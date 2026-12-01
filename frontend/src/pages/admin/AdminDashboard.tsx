import React from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { StatCard } from "../../components/StatCard";

// Illustrative placeholder dataset for Task 1 Recharts architecture verification.
const SAMPLE_CATEGORY_DATA = [
  { category: "Electrical", count: 14 },
  { category: "Plumbing", count: 9 },
  { category: "IT & Network", count: 12 },
  { category: "Furniture", count: 6 },
];

export const AdminDashboard: React.FC = () => {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-900">
          Administrator Dashboard
        </h1>
        <p className="mt-1 text-sm text-slate-600">
          Campus-wide maintenance triage, staff dispatch, and analytics overview.
        </p>
      </div>

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard label="Total Issues" value="—" helperText="GET /analytics/overview" />
        <StatCard label="Pending Triage" value="—" helperText="SUBMITTED / ACKNOWLEDGED" />
        <StatCard label="In Progress" value="—" helperText="ASSIGNED / IN_PROGRESS" />
        <StatCard label="Resolved" value="—" helperText="RESOLVED / CLOSED" />
      </div>

      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 className="text-base font-semibold text-slate-900">
              Issues by Category (Recharts Layout Preview)
            </h2>
            <p className="text-xs text-slate-500">
              Sample architecture data — wired to{" "}
              <code>GET /api/v1/analytics/issues-by-category</code> in Task 4.
            </p>
          </div>
        </div>

        <div className="h-64 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={SAMPLE_CATEGORY_DATA}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="category" tick={{ fontSize: 12 }} />
              <YAxis allowDecimals={false} tick={{ fontSize: 12 }} />
              <Tooltip />
              <Bar dataKey="count" fill="#2563eb" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
};
