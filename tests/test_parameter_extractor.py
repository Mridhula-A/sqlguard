
import unittest

from scanner.parameter_extractor import (
    extract_url_parameters,
    extract_html_forms
)


class ParameterExtractorTests(unittest.TestCase):

    def test_url_parameter_extraction(self):

        url = (
            "http://localhost/search?id=10&name=admin"
        )

        result = extract_url_parameters(url)

        self.assertEqual(result["id"], "10")
        self.assertEqual(result["name"], "admin")

    def test_empty_url_parameter(self):

        url = "http://localhost/search?id="

        result = extract_url_parameters(url)

        self.assertEqual(result["id"], "")

    def test_get_form_extraction(self):

        html = """
        <form action="/search" method="GET">
            <input type="text" name="id" value="10">
            <input type="text" name="name" value="admin">
            <input type="submit" value="Search">
        </form>
        """

        forms = extract_html_forms(
            html,
            "http://localhost/"
        )

        self.assertEqual(len(forms), 1)
        self.assertEqual(forms[0]["method"], "GET")
        self.assertEqual(
            forms[0]["action"],
            "http://localhost/search"
        )
        self.assertEqual(
            forms[0]["parameters"]["id"],
            "10"
        )

    def test_post_form_extraction(self):

        html = """
        <form action="/login" method="POST">
            <input type="text" name="username" value="student">
            <input type="password" name="password">
        </form>
        """

        forms = extract_html_forms(
            html,
            "http://localhost/"
        )

        self.assertEqual(len(forms), 1)
        self.assertEqual(forms[0]["method"], "POST")
        self.assertIn(
            "username",
            forms[0]["parameters"]
        )

        self.assertNotIn(
            "password",
            forms[0]["parameters"]
        )


if __name__ == "__main__":
    unittest.main()
