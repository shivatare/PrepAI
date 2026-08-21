from app.services.project_extractor import extract_projects

text = """

PrepAI AI Resume Analyzer
Student Management System
E-Commerce Web Application
Weather App

"""

print(extract_projects(text))