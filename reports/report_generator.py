
import json
import html
from io import BytesIO
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)


# ==========================================================
# SQLGUARD - STAGE 7.5
# SECURITY INTELLIGENCE & ASSESSMENT REPORTS
# ==========================================================

DARK = colors.HexColor("#111111")
RED = colors.HexColor("#B91C1C")
DARK_RED = colors.HexColor("#7F1D1D")
LIGHT_RED = colors.HexColor("#FEE2E2")
LIGHT_GREY = colors.HexColor("#F3F4F6")
MID_GREY = colors.HexColor("#6B7280")
BORDER = colors.HexColor("#D1D5DB")
WHITE = colors.white


# ==========================================================
# DATA NORMALIZATION
# ==========================================================

def _safe_text(value, default="N/A"):
    if value is None:
        return default

    if isinstance(value, (dict, list)):
        return json.dumps(value, indent=2, ensure_ascii=False, default=str)

    return str(value)


def _get_result(scan_record):
    if not isinstance(scan_record, dict):
        return {}

    result = scan_record.get("result", {})

    if isinstance(result, str):
        try:
            result = json.loads(result)
        except (json.JSONDecodeError, TypeError):
            return {}

    return result if isinstance(result, dict) else {}


def _get_findings(result):
    findings = []
    parameter_results = result.get("results", [])

    if not isinstance(parameter_results, list):
        return findings

    for parameter_result in parameter_results:
        if not isinstance(parameter_result, dict):
            continue

        parameter_findings = parameter_result.get("findings", [])

        if not isinstance(parameter_findings, list):
            continue

        for finding in parameter_findings:
            if not isinstance(finding, dict):
                continue

            normalized = dict(finding)

            if not normalized.get("parameter"):
                normalized["parameter"] = parameter_result.get(
                    "parameter",
                    "N/A"
                )

            findings.append(normalized)

    return findings


def _severity_summary(result, findings):
    supplied = result.get("severity_summary", {})

    severity_levels = [
        "Critical",
        "High",
        "Medium",
        "Low",
        "Informational"
    ]

    summary = {}

    for level in severity_levels:
        if isinstance(supplied, dict) and level in supplied:
            try:
                summary[level] = int(supplied[level])
            except (TypeError, ValueError):
                summary[level] = 0
        else:
            summary[level] = sum(
                1 for finding in findings
                if str(finding.get("severity", "")).lower() == level.lower()
            )

    return summary


def _confidence_summary(findings):
    levels = ["High", "Medium", "Low", "Not assessed"]

    return {
        level: sum(
            1 for finding in findings
            if str(
                finding.get("confidence", "Not assessed")
            ).lower() == level.lower()
        )
        for level in levels
    }


def _get_risk_assessment(result):
    assessment = result.get("risk_assessment", {})
    return assessment if isinstance(assessment, dict) else {}


def _escape(value):
    return html.escape(_safe_text(value), quote=True)


def _format_evidence_value(value):
    if value is None:
        return "Not available"

    if isinstance(value, bool):
        return "Yes" if value else "No"

    if isinstance(value, float):
        return f"{value:.4f}"

    if isinstance(value, (dict, list)):
        return json.dumps(value, indent=2, ensure_ascii=False, default=str)

    return str(value)


# ==========================================================
# TECHNICAL EVIDENCE
# ==========================================================

def _find_evidence(finding):
    for key in (
        "evidence",
        "technical_evidence",
        "details",
        "analysis"
    ):
        value = finding.get(key)

        if isinstance(value, dict):
            return value

    return {}


def _collect_evidence_rows(evidence):
    rows = []

    preferred_labels = [
        "baseline_status",
        "true_status",
        "false_status",
        "baseline_true_similarity",
        "baseline_false_similarity",
        "true_false_similarity",
        "true_length_delta",
        "false_length_delta"
    ]

    for key in preferred_labels:
        if key in evidence:
            rows.append((
                key.replace("_", " ").title(),
                _format_evidence_value(evidence[key])
            ))

    for key, value in evidence.items():
        if key in preferred_labels:
            continue

        rows.append((
            key.replace("_", " ").title(),
            _format_evidence_value(value)
        ))

    return rows


# ==========================================================
# RISK AND CONFIDENCE EXPLANATIONS
# ==========================================================

def _risk_explanation(severity):
    explanations = {
        "Critical": (
            "Critical severity indicates a potentially serious "
            "security issue requiring immediate investigation."
        ),
        "High": (
            "High severity indicates a potentially significant "
            "security concern requiring prompt verification."
        ),
        "Medium": (
            "Medium severity indicates a potentially meaningful "
            "response difference that needs further verification."
        ),
        "Low": (
            "Low severity indicates a limited or less conclusive "
            "indicator that should be reviewed."
        ),
        "Informational": (
            "Informational results do not currently indicate a "
            "confirmed security issue."
        )
    }

    return explanations.get(
        str(severity),
        "Severity requires manual interpretation."
    )


def _confidence_explanation(confidence):
    explanations = {
        "High": (
            "High confidence means the observed indicators are "
            "stronger, but manual verification is still required."
        ),
        "Medium": (
            "Medium confidence means the observed indicators are "
            "suggestive but may have alternative explanations."
        ),
        "Low": (
            "Low confidence means the response difference may have "
            "another explanation, such as normal application behavior."
        ),
        "Not assessed": (
            "Confidence has not been assessed for this result."
        )
    }

    return explanations.get(
        str(confidence),
        "Confidence requires manual verification."
    )


def _recommendation(finding):
    recommendation = finding.get("recommendation")

    if recommendation:
        return _safe_text(recommendation)

    return (
        "Review server-side SQL query construction and use "
        "parameterized queries. Validate and safely handle input."
    )


# ==========================================================
# JSON REPORT
# ==========================================================

def generate_json_report(scan_record):
    if not isinstance(scan_record, dict):
        scan_record = {}

    result = _get_result(scan_record)
    findings = _get_findings(result)

    severity_summary = _severity_summary(result, findings)
    confidence_summary = _confidence_summary(findings)
    risk_assessment = _get_risk_assessment(result)

    enhanced_findings = []

    for index, finding in enumerate(findings, start=1):
        severity = finding.get("severity", "Informational")
        confidence = finding.get("confidence", "Not assessed")

        enhanced_findings.append({
            "finding_number": index,
            "type": finding.get("type", "Unknown"),
            "parameter": finding.get("parameter", "N/A"),
            "severity": severity,
            "confidence": confidence,
            "risk_score": finding.get("risk_score", 0),
            "risk_basis": finding.get("risk_basis", "Not available"),
            "description": finding.get("description", "N/A"),
            "risk_interpretation": _risk_explanation(severity),
            "confidence_interpretation": _confidence_explanation(
                confidence
            ),
            "technical_evidence": _find_evidence(finding),
            "recommendation": _recommendation(finding),
            "original_finding": finding
        })

    report = {
        "report_title": "SQLGUARD Security Assessment Report",
        "application": "SQLGUARD",

        "report_generated_at": datetime.now().astimezone().isoformat(),

        "scan_information": {
            "scan_id": scan_record.get("id"),
            "target": scan_record.get("target_url", "N/A"),
            "status": scan_record.get("scan_status", "N/A"),
            "created_at": scan_record.get("created_at", "N/A"),
            "method": result.get("method", "N/A"),
            "findings_count": len(findings),
            "parameters_tested": result.get(
                "parameters_tested",
                "N/A"
            )
        },

        "executive_summary": {
            "overall_assessment": (
                "Potential indicators detected"
                if findings
                else "No potential indicators detected"
            ),
            "severity_distribution": severity_summary,
            "confidence_distribution": confidence_summary
        },

        "risk_assessment": risk_assessment,

        "findings": enhanced_findings,

        "scan_result": result,

        "important_notes": [
            "Findings are heuristic indicators, not proof of an exploitable vulnerability.",
            "All findings require manual verification.",
            "Risk scores are prioritization aids, not probabilities of exploitation.",
            "Absence of detected indicators does not guarantee that a system is secure.",
            "Only scan systems you own or have explicit permission to test."
        ]
    }

    output = BytesIO()

    output.write(
        json.dumps(
            report,
            indent=4,
            ensure_ascii=False,
            default=str
        ).encode("utf-8")
    )

    output.seek(0)
    return output


# ==========================================================
# PDF FOOTER
# ==========================================================

def _draw_footer(canvas, document):
    canvas.saveState()

    page_width, _ = A4

    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)

    canvas.line(
        18 * mm,
        14 * mm,
        page_width - 18 * mm,
        14 * mm
    )

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MID_GREY)

    canvas.drawString(
        18 * mm,
        9 * mm,
        "SQLGUARD | Security Assessment Report"
    )

    canvas.drawRightString(
        page_width - 18 * mm,
        9 * mm,
        f"Page {document.page}"
    )

    canvas.restoreState()


# ==========================================================
# PDF TABLE HELPER
# ==========================================================

def _create_report_table(
    data,
    col_widths,
    header_background=DARK_RED
):
    table = Table(
        data,
        colWidths=col_widths,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_background),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("BACKGROUND", (0, 1), (-1, -1), LIGHT_GREY),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7)
    ]))

    return table


def _create_key_value_table(rows, col_widths):
    data = []

    for label, value in rows:
        data.append([
            Paragraph(f"<b>{_escape(label)}</b>", _PDF_STYLES["small"]),
            Paragraph(_escape(value), _PDF_STYLES["small"])
        ])

    table = Table(data, colWidths=col_widths, hAlign="LEFT")

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), LIGHT_RED),
        ("BACKGROUND", (1, 0), (1, -1), WHITE),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7)
    ]))

    return table


# ==========================================================
# PDF REPORT
# ==========================================================

_PDF_STYLES = {}


def generate_pdf_report(scan_record):
    global _PDF_STYLES

    if not isinstance(scan_record, dict):
        scan_record = {}

    output = BytesIO()

    document = SimpleDocTemplate(
        output,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=17 * mm,
        bottomMargin=22 * mm,
        title="SQLGUARD Security Assessment Report",
        author="SQLGUARD"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "SQLGuardTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=25,
        leading=30,
        alignment=1,
        textColor=RED,
        spaceAfter=5
    )

    subtitle_style = ParagraphStyle(
        "SQLGuardSubtitle",
        parent=styles["Normal"],
        fontSize=11,
        alignment=1,
        textColor=MID_GREY,
        spaceAfter=18
    )

    heading_style = ParagraphStyle(
        "SQLGuardHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=18,
        textColor=DARK_RED,
        spaceBefore=13,
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        "SQLGuardBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        spaceAfter=5,
        wordWrap="CJK"
    )

    small_style = ParagraphStyle(
        "SQLGuardSmall",
        parent=body_style,
        fontSize=8,
        leading=11
    )

    finding_title_style = ParagraphStyle(
        "FindingTitle",
        parent=styles["Heading3"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=DARK_RED,
        spaceBefore=8,
        spaceAfter=7
    )

    evidence_style = ParagraphStyle(
        "EvidenceValue",
        parent=small_style,
        wordWrap="CJK"
    )

    closing_style = ParagraphStyle(
        "ReportClosing",
        parent=body_style,
        alignment=1,
        textColor=MID_GREY,
        fontSize=8
    )

    _PDF_STYLES = {
        "small": small_style
    }

    story = []

    result = _get_result(scan_record)
    findings = _get_findings(result)

    severity_summary = _severity_summary(result, findings)
    confidence_summary = _confidence_summary(findings)
    risk_assessment = _get_risk_assessment(result)

    # ------------------------------------------------------
    # COVER
    # ------------------------------------------------------

    story.append(Spacer(1, 8 * mm))
    story.append(Paragraph("SQLGUARD", title_style))

    story.append(
        Paragraph(
            "SQL Injection Security Assessment Report",
            subtitle_style
        )
    )

    # ------------------------------------------------------
    # EXECUTIVE SUMMARY
    # ------------------------------------------------------

    story.append(
        Paragraph("EXECUTIVE SUMMARY", heading_style)
    )

    overall_assessment = (
        "Potential indicators detected"
        if findings
        else "No potential indicators detected"
    )

    summary_text = (
        f"<b>Scan result:</b> {_escape(overall_assessment)}<br/>"
        f"<b>Total findings:</b> {len(findings)}<br/>"
        f"<b>Scan method:</b> {_escape(result.get('method', 'N/A'))}<br/>"
        f"<b>Parameters tested:</b> "
        f"{_escape(result.get('parameters_tested', 'N/A'))}"
    )

    story.append(Paragraph(summary_text, body_style))
    story.append(Spacer(1, 5))

    # ------------------------------------------------------
    # SCAN INFORMATION
    # ------------------------------------------------------

    story.append(
        Paragraph("SCAN INFORMATION", heading_style)
    )

    scan_data = [
        ("Scan ID", _safe_text(scan_record.get("id"))),
        ("Target URL", _safe_text(scan_record.get("target_url"))),
        ("Scan Date", _safe_text(scan_record.get("created_at"))),
        ("Status", _safe_text(scan_record.get("scan_status"))),
        ("HTTP Method", _safe_text(result.get("method"))),
        ("Findings", str(len(findings)))
    ]

    story.append(
        _create_key_value_table(
            scan_data,
            [42 * mm, 121 * mm]
        )
    )

    # ------------------------------------------------------
    # OVERALL RISK ASSESSMENT - STAGE 7.5
    # ------------------------------------------------------

    story.append(
        Paragraph("OVERALL RISK ASSESSMENT", heading_style)
    )

    risk_score = risk_assessment.get("risk_score", 0)
    risk_label = risk_assessment.get("assessment", "Not assessed")

    risk_status = risk_assessment.get(
        "overall_status",
        "Assessment unavailable"
    )

    risk_interpretation = risk_assessment.get(
        "interpretation",
        "No risk interpretation is available."
    )

    risk_data = [
        ("Assessment", _safe_text(risk_label)),
        ("Risk Score", f"{_safe_text(risk_score)}/100"),
        ("Overall Status", _safe_text(risk_status)),
        (
            "Findings Assessed",
            str(risk_assessment.get("finding_count", 0))
        ),
        (
            "Parameters Assessed",
            str(risk_assessment.get("parameters_assessed", 0))
        ),
        (
            "Highest Severity",
            _safe_text(risk_assessment.get("highest_severity", "N/A"))
        ),
        (
            "Highest Confidence",
            _safe_text(risk_assessment.get("highest_confidence", "N/A"))
        )
    ]

    story.append(
        _create_key_value_table(
            risk_data,
            [48 * mm, 115 * mm]
        )
    )

    story.append(Spacer(1, 8))

    story.append(
        Paragraph("<b>Assessment Interpretation</b>", body_style)
    )

    story.append(
        Paragraph(
            _escape(risk_interpretation),
            body_style
        )
    )

    # ------------------------------------------------------
    # PARAMETER-LEVEL RISK COMPARISON
    # ------------------------------------------------------

    story.append(
        Paragraph(
            "PARAMETER-LEVEL RISK COMPARISON",
            heading_style
        )
    )

    parameter_assessments = risk_assessment.get(
        "parameter_assessments",
        []
    )

    parameter_data = [
        ["Parameter", "Score", "Assessment", "Findings"]
    ]

    if isinstance(parameter_assessments, list):
        for item in parameter_assessments:
            if not isinstance(item, dict):
                continue

            parameter_data.append([
                Paragraph(
                    _escape(item.get("parameter")),
                    small_style
                ),
                _escape(item.get("risk_score", 0)),
                _escape(item.get("assessment", "Not assessed")),
                _escape(item.get("finding_count", 0))
            ])

    if len(parameter_data) > 1:
        story.append(
            _create_report_table(
                parameter_data,
                [
                    55 * mm,
                    25 * mm,
                    45 * mm,
                    38 * mm
                ]
            )
        )
    else:
        story.append(
            Paragraph(
                "No parameter-level risk assessments are available.",
                small_style
            )
        )

    limitations = risk_assessment.get("limitations")

    if limitations:
        story.append(Spacer(1, 6))
        story.append(
            Paragraph(
                f"<b>Scoring limitations:</b> {_escape(limitations)}",
                small_style
            )
        )

    story.append(Spacer(1, 5))

    # ------------------------------------------------------
    # SEVERITY DISTRIBUTION
    # ------------------------------------------------------

    story.append(
        Paragraph("SEVERITY DISTRIBUTION", heading_style)
    )

    severity_data = [
        ["Severity", "Finding Count"]
    ]

    for level, count in severity_summary.items():
        severity_data.append([level, str(count)])

    story.append(
        _create_report_table(
            severity_data,
            [100 * mm, 63 * mm]
        )
    )

    # ------------------------------------------------------
    # CONFIDENCE DISTRIBUTION
    # ------------------------------------------------------

    story.append(
        Paragraph("CONFIDENCE DISTRIBUTION", heading_style)
    )

    confidence_data = [
        ["Confidence", "Finding Count"]
    ]

    for level, count in confidence_summary.items():
        confidence_data.append([level, str(count)])

    story.append(
        _create_report_table(
            confidence_data,
            [100 * mm, 63 * mm],
            header_background=DARK
        )
    )

    # ------------------------------------------------------
    # DETAILED FINDINGS
    # ------------------------------------------------------

    story.append(
        Paragraph("DETAILED FINDINGS", heading_style)
    )

    if not findings:
        story.append(
            Paragraph(
                "No potential findings were reported during this scan. "
                "This does not prove that the target is secure.",
                body_style
            )
        )

    for index, finding in enumerate(findings, start=1):
        severity = finding.get("severity", "Informational")
        confidence = finding.get("confidence", "Not assessed")

        finding_type = finding.get("type", "Unknown")
        parameter = finding.get("parameter", "N/A")
        description = finding.get("description", "N/A")

        evidence = _find_evidence(finding)
        evidence_rows = _collect_evidence_rows(evidence)

        story.append(
            Paragraph(
                f"FINDING {index:02d} — {_escape(finding_type)}",
                finding_title_style
            )
        )

        finding_info = [
            ("Affected Parameter", _safe_text(parameter)),
            ("Severity", _safe_text(severity)),
            ("Confidence", _safe_text(confidence)),
            (
                "Finding Risk Score",
                _safe_text(finding.get("risk_score", "N/A"))
            )
        ]

        story.append(
            _create_key_value_table(
                finding_info,
                [42 * mm, 121 * mm]
            )
        )

        story.append(Spacer(1, 7))

        story.append(
            Paragraph("<b>Description</b>", body_style)
        )

        story.append(
            Paragraph(_escape(description), body_style)
        )

        story.append(
            Paragraph("<b>Risk Interpretation</b>", body_style)
        )

        story.append(
            Paragraph(
                _escape(_risk_explanation(severity)),
                body_style
            )
        )

        story.append(
            Paragraph("<b>Confidence Interpretation</b>", body_style)
        )

        story.append(
            Paragraph(
                _escape(_confidence_explanation(confidence)),
                body_style
            )
        )

        # Technical evidence

        story.append(
            Paragraph("TECHNICAL EVIDENCE", body_style)
        )

        if evidence_rows:
            evidence_data = [
                [
                    Paragraph("<b>Evidence Metric</b>", small_style),
                    Paragraph("<b>Observed Value</b>", small_style)
                ]
            ]

            for label, value in evidence_rows:
                evidence_data.append([
                    Paragraph(_escape(label), small_style),
                    Paragraph(_escape(value), evidence_style)
                ])

            evidence_table = Table(
                evidence_data,
                colWidths=[60 * mm, 103 * mm],
                repeatRows=1
            )

            evidence_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), DARK),
                ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
                ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
                    WHITE,
                    LIGHT_GREY
                ]),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
            ]))

            story.append(evidence_table)

        else:
            story.append(
                Paragraph(
                    "No structured technical evidence was available "
                    "for this finding.",
                    small_style
                )
            )

        # Remediation

        story.append(
            Paragraph("RECOMMENDED REMEDIATION", body_style)
        )

        story.append(
            Paragraph(
                _escape(_recommendation(finding)),
                body_style
            )
        )

        story.append(Spacer(1, 12))

    # ------------------------------------------------------
    # IMPORTANT NOTES
    # ------------------------------------------------------

    story.append(
        Paragraph("IMPORTANT NOTES", heading_style)
    )

    notes = [
        "Findings are heuristic indicators, not proof of an exploitable vulnerability.",
        "Manually verify all results before treating them as confirmed vulnerabilities.",
        "The overall risk score is a prioritization aid, not a probability of exploitation.",
        "A scan with no detected indicators does not guarantee that a system is secure.",
        "Only scan systems you own or have explicit permission to test.",
        "Use parameterized queries and safe server-side input handling to reduce SQL injection risk."
    ]

    for note in notes:
        story.append(
            Paragraph(
                f"&bull; {_escape(note)}",
                body_style
            )
        )

    story.append(Spacer(1, 10))

    story.append(
        Paragraph(
            "Generated by SQLGUARD Security Intelligence Center",
            closing_style
        )
    )

    # ------------------------------------------------------
    # BUILD PDF
    # ------------------------------------------------------

    document.build(
        story,
        onFirstPage=_draw_footer,
        onLaterPages=_draw_footer
    )

    output.seek(0)
    return output
