from app.services.contact_extractor import extract_contact

text = """
Omkar Shivatare
+91 9876543210
omkar@gmail.com
https://github.com/shivatare
https://linkedin.com/in/omkar
"""

print(extract_contact(text))