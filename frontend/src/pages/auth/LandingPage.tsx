import React from "react";
import { Link } from "react-router-dom";

const WORKFLOW_STEPS = [
  "SUBMITTED",
  "ACKNOWLEDGED",
  "ASSIGNED",
  "IN_PROGRESS",
  "RESOLVED",
  "CLOSED",
];

export const LandingPage: React.FC = () => {
  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-4 sm:px-6">
          <div className="flex items-center gap-2.5">
            <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-brand-600 text-sm font-bold text-white">
              CF
            </span>
            <span className="text-lg font-semibold tracking-tight">CampusFix</span>
          </div>
          <div className="flex items-center gap-3">
            <Link
              to="/login"
              className="rounded-lg px-3.5 py-2 text-sm font-medium text-slate-700 hover:bg-slate-100"
            >
              Sign In
            </Link>
            <Link
              to="/register"
              className="rounded-lg bg-brand-600 px-3.5 py-2 text-sm font-medium text-white hover:bg-brand-700"
            >
              Student Register
            </Link>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-16 sm:px-6">
        <section className="max-w-3xl">
          <span className="inline-flex rounded-full bg-brand-50 px-3 py-1 text-xs font-semibold text-brand-700">
            SWYNEX Technologies Internship — Task 1 Starter
          </span>
          <h1 className="mt-4 text-4xl font-bold tracking-tight text-slate-900 sm:text-5xl">
            Smart Campus Issue Reporting & Resolution Platform
          </h1>
          <p className="mt-4 text-lg text-slate-600">
            A centralized maintenance management portal connecting students, campus
            administrators, and maintenance staff through a transparent, auditable workflow.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link
              to="/login"
              className="rounded-lg bg-brand-600 px-5 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-brand-700"
            >
              Open Portal / Preview Dashboards
            </Link>
            <Link
              to="/register"
              className="rounded-lg border border-slate-300 bg-white px-5 py-2.5 text-sm font-semibold text-slate-700 hover:bg-slate-50"
            >
              Create Student Account
            </Link>
          </div>
        </section>

        <section className="mt-16 grid gap-6 md:grid-cols-3">
          <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
            <h2 className="text-base font-semibold text-slate-900">Students</h2>
            <p className="mt-2 text-sm text-slate-600">
              Report electrical, plumbing, IT, or facility issues with location tags and
              supporting photos, track live progress, and submit feedback.
            </p>
          </div>
          <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
            <h2 className="text-base font-semibold text-slate-900">Administrators</h2>
            <p className="mt-2 text-sm text-slate-600">
              Triage complaints, set priority levels, assign maintenance technicians, inspect
              audit trails, and monitor campus analytics.
            </p>
          </div>
          <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
            <h2 className="text-base font-semibold text-slate-900">Maintenance Staff</h2>
            <p className="mt-2 text-sm text-slate-600">
              View prioritized work orders, inspect issue locations and photos, transition
              work status, and record resolution notes.
            </p>
          </div>
        </section>

        <section className="mt-12 rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
          <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">
            Standardized Issue Lifecycle
          </h2>
          <div className="mt-4 flex flex-wrap items-center gap-2">
            {WORKFLOW_STEPS.map((step, index) => (
              <React.Fragment key={step}>
                <span className="rounded-md bg-slate-100 px-3 py-1.5 font-mono text-xs font-medium text-slate-800">
                  {step}
                </span>
                {index < WORKFLOW_STEPS.length - 1 && (
                  <span className="text-slate-400">→</span>
                )}
              </React.Fragment>
            ))}
          </div>
        </section>
      </main>
    </div>
  );
};
