# SQLGUARD - SQL Injection Detection Tool

**A Web-Based SQL Injection Detection and Risk Assessment System**

SQLGUARD is a Python Flask-based cybersecurity application designed to identify potential SQL injection indicators in web applications. It performs controlled security checks, analyzes server responses, evaluates risk, stores scan history, and generates detailed security reports.

> **Disclaimer:** SQLGUARD is intended for authorized security testing and educational use only. Only scan systems you own or have explicit permission to test.

## Features

- **SQL Injection Detection:** Tests GET and POST parameters using controlled probe payloads.
- **Parameter Extraction:** Identifies parameters and extracts HTML form information.
- **Response Analysis:** Examines server responses for potential SQL error indicators and behavioral differences.
- **Risk Assessment:** Calculates heuristic risk scores and assigns severity and confidence levels.
- **Technical Evidence:** Presents observations supporting potential findings.
- **Scan History:** Stores completed scans using SQLite.
- **Security Reports:** Generates JSON and PDF reports.
- **Dashboard:** Provides a web-based interface for scan results, risk assessments, and module status.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| HTTP Requests | Requests |
| HTML Parsing | BeautifulSoup |
| Database | SQLite |
| PDF Reports | ReportLab |
| Frontend | HTML, CSS, JavaScript |
| Visualization | Chart.js (if enabled in the dashboard) |

## Project Structure

```text
sql_injection_detection_tool/
â”‚
â”œâ”€â”€ app.py
â”œâ”€â”€ config.py
â”œâ”€â”€ lab_app.py
â”œâ”€â”€ requirements.txt
â”‚
â”œâ”€â”€ scanner/
â”‚   â”œâ”€â”€ scanner_engine.py
â”‚   â”œâ”€â”€ payloads.py
â”‚   â”œâ”€â”€ parameter_extractor.py
â”‚   â”œâ”€â”€ response_analyzer.py
â”‚   â”œâ”€â”€ risk_analyzer.py
â”‚   â”œâ”€â”€ target_validator.py
â”‚   â””â”€â”€ form_scanner.py
â”‚
â”œâ”€â”€ database/
â”‚   â””â”€â”€ db.py
â”‚
â”œâ”€â”€ reports/
â”‚   â””â”€â”€ report_generator.py
â”‚
â”œâ”€â”€ templates/
â”‚   â””â”€â”€ index.html
â”‚
â”œâ”€â”€ static/
â”‚   â”œâ”€â”€ css/
â”‚   â”‚   â””â”€â”€ style.css
â”‚   â””â”€â”€ js/
â”‚       â””â”€â”€ app.js
â”‚
â”œâ”€â”€ tests/
â”œâ”€â”€ examples/
â””â”€â”€ README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start SQLGUARD

```bash
python app.py
```

Open the dashboard:

```text
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Application health |
| GET | `/api/modules` | Module status |
| POST | `/api/scan` | Start a security scan |
| GET | `/api/history` | Retrieve scan history |
| GET | `/api/history/<scan_id>` | Retrieve a specific scan |
| GET | `/api/reports/<scan_id>/json` | Generate JSON report |
| GET | `/api/reports/<scan_id>/pdf` | Generate PDF report |

### Example scan request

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

Send this request as JSON to:

```text
POST http://127.0.0.1:5000/api/scan
```

## Risk Assessment

SQLGUARD evaluates potential findings using observed severity, confidence, and supporting indicators.

The overall risk score is a heuristic prioritization aid. It is not a probability of exploitation and does not prove that a vulnerability exists.

All potential findings require manual verification.

## Testing

The project has undergone the following verification:

- Python syntax compilation.
- JavaScript syntax validation.
- Application health endpoint testing.
- Scan history API testing.
- Module status API testing.
- End-to-end scan execution.
- Risk assessment verification.
- Database scan persistence verification.
- JSON and PDF report generation checks.
- Dashboard verification.

## Security Limitations

- Findings are potential indicators, not confirmed vulnerabilities.
- Automated detection may produce false positives or miss vulnerabilities.
- Manual verification is necessary.
- Use only against authorized targets.
- Keep the testing environment isolated and controlled.

## Future Improvements

Possible future enhancements include expanded detection techniques, additional test coverage, and improved reporting.

## Author

**Developed by Mridhula A**

SQLGUARD - SQL Injection Detection Tool

*Crafted with passion & precision by Mridhula.*

