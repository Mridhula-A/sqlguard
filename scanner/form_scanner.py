
from scanner.parameter_extractor import extract_html_forms
from scanner.scanner_engine import ScanError


def scan_extracted_forms(scanner, html, page_url):

    forms = extract_html_forms(
        html,
        page_url
    )

    form_results = []

    for index, form in enumerate(forms, start=1):

        if not form["parameters"]:
            form_results.append({
                "form_number": index,
                "action": form["action"],
                "method": form["method"],
                "status": "skipped",
                "reason": "No testable form parameters found."
            })
            continue

        try:

            result = scanner.scan(
                target_url=form["action"],
                method=form["method"],
                parameters=form["parameters"]
            )

            form_results.append({
                "form_number": index,
                "action": form["action"],
                "method": form["method"],
                "status": "completed",
                "result": result
            })

        except (ScanError, ValueError) as error:

            form_results.append({
                "form_number": index,
                "action": form["action"],
                "method": form["method"],
                "status": "failed",
                "reason": str(error)
            })

    return {
        "page_url": page_url,
        "forms_found": len(forms),
        "forms_tested": sum(
            1 for item in form_results
            if item["status"] == "completed"
        ),
        "results": form_results
    }
