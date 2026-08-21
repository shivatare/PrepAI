import ResumeUpload from "../components/ResumeUpload";

function ResumePage() {
  return (
    <div className="resume-page">

      <div className="page-header">

        <p className="welcome-label">
          RESUME CENTER
        </p>

        <h1>
          Manage Your Resume 📄
        </h1>

        <p>
          Upload your resume and let PrepAI analyze
          your skills, experience, education and projects.
        </p>

      </div>

      <div className="resume-upload-container">

        <div className="resume-upload-icon">
          📄
        </div>

        <h2>
          Upload Your Resume
        </h2>

        <p>
          Upload your latest resume in PDF or DOCX format.
        </p>

        <ResumeUpload />

      </div>

    </div>
  );
}

export default ResumePage;