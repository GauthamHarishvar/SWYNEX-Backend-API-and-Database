import React from "react";

interface PlaceholderPageProps {
  title: string;
  description: string;
  plannedEndpoints: string[];
  plannedFeatures: string[];
}

export const PlaceholderPage: React.FC<PlaceholderPageProps> = ({
  title,
  description,
  plannedEndpoints,
  plannedFeatures,
}) => {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-900">{title}</h1>
        <p className="mt-1 text-sm text-slate-600">{description}</p>
      </div>

      <div className="rounded-xl border border-dashed border-slate-300 bg-white p-6">
        <span className="inline-flex rounded-full bg-slate-100 px-2.5 py-1 text-xs font-medium text-slate-700">
          Task 1 Architecture Placeholder Screen
        </span>
        <p className="mt-3 text-sm text-slate-600">
          This route is defined in the frontend navigation architecture and will be
          connected to live FastAPI + MongoDB endpoints in subsequent internship tasks.
        </p>

        <div className="mt-5 grid gap-6 md:grid-cols-2">
          <div>
            <h2 className="text-sm font-semibold text-slate-900">
              Planned Capabilities
            </h2>
            <ul className="mt-2 list-disc space-y-1 pl-5 text-sm text-slate-600">
              {plannedFeatures.map((feature) => (
                <li key={feature}>{feature}</li>
              ))}
            </ul>
          </div>

          <div>
            <h2 className="text-sm font-semibold text-slate-900">
              Target API Endpoints
            </h2>
            <ul className="mt-2 space-y-1 font-mono text-xs text-slate-700">
              {plannedEndpoints.map((endpoint) => (
                <li
                  key={endpoint}
                  className="rounded bg-slate-100 px-2.5 py-1"
                >
                  {endpoint}
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};
