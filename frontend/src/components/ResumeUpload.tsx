import { useState } from "react";
import { useNavigate } from "react-router-dom";

function ResumeUpload() {
  const navigate = useNavigate();

  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [uploaded, setUploaded] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleUpload = async () => {
    if (!file) {
      setError("Please select a resume first.");
      return;
    }

    const token = localStorage.getItem("access_token");

    if (!token) {
      setError("Please login again.");
      return;
    }

    const formData = new FormData();

    formData.append("file", file);

    setLoading(true);
    setMessage("");
    setError("");

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/resume/upload",
        {
          method: "POST",

          headers: {
            Authorization: `Bearer ${token}`,
          },

          body: formData,
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Resume upload failed."
        );
      }

      console.log("Resume uploaded:", data);

      setUploaded(true);
      setMessage("Resume uploaded successfully!");

    } catch (error) {
      console.error("Upload error:", error);

      setError(
        error instanceof Error
          ? error.message
          : "Something went wrong."
      );

    } finally {
      setLoading(false);
    }
  };

  const handleRemove = () => {
    setFile(null);
    setUploaded(false);
    setMessage("");
    setError("");
  };

  return (
    <div className="resume-upload-box">

      {/* Upload Icon */}

      <div className="resume-upload-icon">
        {uploaded ? "✅" : "📄"}
      </div>


      {/* Title */}

      <h2>
        {uploaded
          ? "Resume Uploaded!"
          : "Upload Your Resume"}
      </h2>


      {/* Description */}

      <p className="resume-upload-description">
        {uploaded
          ? "Your resume is ready for analysis."
          : "Upload your latest PDF or DOCX resume."}
      </p>


      {/* File Selection */}

      {!uploaded && (
        <label className="resume-file-label">

          <input
            type="file"
            accept=".pdf,.doc,.docx"
            onChange={(event) => {

              const selectedFile =
                event.target.files?.[0] || null;

              setFile(selectedFile);
              setMessage("");
              setError("");

            }}
          />

          <span>
            📁 Choose Resume
          </span>

        </label>
      )}


      {/* Selected File */}

      {file && (
        <div className="selected-resume">

          <span className="selected-resume-icon">
            📄
          </span>

          <div className="selected-resume-info">

            <strong>
              {file.name}
            </strong>

            <small>
              {(file.size / 1024 / 1024).toFixed(2)} MB
            </small>

          </div>

        </div>
      )}


      {/* Upload Button */}

      {!uploaded && (
        <button
          className="resume-upload-button"
          onClick={handleUpload}
          disabled={loading || !file}
        >
          {loading
            ? "Uploading..."
            : "Upload Resume →"}
        </button>
      )}


      {/* Success */}

      {message && (
        <div className="resume-success">
          ✅ {message}
        </div>
      )}


      {/* Error */}

      {error && (
        <div className="resume-error">
          ⚠️ {error}
        </div>
      )}


      {/* After Upload */}

      {uploaded && (
        <div className="resume-actions">

          <button
            className="analyze-resume-button"
            onClick={() => navigate("/analysis")}
          >
            📊 Analyze Resume →
          </button>

          <button
            className="upload-again-button"
            onClick={handleRemove}
          >
            Upload Another Resume
          </button>

        </div>
      )}

    </div>
  );
}

export default ResumeUpload;