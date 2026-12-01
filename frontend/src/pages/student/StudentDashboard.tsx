import React from "react";
import { Link } from "react-router-dom";
import { StatCard } from "../../components/StatCard";
import { StatusBadge } from "../../components/StatusBadge";

export const StudentDashboard: React.FC = () => {
  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold text-slate-900">Student Dashboard</h1>
          <p className="mt-1 text-sm text-slate-600">
            Track your reported campus maintenance issues and submit new complaints.
          </p>
        </div>
        <Link
          to="/student/report"
          className="rounded-lg bg-brand-600 px-4 py-2 text-sm font-semibold text-white hover:bg-brand-700"
        >
          + Report New Issue
        </Link>
      </div>

      <div className="grid gap-4 sm:grid-cols-3">
        <StatCard label="Submitted Issues" value="—" helperText="Connected in Task 3" />
        <StatCard label="In Progress" value="—" helperText="Connected in Task 3" />
        <StatCard label="Resolved" value="—" helperText="Connected in Task 3" />
      </div>

      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center justify-between">
          <h2 className="text-base font-semibold text-slate-900">
            Lifecycle Reference (Starter Placeholder)
          </h2>
          <StatusBadge status="SUBMITTED" />
        </div>
        <p className="mt-2 text-sm text-slate-600">
          Your personal issue list will load from <code className="text-xs">GET /api/v1/issues</code>{" "}
          once backend persistence is wired.
        </p>
      </div>
    </div>
  );
};
