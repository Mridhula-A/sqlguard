<p align="center">
  <img src="sqlguard.png"
       alt="SQLGUARD - SQL Injection Detection & Risk Assessment Platform"
       width="100%">
</p>
# 🛡️ SQLGUARD
### SQL Injection Detection & Risk Assessment Platform

<p align="center">
  <strong>DISCOVER. ANALYZE. ASSESS. SECURE.</strong>
</p>

<p align="center">
  A Python Flask-powered web security platform designed to identify potential SQL injection indicators through controlled parameter testing, intelligent response analysis, heuristic risk assessment, and automated security reporting.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-Web%20Framework-black?style=for-the-badge&logo=flask" alt="Flask">
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/Project-Cybersecurity-red?style=for-the-badge" alt="Cybersecurity">
</p>

---

## ◈ 01. About the Project

SQLGUARD is a web-based SQL injection detection and risk assessment application developed to support authorized web application security testing.

It examines selected web parameters using controlled test inputs, analyzes server responses, identifies potential SQL injection indicators, and organizes the observations into understandable security findings.

Rather than simply displaying scan results, SQLGUARD provides an assessment-oriented workflow that helps users understand what was observed, where it occurred, and why further verification may be necessary.

**The objective:** Make SQL injection security testing more structured, understandable, and accessible through a unified dashboard.

## ◈ 02. Key Capabilities

| Capability | Description |
|---|---|
| 🔍 Parameter Scanning | Performs controlled checks on GET and POST parameters |
| ⚙️ Payload Engine | Supplies test inputs for SQL injection indicator detection |
| 🧩 Parameter Extraction | Identifies parameters and extracts information from HTML forms |
| 🧠 Response Analysis | Examines server responses for SQL-related errors and behavioral differences |
| 📊 Risk Assessment | Calculates heuristic risk scores using observed findings |
| 🎯 Severity Classification | Organizes findings by severity and confidence |
| 🧾 Technical Evidence | Presents supporting observations for potential findings |
| 🗂️ Scan History | Stores scan records using SQLite |
| 📄 PDF Reporting | Generates downloadable security assessment reports |
| 📦 JSON Reporting | Provides structured scan results in JSON format |
| 🖥️ Web Dashboard | Displays scan results, assessment information, history, and module status |

## ◈ 03. How SQLGUARD Works

The application follows a structured assessment workflow:

```text
       AUTHORIZED TARGET
               │
               ▼
       TARGET VALIDATION
               │
               ▼
      PARAMETER EXTRACTION
               │
               ▼
        PAYLOAD ENGINE
               │
               ▼
       CONTROLLED TESTING
               │
               ▼
       RESPONSE ANALYSIS
               │
               ▼
        FINDING ANALYSIS
               │
               ▼
       RISK ASSESSMENT
               │
         ┌─────┴─────┐
         ▼           ▼
    WEB DASHBOARD  DATABASE
         │           │
         └─────┬─────┘
               ▼
       SECURITY REPORTS
          PDF / JSON
```

### Assessment Process

1. **Target validation:** Checks the supplied target URL and scan parameters.
2. **Parameter extraction:** Identifies the input parameters selected for testing.
3. **Controlled testing:** Sends supported test inputs through the scanner.
4. **Response analysis:** Examines server responses for potential SQL-related indicators.
5. **Finding assessment:** Organizes observations with severity, confidence, and technical evidence.
6. **Risk evaluation:** Calculates a heuristic score to help prioritize findings.
7. **Report generation:** Saves scan information and produces structured reports.

## ◈ 04. Technology Stack

| Layer | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| HTTP Communication | Requests |
| HTML Parsing | BeautifulSoup |
| Database | SQLite |
| Report Generation | ReportLab |
| Frontend | HTML5, CSS3, JavaScript |
| API Communication | REST-style HTTP endpoints |

## ◈ 05. Project Architecture

```text
SQLGUARD/
│
├── app.py
├── config.py
├── lab_app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── scanner/
│   ├── __init__.py
│   ├── scanner_engine.py
│   ├── payloads.py
│   ├── parameter_extractor.py
│   ├── response_analyzer.py
│   ├── risk_analyzer.py
│   ├── target_validator.py
│   └── form_scanner.py
│
├── database/
│   ├── __init__.py
│   └── db.py
│
├── reports/
│   ├── __init__.py
│   └── report_generator.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
│
├── tests/
│
└── examples/
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `scanner_engine.py` | Coordinates scanning and finding generation |
| `payloads.py` | Manages controlled test payloads |
| `parameter_extractor.py` | Extracts input parameters |
| `response_analyzer.py` | Analyzes HTTP responses |
| `risk_analyzer.py` | Calculates risk assessments |
| `target_validator.py` | Validates scan targets |
| `form_scanner.py` | Handles HTML form scanning |
| `db.py` | Manages SQLite scan records |
| `report_generator.py` | Generates PDF and JSON reports |
| `app.py` | Integrates the Flask application and API endpoints |

## ◈ 06. Dashboard & Assessment

SQLGUARD brings the scan workflow into a centralized web interface.

The dashboard presents:

- Application and module status
- Target and scan configuration
- Potential security findings
- Severity and confidence information
- Overall risk assessment
- Parameter-level risk comparison
- Technical evidence and explanations
- Scan history
- Report access

### Risk Scoring

SQLGUARD uses a heuristic scoring approach to help prioritize potential findings.

The assessment considers observed severity, confidence, and corroborating indicators.

**Example assessment:**

| Metric | Example Result |
|---|---|
| Overall Risk Score | 24 / 100 |
| Overall Assessment | Low |
| Potential Findings | 2 |
| Parameters Assessed | 2 |
| Highest Severity | Medium |
| Highest Confidence | Low |

> **Important:** The risk score is a prioritization aid, not a probability of exploitation. A finding is not proof of SQL injection. Manual verification is required.

## ◈ 07. Installation & Setup

### Prerequisites

- Python 3.x
- pip package manager
- A modern web browser
- Windows, Linux, or macOS

### Step 1 — Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/SQLGUARD.git
cd SQLGUARD
```

Replace `YOUR_USERNAME` with your GitHub username.

### Step 2 — Create a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Launch SQLGUARD

```bash
python app.py
```

### Step 5 — Open the Dashboard

Navigate to:

```text
http://127.0.0.1:5000
```

SQLGUARD should now be accessible through your local browser.

## ◈ 08. API Reference

SQLGUARD provides endpoints for application health, module information, scanning, history, and report generation.

| HTTP Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check application health |
| GET | `/api/modules` | Retrieve module status |
| POST | `/api/scan` | Submit a scan request |
| GET | `/api/history` | Retrieve scan history |
| GET | `/api/history/<scan_id>` | Retrieve a scan record |
| GET | `/api/reports/<scan_id>/json` | Retrieve a JSON report |
| GET | `/api/reports/<scan_id>/pdf` | Retrieve a PDF report |

### Example Scan Request

**Endpoint**

```text
POST /api/scan
```

**Request Body**

```json
{
  "target_url": "http://127.0.0.1:8080/search",
  "method": "GET",
  "parameters": {
    "id": "1",
    "category": "books"
  }
}
```

The request demonstrates testing a local lab endpoint. Only submit requests to systems you own or are explicitly authorized to assess.

## ◈ 09. Verification & Testing

The following checks were completed during project verification:

| Test | Result |
|---|---|
| Python compilation | ✅ Passed |
| JavaScript syntax validation | ✅ Passed |
| Application health API | ✅ Passed |
| Scan history API | ✅ Passed |
| Module status API | ✅ Passed |
| End-to-end scan request | ✅ Passed |
| Risk assessment generation | ✅ Passed |
| Scan database persistence | ✅ Passed |
| JSON report generation | ✅ Passed |
| PDF report generation | ✅ Passed |
| Dashboard verification | ✅ Passed |

Verification was performed in a local development environment. Results do not imply that every possible target or vulnerability can be detected.

## ◈ 10. Security & Responsible Use

SQLGUARD is designed for authorized security testing and educational purposes.

### Responsible Testing Guidelines

- Test only systems you own or have explicit permission to assess.
- Prefer isolated local testing environments.
- Do not use the tool against public targets without authorization.
- Do not treat automated findings as confirmed vulnerabilities.
- Manually validate observations before reporting them.
- Protect scan history, reports, credentials, and other sensitive information.

### Limitations

- Automated analysis can produce false positives and false negatives.
- Response-based indicators may require manual investigation.
- The heuristic risk score does not establish exploitability.
- Detection results depend on target behavior and the responses available to the scanner.

## ◈ 11. Project Purpose

SQLGUARD was developed as a cybersecurity project to explore practical web application security concepts, including:

- SQL injection detection
- HTTP request and response analysis
- Web parameter testing
- Vulnerability assessment
- Risk classification
- Security report generation
- Flask application development
- Database integration

It demonstrates how individual security analysis components can be integrated into a unified web-based tool.

## ◈ 12. Future Scope

Potential areas for future development include improved detection accuracy, expanded test coverage, enhanced evidence analysis, and additional reporting capabilities.

## ◈ 13. Author

**Mridhula A**

Cybersecurity | Web Application Security | Python Development

<p align="center">
  <strong>SQLGUARD</strong>
  <br>
  <em>See the indicators. Understand the risk. Strengthen security.</em>
  <br><br>
  Crafted with passion & precision by Mridhula ❤️
</p>

---

<p align="center">
  <sub>Built for learning, security awareness, and responsible vulnerability assessment.</sub>
</p>
