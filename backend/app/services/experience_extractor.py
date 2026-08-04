import re

EXPERIENCE_KEYWORDS = [
    "Intern",
    "Internship",
    "Software Engineer",
    "Developer",
    "Engineer",
    "Manager",
    "Analyst",
    "Consultant"
]


def extract_experience(text: str):

    experience = []

    lines = text.splitlines()

    for line in lines:

        for keyword in EXPERIENCE_KEYWORDS:

            if re.search(keyword, line, re.IGNORECASE):
                experience.append(line.strip())

    return list(dict.fromkeys(experience))