"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";
import type { School } from "@/types";
import { SCHOOL_LEVEL_LABELS, SCHOOL_TYPE_LABELS } from "@/types";

export default function SchoolDetailPage() {
  const { id } = useParams<{ id: string }>();
  const [school, setSchool] = useState<School | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.schools.get(Number(id)).then((data) => {
      setSchool(data);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, [id]);

  if (loading) {
    return <div className="mx-auto max-w-4xl px-4 py-16 text-center text-gray-500">載入中...</div>;
  }

  if (!school) {
    return (
      <div className="mx-auto max-w-4xl px-4 py-16 text-center">
        <p className="text-gray-500">學校不存在</p>
        <Link href="/schools" className="mt-4 inline-block text-blue-600 hover:underline">
          &larr; 返回學校列表
        </Link>
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-4xl px-4 py-8 sm:px-6 lg:px-8">
      <Link href="/schools" className="text-sm text-blue-600 hover:underline">
        &larr; 返回學校列表
      </Link>

      <div className="mt-4">
        <h1 className="text-3xl font-bold text-gray-900">{school.name_zh}</h1>
        <p className="mt-1 text-lg text-gray-500">{school.name_en}</p>
      </div>

      <div className="mt-6 flex flex-wrap gap-2">
        <span className="rounded-md bg-blue-50 px-3 py-1 text-sm font-medium text-blue-700">
          {SCHOOL_LEVEL_LABELS[school.level] || school.level}
        </span>
        <span className="rounded-md bg-green-50 px-3 py-1 text-sm font-medium text-green-700">
          {SCHOOL_TYPE_LABELS[school.school_type] || school.school_type}
        </span>
        <span className="rounded-md bg-gray-50 px-3 py-1 text-sm font-medium text-gray-600">
          {school.district}
        </span>
        {school.through_train && (
          <span className="rounded-md bg-purple-50 px-3 py-1 text-sm font-medium text-purple-700">
            一條龍
          </span>
        )}
      </div>

      <div className="mt-8 grid gap-6 sm:grid-cols-2">
        <div className="rounded-xl border border-gray-200 bg-white p-6">
          <h2 className="text-lg font-semibold text-gray-900">基本資訊</h2>
          <dl className="mt-4 space-y-3 text-sm">
            {school.address && (
              <div className="flex justify-between">
                <dt className="text-gray-500">地址</dt>
                <dd className="text-gray-900">{school.address}</dd>
              </div>
            )}
            {school.phone && (
              <div className="flex justify-between">
                <dt className="text-gray-500">電話</dt>
                <dd className="text-gray-900">{school.phone}</dd>
              </div>
            )}
            {school.website && (
              <div className="flex justify-between">
                <dt className="text-gray-500">網站</dt>
                <dd className="text-gray-900">
                  <a href={school.website} target="_blank" rel="noopener noreferrer" className="text-blue-600 hover:underline">
                    {school.website}
                  </a>
                </dd>
              </div>
            )}
            {school.religion && (
              <div className="flex justify-between">
                <dt className="text-gray-500">宗教</dt>
                <dd className="text-gray-900">{school.religion}</dd>
              </div>
            )}
            {school.language && (
              <div className="flex justify-between">
                <dt className="text-gray-500">教學語言</dt>
                <dd className="text-gray-900">{school.language}</dd>
              </div>
            )}
            {school.net && (
              <div className="flex justify-between">
                <dt className="text-gray-500">校網</dt>
                <dd className="text-gray-900">{school.net}</dd>
              </div>
            )}
          </dl>
        </div>

        <div className="rounded-xl border border-gray-200 bg-white p-6">
          <h2 className="text-lg font-semibold text-gray-900">學費</h2>
          <dl className="mt-4 space-y-3 text-sm">
            {school.tuition_min !== null ? (
              <div className="flex justify-between">
                <dt className="text-gray-500">學費範圍</dt>
                <dd className="text-gray-900">
                  {school.tuition_min === 0
                    ? "免費"
                    : `$${school.tuition_min.toLocaleString()} - $${school.tuition_max?.toLocaleString()}/年`
                  }
                </dd>
              </div>
            ) : (
              <p className="text-gray-400">暫無資料</p>
            )}
            {school.feeder_school && (
              <div className="flex justify-between">
                <dt className="text-gray-500">聯繫中學</dt>
                <dd className="text-gray-900">{school.feeder_school}</dd>
              </div>
            )}
          </dl>
        </div>
      </div>

      {school.description_zh && (
        <div className="mt-6 rounded-xl border border-gray-200 bg-white p-6">
          <h2 className="text-lg font-semibold text-gray-900">學校簡介</h2>
          <p className="mt-3 text-sm leading-relaxed text-gray-700">
            {school.description_zh}
          </p>
          {school.description_en && (
            <p className="mt-2 text-sm leading-relaxed text-gray-500">
              {school.description_en}
            </p>
          )}
        </div>
      )}
    </div>
  );
}
