import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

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

  score_breakdown: {
    skills: number;
    education: number;
    experience: number;
    projects: number;
    certifications: number;
    completeness: number;
    keywords: number;
  };

  feedback: string[];
  recommended_jobs: string[];
  improvements: string[];
}

function AnalysisPage() {
  const navigate = useNavigate();

  const [analysis, setAnalysis] =
    useState<AnalysisData | null>(null);

  const [loading, setLoading] =
    useState(true);

  const [error, setError] =
    useState("");

  // =========================================================
  // LOAD ANALYSIS
  // =========================================================

  const loadAnalysis = async () => {
    const token =
      localStorage.getItem("access_token");

    if (!token) {
      setError("Please login again.");
      setLoading(false);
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

      const data =
        await response.json();

      console.log(
        "Analysis response:",
        data
      );

      if (!response.ok) {
        let errorMessage =
          "Failed to load resume analysis.";

        if (
          typeof data.detail === "string"
        ) {
          errorMessage =
            data.detail;
        }

        else if (
          Array.isArray(data.detail)
        ) {
          errorMessage =
            data.detail
              .map(
                (item: any) =>
                  item.msg ||
                  JSON.stringify(item)
              )
              .join(", ");
        }

        throw new Error(
          errorMessage
        );
      }

      setAnalysis(data);

    } catch (err) {

      console.error(
        "Analysis error:",
        err
      );

      if (err instanceof Error) {
        setError(err.message);
      }

      else {
        setError(
          "Unable to load resume analysis."
        );
      }

    } finally {
      setLoading(false);
    }
  };


  // =========================================================
  // LOAD WHEN PAGE OPENS
  // =========================================================

  useEffect(() => {
    loadAnalysis();
  }, []);


  // =========================================================
  // SCORE LABEL
  // =========================================================

  const getScoreLabel =
    (score: number) => {

      if (score >= 80) {
        return "Excellent Resume";
      }

      if (score >= 60) {
        return "Good Resume";
      }

      if (score >= 40) {
        return "Needs Improvement";
      }

      return "Needs Major Improvement";
    };


  // =========================================================
  // LOADING
  // =========================================================

  if (loading) {

    return (
      <div className="page-wrapper analysis-page">

        <div className="page-header">

          <p className="welcome-label">
            RESUME ANALYSIS
          </p>

          <h1>
            Your Resume Insights 📊
          </h1>

          <p>
            Analyzing your resume...
          </p>

        </div>


        <div className="analysis-loading">

          <div className="loading-spinner">
            ⟳
          </div>

          <h2>
            Analyzing Your Resume
          </h2>

          <p>
            Please wait while PrepAI processes
            your resume.
          </p>

        </div>

      </div>
    );
  }


  // =========================================================
  // ERROR
  // =========================================================

  if (error) {

    return (
      <div className="page-wrapper analysis-page">

        <div className="page-header">

          <p className="welcome-label">
            RESUME ANALYSIS
          </p>

          <h1>
            Your Resume Insights 📊
          </h1>

          <p>
            Here's what PrepAI found in your resume
            and how you can improve it.
          </p>

        </div>


        <div className="analysis-error">

          ⚠️ {error}

        </div>


        <button
          className="feature-button"
          onClick={loadAnalysis}
        >
          Try Again →
        </button>

      </div>
    );
  }


  // =========================================================
  // NO ANALYSIS
  // =========================================================

  if (!analysis) {

    return (
      <div className="page-wrapper analysis-page">

        <div className="page-header">

          <p className="welcome-label">
            RESUME ANALYSIS
          </p>

          <h1>
            Your Resume Insights 📊
          </h1>

        </div>


        <div className="analysis-empty">

          <div>
            📄
          </div>

          <h2>
            No Resume Analysis Found
          </h2>

          <p>
            Please upload your resume first
            before viewing your analysis.
          </p>

        </div>

      </div>
    );
  }


  // =========================================================
  // MAIN UI
  // =========================================================

  return (
    <div className="page-wrapper analysis-page">


      {/* =====================================================
          HEADER
      ===================================================== */}

      <div className="page-header">

        <p className="welcome-label">
          RESUME ANALYSIS
        </p>

        <h1>
          Your Resume Insights 📊
        </h1>

        <p>
          Here's what PrepAI found in your resume
          and how you can improve it.
        </p>

      </div>


      {/* =====================================================
          ATS SCORE
      ===================================================== */}

      <div className="ats-analysis-card">

        <div className="ats-score-circle">

          <span>
            {analysis.ats_score}
          </span>

          <small>
            /100
          </small>

        </div>


        <div className="ats-score-content">

          <p className="ats-label">
            ATS PERFORMANCE
          </p>

          <h2>
            {getScoreLabel(
              analysis.ats_score
            )}
          </h2>

          <p>
            Your resume has been analyzed against
            common ATS requirements.
          </p>

        </div>


        <div className="ats-icon">
          🎯
        </div>

      </div>


      {/* =====================================================
          ATS SCORE BREAKDOWN
      ===================================================== */}

      <div className="ats-breakdown-card">

        <div className="analysis-card-header">

          <div className="analysis-section-icon">
            📊
          </div>

          <div>

            <h2>
              ATS Score Breakdown
            </h2>

            <p>
              See how your resume score was calculated.
            </p>

          </div>

        </div>


        <div className="ats-breakdown-list">

          {[
            {
              label: "Technical Skills",
              icon: "🛠️",
              score: analysis.score_breakdown.skills,
              max: 20
            },

            {
              label: "Education",
              icon: "🎓",
              score: analysis.score_breakdown.education,
              max: 15
            },

            {
              label: "Experience",
              icon: "💼",
              score: analysis.score_breakdown.experience,
              max: 20
            },

            {
              label: "Projects",
              icon: "🚀",
              score: analysis.score_breakdown.projects,
              max: 20
            },

            {
              label: "Certifications",
              icon: "🏆",
              score: analysis.score_breakdown.certifications,
              max: 10
            },

            {
              label: "Resume Completeness",
              icon: "📋",
              score: analysis.score_breakdown.completeness,
              max: 10
            },

            {
              label: "ATS Keywords",
              icon: "🔑",
              score: analysis.score_breakdown.keywords,
              max: 5
            }

          ].map((item) => {

            const percentage =
              (item.score / item.max) * 100;

            return (

              <div
                className="ats-breakdown-item"
                key={item.label}
              >

                <div className="ats-breakdown-top">

                  <div className="ats-breakdown-title">

                    <div className="ats-breakdown-icon">
                      {item.icon}
                    </div>

                    <span>
                      {item.label}
                    </span>

                  </div>


                  <div className="ats-breakdown-score">

                    <strong>
                      {item.score}
                    </strong>

                    <span>
                      /{item.max}
                    </span>

                  </div>

                </div>


                <div className="ats-progress-track">

                  <div
                    className="ats-progress-bar"
                    style={{
                      width: `${percentage}%`
                    }}
                  />

                </div>


                <div className="ats-breakdown-bottom">

                  <span>
                    {Math.round(percentage)}%
                  </span>

                  <span>

                    {item.score === item.max
                      ? "Strong"
                      : item.score === 0
                      ? "Needs attention"
                      : "Can improve"}

                  </span>

                </div>

              </div>

            );

          })}

        </div>

      </div>


      {/* =====================================================
          TARGET JOB ROLE
      ===================================================== */}

      <div className="target-role-entry">

        <div className="target-role-entry-content">

          <div className="analysis-section-icon">
            🎯
          </div>

          <div>

            <h2>
              Find Your Best Job Match
            </h2>

            <p>
              Check how well your resume matches
              a specific career role.
            </p>

          </div>

        </div>


        <button
          className="feature-button"
          onClick={() =>
            navigate("/analysis/role-match")
          }
        >
          Analyze Target Role →
        </button>

      </div>


      {/* =====================================================
          STATISTICS
      ===================================================== */}

      <div className="analysis-stats-grid">

        <div className="analysis-stat-card">

          <div className="analysis-stat-icon">
            🛠️
          </div>

          <h2>
            {analysis.total_skills}
          </h2>

          <p>
            Technical Skills
          </p>

        </div>


        <div className="analysis-stat-card">

          <div className="analysis-stat-icon">
            🎓
          </div>

          <h2>
            {analysis.total_education}
          </h2>

          <p>
            Education
          </p>

        </div>


        <div className="analysis-stat-card">

          <div className="analysis-stat-icon">
            💼
          </div>

          <h2>
            {analysis.total_experience}
          </h2>

          <p>
            Experience
          </p>

        </div>


        <div className="analysis-stat-card">

          <div className="analysis-stat-icon">
            📁
          </div>

          <h2>
            {analysis.projects.length}
          </h2>

          <p>
            Projects
          </p>

        </div>

      </div>


      {/* =====================================================
          TECHNICAL SKILLS
      ===================================================== */}

      <div className="analysis-card">

        <div className="analysis-card-header">

          <div className="analysis-section-icon">
            🛠️
          </div>

          <div>

            <h2>
              Technical Skills
            </h2>

            <p>
              Technologies detected in your resume
            </p>

          </div>

        </div>


        <div className="skills-list">

          {analysis.skills.length > 0
            ? analysis.skills.map(
                (skill, index) => (

                  <span
                    className="skill-tag"
                    key={index}
                  >
                    {skill}
                  </span>

                )
              )

            : (

              <p className="empty-analysis">
                No technical skills detected.
              </p>

            )}

        </div>

      </div>


      {/* =====================================================
          EDUCATION
      ===================================================== */}

      <div className="analysis-card">

        <div className="analysis-card-header">

          <div className="analysis-section-icon">
            🎓
          </div>

          <div>

            <h2>
              Education
            </h2>

            <p>
              Academic qualifications found
            </p>

          </div>

        </div>


        {analysis.education.length > 0 ? (

          <div className="analysis-list">

            {analysis.education.map(
              (item, index) => (

                <div
                  className="analysis-list-item"
                  key={index}
                >
                  🎓 {item}
                </div>

              )
            )}

          </div>

        ) : (

          <p className="empty-analysis">
            No education information detected.
          </p>

        )}

      </div>


      {/* =====================================================
          EXPERIENCE
      ===================================================== */}

      <div className="analysis-card">

        <div className="analysis-card-header">

          <div className="analysis-section-icon">
            💼
          </div>

          <div>

            <h2>
              Experience
            </h2>

            <p>
              Professional experience found
            </p>

          </div>

        </div>


        {analysis.experience.length > 0 ? (

          <div className="analysis-list">

            {analysis.experience.map(
              (item, index) => (

                <div
                  className="analysis-list-item"
                  key={index}
                >
                  💼 {item}
                </div>

              )
            )}

          </div>

        ) : (

          <div className="analysis-empty-small">

            <span>
              💡
            </span>

            <p>
              No professional experience found.
              Consider adding internships,
              freelance work, or relevant experience.
            </p>

          </div>

        )}

      </div>


      {/* =====================================================
          PROJECTS
      ===================================================== */}

      <div className="analysis-card">

        <div className="analysis-card-header">

          <div className="analysis-section-icon">
            🚀
          </div>

          <div>

            <h2>
              Projects
            </h2>

            <p>
              Projects detected in your resume
            </p>

          </div>

        </div>


        {analysis.projects.length > 0 ? (

          <div className="analysis-list">

            {analysis.projects.map(
              (project, index) => (

                <div
                  className="analysis-list-item"
                  key={index}
                >
                  🚀 {project}
                </div>

              )
            )}

          </div>

        ) : (

          <p className="empty-analysis">
            No projects detected.
          </p>

        )}

      </div>


      {/* =====================================================
          FEEDBACK
      ===================================================== */}

      <div className="analysis-card">

        <div className="analysis-card-header">

          <div className="analysis-section-icon">
            💡
          </div>

          <div>

            <h2>
              Resume Feedback
            </h2>

            <p>
              What you're already doing well
            </p>

          </div>

        </div>


        {analysis.feedback.length > 0 ? (

          <div className="feedback-list">

            {analysis.feedback.map(
              (item, index) => (

                <div
                  className="feedback-item"
                  key={index}
                >

                  <span>
                    ✓
                  </span>

                  <p>
                    {item}
                  </p>

                </div>

              )
            )}

          </div>

        ) : (

          <p className="empty-analysis">
            No feedback available.
          </p>

        )}

      </div>


      {/* =====================================================
          RECOMMENDED JOBS
      ===================================================== */}

      <div className="analysis-card">

        <div className="analysis-card-header">

          <div className="analysis-section-icon">
            🚀
          </div>

          <div>

            <h2>
              Recommended Jobs
            </h2>

            <p>
              Roles that match your current skills
            </p>

          </div>

        </div>


        <div className="job-recommendation-grid">

          {analysis.recommended_jobs.map(
            (job, index) => (

              <div
                className="job-recommendation-card"
                key={index}
              >

                <div>
                  💼
                </div>

                <span>
                  {job}
                </span>

                <span className="job-arrow">
                  →
                </span>

              </div>

            )
          )}

        </div>

      </div>


      {/* =====================================================
          AI IMPROVEMENTS
      ===================================================== */}

      <div className="analysis-card ai-improvements-card">

        <div className="analysis-card-header">

          <div className="analysis-section-icon ai-icon">
            ✨
          </div>

          <div>

            <h2>
              AI Improvements
            </h2>

            <p>
              Personalized suggestions to strengthen
              your resume.
            </p>

          </div>

        </div>


        {analysis.improvements.length > 0 ? (

          <div className="improvements-list">

            {analysis.improvements.map(
              (item, index) => (

                <div
                  className="analysis-improvement-item"
                  key={index}
                >

                  <span>
                    {String(
                      index + 1
                    ).padStart(
                      2,
                      "0"
                    )}
                  </span>

                  <p>
                    {item}
                  </p>

                </div>

              )
            )}

          </div>

        ) : (

          <div className="analysis-empty-small">

            <span>
              🎉
            </span>

            <p>
              Your resume looks great!
              No major improvements were suggested.
            </p>

          </div>

        )}

      </div>


      {/* =====================================================
          REFRESH BUTTON
      ===================================================== */}

      <div className="analysis-refresh">

        <button
          className="feature-button"
          onClick={loadAnalysis}
        >
          ↻ Refresh Analysis
        </button>

      </div>

    </div>
  );
}

export default AnalysisPage;