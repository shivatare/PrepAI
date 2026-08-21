def extract_certifications(text: str):

    certifications = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        certifications.append(line)

    return list(dict.fromkeys(certifications))