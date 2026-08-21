import re


# Common words that usually indicate a project heading
PROJECT_KEYWORDS = [
    "application",
    "system",
    "website",
    "web app",
    "portal",
    "dashboard",
    "platform",
    "tool",
    "engine",
    "analyzer",
    "tracker",
    "manager",
    "assistant",
]


# Words that usually indicate a description/bullet,
# NOT a project title.
DESCRIPTION_WORDS = [
    "developed",
    "built",
    "implemented",
    "designed",
    "created",
    "worked",
    "responsible",
    "integrated",
    "added",
    "used",
    "automated",
    "improved",
    "managed",
    "configured",
    "deployed",
]


def clean_project_title(line: str) -> str:
    """
    Clean a project heading.

    Example:
        D-Mart Inventory Management System | Python
    becomes:
        D-Mart Inventory Management System
    """

    line = line.strip()

    # Remove bullet symbols
    line = re.sub(
        r"^[•●▪◦\-*]+\s*",
        "",
        line
    )

    # If technologies are written after |
    if "|" in line:
        line = line.split("|")[0].strip()

    return line


def looks_like_project_title(line: str) -> bool:

    original = line.strip()

    if not original:
        return False

    # Remove bullets for checking
    cleaned = re.sub(
        r"^[•●▪◦\-*]+\s*",
        "",
        original
    ).strip()

    lower = cleaned.lower()

    # --------------------------------
    # Ignore obvious description lines
    # --------------------------------

    for word in DESCRIPTION_WORDS:

        if lower.startswith(word + " "):
            return False

        if lower.startswith(word + ","):
            return False

    # --------------------------------
    # Ignore very long sentences
    # --------------------------------

    if len(cleaned) > 120:
        return False

    # --------------------------------
    # Strong signal:
    # Project title | Technology
    #
    # Example:
    # D-Mart Inventory Management System | Python
    # --------------------------------

    if "|" in cleaned:

        parts = cleaned.split("|")

        title = parts[0].strip()

        if len(title) >= 4 and len(title) <= 100:
            return True

    # --------------------------------
    # Ignore lines that look like
    # normal bullet descriptions
    # --------------------------------

    if original.startswith(
        ("•", "●", "▪", "◦", "-", "*")
    ):
        return False

    # --------------------------------
    # Check project keywords
    # --------------------------------

    for keyword in PROJECT_KEYWORDS:

        if keyword in lower:

            # Project titles are usually short
            word_count = len(cleaned.split())

            if 2 <= word_count <= 12:
                return True

    return False


def extract_projects(text: str):

    projects = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        if looks_like_project_title(line):

            title = clean_project_title(line)

            if title:

                projects.append(title)

    # Remove duplicates while preserving order
    return list(
        dict.fromkeys(projects)
    )