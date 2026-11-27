
# ==========================================================
# SQLGUARD - SECURITY INTELLIGENCE CENTER
# INTELLIGENT SQL INJECTION SCANNER ENGINE
# STAGE 7.5 - SCAN INTELLIGENCE & ASSESSMENT
# ==========================================================

import time
import requests

from scanner.payloads import (
    ERROR_PROBES,
    BOOLEAN_PROBES
)

from scanner.response_analyzer import (
    analyze_error_response,
    analyze_boolean_responses
)

from scanner.risk_analyzer import (
    calculate_risk,
    build_scan_assessment,
    assess_parameter
)

from scanner.target_validator import validate_lab_target


class ScanError(RuntimeError):
    """Raised when a scanning operation fails."""
    pass


class SQLInjectionScanner:

    def __init__(
        self,
        timeout=8,
        max_response_bytes=1000000,
        delay=0.35
    ):

        self.timeout = timeout
        self.max_response_bytes = max_response_bytes
        self.delay = delay

        self.session = requests.Session()
        self.session.trust_env = False

        self.session.headers.update({
            "User-Agent": "SQLGUARD/1.0"
        })

    # ------------------------------------------------------
    # PARAMETER VALIDATION
    # ------------------------------------------------------

    def _validate_parameters(self, parameters):

        if not isinstance(parameters, dict) or not parameters:
            raise ScanError("Provide at least one parameter.")

        clean = {}

        for key, value in parameters.items():

            if not isinstance(key, str) or not key:
                raise ScanError("Invalid parameter name.")

            if isinstance(value, (dict, list, tuple)):
                raise ScanError(
                    "Parameter values must be simple values."
                )

            clean[key] = str(value)

        return clean

    # ------------------------------------------------------
    # HTTP REQUEST HANDLER
    # ------------------------------------------------------

    def _request(self, url, method, parameters):

        response = None

        try:

            response = self.session.request(
                method=method,
                url=url,
                params=parameters if method == "GET" else None,
                data=parameters if method == "POST" else None,
                timeout=self.timeout,
                allow_redirects=False,
                stream=True,
                verify=True
            )

            chunks = []
            size = 0

            for chunk in response.iter_content(
                chunk_size=8192
            ):

                if not chunk:
                    continue

                size += len(chunk)

                if size > self.max_response_bytes:
                    raise ScanError(
                        "Response size limit exceeded."
                    )

                chunks.append(chunk)

            body = b"".join(chunks).decode(
                response.encoding or "utf-8",
                errors="replace"
            )

            return {
                "status_code": response.status_code,
                "text": body,
                "url": response.url
            }

        except requests.RequestException as exc:

            raise ScanError(
                f"HTTP request failed: {exc}"
            ) from exc

        finally:

            if response is not None:
                response.close()

    # ------------------------------------------------------
    # FINDING CREATION
    # ------------------------------------------------------

    def _create_finding(
        self,
        parameter_name,
        finding_type,
        indicators,
        description,
        evidence,
        recommendation
    ):

        risk = calculate_risk(indicators)

        return {
            "parameter": parameter_name,
            "type": finding_type,
            "severity": risk["severity"],
            "confidence": risk["confidence"],
            "risk_score": risk["risk_score"],
            "risk_basis": risk["risk_basis"],
            "description": description,
            "evidence": evidence,
            "recommendation": recommendation,
            "verification_required": True
        }

    # ------------------------------------------------------
    # SINGLE PARAMETER SCAN
    # ------------------------------------------------------

    def scan_parameter(
        self,
        url,
        parameter_name,
        parameter_value,
        method="GET",
        base_parameters=None
    ):

        method = method.upper()

        if method not in ("GET", "POST"):
            raise ScanError(
                "Only GET and POST are supported."
            )

        validate_lab_target(url)

        if not parameter_name:
            raise ScanError(
                "Parameter name cannot be empty."
            )

        original_parameters = self._validate_parameters(
            base_parameters or {
                parameter_name: parameter_value
            }
        )

        original_parameters[parameter_name] = str(
            parameter_value
        )

        def make_test_parameters(value):

            test_data = dict(original_parameters)
            test_data[parameter_name] = value

            return test_data

        # --------------------------------------------------
        # BASELINE REQUEST
        # --------------------------------------------------

        baseline = self._request(
            url,
            method,
            original_parameters
        )

        time.sleep(self.delay)

        findings = []

        evidence = {
            "baseline_status": baseline["status_code"],
            "error_probe_results": []
        }

        # --------------------------------------------------
        # ERROR-BASED INDICATOR TESTING
        # --------------------------------------------------

        for payload in ERROR_PROBES:

            test_response = self._request(
                url,
                method,
                make_test_parameters(
                    str(parameter_value) + payload
                )
            )

            analysis = analyze_error_response(
                test_response["text"]
            )

            probe_evidence = {
                "probe": repr(payload),
                "status_code": test_response["status_code"],
                "sql_error_detected": analysis[
                    "possible_sql_error"
                ],
                "indicators": analysis["indicators"]
            }

            evidence["error_probe_results"].append(
                probe_evidence
            )

            if analysis["possible_sql_error"]:

                findings.append(
                    self._create_finding(
                        parameter_name=parameter_name,
                        finding_type="Error-based indicator",
                        indicators=analysis,
                        description=(
                            "A database error signature appeared "
                            "after a test probe. This requires "
                            "manual verification."
                        ),
                        evidence={
                            "baseline_status": baseline["status_code"],
                            "probe_result": probe_evidence
                        },
                        recommendation=(
                            "Use parameterized queries and avoid "
                            "exposing database error details."
                        )
                    )
                )

            time.sleep(self.delay)

        # --------------------------------------------------
        # BOOLEAN-RESPONSE DIFFERENCE TESTING
        # --------------------------------------------------

        true_value = (
            str(parameter_value)
            + BOOLEAN_PROBES["true"]
        )

        false_value = (
            str(parameter_value)
            + BOOLEAN_PROBES["false"]
        )

        true_response = self._request(
            url,
            method,
            make_test_parameters(true_value)
        )

        time.sleep(self.delay)

        false_response = self._request(
            url,
            method,
            make_test_parameters(false_value)
        )

        boolean_analysis = analyze_boolean_responses(
            baseline["text"],
            true_response["text"],
            false_response["text"]
        )

        boolean_evidence = {
            **boolean_analysis,
            "baseline_status": baseline["status_code"],
            "true_status": true_response["status_code"],
            "false_status": false_response["status_code"]
        }

        evidence["boolean_test"] = boolean_evidence

        if boolean_analysis["possible_boolean_difference"]:

            findings.append(
                self._create_finding(
                    parameter_name=parameter_name,
                    finding_type="Boolean-response difference",
                    indicators=boolean_analysis,
                    description=(
                        "True-like and false-like probes produced "
                        "different responses. This may indicate "
                        "input-dependent application behaviour "
                        "and requires manual verification."
                    ),
                    evidence=boolean_evidence,
                    recommendation=(
                        "Review server-side SQL query construction "
                        "and use parameterized queries. Verify "
                        "whether the response difference is caused "
                        "by SQL query behaviour."
                    )
                )
            )

        # --------------------------------------------------
        # PARAMETER ASSESSMENT
        # --------------------------------------------------

        parameter_result = {
            "target": url,
            "method": method,
            "parameter": parameter_name,
            "findings": findings,
            "finding_count": len(findings),
            "status": (
                "indicators_found"
                if findings
                else "no_indicators_detected"
            ),
            "note": (
                "Findings are heuristic indicators, not proof "
                "of an exploitable SQL injection. No indicators "
                "detected does not prove the parameter is secure."
            ),
            "evidence": evidence
        }

        parameter_result["risk_assessment"] = assess_parameter(
            parameter_result
        )

        return parameter_result

    # ------------------------------------------------------
    # COMPLETE TARGET SCAN
    # ------------------------------------------------------

    def scan(
        self,
        target_url,
        method="GET",
        parameters=None
    ):

        method = method.upper()

        if method not in ("GET", "POST"):
            raise ScanError(
                "Only GET and POST are supported."
            )

        validate_lab_target(target_url)

        clean_parameters = self._validate_parameters(
            parameters
        )

        results = []

        for name, value in clean_parameters.items():

            result = self.scan_parameter(
                target_url,
                name,
                value,
                method=method,
                base_parameters=clean_parameters
            )

            results.append(result)

        # --------------------------------------------------
        # COLLECT ALL FINDINGS
        # --------------------------------------------------

        all_findings = [
            finding
            for item in results
            for finding in item["findings"]
        ]

        # --------------------------------------------------
        # SEVERITY SUMMARY
        # --------------------------------------------------

        severity_counts = {
            "Critical": 0,
            "High": 0,
            "Medium": 0,
            "Low": 0,
            "Informational": 0
        }

        for finding in all_findings:

            severity = finding.get("severity")

            if severity in severity_counts:
                severity_counts[severity] += 1

        # --------------------------------------------------
        # CONFIDENCE SUMMARY
        # --------------------------------------------------

        confidence_counts = {
            "High": 0,
            "Medium": 0,
            "Low": 0,
            "Not assessed": 0
        }

        for finding in all_findings:

            confidence = finding.get(
                "confidence",
                "Not assessed"
            )

            if confidence in confidence_counts:
                confidence_counts[confidence] += 1

        # --------------------------------------------------
        # OVERALL SCAN INTELLIGENCE
        # --------------------------------------------------

        assessment = build_scan_assessment(
            results,
            all_findings
        )

        # --------------------------------------------------
        # FINAL SCAN RESULT
        # --------------------------------------------------

        return {
            "target": target_url,
            "method": method,
            "parameters_tested": len(results),
            "total_findings": len(all_findings),
            "severity_summary": severity_counts,
            "confidence_summary": confidence_counts,
            "risk_assessment": assessment,
            "results": results,
            "assessment_note": (
                "Risk scores are heuristic prioritization "
                "indicators based on severity and confidence. "
                "They are not probabilities of exploitation "
                "or proof of SQL injection."
            )
        }

    # ------------------------------------------------------
    # SCAN URL
    # ------------------------------------------------------

    def scan_url(self, target_url):

        from scanner.parameter_extractor import (
            extract_url_parameters
        )

        parameters = extract_url_parameters(
            target_url
        )

        if not parameters:
            raise ScanError(
                "No query parameters found in the URL."
            )

        return self.scan(
            target_url,
            method="GET",
            parameters=parameters
        )

    # ------------------------------------------------------
    # CLOSE SESSION
    # ------------------------------------------------------

    def close(self):

        self.session.close()
