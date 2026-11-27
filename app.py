
import sqlite3
import importlib

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_file
)

from config import Config

from database.db import (
    initialize_database,
    save_scan,
    get_scans,
    get_scan_by_id
)

from scanner.scanner_engine import (
    SQLInjectionScanner,
    ScanError
)

from reports.report_generator import (
    generate_json_report,
    generate_pdf_report
)


# ==========================================================
# SQLGUARD - SECURITY INTELLIGENCE CENTER
# STAGE 7.4 - EVIDENCE & REPORT ENHANCEMENT
# ==========================================================


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    database_path = app.config["DATABASE_PATH"]

    initialize_database(database_path)

    # ------------------------------------------------------
    # MODULE HEALTH CHECK
    # ------------------------------------------------------

    def check_module(module_name, display_name):
        try:
            importlib.import_module(module_name)

            return {
                "name": display_name,
                "status": "online",
                "message": "Module loaded successfully."
            }

        except Exception as error:
            app.logger.exception(
                "Module check failed: %s",
                module_name
            )

            return {
                "name": display_name,
                "status": "offline",
                "message": str(error)
            }

    def check_database():
        connection = None

        try:
            connection = sqlite3.connect(database_path)
            connection.execute("SELECT 1")

            return {
                "name": "SQLite Database",
                "status": "online",
                "message": "Database connection successful."
            }

        except Exception as error:
            app.logger.exception(
                "Database health check failed"
            )

            return {
                "name": "SQLite Database",
                "status": "offline",
                "message": str(error)
            }

        finally:
            if connection is not None:
                connection.close()

    # ------------------------------------------------------
    # DASHBOARD
    # ------------------------------------------------------

    @app.get("/")
    def dashboard():
        return render_template(
            "index.html",
            project_name=app.config["PROJECT_NAME"]
        )

    # ------------------------------------------------------
    # APPLICATION HEALTH
    # ------------------------------------------------------

    @app.get("/api/health")
    def health():
        return jsonify({
            "success": True,
            "status": "ok",
            "application": app.config["PROJECT_NAME"],
            "message": "SQLGUARD is running successfully."
        })

    # ------------------------------------------------------
    # MODULE STATUS
    # ------------------------------------------------------

    @app.get("/api/modules")
    def module_status():

        modules = [
            check_module(
                "scanner.scanner_engine",
                "Scanner Engine"
            ),
            check_module(
                "scanner.payloads",
                "Payload Engine"
            ),
            check_module(
                "scanner.parameter_extractor",
                "Parameter Extractor"
            ),
            check_module(
                "scanner.response_analyzer",
                "Response Analyzer"
            ),
            check_module(
                "scanner.risk_analyzer",
                "Risk Analyzer"
            ),
            check_module(
                "scanner.target_validator",
                "Target Validator"
            ),
            check_module(
                "scanner.form_scanner",
                "Form Scanner"
            ),
            check_module(
                "database.db",
                "SQLite Database Manager"
            ),
            check_module(
                "reports.report_generator",
                "Report Generator"
            ),
            check_database()
        ]

        online_count = sum(
            1
            for module in modules
            if module["status"] == "online"
        )

        total_count = len(modules)

        return jsonify({
            "success": True,
            "application": app.config["PROJECT_NAME"],
            "total_modules": total_count,
            "online_modules": online_count,
            "offline_modules": total_count - online_count,
            "overall_status": (
                "online"
                if online_count == total_count
                else "partial"
            ),
            "modules": modules
        })

    # ------------------------------------------------------
    # SQL INJECTION SCAN
    # ------------------------------------------------------

    @app.post("/api/scan")
    def start_scan():

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "success": False,
                "error": "A valid JSON request body is required."
            }), 400

        target_url = data.get("target_url")

        method = str(
            data.get("method", "GET")
        ).upper()

        parameters = data.get("parameters")

        if not isinstance(target_url, str) or not target_url.strip():
            return jsonify({
                "success": False,
                "error": "A valid target_url is required."
            }), 400

        if method not in ("GET", "POST"):
            return jsonify({
                "success": False,
                "error": "Only GET and POST methods are supported."
            }), 400

        if not isinstance(parameters, dict) or not parameters:
            return jsonify({
                "success": False,
                "error": "A non-empty parameters object is required."
            }), 400

        scanner = SQLInjectionScanner()

        try:
            result = scanner.scan(
                target_url=target_url.strip(),
                method=method,
                parameters=parameters
            )

            scan_id = save_scan(
                database_path,
                target_url.strip(),
                result
            )

            return jsonify({
                "success": True,
                "scan_id": scan_id,
                "message": "Scan completed and saved successfully.",
                "result": result
            })

        except (ScanError, ValueError) as error:
            return jsonify({
                "success": False,
                "error": str(error)
            }), 422

        except Exception:
            app.logger.exception(
                "Unexpected scan error"
            )

            return jsonify({
                "success": False,
                "error": "An unexpected error occurred during scanning."
            }), 500

        finally:
            scanner.close()

    # ------------------------------------------------------
    # SCAN HISTORY
    # ------------------------------------------------------

    @app.get("/api/history")
    def scan_history():

        limit = request.args.get("limit", 20, type=int)

        if limit is None or limit < 1:
            return jsonify({
                "success": False,
                "error": "History limit must be a positive integer."
            }), 400

        limit = min(limit, 100)

        try:
            records = get_scans(
                database_path,
                limit
            )

            return jsonify({
                "success": True,
                "count": len(records),
                "history": records
            })

        except Exception:
            app.logger.exception(
                "Unable to retrieve scan history"
            )

            return jsonify({
                "success": False,
                "error": "Unable to retrieve scan history."
            }), 500

    # ------------------------------------------------------
    # INDIVIDUAL SCAN DETAILS
    # ------------------------------------------------------

    @app.get("/api/history/<int:scan_id>")
    def scan_details(scan_id):

        record = get_scan_by_id(
            database_path,
            scan_id
        )

        if record is None:
            return jsonify({
                "success": False,
                "error": "Scan record not found."
            }), 404

        return jsonify({
            "success": True,
            "scan": record
        })

    # ------------------------------------------------------
    # JSON SECURITY REPORT
    # ------------------------------------------------------

    @app.get("/api/reports/<int:scan_id>/json")
    def download_json_report(scan_id):

        record = get_scan_by_id(
            database_path,
            scan_id
        )

        if record is None:
            return jsonify({
                "success": False,
                "error": "Scan record not found."
            }), 404

        try:
            report = generate_json_report(record)

            return send_file(
                report,
                mimetype="application/json",
                as_attachment=True,
                download_name=f"sqlguard_scan_{scan_id}.json"
            )

        except Exception:
            app.logger.exception(
                "JSON report generation failed"
            )

            return jsonify({
                "success": False,
                "error": "Unable to generate JSON report."
            }), 500

    # ------------------------------------------------------
    # PDF SECURITY REPORT
    # ------------------------------------------------------

    @app.get("/api/reports/<int:scan_id>/pdf")
    def download_pdf_report(scan_id):

        record = get_scan_by_id(
            database_path,
            scan_id
        )

        if record is None:
            return jsonify({
                "success": False,
                "error": "Scan record not found."
            }), 404

        try:
            report = generate_pdf_report(record)

            return send_file(
                report,
                mimetype="application/pdf",
                as_attachment=True,
                download_name=f"sqlguard_scan_{scan_id}.pdf"
            )

        except Exception:
            app.logger.exception(
                "PDF report generation failed"
            )

            return jsonify({
                "success": False,
                "error": "Unable to generate PDF report."
            }), 500

    return app


# ==========================================================
# APPLICATION ENTRY POINT
# ==========================================================

app = create_app()


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
