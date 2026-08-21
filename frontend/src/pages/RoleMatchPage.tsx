import { useState } from "react";

interface SkillGap {
  skill: string;
  priority: string;
  reason: string;
}

interface RoleMatchResult {
  target_role: string;
  match_score: number;
  match_level: string;

  total_required_skills: number;
  matched_count: number;
  missing_count: number;

  matched_skills: string[];
  missing_skills: string[];

  recommendations: string[];

  skill_gaps: SkillGap[];

  learning_roadmap: string[];

  recommended_project: string;
}

function RoleMatchPage() {
  const [targetRole, setTargetRole] = useState(
    "Python Backend Developer"
  );

  const [result, setResult] =
    useState<RoleMatchResult | null>(null);

  const [loading, setLoading] =
    useState(false);

  const [error, setError] =
    useState("");


  // ============================================================
  // MATCH TARGET ROLE
  // ============================================================

  const handleRoleMatch = async () => {
    const token =
      localStorage.getItem("access_token");

    if (!token) {
      setError("Please login again.");
      return;
    }

    if (!targetRole.trim()) {
      setError("Please select a target role.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/analysis/match-role",
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },

          body: JSON.stringify({
            target_role: targetRole,
          }),
        }
      );

      const data =
        await response.json();

      console.log(
        "Target Role Match Response:",
        data
      );

      if (!response.ok) {
        let message =
          "Role matching failed.";

        if (
          typeof data.detail === "string"
        ) {
          message = data.detail;

        } else if (
          Array.isArray(data.detail)
        ) {
          message = data.detail
            .map(
              (item: any) =>
                item.msg ||
                JSON.stringify(item)
            )
            .join(", ");

        } else if (data.detail) {
          message =
            data.detail.message ||
            data.detail.error ||
            JSON.stringify(data.detail);
        }

        throw new Error(message);
      }

      setResult(data);

    } catch (err) {
      console.error(
        "Role match error:",
        err
      );

      if (err instanceof Error) {
        setError(err.message);
      } else {
        setError(
          "Unable to analyze target role."
        );
      }

    } finally {
      setLoading(false);
    }
  };


  // ============================================================
  // SCORE LABEL
  // ============================================================

  const getScoreLabel = (
    score: number
  ) => {
    if (score >= 80) {
      return "Excellent Match";
    }

    if (score >= 60) {
      return "Good Match";
    }

    if (score >= 40) {
      return "Moderate Match";
    }

    return "Low Match";
  };


  // ============================================================
  // SCORE DESCRIPTION
  // ============================================================

  const getScoreDescription = (
    score: number
  ) => {
    if (score >= 80) {
      return (
        "Your resume is strongly aligned with this role."
      );
    }

    if (score >= 60) {
      return (
        "Your resume has a good foundation for this role."
      );
    }

    if (score >= 40) {
      return (
        "You have a reasonable foundation, but several important skills are missing."
      );
    }

    return (
      "Your resume needs significant skill development for this role."
    );
  };


  // ============================================================
  // CLEAR RESULTS
  // ============================================================

  const handleClear = () => {
    setResult(null);
    setError("");
  };


  // ============================================================
  // UI
  // ============================================================

  return (
    <div className="page-wrapper role-match-page">


      {/* ======================================================
          HEADER
      ======================================================= */}

      <div className="page-header">

        <p className="welcome-label">
          TARGET JOB ROLE
        </p>

        <h1>
          Find Your Best Job Match 🎯
        </h1>

        <p>
          Select your target career role and discover
          how well your resume matches it.
        </p>

      </div>


      {/* ======================================================
          ROLE SELECTOR
      ======================================================= */}

      <div className="role-selector-card">

        <div className="analysis-card-header">

          <div className="analysis-section-icon">
            🎯
          </div>

          <div>
            <h2>
              Choose Your Target Role
            </h2>

            <p>
              Select the role you want to apply for.
            </p>
          </div>

        </div>


        <div className="role-selector-actions">

          <select
            value={targetRole}
            onChange={(event) => {
              setTargetRole(
                event.target.value
              );

              setResult(null);
              setError("");
            }}
            className="role-select"
          >

            <option value="Python Backend Developer">
              Python Backend Developer
            </option>

            <option value="Machine Learning Engineer">
              Machine Learning Engineer
            </option>

            <option value="Full Stack Developer">
              Full Stack Developer
            </option>

            <option value="Data Analyst">
              Data Analyst
            </option>

            <option value="Frontend Developer">
              Frontend Developer
            </option>

            <option value="DevOps Engineer">
              DevOps Engineer
            </option>

          </select>


          <button
            className="feature-button"
            onClick={handleRoleMatch}
            disabled={loading}
          >
            {loading
              ? "Analyzing..."
              : "Analyze for This Role →"}
          </button>

        </div>

      </div>


      {/* ======================================================
          ERROR
      ======================================================= */}

      {error && (
        <div className="analysis-error">
          ⚠️ {error}
        </div>
      )}


      {/* ======================================================
          RESULTS
      ======================================================= */}

      {result && (

        <div className="role-match-results">


          {/* ==================================================
              ROLE HEADER
          =================================================== */}

          <div className="role-result-header">

            <p className="welcome-label">
              TARGET ROLE
            </p>

            <h2>
              {result.target_role}
            </h2>

            <p>
              {result.match_level ||
                getScoreLabel(
                  result.match_score
                )}
            </p>

          </div>


          {/* ==================================================
              SCORE
          =================================================== */}

          <div className="role-score-card">

            <div className="role-score-circle">

              <strong>
                {result.match_score}
              </strong>

              <span>
                /100
              </span>

            </div>


            <div className="role-score-content">

              <p className="ats-label">
                ROLE MATCH SCORE
              </p>

              <h2>
                {result.match_level ||
                  getScoreLabel(
                    result.match_score
                  )}
              </h2>

              <p>
                {getScoreDescription(
                  result.match_score
                )}
              </p>

              <p>
                Your resume matches{" "}
                <strong>
                  {result.matched_count}
                </strong>{" "}
                out of{" "}
                <strong>
                  {result.total_required_skills}
                </strong>{" "}
                required skills.
              </p>

            </div>

          </div>


          {/* ==================================================
              STATISTICS
          =================================================== */}

          <div className="match-stats-grid">

            <div className="match-stat-card">

              <span>
                📋
              </span>

              <h3>
                {result.total_required_skills}
              </h3>

              <p>
                Required Skills
              </p>

            </div>


            <div
              className="
                match-stat-card
                matched-stat
              "
            >

              <span>
                ✓
              </span>

              <h3>
                {result.matched_count}
              </h3>

              <p>
                Matched Skills
              </p>

            </div>


            <div
              className="
                match-stat-card
                missing-stat
              "
            >

              <span>
                ✕
              </span>

              <h3>
                {result.missing_count}
              </h3>

              <p>
                Missing Skills
              </p>

            </div>

          </div>


          {/* ==================================================
              MATCHED SKILLS
          =================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div
                className="
                  analysis-section-icon
                  matched-icon
                "
              >
                ✓
              </div>

              <div>
                <h2>
                  Matched Skills
                </h2>

                <p>
                  Skills you already have
                </p>
              </div>

            </div>


            <div className="skills-list">

              {result.matched_skills.length > 0 ? (

                result.matched_skills.map(
                  (skill, index) => (

                    <span
                      className="
                        skill-tag
                        matched
                      "
                      key={index}
                    >
                      ✓ {skill}
                    </span>

                  )
                )

              ) : (

                <p className="empty-analysis">
                  No matching skills found.
                </p>

              )}

            </div>

          </div>


          {/* ==================================================
              MISSING SKILLS
          =================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div
                className="
                  analysis-section-icon
                  missing-icon
                "
              >
                !
              </div>

              <div>
                <h2>
                  Missing Skills
                </h2>

                <p>
                  Skills you should consider learning
                </p>
              </div>

            </div>


            <div className="skills-list">

              {result.missing_skills.length > 0 ? (

                result.missing_skills.map(
                  (skill, index) => (

                    <span
                      className="
                        skill-tag
                        missing
                      "
                      key={index}
                    >
                      ✕ {skill}
                    </span>

                  )
                )

              ) : (

                <p className="empty-analysis">
                  No missing skills. Great job!
                </p>

              )}

            </div>

          </div>


          {/* ==================================================
              SKILL GAP ANALYSIS
          =================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon">
                🎯
              </div>

              <div>
                <h2>
                  Skill Gap Analysis
                </h2>

                <p>
                  Skills prioritized based on their
                  importance for your target role.
                </p>
              </div>

            </div>


            {result.skill_gaps.length > 0 ? (

              <div className="skill-gap-list">

                {result.skill_gaps.map(
                  (gap, index) => (

                    <div
                      className="skill-gap-item"
                      key={index}
                    >

                      <div className="skill-gap-number">
                        {String(index + 1).padStart(2, "0")}
                      </div>


                      <div className="skill-gap-content">

                        <div className="skill-gap-title">

                          <h3>
                            {gap.skill}
                          </h3>

                          <span
                            className={`priority-badge ${gap.priority.toLowerCase()}`}
                          >
                            {gap.priority} Priority
                          </span>

                        </div>


                        <p>
                          {gap.reason}
                        </p>

                      </div>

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
                  Excellent! No skill gaps were detected
                  for this role.
                </p>

              </div>

            )}

          </div>


          {/* ==================================================
              LEARNING ROADMAP
          =================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon">
                📚
              </div>

              <div>
                <h2>
                  Personalized Learning Roadmap
                </h2>

                <p>
                  Follow this roadmap to close your
                  identified skill gaps.
                </p>
              </div>

            </div>


            {result.learning_roadmap.length > 0 ? (

              <div className="learning-roadmap">

                {result.learning_roadmap.map(
                  (skill, index) => (

                    <div
                      className="roadmap-item"
                      key={index}
                    >

                      <div className="roadmap-number">
                        {String(index + 1).padStart(2, "0")}
                      </div>


                      {index <
                        result.learning_roadmap.length - 1 && (
                          <div className="roadmap-line" />
                      )}


                      <div className="roadmap-content">

                        <h3>
                          {skill}
                        </h3>

                        <p>
                          Focus on this skill before
                          moving to the next stage.
                        </p>

                      </div>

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
                  Your current skills already cover
                  the major requirements for this role.
                </p>

              </div>

            )}

          </div>


          {/* ==================================================
              RECOMMENDED PROJECT
          =================================================== */}

          <div className="analysis-card recommended-project-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon">
                🚀
              </div>

              <div>
                <h2>
                  Recommended Project
                </h2>

                <p>
                  Build a practical project to strengthen
                  your missing skills.
                </p>
              </div>

            </div>


            <div className="recommended-project">

              <div className="project-icon">
                🚀
              </div>

              <div>

                <p>
                  PROJECT RECOMMENDATION
                </p>

                <h3>
                  {result.recommended_project}
                </h3>

              </div>

            </div>

          </div>


          {/* ==================================================
              RECOMMENDED LEARNING
          =================================================== */}

          <div className="analysis-card">

            <div className="analysis-card-header">

              <div className="analysis-section-icon">
                ✨
              </div>

              <div>
                <h2>
                  Recommended Learning
                </h2>

                <p>
                  Detailed suggestions based on
                  your skill gaps.
                </p>
              </div>

            </div>


            <div className="recommendation-list">

              {result.recommendations.length > 0 ? (

                result.recommendations.map(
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

              ) : (

                <div className="analysis-empty-small">

                  <span>
                    🎉
                  </span>

                  <p>
                    No additional learning recommendations.
                  </p>

                </div>

              )}

            </div>

          </div>


          {/* ==================================================
              ACTIONS
          =================================================== */}

          <div className="analysis-refresh">

            <button
              className="clear-button"
              onClick={handleClear}
            >
              Clear Results
            </button>

            <button
              className="feature-button"
              onClick={handleRoleMatch}
              disabled={loading}
            >
              {loading
                ? "Analyzing..."
                : "↻ Re-analyze Role"}
            </button>

          </div>

        </div>

      )}

    </div>
  );
}

export default RoleMatchPage;