
# ==========================================================
# SQLGUARD - INTELLIGENT RISK ANALYZER
# STAGE 7.5 - SCAN INTELLIGENCE & ASSESSMENT
# ==========================================================


SEVERITY_WEIGHTS = {
    "Critical": 100,
    "High": 75,
    "Medium": 50,
    "Low": 25,
    "Informational": 0
}

CONFIDENCE_WEIGHTS = {
    "High": 1.0,
    "Medium": 0.70,
    "Low": 0.40,
    "Not assessed": 0.20
}


def _assessment_label(score):
    if score >= 80:
        return "Critical"
    if score >= 60:
        return "High"
    if score >= 40:
        return "Medium"
    if score >= 20:
        return "Low"
    return "Informational"


def calculate_risk(indicators):
    """
    Calculate finding-level severity, confidence and
    confidence-adjusted heuristic risk score.

    Scores are prioritization indicators, not probabilities
    of exploitability.
    """

    if not isinstance(indicators, dict):
        return {
            "severity": "Informational",
            "confidence": "Not assessed",
            "risk_score": 0,
            "risk_basis": "No structured indicators were available."
        }

    sql_error = (
        bool(indicators.get("possible_sql_error", False))
        or bool(indicators.get("indicators", []))
    )

    boolean_difference = bool(
        indicators.get("possible_boolean_difference", False)
    )

    if sql_error:
        severity = "High"
        confidence = "Medium"
        basis = (
            "A database error signature was detected. "
            "Application behaviour and the response context "
            "require manual verification."
        )

    elif boolean_difference:
        severity = "Medium"
        confidence = "Low"
        basis = (
            "True-like and false-like probes produced different "
            "responses. Normal application behaviour may explain "
            "the difference."
        )

    else:
        severity = "Informational"
        confidence = "Not assessed"
        basis = "No supported detection indicator was identified."

    raw_weight = SEVERITY_WEIGHTS[severity]
    confidence_weight = CONFIDENCE_WEIGHTS[confidence]

    risk_score = round(raw_weight * confidence_weight)

    return {
        "severity": severity,
        "confidence": confidence,
        "risk_score": risk_score,
        "risk_basis": basis
    }


def assess_finding(finding):
    """
    Normalize and score an existing scanner finding.
    """

    if not isinstance(finding, dict):
        finding = {}

    severity = str(
        finding.get("severity", "Informational")
    ).title()

    confidence = str(
        finding.get("confidence", "Not assessed")
    ).title()

    severity_weight = SEVERITY_WEIGHTS.get(
        severity,
        0
    )

    confidence_weight = CONFIDENCE_WEIGHTS.get(
        confidence,
        0.20
    )

    score = round(
        severity_weight * confidence_weight
    )

    return {
        "severity": severity,
        "confidence": confidence,
        "risk_score": score,
        "assessment": _assessment_label(score),
        "risk_basis": finding.get(
            "risk_basis",
            "Score is based on finding severity and confidence."
        )
    }


def assess_parameter(parameter_result):
    """
    Generate a risk assessment for one tested parameter.
    """

    if not isinstance(parameter_result, dict):
        parameter_result = {}

    findings = parameter_result.get("findings", [])

    if not isinstance(findings, list):
        findings = []

    scored_findings = [
        assess_finding(finding)
        for finding in findings
        if isinstance(finding, dict)
    ]

    if not scored_findings:
        return {
            "parameter": parameter_result.get(
                "parameter",
                "Unknown"
            ),
            "finding_count": 0,
            "risk_score": 0,
            "assessment": "Informational",
            "highest_severity": "Informational",
            "highest_confidence": "Not assessed",
            "interpretation": (
                "No potential indicators were detected for "
                "this parameter during the scan."
            )
        }

    # Use the strongest individual finding as the base.
    highest_score = max(
        item["risk_score"]
        for item in scored_findings
    )

    # Additional findings increase prioritization slightly.
    corroboration_bonus = min(
        10,
        max(0, len(scored_findings) - 1) * 4
    )

    score = min(
        100,
        highest_score + corroboration_bonus
    )

    severity_order = {
        "Informational": 0,
        "Low": 1,
        "Medium": 2,
        "High": 3,
        "Critical": 4
    }

    highest = max(
        scored_findings,
        key=lambda item: severity_order.get(
            item["severity"],
            0
        )
    )

    return {
        "parameter": parameter_result.get(
            "parameter",
            "Unknown"
        ),
        "finding_count": len(scored_findings),
        "risk_score": score,
        "assessment": _assessment_label(score),
        "highest_severity": highest["severity"],
        "highest_confidence": highest["confidence"],
        "interpretation": (
            f"{len(scored_findings)} potential indicator(s) "
            f"were identified for this parameter. "
            f"The highest severity is {highest['severity']} "
            f"with {highest['confidence']} confidence. "
            "Manual verification is required."
        )
    }


def build_scan_assessment(results, findings):
    """
    Generate an overall assessment and parameter comparison.

    The overall score uses the strongest finding score and a
    small corroboration adjustment for additional findings.
    It is not a probability of successful exploitation.
    """

    if not isinstance(results, list):
        results = []

    if not isinstance(findings, list):
        findings = []

    parameter_assessments = [
        assess_parameter(item)
        for item in results
        if isinstance(item, dict)
    ]

    finding_assessments = [
        assess_finding(item)
        for item in findings
        if isinstance(item, dict)
    ]

    if not finding_assessments:
        return {
            "risk_score": 0,
            "assessment": "Informational",
            "overall_status": "No potential indicators detected",
            "finding_count": 0,
            "parameters_assessed": len(parameter_assessments),
            "parameter_assessments": parameter_assessments,
            "interpretation": (
                "No potential SQL injection indicators were detected "
                "by the configured checks. This does not prove that "
                "the target is secure."
            ),
            "limitations": (
                "The score reflects configured heuristic checks only. "
                "It is not a probability of exploitability or a "
                "comprehensive security rating."
            )
        }

    highest_score = max(
        item["risk_score"]
        for item in finding_assessments
    )

    corroboration_bonus = min(
        10,
        max(0, len(finding_assessments) - 1) * 4
    )

    overall_score = min(
        100,
        highest_score + corroboration_bonus
    )

    severity_order = {
        "Informational": 0,
        "Low": 1,
        "Medium": 2,
        "High": 3,
        "Critical": 4
    }

    highest = max(
        finding_assessments,
        key=lambda item: severity_order.get(
            item["severity"],
            0
        )
    )

    return {
        "risk_score": overall_score,
        "assessment": _assessment_label(overall_score),
        "overall_status": "Potential indicators detected",
        "finding_count": len(finding_assessments),
        "parameters_assessed": len(parameter_assessments),
        "highest_severity": highest["severity"],
        "highest_confidence": highest["confidence"],
        "parameter_assessments": parameter_assessments,
        "interpretation": (
            f"{len(finding_assessments)} potential finding(s) were "
            f"identified across {len(parameter_assessments)} "
            f"parameter(s). The overall heuristic assessment is "
            f"{_assessment_label(overall_score)}. "
            "All findings require manual verification."
        ),
        "limitations": (
            "This score is a prioritization aid based on observed "
            "severity and confidence. It is not a probability of "
            "exploitation, proof of SQL injection, or a guarantee "
            "of security."
        )
    }
