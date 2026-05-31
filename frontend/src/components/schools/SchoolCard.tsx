import Link from "next/link";
import Card from "@/components/ui/Card";
import type { School } from "@/types";
import { SCHOOL_LEVEL_LABELS, SCHOOL_TYPE_LABELS } from "@/types";

export default function SchoolCard({ school }: { school: School }) {
  return (
    <Link href={`/schools/${school.id}`}>
      <Card className="p-5">
        <div className="flex items-start justify-between gap-4">
          <div className="min-w-0 flex-1">
            <h3 className="text-lg font-semibold text-gray-900 truncate">
              {school.name_zh}
            </h3>
            <p className="text-sm text-gray-500">{school.name_en}</p>
          </div>
          {school.through_train && (
            <span className="shrink-0 rounded-full bg-purple-100 px-2.5 py-0.5 text-xs font-medium text-purple-700">
              一條龍
            </span>
          )}
        </div>
        <div className="mt-3 flex flex-wrap gap-2">
          <span className="rounded-md bg-blue-50 px-2 py-0.5 text-xs font-medium text-blue-700">
            {SCHOOL_LEVEL_LABELS[school.level] || school.level}
          </span>
          <span className="rounded-md bg-green-50 px-2 py-0.5 text-xs font-medium text-green-700">
            {SCHOOL_TYPE_LABELS[school.school_type] || school.school_type}
          </span>
          <span className="rounded-md bg-gray-50 px-2 py-0.5 text-xs font-medium text-gray-600">
            {school.district}
          </span>
          {school.tuition_min !== null && (
            <span className="rounded-md bg-amber-50 px-2 py-0.5 text-xs font-medium text-amber-700">
              ${school.tuition_min.toLocaleString()} - ${school.tuition_max?.toLocaleString()}/年
            </span>
          )}
          {school.tuition_min === 0 && (
            <span className="rounded-md bg-emerald-50 px-2 py-0.5 text-xs font-medium text-emerald-700">
              免費
            </span>
          )}
        </div>
        {school.description_zh && (
          <p className="mt-3 line-clamp-2 text-sm text-gray-600">
            {school.description_zh}
          </p>
        )}
      </Card>
    </Link>
  );
}
