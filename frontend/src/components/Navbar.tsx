import React from "react";
import { UserSummary } from "../types";
import { getRoleDisplayLabel } from "../utils/roleHelpers";

interface NavbarProps {
  user: UserSummary;
  isPreviewMode: boolean;
  onMenuToggle: () => void;
}

export const Navbar: React.FC<NavbarProps> = ({
  user,
  isPreviewMode,
  onMenuToggle,
}) => {
  return (
    <header className="flex h-16 items-center justify-between border-b border-slate-200 bg-white px-4 sm:px-6">
      <div className="flex items-center gap-3">
        <button
          type="button"
          onClick={onMenuToggle}
          className="rounded-md border border-slate-200 px-2.5 py-1.5 text-sm font-medium text-slate-700 hover:bg-slate-50 lg:hidden"
          aria-label="Open navigation menu"
        >
          Menu
        </button>
        <span className="text-sm font-medium text-slate-500">
          {getRoleDisplayLabel(user.role)} Portal
        </span>
        {isPreviewMode && (
          <span className="rounded-full bg-amber-100 px-2.5 py-0.5 text-xs font-medium text-amber-800">
            Task 1 UI Preview
          </span>
        )}
      </div>

      <div className="flex items-center gap-3">
        <div className="text-right">
          <p className="text-sm font-medium text-slate-900">{user.name}</p>
          <p className="text-xs text-slate-500">{user.email}</p>
        </div>
      </div>
    </header>
  );
};
