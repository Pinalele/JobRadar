import pytest
from llm import parse_seniority



@pytest.mark.parametrize("text, expected", [("Senior", "Senior"),
                                            ("  senior\n", "Senior"),
                                            ("Lead.", "Lead"),
                                            ("I think it is Senior", "Unknown"),
                                            ("", "Unknown")])
def test_parse_seniority(text, expected):
    assert parse_seniority(text) == expected