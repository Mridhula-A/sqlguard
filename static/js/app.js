
// ============================================================
// SQLGUARD - SECURITY INTELLIGENCE CENTER
// STAGE 7.5 - ADVANCED SCAN INTELLIGENCE & ASSESSMENT
// ============================================================

"use strict";

const API = {
    health: "/api/health",
    scan: "/api/scan",
    history: "/api/history",
    modules: "/api/modules"
};

// ============================================================
// SELF-CONTAINED UI STYLES
// ============================================================

function injectIntelligenceStyles() {
    if (document.getElementById("sqlguard-stage75-styles")) return;

    const style = document.createElement("style");
    style.id = "sqlguard-stage75-styles";

    style.textContent = `
        .scan-intelligence-card {
            margin: 24px 0;
            padding: 25px;
            border: 1px solid rgba(185,28,28,.4);
            border-radius: 16px;
            background: linear-gradient(145deg,#191919,#101010);
            color: #f5f5f5;
            box-shadow: 0 12px 35px rgba(0,0,0,.25);
        }

        .intelligence-heading { margin-bottom: 22px; }
        .intelligence-eyebrow {
            color: #f87171;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 2px;
            margin-bottom: 9px;
        }

        .intelligence-heading h3 {
            color: #fff;
            font-size: 22px;
            margin: 0 0 8px;
        }

        .intelligence-heading p {
            color: #aaa;
            font-size: 13px;
            line-height: 1.7;
            margin: 0;
        }

        .intelligence-overview {
            display: grid;
            grid-template-columns: minmax(190px,.8fr) 1.5fr;
            gap: 18px;
        }

        .intelligence-score {
            padding: 23px;
            border-radius: 12px;
            background: rgba(185,28,28,.11);
            border: 1px solid rgba(248,113,113,.25);
        }

        .intelligence-score-label,
        .intelligence-score-scale,
        .intelligence-assessment-label {
            color: #aaa;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 1.3px;
        }

        .intelligence-number {
            display: block;
            color: #f87171;
            font-size: 54px;
            line-height: 1.2;
            margin: 9px 0 3px;
        }

        .intelligence-score-track {
            height: 8px;
            margin-top: 18px;
            background: #333;
            border-radius: 20px;
            overflow: hidden;
        }

        .intelligence-score-fill {
            height: 100%;
            border-radius: 20px;
            background: linear-gradient(90deg,#991b1b,#ef4444);
            transition: width .4s ease;
        }

        .intelligence-overview-details {
            padding: 22px;
            border-radius: 12px;
            background: #1d1d1d;
            border: 1px solid #333;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: flex-start;
            gap: 10px;
        }

        .intelligence-assessment {
            font-size: 27px;
            font-weight: 800;
        }

        .critical { color: #f87171 !important; }
        .high { color: #fb923c !important; }
        .medium { color: #fbbf24 !important; }
        .low { color: #4ade80 !important; }
        .informational { color: #93c5fd !important; }

        .intelligence-status {
            color: #eee;
            font-size: 13px;
            font-weight: 700;
        }

        .intelligence-interpretation {
            color: #aaa;
            font-size: 13px;
            line-height: 1.7;
            margin: 0;
        }

        .intelligence-metrics {
            display: grid;
            grid-template-columns: repeat(4,minmax(0,1fr));
            gap: 12px;
            margin-top: 17px;
        }

        .intelligence-metric {
            padding: 16px;
            background: #1d1d1d;
            border: 1px solid #333;
            border-radius: 10px;
            min-width: 0;
        }

        .intelligence-metric-label {
            display: block;
            color: #aaa;
            font-size: 12px;
            margin-bottom: 10px;
        }

        .intelligence-metric-value {
            display: block;
            color: #fff;
            font-size: 18px;
            overflow-wrap: anywhere;
        }

        .parameter-assessment-section { margin-top: 24px; }

        .parameter-assessment-title {
            color: #fff;
            font-size: 16px;
            margin: 0 0 13px;
        }

        .parameter-risk-table {
            width: 100%;
            border: 1px solid #333;
            border-radius: 10px;
            overflow: hidden;
        }

        .parameter-risk-row {
            display: grid;
            grid-template-columns: 1.3fr 1fr 1fr .7fr;
            gap: 10px;
            align-items: center;
            padding: 14px;
            border-top: 1px solid #333;
            color: #ddd;
            font-size: 12px;
        }

        .parameter-risk-header {
            border-top: 0;
            background: #252525;
            color: #f87171;
            font-weight: 800;
            font-size: 10px;
            letter-spacing: .7px;
            text-transform: uppercase;
        }

        .parameter-risk-name {
            font-weight: 700;
            overflow-wrap: anywhere;
        }

        .parameter-risk-badge { font-weight: 800; }

        .intelligence-limitations {
            margin-top: 20px;
            padding: 15px;
            border-left: 3px solid #b91c1c;
            border-radius: 5px;
            background: rgba(185,28,28,.08);
        }

        .intelligence-limitations strong {
            display: block;
            color: #fca5a5;
            font-size: 12px;
            margin-bottom: 7px;
        }

        .intelligence-limitations p {
            color: #bbb;
            font-size: 12px;
            line-height: 1.7;
            margin: 0;
        }

        .intelligence-empty {
            color: #aaa;
            font-size: 13px;
            line-height: 1.6;
        }

        .scan-result-overview {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 18px;
            flex-wrap: wrap;
            padding: 19px;
            margin-bottom: 16px;
            border: 1px solid #333;
            border-radius: 12px;
            background: #191919;
        }

        .scan-overview-details {
            display: flex;
            flex-direction: column;
            gap: 8px;
            min-width: 0;
        }

        .scan-overview-details strong {
            color: #fff;
            font-size: 16px;
        }

        .scan-overview-details span {
            color: #aaa;
            font-size: 13px;
            overflow-wrap: anywhere;
        }

        .scan-overview-stats {
            display: flex;
            gap: 12px;
        }

        .overview-stat {
            min-width: 90px;
            padding: 13px;
            text-align: center;
            background: #252525;
            border-radius: 9px;
        }

        .overview-stat strong {
            display: block;
            color: #f87171;
            font-size: 22px;
        }

        .overview-stat span {
            display: block;
            color: #aaa;
            font-size: 11px;
            margin-top: 5px;
        }

        .scan-result-note {
            margin-top: 18px;
            padding: 14px 16px;
            border-radius: 8px;
            background: #202020;
            color: #aaa;
            font-size: 12px;
            line-height: 1.7;
        }

        .no-findings-card {
            padding: 23px;
            border: 1px solid #333;
            border-radius: 12px;
            background: #191919;
        }

        .no-findings-card strong { color: #4ade80; }
        .no-findings-card p {
            color: #aaa;
            font-size: 13px;
            line-height: 1.7;
        }

        .evidence-metrics-grid {
            display: grid;
            grid-template-columns: repeat(2,minmax(0,1fr));
            gap: 10px;
            margin: 13px 0;
        }

        .evidence-metric {
            padding: 12px;
            border: 1px solid #333;
            border-radius: 8px;
            background: #1b1b1b;
            min-width: 0;
        }

        .evidence-metric-label,
        .evidence-metric-value {
            display: block;
            overflow-wrap: anywhere;
        }

        .evidence-metric-label {
            color: #aaa;
            font-size: 11px;
            margin-bottom: 7px;
        }

        .evidence-metric-value {
            color: #fff;
            font-size: 13px;
        }

        .evidence-row {
            display: flex;
            justify-content: space-between;
            gap: 15px;
            padding: 9px 0;
            border-bottom: 1px solid #333;
            font-size: 12px;
        }

        .evidence-label { color: #aaa; }
        .evidence-value {
            color: #eee;
            text-align: right;
            overflow-wrap: anywhere;
        }

        .evidence-group {
            margin: 11px 0;
            padding: 11px;
            background: #202020;
            border-radius: 7px;
        }

        .evidence-group-title {
            color: #fca5a5;
            font-size: 12px;
            font-weight: 700;
            margin-bottom: 8px;
        }

        .finding-card { margin: 16px 0; }
        .finding-evidence { margin-top: 13px; }

        .finding-evidence summary {
            cursor: pointer;
            color: #fca5a5;
            font-size: 13px;
            font-weight: 700;
            padding: 11px 0;
        }

        .evidence-content {
            padding: 13px;
            border: 1px solid #333;
            border-radius: 8px;
            background: #151515;
        }

        .evidence-empty {
            color: #aaa;
            font-size: 12px;
        }

        .technical-evidence-heading {
            color: #fca5a5;
            font-size: 13px;
            font-weight: 800;
            margin: 12px 0;
        }

        .scan-status.error { color: #f87171; }
        .scan-status.success { color: #4ade80; }

        @media(max-width:750px) {
            .intelligence-overview { grid-template-columns: 1fr; }
            .intelligence-metrics { grid-template-columns: repeat(2,minmax(0,1fr)); }
            .parameter-risk-row {
                grid-template-columns: 1.2fr .8fr 1fr .6fr;
                gap: 6px;
                padding: 11px 8px;
                font-size: 10px;
            }
            .parameter-risk-header { font-size: 9px; }
        }

        @media(max-width:430px) {
            .scan-intelligence-card { padding: 15px; }
            .intelligence-metrics { grid-template-columns: 1fr 1fr; }
            .evidence-metrics-grid { grid-template-columns: 1fr; }
            .scan-result-overview { align-items: stretch; }
        }
    `;

    document.head.appendChild(style);
}

// ============================================================
// SAFE DOM HELPERS
// ============================================================

function createElement(tag, className = "", text = null) {
    const element = document.createElement(tag);

    if (className) element.className = className;

    if (text !== null && text !== undefined) {
        element.textContent = String(text);
    }

    return element;
}

function formatLabel(value) {
    return String(value)
        .replace(/_/g, " ")
        .replace(/([a-z])([A-Z])/g, "$1 $2")
        .replace(/\b\w/g, character => character.toUpperCase());
}

function formatEvidenceValue(value) {
    if (value === null || value === undefined) return "Not available";

    if (typeof value === "boolean") return value ? "Yes" : "No";

    if (typeof value === "number") {
        return Number(value).toLocaleString();
    }

    if (typeof value === "object") {
        return Array.isArray(value)
            ? `${value.length} item(s)`
            : "Details available";
    }

    return String(value);
}

function formatNumber(value, fallback = 0) {
    const number = Number(value);

    return Number.isFinite(number)
        ? number.toLocaleString()
        : fallback;
}

function getObject(value) {
    return value && typeof value === "object" && !Array.isArray(value)
        ? value
        : {};
}

// ============================================================
// APPLICATION HEALTH
// ============================================================

async function checkApplicationHealth() {
    const status = document.getElementById("health-status");
    const message = document.getElementById("health-message");
    const topStatus = document.getElementById("top-health");

    try {
        const response = await fetch(API.health);

        if (!response.ok) throw new Error("Health endpoint returned an error.");

        const data = await response.json();

        if (status) status.textContent = "Operational";
        if (message) message.textContent = data.message || "Backend is running.";
        if (topStatus) topStatus.textContent = "SYSTEM ONLINE";

    } catch (error) {
        if (status) status.textContent = "Unavailable";
        if (message) message.textContent = "Could not connect to Flask backend.";
        if (topStatus) topStatus.textContent = "SYSTEM OFFLINE";

        console.error("Health error:", error);
    }
}

// ============================================================
// SCAN STATUS
// ============================================================

function setScanStatus(message, type = "") {
    const status = document.getElementById("scan-status");
    if (!status) return;

    status.textContent = message;
    status.className = `scan-status ${type}`.trim();
}

// ============================================================
// SEVERITY & CONFIDENCE
// ============================================================

function normalizeSeverity(value) {
    const allowed = ["critical", "high", "medium", "low", "informational"];
    const normalized = String(value || "informational").toLowerCase();

    return allowed.includes(normalized) ? normalized : "informational";
}

function getRiskExplanation(severity, confidence) {
    const explanations = {
        critical: "Critical severity indicates a potentially serious security issue requiring immediate manual investigation.",
        high: "High severity indicates a significant security concern that should be investigated promptly.",
        medium: "Medium severity indicates a potentially meaningful response difference that needs further verification.",
        low: "Low severity indicates a limited or uncertain security indicator.",
        informational: "Informational severity means the scan did not establish a significant security indicator."
    };

    const confidenceText = {
        high: "High confidence means stronger indicators support this finding. Manual verification is still required.",
        medium: "Medium confidence means the observed response provides some supporting evidence.",
        low: "Low confidence means the response difference may have another explanation, such as normal application behavior.",
        "not assessed": "Confidence was not assessed by the scanner."
    };

    const normalizedConfidence = String(confidence || "not assessed").toLowerCase();

    return {
        severity: explanations[severity] || explanations.informational,
        confidence: confidenceText[normalizedConfidence] ||
            "Confidence should be interpreted as an estimate, not proof."
    };
}

// ============================================================
// TECHNICAL EVIDENCE
// ============================================================

function findEvidenceValue(evidence, keys) {
    if (!evidence || typeof evidence !== "object") return undefined;

    for (const key of keys) {
        if (Object.prototype.hasOwnProperty.call(evidence, key)) {
            return evidence[key];
        }
    }

    return undefined;
}

function formatSimilarity(value) {
    if (value === null || value === undefined || value === "") {
        return "Not recorded";
    }

    const number = Number(value);

    if (!Number.isFinite(number)) return String(value);

    return `${(number * 100).toFixed(2)}%`;
}

function formatLengthDelta(value) {
    if (value === null || value === undefined || value === "") {
        return "Not recorded";
    }

    const number = Number(value);

    if (!Number.isFinite(number)) return String(value);

    // Length deltas are measurements, not similarity percentages.
    return `${number > 0 ? "+" : ""}${number.toLocaleString()} characters`;
}

function createEvidenceMetric(label, value) {
    const item = createElement("div", "evidence-metric");

    item.append(
        createElement("span", "evidence-metric-label", label),
        createElement("strong", "evidence-metric-value", value)
    );

    return item;
}

function renderEvidenceRows(container, evidence, depth = 0) {
    if (!evidence || depth > 3) return;

    if (Array.isArray(evidence)) {
        evidence.forEach((item, index) => {
            const group = createElement("div", "evidence-group");

            group.appendChild(
                createElement("div", "evidence-group-title", `Evidence item ${index + 1}`)
            );

            if (item && typeof item === "object") {
                renderEvidenceRows(group, item, depth + 1);
            } else {
                group.appendChild(
                    createElement("div", "evidence-row", formatEvidenceValue(item))
                );
            }

            container.appendChild(group);
        });

        return;
    }

    Object.entries(evidence).forEach(([key, value]) => {
        if (value && typeof value === "object") {
            const group = createElement("div", "evidence-group");

            group.appendChild(
                createElement("div", "evidence-group-title", formatLabel(key))
            );

            renderEvidenceRows(group, value, depth + 1);
            container.appendChild(group);
        } else {
            const row = createElement("div", "evidence-row");

            row.append(
                createElement("span", "evidence-label", formatLabel(key)),
                createElement("span", "evidence-value", formatEvidenceValue(value))
            );

            container.appendChild(row);
        }
    });
}

function renderTechnicalEvidence(container, evidence) {
    const section = createElement("div", "technical-evidence");

    section.appendChild(
        createElement("div", "technical-evidence-heading", "Response Analysis")
    );

    const comparison = createElement("div", "evidence-metrics-grid");

    const metrics = [
        ["Baseline HTTP status", ["baseline_status", "baseline_http_status"], "normal"],
        ["True-like HTTP status", ["true_status", "true_http_status"], "normal"],
        ["False-like HTTP status", ["false_status", "false_http_status"], "normal"],
        ["Baseline / true similarity", ["baseline_true_similarity"], "similarity"],
        ["Baseline / false similarity", ["baseline_false_similarity"], "similarity"],
        ["True / false similarity", ["true_false_similarity"], "similarity"],
        ["True response length change", ["true_length_delta"], "length"],
        ["False response length change", ["false_length_delta"], "length"]
    ];

    let displayed = 0;

    metrics.forEach(([label, keys, type]) => {
        const value = findEvidenceValue(evidence, keys);
        if (value === undefined) return;

        let formatted = formatEvidenceValue(value);

        if (type === "similarity") formatted = formatSimilarity(value);
        if (type === "length") formatted = formatLengthDelta(value);

        comparison.appendChild(createEvidenceMetric(label, formatted));
        displayed++;
    });

    if (displayed > 0) section.appendChild(comparison);

    section.appendChild(
        createElement("div", "technical-evidence-heading", "Recorded Technical Details")
    );

    const rawDetails = createElement("div", "evidence-raw-details");
    renderEvidenceRows(rawDetails, evidence);

    if (rawDetails.children.length) {
        section.appendChild(rawDetails);
    } else {
        section.appendChild(
            createElement("p", "evidence-empty", "No additional technical measurements were recorded.")
        );
    }

    container.appendChild(section);
}

// ============================================================
// FINDING CARDS
// ============================================================

function createFindingBadge(label, value, className) {
    return createElement(
        "span",
        `finding-badge ${className}`,
        `${label}: ${value || "Not assessed"}`
    );
}

function getRemediation(finding) {
    if (finding.recommendation) return finding.recommendation;

    const type = String(finding.type || "").toLowerCase();

    if (type.includes("error")) {
        return "Use parameterized queries or prepared statements. Avoid exposing database errors to users and log diagnostic details securely on the server.";
    }

    if (type.includes("boolean")) {
        return "Review the affected server-side query. Use parameterized queries, validate input according to expected types, and compare application behavior under controlled tests.";
    }

    return "Review input handling and database query construction. Use parameterized queries or prepared statements and apply least-privilege database permissions.";
}

function createFindingCard(finding, index, parameterResult = {}) {
    finding = getObject(finding);
    parameterResult = getObject(parameterResult);

    const severity = normalizeSeverity(finding.severity);
    const confidence = finding.confidence || "Not assessed";
    const risk = getRiskExplanation(severity, confidence);

    const card = createElement("article", `finding-card severity-${severity}`);

    const header = createElement("div", "finding-card-header");

    header.append(
        createElement("span", "finding-number", `FINDING ${String(index + 1).padStart(2, "0")}`),
        createElement("h4", "finding-type", finding.type || "Potential SQL injection indicator")
    );

    card.appendChild(header);

    const badges = createElement("div", "finding-badges");

    badges.append(
        createFindingBadge("Severity", finding.severity || "Informational", `severity-badge ${severity}`),
        createFindingBadge("Confidence", confidence, "confidence-badge")
    );

    if (finding.risk_score !== undefined) {
        badges.appendChild(
            createFindingBadge("Risk score", `${finding.risk_score}/100`, "confidence-badge")
        );
    }

    card.appendChild(badges);

    const parameter = createElement("div", "finding-field");

    parameter.append(
        createElement("span", "finding-field-label", "Affected parameter"),
        createElement("strong", "parameter-value", finding.parameter || parameterResult.parameter || "Unknown")
    );

    card.appendChild(parameter);

    if (finding.description) {
        const description = createElement("div", "finding-field");

        description.append(
            createElement("span", "finding-field-label", "Description"),
            createElement("p", "finding-field-value", finding.description)
        );

        card.appendChild(description);
    }

    const riskBox = createElement("div", "risk-explanation");

    riskBox.append(
        createElement("strong", "risk-explanation-title", "Risk interpretation"),
        createElement("p", "", risk.severity),
        createElement("strong", "risk-explanation-title", "Confidence interpretation"),
        createElement("p", "", risk.confidence)
    );

    card.appendChild(riskBox);

    const evidence = finding.evidence ||
        finding.technical_evidence ||
        finding.details ||
        parameterResult.evidence ||
        {};

    const details = createElement("details", "finding-evidence");

    details.appendChild(createElement("summary", "", "View technical evidence"));

    const evidenceContent = createElement("div", "evidence-content");
    renderTechnicalEvidence(evidenceContent, evidence);

    details.appendChild(evidenceContent);
    card.appendChild(details);

    const recommendation = createElement("div", "finding-recommendation");

    recommendation.append(
        createElement("strong", "finding-field-label", "Recommended remediation"),
        createElement("p", "", getRemediation(finding))
    );

    card.appendChild(recommendation);

    return card;
}

// ============================================================
// FINDING EXTRACTION
// ============================================================

function extractFindings(result) {
    const findings = [];

    const parameterResults = Array.isArray(result.results)
        ? result.results
        : [];

    parameterResults.forEach(parameterResult => {
        const items = Array.isArray(parameterResult.findings)
            ? parameterResult.findings
            : [];

        items.forEach(finding => {
            findings.push({ finding, parameterResult });
        });
    });

    if (findings.length === 0 && Array.isArray(result.findings)) {
        result.findings.forEach(finding => {
            findings.push({ finding, parameterResult: {} });
        });
    }

    return findings;
}

// ============================================================
// STAGE 7.5 - ASSESSMENT HELPERS
// ============================================================

function getAssessmentColor(assessment) {
    const normalized = String(assessment || "informational").toLowerCase();

    const colors = {
        critical: "critical",
        high: "high",
        medium: "medium",
        low: "low",
        informational: "informational",
        "not assessed": "informational"
    };

    return colors[normalized] || "informational";
}

function createAssessmentMetric(label, value) {
    const metric = createElement("div", "intelligence-metric");

    metric.append(
        createElement("span", "intelligence-metric-label", label),
        createElement("strong", "intelligence-metric-value", value)
    );

    return metric;
}

// ============================================================
// PARAMETER RISK COMPARISON
// ============================================================

function renderParameterAssessments(container, assessments) {
    const section = createElement("div", "parameter-assessment-section");

    section.appendChild(
        createElement("h4", "parameter-assessment-title", "Parameter Risk Comparison")
    );

    if (!Array.isArray(assessments) || assessments.length === 0) {
        section.appendChild(
            createElement("p", "intelligence-empty", "No parameter-level assessments are available.")
        );

        container.appendChild(section);
        return;
    }

    const table = createElement("div", "parameter-risk-table");
    const header = createElement("div", "parameter-risk-row parameter-risk-header");

    ["Parameter", "Risk Score", "Assessment", "Findings"].forEach(label => {
        header.appendChild(createElement("span", "", label));
    });

    table.appendChild(header);

    assessments.forEach(item => {
        if (!item || typeof item !== "object") return;

        const row = createElement("div", "parameter-risk-row");
        const assessment = item.assessment || "Not assessed";

        row.append(
            createElement("span", "parameter-risk-name", item.parameter || "Unknown"),
            createElement("span", "parameter-risk-score", `${formatNumber(item.risk_score)}/100`),
            createElement("span", `parameter-risk-badge ${getAssessmentColor(assessment)}`, assessment),
            createElement("span", "parameter-risk-count", formatNumber(item.finding_count))
        );

        table.appendChild(row);
    });

    section.appendChild(table);
    container.appendChild(section);
}

// ============================================================
// MAIN SCAN INTELLIGENCE CARD
// ============================================================

function renderScanAssessment(container, assessment) {
    assessment = getObject(assessment);

    if (Object.keys(assessment).length === 0) {
        container.appendChild(
            createElement("p", "intelligence-empty", "Scan assessment data was not returned by the backend.")
        );
        return;
    }

    const card = createElement("section", "scan-intelligence-card");

    const heading = createElement("div", "intelligence-heading");

    heading.append(
        createElement("div", "intelligence-eyebrow", "SQLGUARD ANALYSIS ENGINE"),
        createElement("h3", "", "Scan Intelligence Assessment"),
        createElement("p", "", "Automated risk prioritization based on observed scan indicators.")
    );

    card.appendChild(heading);

    const overview = createElement("div", "intelligence-overview");
    const scoreBox = createElement("div", "intelligence-score");

    const score = Number(assessment.risk_score);
    const validScore = Number.isFinite(score)
        ? Math.max(0, Math.min(100, score))
        : 0;

    scoreBox.append(
        createElement("span", "intelligence-score-label", "OVERALL RISK SCORE"),
        createElement("strong", "intelligence-number", Math.round(validScore)),
        createElement("span", "intelligence-score-scale", "OUT OF 100")
    );

    const track = createElement("div", "intelligence-score-track");
    const fill = createElement("div", "intelligence-score-fill");

    fill.style.width = `${validScore}%`;
    fill.setAttribute("role", "progressbar");
    fill.setAttribute("aria-valuenow", String(validScore));
    fill.setAttribute("aria-valuemin", "0");
    fill.setAttribute("aria-valuemax", "100");

    track.appendChild(fill);
    scoreBox.appendChild(track);

    const overviewDetails = createElement("div", "intelligence-overview-details");
    const label = assessment.assessment || "Not assessed";

    overviewDetails.append(
        createElement("span", "intelligence-assessment-label", "OVERALL ASSESSMENT"),
        createElement("strong", `intelligence-assessment ${getAssessmentColor(label)}`, label),
        createElement("span", "intelligence-status", assessment.overall_status || "Assessment unavailable"),
        createElement("p", "intelligence-interpretation", assessment.interpretation || "No interpretation is available.")
    );

    overview.append(scoreBox, overviewDetails);
    card.appendChild(overview);

    const metrics = createElement("div", "intelligence-metrics");

    metrics.append(
        createAssessmentMetric("Potential findings", formatNumber(assessment.finding_count)),
        createAssessmentMetric("Parameters assessed", formatNumber(assessment.parameters_assessed)),
        createAssessmentMetric("Highest severity", assessment.highest_severity || "Not assessed"),
        createAssessmentMetric("Highest confidence", assessment.highest_confidence || "Not assessed")
    );

    card.appendChild(metrics);

    renderParameterAssessments(card, assessment.parameter_assessments);

    if (assessment.limitations) {
        const limitations = createElement("div", "intelligence-limitations");

        limitations.append(
            createElement("strong", "", "Assessment limitations"),
            createElement("p", "", assessment.limitations)
        );

        card.appendChild(limitations);
    }

    container.appendChild(card);
}

// ============================================================
// DISPLAY SCAN RESULTS
// ============================================================

function showScanResults(data) {
    data = getObject(data);

    const placeholder = document.getElementById("results-placeholder");
    const content = document.getElementById("results-content");
    const summary = document.getElementById("result-summary");
    const output = document.getElementById("result-output");

    if (!placeholder || !content || !summary || !output) {
        console.error("Scan result elements are missing.");
        return;
    }

    const result = getObject(data.result);
    const findings = extractFindings(result);

    placeholder.hidden = true;
    content.hidden = false;

    summary.replaceChildren();
    output.replaceChildren();

    const overview = createElement("div", "scan-result-overview");
    const details = createElement("div", "scan-overview-details");

    details.append(
        createElement("strong", "", data.message || "Security scan completed"),
        createElement("span", "", `Target: ${result.target || "Not available"}`),
        createElement("span", "", `Request method: ${result.method || "Not available"}`)
    );

    const stats = createElement("div", "scan-overview-stats");

    [
        ["Parameters", result.parameters_tested ?? 0],
        ["Findings", result.total_findings ?? findings.length]
    ].forEach(([label, value]) => {
        const stat = createElement("div", "overview-stat");

        stat.append(
            createElement("strong", "", formatNumber(value)),
            createElement("span", "", label)
        );

        stats.appendChild(stat);
    });

    overview.append(details, stats);
    summary.appendChild(overview);

    renderScanAssessment(summary, result.risk_assessment);

    if (findings.length === 0) {
        const empty = createElement("div", "no-findings-card");

        empty.append(
            createElement("strong", "", "No potential findings detected"),
            createElement("p", "", "No indicators were identified in the tested parameters. This does not guarantee that the target is free from SQL injection vulnerabilities.")
        );

        output.appendChild(empty);
    } else {
        findings.forEach((item, index) => {
            output.appendChild(
                createFindingCard(item.finding, index, item.parameterResult)
            );
        });
    }

    output.appendChild(
        createElement(
            "div",
            "scan-result-note",
            result.assessment_note ||
                result.note ||
                "Findings are heuristic indicators, not proof of an exploitable vulnerability. Manually verify all results."
        )
    );

    const resultsSection = document.getElementById("results");

    if (resultsSection) {
        resultsSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });
    }
}

// ============================================================
// START SCAN
// ============================================================

async function startScan(event) {
    event.preventDefault();

    const button = document.getElementById("scan-button");
    const buttonText = document.getElementById("button-text");
    const targetElement = document.getElementById("target-url");
    const methodElement = document.getElementById("scan-method");
    const parametersElement = document.getElementById("scan-parameters");

    if (!button || !buttonText || !targetElement || !methodElement || !parametersElement) {
        setScanStatus("Scanner form elements are missing.", "error");
        return;
    }

    const targetURL = targetElement.value.trim();
    const method = String(methodElement.value || "GET").toUpperCase();

    if (!["GET", "POST"].includes(method)) {
        setScanStatus("Only GET and POST methods are supported.", "error");
        return;
    }

    let parameters;

    try {
        parameters = JSON.parse(parametersElement.value);

        if (
            !parameters ||
            typeof parameters !== "object" ||
            Array.isArray(parameters) ||
            Object.keys(parameters).length === 0
        ) {
            throw new Error("Enter a non-empty JSON object of parameters.");
        }
    } catch (error) {
        setScanStatus(`Invalid parameters: ${error.message}`, "error");
        return;
    }

    try {
        const parsedURL = new URL(targetURL);

        if (!["http:", "https:"].includes(parsedURL.protocol)) {
            throw new Error("Only HTTP and HTTPS URLs are supported.");
        }
    } catch (error) {
        setScanStatus(error.message || "Please enter a valid target URL.", "error");
        return;
    }

    button.disabled = true;
    buttonText.textContent = "⟳ SCANNING...";

    setScanStatus("Scan in progress. Please wait.");

    try {
        const response = await fetch(API.scan, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                target_url: targetURL,
                method,
                parameters
            })
        });

        let data;

        try {
            data = await response.json();
        } catch {
            throw new Error(`Server returned an invalid response (HTTP ${response.status}).`);
        }

        if (!response.ok || data.success !== true) {
            throw new Error(data.error || data.message || "Scan request failed.");
        }

        showScanResults(data);

        const result = getObject(data.result);
        const findings = Number(
            result.total_findings ?? extractFindings(result).length
        );

        const assessment = getObject(result.risk_assessment);
        const assessmentText = assessment.assessment
            ? ` Overall assessment: ${assessment.assessment}.`
            : "";

        setScanStatus(
            `Scan #${data.scan_id} completed successfully. ${findings} potential findings detected.${assessmentText}`,
            "success"
        );

        await loadScanHistory();

    } catch (error) {
        console.error("Scan error:", error);
        setScanStatus(`Scan failed: ${error.message}`, "error");
    } finally {
        button.disabled = false;
        buttonText.textContent = "▶  START SECURITY SCAN";
    }
}

// ============================================================
// DASHBOARD STATISTICS
// ============================================================

function updateDashboardStatistics(history, totalCount) {
    const scans = document.getElementById("total-scans");
    const findings = document.getElementById("total-findings");
    const lastScan = document.getElementById("last-scan");

    const findingTotal = history.reduce(
        (sum, scan) => sum + Number(scan.findings_count || 0),
        0
    );

    if (scans) scans.textContent = formatNumber(totalCount);
    if (findings) findings.textContent = formatNumber(findingTotal);

    if (lastScan) {
        lastScan.textContent = history.length
            ? history[0].created_at || "Available"
            : "—";
    }
}

// ============================================================
// REPORT BUTTONS
// ============================================================

function createReportButton(label, url) {
    const button = createElement("button", "report-download-button", label);
    button.type = "button";

    button.addEventListener("click", () => {
        window.open(url, "_blank", "noopener,noreferrer");
    });

    return button;
}

// ============================================================
// SCAN HISTORY
// ============================================================

async function loadScanHistory() {
    const container = document.getElementById("scan-history");
    if (!container) return;

    try {
        const response = await fetch(API.history);

        if (!response.ok) throw new Error("Could not load scan history.");

        const data = await response.json();

        if (data.success === false) {
            throw new Error(data.error || "History request failed.");
        }

        const history = Array.isArray(data.history) ? data.history : [];

        updateDashboardStatistics(history, data.count ?? history.length);
        container.replaceChildren();

        if (history.length === 0) {
            container.appendChild(
                createElement("p", "history-empty", "No previous scans available.")
            );
            return;
        }

        history.forEach(scan => {
            const item = createElement("div", "history-item");
            const details = createElement("div", "history-details");
            const actions = createElement("div", "history-actions");

            details.append(
                createElement("strong", "", `Scan #${scan.id}`),
                createElement("p", "", scan.target_url || "Target unavailable"),
                createElement(
                    "small",
                    "",
                    `${scan.created_at || "Unknown date"} | ${scan.findings_count || 0} findings | ${scan.scan_status || "Unknown"}`
                )
            );

            actions.append(
                createReportButton("JSON", `/api/reports/${encodeURIComponent(scan.id)}/json`),
                createReportButton("PDF", `/api/reports/${encodeURIComponent(scan.id)}/pdf`)
            );

            item.append(details, actions);
            container.appendChild(item);
        });

    } catch (error) {
        console.error("History error:", error);
        container.textContent = "Unable to load scan history.";
    }
}

// ============================================================
// MODULE STATUS
// ============================================================

async function loadModuleStatus() {
    const summary = document.getElementById("module-summary");
    const list = document.getElementById("module-status-list");

    if (!summary || !list) return;

    summary.textContent = "Checking module health...";

    try {
        const response = await fetch(API.modules);

        if (!response.ok) throw new Error("Unable to retrieve module status.");

        const data = await response.json();

        if (data.success === false) {
            throw new Error(data.error || "Module status request failed.");
        }

        const online = Number(data.online_modules || 0);
        const total = Number(data.total_modules || 0);
        const offline = Number(data.offline_modules || 0);

        summary.textContent =
            `${online}/${total} modules online · ${offline} offline`;

        summary.className = offline === 0
            ? "module-summary online"
            : "module-summary warning";

        list.replaceChildren();

        const modules = Array.isArray(data.modules) ? data.modules : [];

        modules.forEach(module => {
            const item = createElement("div", "history-item module-item");
            const details = createElement("div", "history-details");

            details.append(
                createElement("strong", "", module.name || "Unnamed module"),
                createElement("p", "", module.message || "No status details available.")
            );

            item.append(
                details,
                createElement(
                    "span",
                    `module-status-badge ${module.status || "unknown"}`,
                    String(module.status || "unknown").toUpperCase()
                )
            );

            list.appendChild(item);
        });

    } catch (error) {
        console.error("Module status error:", error);
        summary.textContent = "Module status unavailable.";
        list.textContent = error.message;
    }
}

// ============================================================
// DASHBOARD INITIALIZATION
// ============================================================

document.addEventListener("DOMContentLoaded", () => {
    injectIntelligenceStyles();

    checkApplicationHealth();

    const scanForm = document.getElementById("scan-form");

    if (scanForm) {
        scanForm.addEventListener("submit", startScan);
    }

    loadScanHistory();
    loadModuleStatus();
});
