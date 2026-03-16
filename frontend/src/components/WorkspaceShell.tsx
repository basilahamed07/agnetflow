import type { ReactNode } from "react";
import { NavLink } from "react-router-dom";
import type { User } from "../lib/types";

interface WorkspaceShellProps {
  user: User;
  title: string;
  subtitle: string;
  navItems: Array<{ to: string; label: string }>;
  actions?: ReactNode;
  children: ReactNode;
  onLogout: () => void;
}

export function WorkspaceShell({
  user,
  title,
  subtitle,
  navItems,
  actions,
  children,
  onLogout,
}: WorkspaceShellProps) {
  return (
    <div className="shell">
      <aside className="shell-sidebar">
        <div className="brand-column">
          <span className="eyebrow">ReqFlow</span>
          <h1>{title}</h1>
          <p>{subtitle}</p>
        </div>

        <nav className="shell-nav">
          {navItems.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              end
              className={({ isActive }) => `shell-link ${isActive ? "active" : ""}`}
            >
              {item.label}
            </NavLink>
          ))}
        </nav>

        <div className="shell-user panel">
          <span className="eyebrow">Signed in</span>
          <strong>{user.full_name}</strong>
          <small>{user.role === "admin" ? "Admin Studio" : "Business Analyst Workspace"}</small>
          <button className="button secondary" type="button" onClick={onLogout}>
            Log out
          </button>
        </div>
      </aside>

      <div className="shell-main">
        <header className="shell-topbar">
          <div className="shell-topbar-copy">
            <span className="eyebrow">Active Surface</span>
            <h2>{title}</h2>
          </div>
          <div className="shell-topbar-actions">{actions}</div>
        </header>

        <main className="shell-content">{children}</main>
      </div>
    </div>
  );
}
