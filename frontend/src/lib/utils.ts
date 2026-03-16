export function formatDate(value?: string | null) {
  if (!value) return "Not set";
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return "Invalid date";
  return new Intl.DateTimeFormat("en-US", {
    month: "short",
    day: "numeric",
    year: "numeric",
  }).format(date);
}

export function formatDateTime(value?: string | null) {
  if (!value) return "Pending";
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return "Invalid date";
  return new Intl.DateTimeFormat("en-US", {
    month: "short",
    day: "numeric",
    year: "numeric",
    hour: "numeric",
    minute: "2-digit",
  }).format(date);
}

export function roleLabel(role: string) {
  if (role === "ba") return "Business Analyst";
  if (role === "developer") return "Developer";
  if (role === "admin") return "Admin";
  return role;
}

export function statusLabel(status: string) {
  return status
    .split("_")
    .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
    .join(" ");
}

export function statusTone(status: string) {
  if (["completed", "approved"].includes(status)) return "success";
  if (["blocked", "rejected", "failed"].includes(status)) return "danger";
  if (["processing", "in_progress", "assigned"].includes(status)) return "warning";
  return "info";
}

export function toPercent(value: number) {
  const normalized = value <= 1 ? value * 100 : value;
  return `${Math.round(normalized)}%`;
}

export function clampProgress(value: number) {
  return Math.min(100, Math.max(0, value));
}

export function projectScopedCount<T extends { project_id: number }>(items: T[], activeProjectId: number | null) {
  if (!activeProjectId) return items.length;
  return items.filter((item) => item.project_id === activeProjectId).length;
}
