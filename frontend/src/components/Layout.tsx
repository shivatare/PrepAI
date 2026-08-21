import { Link, Outlet, useLocation, useNavigate } from "react-router-dom";

interface LayoutProps {
  onLogout: () => void;
}

function Layout({ onLogout }: LayoutProps) {
  const location = useLocation();
  const navigate = useNavigate();

  const isActive = (path: string) => {
    return location.pathname === path ? "nav-item active" : "nav-item";
  };

  const handleLogout = () => {
    onLogout();
    navigate("/login");
  };

  return (
    <div className="dashboard-layout">

      {/* ================= SIDEBAR ================= */}

      <aside className="sidebar">

        <div className="sidebar-logo">
          <div className="logo-icon">
            ✦
          </div>

          <span>PrepAI</span>
        </div>

        <nav className="sidebar-nav">

          <Link
            to="/dashboard"
            className={isActive("/dashboard")}
          >
            <span>🏠</span>
            <span>Dashboard</span>
          </Link>

          <Link
            to="/resume"
            className={isActive("/resume")}
          >
            <span>📄</span>
            <span>Resume</span>
          </Link>

          <Link
            to="/analysis"
            className={isActive("/analysis")}
          >
            <span>📊</span>
            <span>Analysis</span>
          </Link>

          <Link
            to="/job-matcher"
            className={isActive("/job-matcher")}
          >
            <span>💼</span>
            <span>Job Matcher</span>
          </Link>

          <Link
            to="/improvements"
            className={isActive("/improvements")}
          >
            <span>✨</span>
            <span>Improvements</span>
          </Link>

        </nav>

        <button
          className="sidebar-logout"
          onClick={handleLogout}
        >
          🚪 Logout
        </button>

      </aside>

      {/* ================= PAGE CONTENT ================= */}

      <main className="dashboard-main">
        <Outlet />
      </main>

    </div>
  );
}

export default Layout;