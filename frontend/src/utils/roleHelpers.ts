import { IssuePriority, IssueStatus, UserRole } from "../types";

export function getDashboardPathForRole(role: UserRole): string {
  switch (role) {
    case "ADMIN":
      return "/admin/dashboard";
    case "MAINTENANCE_STAFF":
      return "/staff/dashboard";
    case "STUDENT":
    default:
      return "/student/dashboard";
  }
}

export function getRoleDisplayLabel(role: UserRole): string {
  switch (role) {
    case "ADMIN":
      return "Administrator";
    case "MAINTENANCE_STAFF":
      return "Maintenance Staff";
    case "STUDENT":
    default:
      return "Student";
  }
}

export const STATUS_BADGE_CLASSES: Record<IssueStatus, string> = {
  SUBMITTED: "bg-blue-50 text-blue-700 ring-blue-600/20",
  ACKNOWLEDGED: "bg-indigo-50 text-indigo-700 ring-indigo-600/20",
  ASSIGNED: "bg-purple-50 text-purple-700 ring-purple-600/20",
  IN_PROGRESS: "bg-amber-50 text-amber-700 ring-amber-600/20",
  RESOLVED: "bg-emerald-50 text-emerald-700 ring-emerald-600/20",
  CLOSED: "bg-slate-100 text-slate-700 ring-slate-600/20",
  REJECTED: "bg-rose-50 text-rose-700 ring-rose-600/20",
};

export const PRIORITY_BADGE_CLASSES: Record<IssuePriority, string> = {
  LOW: "bg-slate-100 text-slate-700",
  MEDIUM: "bg-sky-50 text-sky-700",
  HIGH: "bg-orange-50 text-orange-700",
  CRITICAL: "bg-red-50 text-red-700",
};
