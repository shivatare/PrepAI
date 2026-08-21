import { useEffect, useState } from "react";

interface AnalysisData {
  skills: string[];
  education: string[];
  experience: string[];
  projects: string[];
  certifications: string[];

  total_skills: number;
  total_education: number;
  total_experience: number;

  ats_score: number;

  feedback: string[];
  recommended_jobs: string[];
  improvements: string[];
}

function Analysis() {
  const [analysis, setAnalysis] =
    useState<AnalysisData | null>(null);

  const [loading, setLoading] =
    useState(false);

  const [error, setError] =
    useState("");

  const loadAnalysis = async () => {
    const token =
      localStorage.getItem("access_token");

    if (!token) {
      setError("Please login again.");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/analysis/",
        {
          method: "GET",
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Failed to load analysis."
        );
      }

      setAnalysis(data);

    } catch (error) {
      console.error(error);

      setError(
        error instanceof Error
          ? error.message
          : "Failed to load analysis."
      );

    } finally {
      setLoading(false);
    }
  };

  // Automatically load analysis when page opens
  useEffect(() => {
    loadAnalysis();
  }, []);

  return (
    <section className="analysis-section">

      {/* Header */}
      <div className="analysis-title">

        <p className="welcome-label">
          RESUME ANALYSIS
        </p>

        <h1>
          Analyze Your Resume 📊
        </h1>

        <p>
          Get your ATS score, skills, job
          recommendations and improvement suggestions.
        </p>

        <button
          className="feature-button"
          onClick={loadAnalysis}
          disabled={loading}
        >
          {loading
            ? "Analyzing..."
            : "Analyze Resume →"}
        </button>

      </div>

      {/* Error */}
      {error && (
        <div className="analysis-error">
          ⚠️ {error}
        </div>
      )}

      {/* Loading */}
      {loading && !analysis && (
        <div className="analysis-loading">
          <div className="loading-spinner"></div>

          <p>
            Analyzing your resume...
          </p>
        </div>
      )}

      {/* Analysis Result */}
      {analysis && (
        <>

          {/* Statistics */}
          <div className="stats-grid">

            <div className="stat-card">
              <span>🛠️</span>

              <h2>
                {analysis.total_skills}
              </h2>

              <p>
                Skills
              </p>
            </div>

            <div className="stat-card">
              <span>🎓</span>

              <h2>
                {analysis.total_education}
              </h2>

              <p>
                Education
              </p>
            </div>

            <div className="stat-card">
              <span>💼</span>

              <h2>
                {analysis.total_experience}
              </h2>

              <p>
                Experience
              </p>
            </div>

            <div className="stat-card ats-card">
              <span>🎯</span>

              <h2>
                {analysis.ats_score}
                <small>/100</small>
              </h2>

              <p>
                ATS Score
              </p>
            </div>

          </div>


          {/* Skills */}
          <div className="analysis-card">

            <h2>
              🛠️ Technical Skills
            </h2>

            <div className="skills-list">

              {analysis.skills.map(
                (skill, index) => (
                  <span
                    className="skill-tag"
                    key={index}
                  >
                    {skill}
                  </span>
                )
              )}

            </div>

          </div>


          {/* Education */}
          <div className="analysis-card">

            <h2>
              🎓 Education
            </h2>

            <ul>
              {analysis.education.map(
                (item, index) => (
                  <li key={index}>
                    {item}
                  </li>
                )
              )}
            </ul>

          </div>


          {/* Experience */}
          <div className="analysis-card">

            <h2>
              💼 Experience
            </h2>

            {analysis.experience.length > 0 ? (
              <ul>
                {analysis.experience.map(
                  (item, index) => (
                    <li key={index}>
                      {item}
                    </li>
                  )
                )}
              </ul>
            ) : (
              <p className="empty-message">
                No work experience detected.
              </p>
            )}

          </div>


          {/* Projects */}
          <div className="analysis-card">

            <h2>
              🚀 Projects
            </h2>

            {analysis.projects.length > 0 ? (
              <ul>
                {analysis.projects.map(
                  (item, index) => (
                    <li key={index}>
                      {item}
                    </li>
                  )
                )}
              </ul>
            ) : (
              <p className="empty-message">
                No projects detected.
              </p>
            )}

          </div>


          {/* Certifications */}
          <div className="analysis-card">

            <h2>
              🏆 Certifications
            </h2>

            {analysis.certifications.length > 0 ? (
              <ul>
                {analysis.certifications.map(
                  (item, index) => (
                    <li key={index}>
                      {item}
                    </li>
                  )
                )}
              </ul>
            ) : (
              <p className="empty-message">
                No certifications detected.
              </p>
            )}

          </div>


          {/* Feedback */}
          <div className="analysis-card">

            <h2>
              💡 Resume Feedback
            </h2>

            <ul>
              {analysis.feedback.map(
                (item, index) => (
                  <li key={index}>
                    {item}
                  </li>
                )
              )}
            </ul>

          </div>


          {/* Recommended Jobs */}
          <div className="analysis-card">

            <h2>
              🚀 Recommended Jobs
            </h2>

            <div className="jobs-grid">

              {analysis.recommended_jobs.map(
                (job, index) => (
                  <div
                    className="job-card"
                    key={index}
                  >
                    💼 {job}
                  </div>
                )
              )}

            </div>

          </div>


          {/* Improvements */}
          <div className="analysis-card">

            <h2>
              ✨ AI Improvements
            </h2>

            <ul>
              {analysis.improvements.map(
                (item, index) => (
                  <li key={index}>
                    {item}
                  </li>
                )
              )}
            </ul>

          </div>

        </>
      )}

    </section>
  );
}

export default Analysis;