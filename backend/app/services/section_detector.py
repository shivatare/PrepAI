SECTION_HEADERS = {
    "education": [
        "education",
        "academic background",
        "qualification",
        "qualifications"
    ],
    "skills": [
        "skills",
        "technical skills",
        "skills and expertise",
        "technical expertise"
    ],
    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "employment history"
    ],
    "projects": [
        "projects",
        "project"
    ],
    "certifications": [
        "certifications",
        "certificates"
    ]
}


def detect_sections(text: str):

    sections = {
        "education": [],
        "skills": [],
        "experience": [],
        "projects": [],
        "certifications": [],
        "other": []
    }

    current = "other"

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        lower = line.lower()

        found = False

        for section, headers in SECTION_HEADERS.items():

            for header in headers:

                if header in lower:

                     current = section
                     found = True
                     break

            if found:
               break 

        if not found:
            sections[current].append(line)

    return sections