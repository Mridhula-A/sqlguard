
from urllib.parse import parse_qs, urlsplit, urljoin
from bs4 import BeautifulSoup


def extract_url_parameters(url):

    parsed = urlsplit(url)

    parameters = parse_qs(
        parsed.query,
        keep_blank_values=True
    )

    return {
        key: values[0] if values else ""
        for key, values in parameters.items()
    }


def extract_html_forms(html, page_url):

    soup = BeautifulSoup(html, "html.parser")

    forms = []

    for form in soup.find_all("form"):

        action = form.get("action") or page_url

        action_url = urljoin(
            page_url,
            action
        )

        method = (
            form.get("method") or "GET"
        ).upper()

        if method not in ("GET", "POST"):
            continue

        parameters = {}

        # Extract input fields

        for field in form.find_all("input"):

            name = field.get("name")
            field_type = (
                field.get("type") or "text"
            ).lower()

            if not name:
                continue

            if field.has_attr("disabled"):
                continue

            if field_type in (
                "submit",
                "button",
                "reset",
                "image",
                "file",
                "password"
            ):
                continue

            if field_type in ("checkbox", "radio"):
                if not field.has_attr("checked"):
                    continue

            parameters[name] = field.get("value", "")

        # Extract textarea fields

        for field in form.find_all("textarea"):

            name = field.get("name")

            if name and not field.has_attr("disabled"):
                parameters[name] = field.get_text()

        # Extract select fields

        for field in form.find_all("select"):

            name = field.get("name")

            if not name or field.has_attr("disabled"):
                continue

            selected = field.find_all(
                "option",
                selected=True
            )

            if selected:
                parameters[name] = (
                    selected[0].get("value")
                    or selected[0].get_text()
                )

            else:
                first_option = field.find("option")

                if first_option:
                    parameters[name] = (
                        first_option.get("value")
                        or first_option.get_text()
                    )

        forms.append({
            "action": action_url,
            "method": method,
            "parameters": parameters
        })

    return forms
