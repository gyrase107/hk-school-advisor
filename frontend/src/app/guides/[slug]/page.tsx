"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";
import type { Guide } from "@/types";
import { GUIDE_CATEGORY_LABELS } from "@/types";

export default function GuideDetailPage() {
  const { slug } = useParams<{ slug: string }>();
  const [guide, setGuide] = useState<Guide | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.guides.getBySlug(slug).then((data) => {
      setGuide(data);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, [slug]);

  if (loading) {
    return <div className="mx-auto max-w-3xl px-4 py-16 text-center text-gray-500">載入中...</div>;
  }

  if (!guide) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-16 text-center">
        <p className="text-gray-500">攻略不存在</p>
        <Link href="/guides" className="mt-4 inline-block text-blue-600 hover:underline">
          &larr; 返回攻略列表
        </Link>
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-3xl px-4 py-8 sm:px-6 lg:px-8">
      <Link href="/guides" className="text-sm text-blue-600 hover:underline">
        &larr; 返回攻略列表
      </Link>

      <div className="mt-4">
        <span className="rounded-full bg-blue-50 px-3 py-1 text-xs font-medium text-blue-700">
          {GUIDE_CATEGORY_LABELS[guide.category] || guide.category}
        </span>
        <h1 className="mt-3 text-3xl font-bold text-gray-900">{guide.title_zh}</h1>
        <p className="mt-2 text-lg text-gray-500">{guide.title_en}</p>
        {guide.author && (
          <p className="mt-2 text-sm text-gray-400">作者：{guide.author}</p>
        )}
      </div>

      <div className="mt-8 prose prose-gray max-w-none">
        {guide.content_zh.split("\n").map((line, i) => {
          if (line.startsWith("## ")) {
            return <h2 key={i} className="mt-8 mb-4 text-xl font-semibold text-gray-900">{line.replace("## ", "")}</h2>;
          }
          if (line.startsWith("### ")) {
            return <h3 key={i} className="mt-6 mb-3 text-lg font-semibold text-gray-900">{line.replace("### ", "")}</h3>;
          }
          if (line.startsWith("- **")) {
            const match = line.match(/- \*\*(.+?)\*\*(.*)/);
            if (match) {
              return <p key={i} className="mb-2 text-gray-700"><strong>{match[1]}</strong>{match[2]}</p>;
            }
          }
          if (line.startsWith("- ")) {
            return <li key={i} className="ml-6 text-gray-700 list-disc">{line.replace("- ", "")}</li>;
          }
          if (line.trim() === "") {
            return <div key={i} className="h-2" />;
          }
          return <p key={i} className="mb-2 text-gray-700">{line}</p>;
        })}
      </div>

      {guide.content_en && (
        <div className="mt-12 border-t border-gray-200 pt-8">
          <h2 className="text-xl font-semibold text-gray-900">English Version</h2>
          <div className="mt-4 text-sm text-gray-600 whitespace-pre-line">
            {guide.content_en}
          </div>
        </div>
      )}
    </div>
  );
}
