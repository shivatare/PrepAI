import re

DEGREE_PATTERNS = [
    r"\bBachelor\b.*",
    r"\bMaster\b.*",
    r"\bB\.?Tech\b.*",
    r"\bM\.?Tech\b.*",
    r"\bB\.?Sc\b.*",
    r"\bM\.?Sc\b.*",
    r"\bBCA\b.*",
    r"\bMCA\b.*",
    r"\bDiploma\b.*",
    r"\bPhD\b.*"
]


def extract_education(text: str):

    education = []

    lines = text.splitlines()

    for line in lines:

        for pattern in DEGREE_PATTERNS:

            if re.search(pattern, line, re.IGNORECASE):
                education.append(line.strip())

    return list(dict.fromkeys(education))