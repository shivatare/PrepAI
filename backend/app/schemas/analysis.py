from pydantic import BaseModel


class ResumeAnalysisResponse(BaseModel):

    skills: list[str]
    education: list[str]
    experience: list[str]
    projects: list[str]
    certifications: list[str]

    total_skills: int
    total_education: int
    total_experience: int

    ats_score: int

    score_breakdown: dict[str, int]

    feedback: list[str]

    recommended_jobs: list[str]
    improvements: list[str]