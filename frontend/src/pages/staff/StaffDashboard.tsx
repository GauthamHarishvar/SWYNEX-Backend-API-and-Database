import React from "react";
import { Link } from "react-router-dom";
import { StatCard } from "../../components/StatCard";
import { StatusBadge } from "../../components/StatusBadge";

export const StaffDashboard: React.FC = () => {
  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold text-slate-900">
            Maintenance Staff Dashboard
          </h1>
          <p className="mt-1 text-sm text-slate-600">
            Review assigned work orders, update repair progress, and record resolution notes.
          </p>
        </div>
        <Link
          to="/staff/issues"
          className="rounded-lg bg-brand-600 px-4 py-2 text-sm font-semibold text-white hover:bg-brand-700"
        >
          View Assigned Issues
        </Link>
      </div>

      <div className="grid gap-4 sm:grid-cols-3">
        <StatCard label="Assigned Queue" value="—" helperText="Status: ASSIGNED" />
        <StatCard label="Active Repairs" value="—" helperText="Status: IN_PROGRESS" />
        <StatCard label="Completed" value="—" helperText="Status: RESOLVED" />
      </div>

      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center justify-between">
          <h2 className="text-base font-semibold text-slate-900">
            Technician Workflow Statuses
          </h2>
          <StatusBadge status="IN_PROGRESS" />
        </div>
        <p className="mt-2 text-sm text-slate-600">
          Assigned maintenance requests will load from{" "}
          <code className="text-xs">GET /api/v1/issues</code> scoped to your technician ID.
        </p>
      </div>
    </div>
  );
};
