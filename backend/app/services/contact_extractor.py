import re


def extract_contact(text: str):

    email = ""

    phone = ""

    linkedin = ""

    github = ""

    email_match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    if email_match:
        email = email_match.group()

    phone_match = re.search(
        r"(\+91[- ]?)?[6-9]\d{9}",
        text
    )

    if phone_match:
        phone = phone_match.group()

    linkedin_match = re.search(
        r"(https?://)?(www\.)?linkedin\.com/[^\s]+",
        text,
        re.I
    )

    if linkedin_match:
        linkedin = linkedin_match.group()

    github_match = re.search(
        r"(https?://)?(www\.)?github\.com/[^\s]+",
        text,
        re.I
    )

    if github_match:
        github = github_match.group()

    return {
        "email": email,
        "phone": phone,
        "linkedin": linkedin,
        "github": github
    }