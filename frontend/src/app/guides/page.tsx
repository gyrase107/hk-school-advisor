"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { api } from "@/lib/api";
import type { Guide } from "@/types";
import { GUIDE_CATEGORY_LABELS } from "@/types";
import Card from "@/components/ui/Card";

export default function GuidesPage() {
  const [guides, setGuides] = useState<Guide[]>([]);
  const [loading, setLoading] = useState(true);
  const [category, setCategory] = useState("");

  useEffect(() => {
    setLoading(true);
    const params: Record<string, string> = {};
    if (category) params.category = category;

    api.guides.list(params).then((data) => {
      setGuides(data);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, [category]);

  return (
    <div className="mx-auto max-w-4xl px-4 py-8 sm:px-6 lg:px-8">
      <h1 className="text-2xl font-bold text-gray-900">攻略指南</h1>
      <p className="mt-1 text-sm text-gray-600">收生貼士、面試準備、Portfolio製作指南</p>

      <div className="mt-6">
        <select
          value={category}
          onChange={(e) => setCategory(e.target.value)}
          className="rounded-lg border border-gray-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
        >
          <option value="">全部類別</option>
          {Object.entries(GUIDE_CATEGORY_LABELS).map(([k, v]) => (
            <option key={k} value={k}>{v}</option>
          ))}
        </select>
      </div>

      <div className="mt-6 space-y-4">
        {loading ? (
          <p className="text-center text-gray-500 py-12">載入中...</p>
        ) : guides.length === 0 ? (
          <p className="text-center text-gray-500 py-12">暫無攻略</p>
        ) : (
          guides.map((guide) => (
            <Link key={guide.id} href={`/guides/${guide.slug}`}>
              <Card className="p-6">
                <div className="flex items-start justify-between gap-4">
                  <div className="min-w-0 flex-1">
                    <h2 className="text-lg font-semibold text-gray-900">
                      {guide.title_zh}
                    </h2>
                    <p className="mt-1 text-sm text-gray-500 line-clamp-2">
                      {guide.excerpt_zh || guide.title_en}
                    </p>
                  </div>
                  <span className="shrink-0 rounded-full bg-blue-50 px-3 py-1 text-xs font-medium text-blue-700">
                    {GUIDE_CATEGORY_LABELS[guide.category] || guide.category}
                  </span>
                </div>
              </Card>
            </Link>
          ))
        )}
      </div>
    </div>
  );
}
