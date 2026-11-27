
"""
Small, non-destructive SQL injection detection probes.

These probes are designed for authorized local lab testing.
"""

ERROR_PROBES = [
    "'",
    '"',
]

BOOLEAN_PROBES = {
    "true": "' AND '1'='1",
    "false": "' AND '1'='2",
}

ALL_PROBES = ERROR_PROBES + list(BOOLEAN_PROBES.values())
