import { useState } from "react";

interface RelatedMatch {
  required_skill: string;
  resume_skill: string;
  reason: string;
}

interface SkillGap {
  skill: string;
  priority: string;
  reason: string;
}

interface JobMatchResult {
  match_score: number;
  match_level: string;

  required_score: number;
  preferred_score: number;

  required_skills: string[];
  preferred_skills: string[];

  matched_required: string[];
  missing_required: string[];

  matched_preferred: string[];
  missing_preferred: string[];

  required_total: number;
  required_matched: number;

  preferred_total: number;
  preferred_matched: number;

  related_matches: RelatedMatch[];

  recommendations: string[];

  skill_gaps: SkillGap[];
}

function JobMatcherPage() {
  const [jobDescription, setJobDescription] =
    useState("");

  const [result, setResult] =
    useState<JobMatchResult | null>(null);

  const [loading, setLoading] =
    useState(false);

  const [error, setError] =
    useState("");


  // =========================================================
  // MATCH JOB DESCRIPTION
  // =========================================================

  const handleMatchJob = async () => {
    if (!jobDescription.trim()) {
      setError(
        "Please paste a job description before analyzing."
      );
      return;
    }

    const token =
      localStorage.getItem("access_token");

    if (!token) {
      setError("Please login again.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const url =
        "http://127.0.0.1:8000/analysis/match-job" +
        "?job_description=" +
        encodeURIComponent(jobDescription);

      const response = await fetch(
        url,
        {
          method: "POST",

          headers: {
            Authorization:
              `Bearer ${token}`,
          },
        }
      );

      const data = await response.json();

      console.log(
        "Job Matcher Response:",
        data
      );

      if (!response.ok) {
        let message =
          "Job matching failed.";

        if (
          typeof data.detail === "string"
        ) {
          message = data.detail;
        }

        else if (
          Array.isArray(data.detail)
        ) {
          message =
            data.detail
              .map(
                (item: any) =>
                  item.msg ||
                  JSON.stringify(item)
              )
              .join(", ");
        }

        else if (data.detail) {
          message =
            data.detail.message ||
            data.detail.error ||
            JSON.stringify(data.detail);
        }

        throw new Error(message);
      }

      setResult(data);
    }

    catch (err) {
      console.error(
        "Job matching error:",
        err
      );

      if (err instanceof Error) {
        setError(err.message);
      }

      else {
        setError(
          "Unable to analyze the job description."
        );
      }
    }

    finally {
      setLoading(false);
    }
  };


  // =========================================================
  // CLEAR
  // =========================================================

  const handleClear = () => {
    setJobDescription("");
    setResult(null);
    setError("");
  };


  // =========================================================
  // SAMPLE JOB DESCRIPTION
  // =========================================================

  const loadSampleJob = () => {
    setJobDescription(
`Job Title: Python Backend Developer

Company: TechNova Solutions

Location: Pune, Maharashtra

Job Type: Full-time

About the Role:

We are looking for a motivated Python Backend Developer
to join our development team.

Responsibilities:

- Develop backend applications using Python.
- Build and integrate REST APIs.
- Develop applications using FastAPI or Django.
- Work with PostgreSQL or MySQL.
- Write efficient SQL queries.
- Use Git and GitHub.
- Deploy applications using Docker.
- Work with AWS or Azure.
- Implement authentication using JWT.

Required Skills:

- Python
- FastAPI or Django
- SQL
- PostgreSQL or MySQL
- Docker
- AWS or Azure
- Git
- GitHub
- JWT
- Authentication

Preferred Skills:

- Redis
- Kubernetes
- CI/CD
- Linux
- Microservices
- Celery
- Machine Learning

Experience:

0-2 years of experience.
Freshers with strong projects are encouraged to apply.`
    );

    setError("");
    setResult(null);
  };


  // =========================================================
  // SCORE MESSAGE
  // =========================================================

  const getScoreMessage = (
    score: number
  ) => {
    if (score >= 80) {
      return "Your resume is a strong match for this job.";
    }

    if (score >= 60) {
      return "Your resume matches most of the important requirements.";
    }

    if (score >= 40) {
      return "You have a reasonable foundation, but several skills are missing.";
    }

    return "Your resume needs significant improvement for this job.";
  };


  // =========================================================
  // RENDER SKILL LIST
  // =========================================================

  const renderSkills = (
    skills: string[],
    type: "matched" | "missing"
  ) => {
    if (!skills || skills.length === 0) {
      return (
        <p className="empty-analysis">
          {type === "matched"
            ? "No matching skills detected."
            : "No missing skills detected."}
        </p>
      );
    }

    return (
      <div className="skills-list">
        {skills.map(
          (skill, index) => (
            <span
              className={`skill-tag ${type}`}
              key={`${skill}-${index}`}
            >
              {type === "matched"
                ? "✓"
                : "✕"}{" "}
              {skill}
            </span>
          )
        )}
      </div>
    );
  };


  // =========================================================
  // RENDER
  // =========================================================

  return (
    <div className="page-wrapper job-matcher-page">

      {/* =====================================================
          HEADER
      ====================================================== */}

      <div className="page-header">

        <p className="welcome-label">
          JOB DESCRIPTION MATCHER
        </p>

        <h1>
          Find Your Job Match 💼
        </h1>

        <p>
          Paste a job description and see how well
          your resume matches the required skills.
        </p>

      </div>


      {/* =====================================================
          JOB DESCRIPTION INPUT
      ====================================================== */}

      <div className="matcher-card">

        <div className="matcher-title-row">

          <div className="feature-icon">
            💼
          </div>

          <div>

            <h2>
              Paste Job Description
            </h2>

            <p>
              We'll compare the requirements
              with the skills in your resume.
            </p>

          </div>

        </div>


        <textarea
          className="job-description-input"

          placeholder={`Example:

We are looking for a Python Backend Developer
with experience in Django, FastAPI, PostgreSQL,
Docker, AWS and REST APIs...`}

          value={jobDescription}

          onChange={(event) =>
            setJobDescription(
              event.target.value
            )
          }

          disabled={loading}
        />


        {/* CHARACTER COUNT */}

        <div className="matcher-meta">

          <span>
            {jobDescription.length} characters
          </span>

          <button
            type="button"
            className="sample-job-button"
            onClick={loadSampleJob}
            disabled={loading}
          >
            ✨ Use Sample Job
          </button>

        </div>


        {/* ACTIONS */}

        <div className="matcher-actions">

          <button
            className="feature-button"
            onClick={handleMatchJob}
            disabled={
              loading ||
              !jobDescription.trim()
            }
          >
            {loading
              ? "Analyzing Job..."
              : "Analyze Job Match →"}
          </button>


          {jobDescription && (
            <button
              className="clear-button"
              onClick={handleClear}
              disabled={loading}
            >
              Clear
            </button>
          )}

        </div>

      </div>


      {/* =====================================================
          ERROR
      ====================================================== */}

      {error && (
        <div className="analysis-error">
          ⚠️ {error}
        </div>
      )}


      {/* =====================================================
          LOADING
      ====================================================== */}

      {loading && (
        <div className="matcher-loading">

          <div className="loading-spinner">
            ⟳
          </div>

          <h2>
            Analyzing Job Description
          </h2>

          <p>
            Comparing the job requirements
            with your resume skills...
          </p>

        </div>
      )}


      {/* =====================================================
          RESULTS
      ====================================================== */}

      {result && !loading && (
        <div className="match-results">

          {/* =================================================
              MAIN SCORE
          ================================================== */}

          <div className="match-score-card">

            <div className="match-score-circle">

              <strong>
                {result.match_score}
              </strong>

              <span>
                /100
              </span>

            </div>


            <div className="match-score-content">

              <p className="ats-label">
                JOB MATCH SCORE
              </p>

              <h2>
                {result.match_level}
              </h2>

              <p>
                {getScoreMessage(
                  result.match_score
                )}
              </p>

            </div>
            

            <div className="score-progress">
              <div
                 className="score-progress-bar"
                 style={{
                 width: `${result.match_score}%`,
                }}
              />
              </div>

              <p className="score-progress-label">
                  {result.match_score}% resume-job compatibility
              </p>

          </div>



          {/* =================================================
              SCORE BREAKDOWN
          ================================================== */}

          <div className="match-stats-grid">

            <div className="match-stat-card">

              <span>
                🎯
              </span>

              <h3>
                {result.match_score}%
              </h3>

              <p>
                Final Match
              </p>

            </div>


            <div className="match-stat-card">

              <span>
                📋
              </span>

              <h3>
                {result.required_score}%
              </h3>

              <p>
                Required Score
              </p>

            </div>


            <div className="match-stat-card">

              <span>
                ⭐
              </span>

              <h3>
                {result.preferred_score}%
              </h3>

              <p>
                Preferred Score
              </p>

            </div>

          </div>


          {/* =================================================
              REQUIRED SKILLS SUMMARY
          ================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon">
                📋
              </div>

              <div>

                <h2>
                  Required Skills
                </h2>

                <p>
                  {result.required_matched} of{" "}
                  {result.required_total} required
                  skills matched.
                </p>

              </div>

            </div>

          </div>


          {/* =================================================
              MATCHED REQUIRED
          ================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon matched-icon">
                ✓
              </div>

              <div>

                <h2>
                  Matched Required Skills
                </h2>

                <p>
                  Required skills already found
                  in your resume.
                </p>

              </div>

            </div>

            {renderSkills(
              result.matched_required,
              "matched"
            )}

          </div>


          {/* =================================================
              MISSING REQUIRED
          ================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon missing-icon">
                !
              </div>

              <div>

                <h2>
                  Missing Required Skills
                </h2>

                <p>
                  These skills should be your
                  highest priority.
                </p>

              </div>

            </div>

            {renderSkills(
              result.missing_required,
              "missing"
            )}

          </div>


          {/* =================================================
              PREFERRED SKILLS
          ================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon">
                ⭐
              </div>

              <div>

                <h2>
                  Preferred Skills
                </h2>

                <p>
                  Additional skills that can
                  strengthen your application.
                </p>

              </div>

            </div>

            <p className="preferred-score-text">
              Preferred score:{" "}
              <strong>
                {result.preferred_score}%
              </strong>
            </p>

          </div>


          {/* =================================================
              MATCHED PREFERRED
          ================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon matched-icon">
                ✓
              </div>

              <div>

                <h2>
                  Matched Preferred Skills
                </h2>

                <p>
                  Preferred skills already present
                  in your resume.
                </p>

              </div>

            </div>

            {renderSkills(
              result.matched_preferred,
              "matched"
            )}

          </div>


          {/* =================================================
              MISSING PREFERRED
          ================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon missing-icon">
                !
              </div>

              <div>

                <h2>
                  Missing Preferred Skills
                </h2>

                <p>
                  These are useful skills to learn
                  after completing the required ones.
                </p>

              </div>

            </div>

            {renderSkills(
              result.missing_preferred,
              "missing"
            )}

          </div>


          {/* =================================================
              RELATED MATCHES
          ================================================== */}

          {result.related_matches &&
            result.related_matches.length > 0 && (

            <div className="analysis-card">

              <div className="analysis-card-header">

                <div className="analysis-section-icon">
                  🔗
                </div>

                <div>

                  <h2>
                    Related Skill Matches
                  </h2>

                  <p>
                    Related technologies found in
                    your resume. These do not count
                    as direct matches.
                  </p>

                </div>

              </div>


              <div className="recommendation-list">

                {result.related_matches.map(
                  (item, index) => (

                    <div
                      className="recommendation-item"
                      key={`${item.required_skill}-${item.resume_skill}-${index}`}
                    >

                      <span>
                        {String(
                          index + 1
                        ).padStart(2, "0")}
                      </span>

                      <p>

                        <strong>
                          {item.required_skill}
                        </strong>

                        {" ← "}

                        <strong>
                          {item.resume_skill}
                        </strong>

                        <br />

                        <small>
                          {item.reason}
                        </small>

                      </p>

                    </div>

                  )
                )}

              </div>

            </div>
          )}


          {/* =================================================
              SKILL GAPS
          ================================================== */}

          {result.skill_gaps &&
            result.skill_gaps.length > 0 && (

            <div className="analysis-card">

              <div className="analysis-card-header">

                <div className="analysis-section-icon">
                  🎯
                </div>

                <div>

                  <h2>
                    Skill Gaps
                  </h2>

                  <p>
                    Skills you should focus on
                    to improve your match.
                  </p>

                </div>

              </div>


              <div className="recommendation-list">

                {result.skill_gaps.map(
                  (gap, index) => (

                    <div
                      className="recommendation-item"
                      key={`${gap.skill}-${index}`}
                    >

                      <span>
                        {gap.priority === "High"
                          ? "🔥"
                          : "⭐"}
                      </span>

                      <p>

                        <strong>
                          {gap.skill}
                        </strong>

                        {" — "}

                        {gap.priority} Priority

                        <br />

                        <small>
                          {gap.reason}
                        </small>

                      </p>

                    </div>

                  )
                )}

              </div>

            </div>
          )}


          {/* =================================================
              RECOMMENDATIONS
          ================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon">
                ✨
              </div>

              <div>

                <h2>
                  Recommended Next Steps
                </h2>

                <p>
                  Improve these areas to increase
                  your job match.
                </p>

              </div>

            </div>


            <div className="recommendation-list">

              {result.recommendations &&
              result.recommendations.length > 0

                ? result.recommendations.map(
                    (recommendation, index) => (

                      <div
                        className="recommendation-item"
                        key={index}
                      >

                        <span>
                          {String(
                            index + 1
                          ).padStart(2, "0")}
                        </span>

                        <p>
                          {recommendation}
                        </p>

                      </div>

                    )
                  )

                : (

                  <p className="empty-analysis">
                    🎉 Your resume already covers
                    the detected job requirements.
                  </p>

                )}

            </div>

          </div>


          {/* =================================================
              ACTION
          ================================================== */}

          <div className="matcher-result-actions">

            <button
              className="clear-button"
              onClick={handleClear}
            >
              ↻ Analyze Another Job
            </button>

          </div>

        </div>
      )}

    </div>
  );
}

export default JobMatcherPage;