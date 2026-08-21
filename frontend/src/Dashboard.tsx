interface DashboardProps {
  onLogout: () => void;
}

export default function Dashboard({
  onLogout,
}: DashboardProps) {
  return (
    <div className="dashboard-layout">

      {/* Sidebar */}
      <aside className="sidebar">

        <div className="sidebar-logo">
          <div className="logo-icon">✦</div>
          <span>PrepAI</span>
        </div>

        <nav className="sidebar-nav">

          <a href="/dashboard" className="nav-item active">
            🏠
            <span>Dashboard</span>
          </a>

          <a href="/resume" className="nav-item">
            📄
            <span>Resume</span>
          </a>

          <a href="/analysis" className="nav-item">
            📊
            <span>Analysis</span>
          </a>

          <a href="/job-matcher" className="nav-item">
            💼
            <span>Job Matcher</span>
          </a>

          <a href="/improvements" className="nav-item">
            ✨
            <span>Improvements</span>
          </a>

        </nav>

        <button
          className="sidebar-logout"
          onClick={onLogout}
        >
          Logout
        </button>

      </aside>


      {/* Main Content */}
      <main className="dashboard-main">

        {/* Header */}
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


        {/* Feature Grid */}
        <div className="feature-grid">


          {/* Resume */}
          <div className="feature-card resume-card">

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

            <a
              href="/resume"
              className="feature-button"
            >
              Upload Resume →
            </a>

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

            <a
              href="/analysis"
              className="feature-button"
            >
              Check ATS Score →
            </a>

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
              Compare your resume skills with any
              job description.
            </p>

            <a
              href="/job-matcher"
              className="feature-button"
            >
              Match a Job →
            </a>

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
              Discover job roles that match your
              current skills.
            </p>

            <a
              href="/analysis"
              className="feature-button"
            >
              View Jobs →
            </a>

          </div>


          {/* Improvements */}
          <div className="feature-card improvement-card">

            <div className="feature-icon">
              ✨
            </div>

            <div>
              <p className="ai-label">
                AI-POWERED
              </p>

              <h2>
                Improve your resume
              </h2>

              <p>
                Get personalized suggestions to strengthen
                your resume and improve your chances
                of getting shortlisted.
              </p>
            </div>

            <a
              href="/improvements"
              className="feature-button"
            >
              Improve Resume →
            </a>

          </div>

        </div>

      </main>

    </div>
  );
}