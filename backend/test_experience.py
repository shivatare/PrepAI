from app.services.experience_extractor import extract_experience

text = """
Software Developer Intern
Infosys

Python Developer

Project Manager

Data Analyst
"""

print(extract_experience(text))