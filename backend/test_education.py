from app.services.education_extractor import extract_education

text = """
Bachelor of Computer Science
MIT-WPU Pune

Python
FastAPI

Master of Science in Computer Science
"""

print(extract_education(text))