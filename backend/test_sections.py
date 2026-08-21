from app.services.section_detector import detect_sections

sample = """
EDUCATION
Master of Science in Computer Science
MIT-WPU

SKILLS
Python
FastAPI
Docker
Git

PROJECTS
PrepAI
Student Management System

EXPERIENCE
Software Developer Intern
"""

sections = detect_sections(sample)

for section, values in sections.items():

    print("=" * 40)

    print(section.upper())

    for value in values:

        print(value)