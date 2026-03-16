import { FormEvent, useState } from "react";

interface LoginPageProps {
  onLogin: (email: string, password: string) => Promise<void>;
  busy: boolean;
  error: string | null;
}

const demoCredentials = [
  {
    role: "Admin",
    email: "admin@example.com",
    password: "admin123",
  },
  {
    role: "BA",
    email: "ba@example.com",
    password: "secret123",
  },
];

export function LoginPage({ onLogin, busy, error }: LoginPageProps) {
  const [email, setEmail] = useState("admin@example.com");
  const [password, setPassword] = useState("admin123");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    await onLogin(email, password);
  }

  return (
    <div className="auth-scene">
      <div className="auth-story panel">
        <span className="eyebrow">Admin + BA Flow</span>
        <h1>Shape requirement narratives before they become documents.</h1>
        <p>
          This interface is built around two deliberate modes: a conversational intake canvas for
          extraction and a selection studio for turning chosen insights into polished DOCX output.
        </p>

        <div className="story-orbits">
          <div className="story-orbit">
            <strong>Chat Intake</strong>
            <span>Upload a file or paste email text into an AI-guided conversation.</span>
          </div>
          <div className="story-orbit">
            <strong>Selection Studio</strong>
            <span>Curate up to five extracted items, choose a template, and generate the final file.</span>
          </div>
          <div className="story-orbit">
            <strong>Admin Studio</strong>
            <span>Manage BA access and maintain reusable output templates.</span>
          </div>
        </div>
      </div>

      <form className="auth-card panel" onSubmit={handleSubmit}>
        <div className="auth-card-header">
          <span className="eyebrow">Secure Session</span>
          <h2>Enter the workspace</h2>
          <p>Use the seeded admin account first, then create your BA account inside the admin studio.</p>
        </div>

        <div className="credential-rail">
          {demoCredentials.map((credential) => (
            <button
              key={credential.role}
              className="credential-chip"
              type="button"
              onClick={() => {
                setEmail(credential.email);
                setPassword(credential.password);
              }}
            >
              <span>{credential.role}</span>
              <strong>{credential.email}</strong>
            </button>
          ))}
        </div>

        <label className="field">
          <span>Email</span>
          <input value={email} onChange={(event) => setEmail(event.target.value)} type="email" required />
        </label>

        <label className="field">
          <span>Password</span>
          <input
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            type="password"
            required
          />
        </label>

        {error ? <div className="inline-alert danger">{error}</div> : null}

        <button className="button primary wide" type="submit" disabled={busy}>
          {busy ? "Opening workspace..." : "Sign in"}
        </button>
      </form>
    </div>
  );
}
