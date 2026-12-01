import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import axios from "axios";
import { useAuth } from "../../hooks/useAuth";
import { ApiErrorEnvelope, UserRole } from "../../types";
import { getDashboardPathForRole } from "../../utils/roleHelpers";

export const LoginPage: React.FC = () => {
  const { login, enterUiPreview } = useAuth();
  const navigate = useNavigate();

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    setErrorMessage(null);
    setSubmitting(true);

    try {
      const user = await login({ email, password });
      navigate(getDashboardPathForRole(user.role));
    } catch (error) {
      if (axios.isAxiosError<ApiErrorEnvelope>(error)) {
        const apiError = error.response?.data?.error;
        setErrorMessage(
          apiError?.message ||
            "Unable to reach authentication endpoint. Verify backend status."
        );
      } else {
        setErrorMessage("Unexpected error while signing in.");
      }
    } finally {
      setSubmitting(false);
    }
  };

  const handlePreviewRole = (role: UserRole) => {
    enterUiPreview(role);
    navigate(getDashboardPathForRole(role));
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-50 px-4 py-12">
      <div className="w-full max-w-md space-y-6">
        <div className="text-center">
          <Link to="/" className="text-xl font-bold text-brand-600">
            CampusFix
          </Link>
          <h1 className="mt-2 text-2xl font-semibold text-slate-900">
            Sign in to your account
          </h1>
          <p className="mt-1 text-sm text-slate-600">
            Authentication calls <code className="text-xs">POST /api/v1/auth/login</code>
          </p>
        </div>

        <form
          onSubmit={handleSubmit}
          className="space-y-4 rounded-xl border border-slate-200 bg-white p-6 shadow-sm"
        >
          {errorMessage && (
            <div className="rounded-lg border border-amber-200 bg-amber-50 p-3 text-sm text-amber-800">
              {errorMessage}
            </div>
          )}

          <div>
            <label className="block text-sm font-medium text-slate-700" htmlFor="email">
              Institutional Email
            </label>
            <input
              id="email"
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="you@campus.edu"
              className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-brand-600 focus:outline-none"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-700" htmlFor="password">
              Password
            </label>
            <input
              id="password"
              type="password"
              required
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-brand-600 focus:outline-none"
            />
          </div>

          <button
            type="submit"
            disabled={submitting}
            className="w-full rounded-lg bg-brand-600 px-4 py-2.5 text-sm font-semibold text-white hover:bg-brand-700 disabled:opacity-60"
          >
            {submitting ? "Signing in..." : "Sign In"}
          </button>

          <p className="text-center text-sm text-slate-600">
            New student?{" "}
            <Link to="/register" className="font-medium text-brand-600 hover:underline">
              Create an account
            </Link>
          </p>
        </form>

        <div className="rounded-xl border border-dashed border-slate-300 bg-white p-4">
          <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">
            Task 1 UI Layout Preview (Client-Side Only)
          </p>
          <p className="mt-1 text-xs text-slate-600">
            Preview role dashboard layouts while backend auth persistence is in placeholder stage:
          </p>
          <div className="mt-3 grid grid-cols-3 gap-2">
            <button
              type="button"
              onClick={() => handlePreviewRole("STUDENT")}
              className="rounded-lg border border-slate-300 px-2.5 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-50"
            >
              Student UI
            </button>
            <button
              type="button"
              onClick={() => handlePreviewRole("ADMIN")}
              className="rounded-lg border border-slate-300 px-2.5 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-50"
            >
              Admin UI
            </button>
            <button
              type="button"
              onClick={() => handlePreviewRole("MAINTENANCE_STAFF")}
              className="rounded-lg border border-slate-300 px-2.5 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-50"
            >
              Staff UI
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
