
import re
from difflib import SequenceMatcher


SQL_ERROR_PATTERNS = [
    r"you have an error in your sql syntax",
    r"warning:\s*mysql",
    r"mysql_fetch",
    r"mysqli?_[a-z_]+\(",
    r"sqlstate\[[0-9a-z]+\]",
    r"unclosed quotation mark after the character string",
    r"quoted string not properly terminated",
    r"ora-\d{4,5}",
    r"postgresql.*error",
    r"syntax error at or near",
    r"sqlite(error|exception)",
    r"odbc sql server driver",
    r"sql server.*(syntax|error)",
]

COMPILED_ERROR_PATTERNS = [
    re.compile(pattern, re.IGNORECASE)
    for pattern in SQL_ERROR_PATTERNS
]


def find_sql_errors(response_text):

    text = response_text or ""
    matches = []

    for pattern in COMPILED_ERROR_PATTERNS:

        match = pattern.search(text)

        if match:
            matches.append({
                "pattern": pattern.pattern,
                "matched_text": match.group(0)[:160]
            })

    return matches


def similarity(left, right):

    return SequenceMatcher(
        None,
        left or "",
        right or ""
    ).ratio()


def analyze_error_response(response_text):

    indicators = find_sql_errors(response_text)

    return {
        "possible_sql_error": bool(indicators),
        "indicators": indicators
    }


def analyze_boolean_responses(
    baseline_text,
    true_text,
    false_text
):

    true_similarity = similarity(
        baseline_text,
        true_text
    )

    false_similarity = similarity(
        baseline_text,
        false_text
    )

    true_false_similarity = similarity(
        true_text,
        false_text
    )

    base_len = max(len(baseline_text or ""), 1)

    true_delta = (
        abs(len(true_text or "") - len(baseline_text or ""))
        / base_len
    )

    false_delta = (
        abs(len(false_text or "") - len(baseline_text or ""))
        / base_len
    )

    different_responses = (
        true_false_similarity < 0.90
        and (
            true_delta > 0.03
            or false_delta > 0.03
        )
    )

    return {
        "possible_boolean_difference": different_responses,
        "baseline_true_similarity": round(
            true_similarity, 4
        ),
        "baseline_false_similarity": round(
            false_similarity, 4
        ),
        "true_false_similarity": round(
            true_false_similarity, 4
        ),
        "true_length_delta": round(
            true_delta, 4
        ),
        "false_length_delta": round(
            false_delta, 4
        )
    }
