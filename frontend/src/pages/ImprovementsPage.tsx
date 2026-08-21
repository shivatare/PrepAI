import { useState } from "react";

interface ImprovementsData {
  improvements: string[];
}

function ImprovementsPage() {
  const [data, setData] = useState<ImprovementsData | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const loadImprovements = async () => {
    const token = localStorage.getItem("access_token");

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

      const result = await response.json();

      if (!response.ok) {
        throw new Error(
          result.detail || "Unable to load improvements."
        );
      }

      setData({
        improvements: result.improvements || [],
      });
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to load improvements."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page-wrapper">

      {/* Header */}
      <div className="page-header">

        <p className="welcome-label">
          AI CAREER ASSISTANT
        </p>

        <h1>
          Improve Your Resume ✨
        </h1>

        <p>
          Get personalized suggestions to strengthen
          your resume and improve your chances of getting
          shortlisted.
        </p>

      </div>


      {/* Main Card */}
      <div className="improvements-hero">

        <div className="improvements-icon">
          ✨
        </div>

        <div>
          <h2>
            AI-Powered Resume Improvements
          </h2>

          <p>
            Our analysis checks your resume and provides
            practical suggestions based on your skills,
            education, experience and target jobs.
          </p>
        </div>

        <button
          className="feature-button"
          onClick={loadImprovements}
          disabled={loading}
        >
          {loading
            ? "Analyzing..."
            : "Generate Improvements →"}
        </button>

      </div>


      {/* Error */}
      {error && (
        <div className="analysis-error">
          ⚠️ {error}
        </div>
      )}


      {/* Results */}
      {data && (
        <div className="improvements-grid">

          {data.improvements.map(
            (improvement, index) => (
              <div
                className="improvement-card"
                key={index}
              >

                <div className="improvement-number">
                  {String(index + 1).padStart(2, "0")}
                </div>

                <div className="improvement-content">

                  <div className="improvement-icon">
                    ✨
                  </div>

                  <p>
                    {improvement}
                  </p>

                </div>

              </div>
            )
          )}

        </div>
      )}


      {/* Empty State */}
      {!data && !loading && !error && (
        <div className="improvements-empty">

          <div>
            ✨
          </div>

          <h2>
            Ready to improve your resume?
          </h2>

          <p>
            Click the button above to analyze your
            resume and receive personalized suggestions.
          </p>

        </div>
      )}

    </div>
  );
}

export default ImprovementsPage;