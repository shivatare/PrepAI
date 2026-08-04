import re


def clean_resume_text(text: str):

    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)

    text = re.sub(r"\n+", "\n", text)

    text = re.sub(r"\t+", " ", text)

    text = text.strip()

    return text