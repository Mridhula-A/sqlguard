
import unittest

from scanner.response_analyzer import (
    analyze_error_response,
    analyze_boolean_responses
)


class ResponseAnalyzerTests(unittest.TestCase):

    def test_detects_mysql_error_signature(self):

        result = analyze_error_response(
            "You have an error in your SQL syntax near test"
        )

        self.assertTrue(
            result["possible_sql_error"]
        )

        self.assertGreater(
            len(result["indicators"]), 0
        )

    def test_ignores_normal_response(self):

        result = analyze_error_response(
            "<html><body>Search results</body></html>"
        )

        self.assertFalse(
            result["possible_sql_error"]
        )

    def test_boolean_comparison(self):

        result = analyze_boolean_responses(
            "same baseline response",
            "same baseline response",
            "a substantially different response body"
        )

        self.assertIn(
            "true_false_similarity", result
        )

        self.assertIn(
            "possible_boolean_difference", result
        )


if __name__ == "__main__":
    unittest.main()
