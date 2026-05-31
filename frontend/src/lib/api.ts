const API_BASE = process.env.NEXT_PUBLIC_API_URL || "/api/v1";

async function fetchJSON<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...init?.headers,
    },
  });
  if (!res.ok) {
    throw new Error(`API error: ${res.status} ${res.statusText}`);
  }
  if (res.status === 204) return undefined as T;
  return res.json();
}

import type { School, TimelineEvent, Guide } from "@/types";

export const api = {
  schools: {
    list: (params?: Record<string, string>) => {
      const qs = params ? "?" + new URLSearchParams(params).toString() : "";
      return fetchJSON<School[]>(`${API_BASE}/schools${qs}`);
    },
    get: (id: number) =>
      fetchJSON<School>(`${API_BASE}/schools/${id}`),
  },
  timeline: {
    list: (params?: Record<string, string>) => {
      const qs = params ? "?" + new URLSearchParams(params).toString() : "";
      return fetchJSON<TimelineEvent[]>(`${API_BASE}/timeline${qs}`);
    },
  },
  guides: {
    list: (params?: Record<string, string>) => {
      const qs = params ? "?" + new URLSearchParams(params).toString() : "";
      return fetchJSON<Guide[]>(`${API_BASE}/guides${qs}`);
    },
    getBySlug: (slug: string) =>
      fetchJSON<Guide>(`${API_BASE}/guides/by-slug/${slug}`),
  },
};
