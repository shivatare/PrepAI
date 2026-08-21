import re


def clean_resume_text(text: str):

    if not text:
        return ""

    # Normalize Windows line endings
    text = text.replace("\r\n", "\n")

    # Replace tabs with spaces
    text = re.sub(r"\t+", " ", text)

    # Remove extra spaces, but keep line breaks
    text = re.sub(r"[ ]{2,}", " ", text)

    # Remove multiple blank lines
    text = re.sub(r"\n{2,}", "\n", text)

    return text.strip()