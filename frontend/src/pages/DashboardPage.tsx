import { Link } from "react-router-dom";

function DashboardPage() {
  return (
    <>
      {/* =========================
          DASHBOARD HEADER
      ========================= */}

      <header className="dashboard-header">

        <p className="welcome-label">
          AI CAREER ASSISTANT
        </p>

        <h1>
          Welcome to PrepAI 🚀
        </h1>

        <p className="dashboard-subtitle">
          Analyze your resume, improve your ATS score,
          and find jobs that match your skills.
        </p>

      </header>


      {/* =========================
          FEATURE CARDS
      ========================= */}

      <section className="feature-grid">

        {/* Resume */}

        <div className="feature-card">

          <div className="feature-icon">
            📄
          </div>

          <h2>
            Upload Resume
          </h2>

          <p>
            Upload your PDF or DOCX resume to analyze
            your skills and experience.
          </p>

          <Link
            to="/resume"
            className="feature-button"
          >
            Upload Resume →
          </Link>

        </div>


        {/* ATS */}

        <div className="feature-card">

          <div className="feature-icon">
            🎯
          </div>

          <h2>
            ATS Score
          </h2>

          <p>
            Check how well your resume performs against
            Applicant Tracking Systems.
          </p>

          <Link
            to="/analysis"
            className="feature-button"
          >
            Check ATS Score →
          </Link>

        </div>


        {/* Job Matcher */}

        <div className="feature-card">

          <div className="feature-icon">
            💼
          </div>

          <h2>
            Job Matcher
          </h2>

          <p>
            Compare your resume skills with any job
            description.
          </p>

          <Link
            to="/job-matcher"
            className="feature-button"
          >
            Match a Job →
          </Link>

        </div>


        {/* Recommended Jobs */}

        <div className="feature-card">

          <div className="feature-icon">
            🚀
          </div>

          <h2>
            Recommended Jobs
          </h2>

          <p>
            Discover job roles that match your current
            skills.
          </p>

          <Link
            to="/analysis"
            className="feature-button"
          >
            View Jobs →
          </Link>

        </div>


        {/* AI Improvements */}

        <div className="feature-card improvement-card">

          <div className="feature-icon">
            ✨
          </div>

          <div>

            <p className="ai-label">
              AI-POWERED
            </p>

            <h2>
              Improve Your Resume
            </h2>

            <p>
              Get personalized suggestions to strengthen
              your resume and improve your chances of
              getting shortlisted.
            </p>

          </div>

          <Link
            to="/improvements"
            className="feature-button"
          >
            Improve Resume →
          </Link>

        </div>

      </section>
    </>
  );
}

export default DashboardPage;