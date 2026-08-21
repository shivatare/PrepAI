import { useState } from "react";

import {
  BrowserRouter,
  Routes,
  Route,
  Navigate,
} from "react-router-dom";

import Login from "./Login";

import Layout from "./components/Layout";

import DashboardPage from "./pages/DashboardPage";
import ResumePage from "./pages/ResumePage";
import AnalysisPage from "./pages/AnalysisPage";
import JobMatcherPage from "./pages/JobMatcherPage";
import ImprovementsPage from "./pages/ImprovementsPage";
import RoleMatchPage from "./pages/RoleMatchPage";

function App() {

  const [isLoggedIn, setIsLoggedIn] = useState(
    Boolean(localStorage.getItem("access_token"))
  );

  const handleLoginSuccess = (token: string) => {

    localStorage.setItem(
      "access_token",
      token
    );

    setIsLoggedIn(true);
  };

  const handleLogout = () => {

    localStorage.removeItem(
      "access_token"
    );

    setIsLoggedIn(false);
  };


  // =========================
  // LOGIN
  // =========================

  if (!isLoggedIn) {

    return (
      <Login
        onLoginSuccess={handleLoginSuccess}

        onSignup={() => {
          alert(
            "Signup page coming soon!"
          );
        }}
      />
    );
  }


  // =========================
  // APPLICATION
  // =========================

  return (
    <BrowserRouter>

      <Routes>

        {/* =========================
            DEFAULT
        ========================= */}

        <Route
          path="/"
          element={
            <Navigate
              to="/dashboard"
              replace
            />
          }
        />


        {/* =========================
            PROTECTED LAYOUT
        ========================= */}

        <Route
          element={
            <Layout
              onLogout={handleLogout}
            />
          }
        >

          {/* DASHBOARD */}

          <Route
            path="/dashboard"
            element={
              <DashboardPage />
            }
          />


          {/* RESUME */}

          <Route
            path="/resume"
            element={
              <ResumePage />
            }
          />


          {/* RESUME ANALYSIS */}

          <Route
            path="/analysis"
            element={
              <AnalysisPage />
            }
          />


          {/* TARGET JOB ROLE */}

          <Route
            path="/analysis/role-match"
            element={
              <RoleMatchPage />
            }
          />


          {/* JOB DESCRIPTION MATCHER */}

          <Route
            path="/job-matcher"
            element={
              <JobMatcherPage />
            }
          />


          {/* IMPROVEMENTS */}

          <Route
            path="/improvements"
            element={
              <ImprovementsPage />
            }
          />

        </Route>


        {/* =========================
            UNKNOWN URL
        ========================= */}

        <Route
          path="*"
          element={
            <Navigate
              to="/dashboard"
              replace
            />
          }
        />

      </Routes>

    </BrowserRouter>
  );
}

export default App;