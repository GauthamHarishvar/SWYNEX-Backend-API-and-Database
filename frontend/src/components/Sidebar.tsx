import React from "react";
import { NavLink } from "react-router-dom";
import { UserRole } from "../types";

export interface NavItem {
  label: string;
  to: string;
}

const ROLE_NAV_ITEMS: Record<UserRole, NavItem[]> = {
  STUDENT: [
    { label: "Dashboard", to: "/student/dashboard" },
    { label: "Report New Issue", to: "/student/report" },
    { label: "My Issues", to: "/student/issues" },
    { label: "Notifications", to: "/student/notifications" },
    { label: "Feedback", to: "/student/feedback" },
    { label: "Profile", to: "/student/profile" },
  ],
  ADMIN: [
    { label: "Dashboard", to: "/admin/dashboard" },
    { label: "All Issues", to: "/admin/issues" },
    { label: "Staff Assignment", to: "/admin/assignments" },
    { label: "User Management", to: "/admin/users" },
    { label: "Categories & Locations", to: "/admin/taxonomy" },
    { label: "Analytics", to: "/admin/analytics" },
  ],
  MAINTENANCE_STAFF: [
    { label: "Dashboard", to: "/staff/dashboard" },
    { label: "Assigned Issues", to: "/staff/issues" },
    { label: "Profile", to: "/staff/profile" },
  ],
};

interface SidebarProps {
  role: UserRole;
  isOpen: boolean;
  onClose: () => void;
  onLogout: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({
  role,
  isOpen,
  onClose,
  onLogout,
}) => {
  const navItems = ROLE_NAV_ITEMS[role];

  return (
    <>
      {isOpen && (
        <div
          className="fixed inset-0 z-30 bg-slate-900/40 lg:hidden"
          onClick={onClose}
          aria-hidden="true"
        />
      )}

      <aside
        className={`fixed inset-y-0 left-0 z-40 flex w-64 flex-col border-r border-slate-200 bg-white transition-transform duration-200 lg:static lg:translate-x-0 ${
          isOpen ? "translate-x-0" : "-translate-x-full"
        }`}
      >
        <div className="flex h-16 items-center justify-between border-b border-slate-200 px-6">
          <div className="flex items-center gap-2.5">
            <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-brand-600 text-sm font-bold text-white">
              CF
            </span>
            <span className="text-lg font-semibold tracking-tight text-slate-900">
              CampusFix
            </span>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="rounded-md p-1 text-slate-500 hover:bg-slate-100 lg:hidden"
            aria-label="Close navigation menu"
          >
            ✕
          </button>
        </div>

        <nav className="flex-1 space-y-1 px-3 py-4" aria-label="Primary sidebar">
          {navItems.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              onClick={onClose}
              className={({ isActive }) =>
                `block rounded-lg px-3 py-2 text-sm font-medium transition-colors ${
                  isActive
                    ? "bg-brand-50 text-brand-700"
                    : "text-slate-600 hover:bg-slate-100 hover:text-slate-900"
                }`
              }
            >
              {item.label}
            </NavLink>
          ))}
        </nav>

        <div className="border-t border-slate-200 p-4">
          <button
            type="button"
            onClick={onLogout}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-left text-sm font-medium text-slate-700 transition-colors hover:bg-slate-100"
          >
            Sign out
          </button>
        </div>
      </aside>
    </>
  );
};
