import { useState } from "react";

interface LoginProps {
  onLoginSuccess: (token: string) => void;
  onSignup: () => void;
}

function Login({
  onLoginSuccess,
  onSignup,
}: LoginProps) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleLogin = async (
    e: React.FormEvent
  ) => {
    e.preventDefault();

    setError("");
    setLoading(true);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/auth/login",
        {
          method: "POST",

          headers: {
            "Content-Type":
              "application/x-www-form-urlencoded",
          },

          body: new URLSearchParams({
            username: email,
            password: password,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Login failed."
        );
      }

      if (!data.access_token) {
        throw new Error(
          "Access token was not returned by the server."
        );
      }

      onLoginSuccess(data.access_token);

    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to login."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-page">

      {/* Background glow */}
      <div className="glow glow-one"></div>
      <div className="glow glow-two"></div>

      <div className="login-card">

        {/* Logo */}
        <div className="auth-logo">
          ✦
        </div>

        {/* Heading */}
        <div className="login-header">

          <h1>
            Welcome <span>Back</span>
          </h1>

          <p>
            Sign in to continue with PrepAI
          </p>

        </div>

        {/* Error */}
        {error && (
          <div className="login-error">
            ⚠️ {error}
          </div>
        )}

        {/* Form */}
        <form onSubmit={handleLogin}>

          {/* Email */}
          <div className="form-group">

            <label>
              Email
            </label>

            <input
              type="email"
              placeholder="Enter your email"
              value={email}
              onChange={(e) =>
                setEmail(e.target.value)
              }
              required
            />

          </div>

          {/* Password */}
          <div className="form-group">

            <label>
              Password
            </label>

            <input
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(e) =>
                setPassword(e.target.value)
              }
              required
            />

          </div>

          {/* Login */}
          <button
            type="submit"
            className="login-button"
            disabled={loading}
          >
            {loading
              ? "Signing In..."
              : "Sign In"}
          </button>

        </form>

        {/* Signup */}
        <div className="signup-text">

          <span>
            Don't have an account?
          </span>

          <button
            type="button"
            onClick={onSignup}
            className="signup-button"
          >
            Create Account
          </button>

        </div>

      </div>

    </div>
  );
}

export default Login;