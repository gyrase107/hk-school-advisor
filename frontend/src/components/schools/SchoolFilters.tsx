"use client";

import { DISTRICT_LIST, SCHOOL_LEVEL_LABELS, SCHOOL_TYPE_LABELS } from "@/types";

interface SchoolFiltersProps {
  level: string;
  district: string;
  schoolType: string;
  query: string;
  onLevelChange: (v: string) => void;
  onDistrictChange: (v: string) => void;
  onTypeChange: (v: string) => void;
  onQueryChange: (v: string) => void;
}

export default function SchoolFilters({
  level, district, schoolType, query,
  onLevelChange, onDistrictChange, onTypeChange, onQueryChange,
}: SchoolFiltersProps) {
  return (
    <div className="space-y-4">
      <div>
        <input
          type="text"
          placeholder="搜尋學校名稱..."
          value={query}
          onChange={(e) => onQueryChange(e.target.value)}
          className="w-full rounded-lg border border-gray-300 px-4 py-2 text-sm focus:border-blue-500 focus:outline-none"
        />
      </div>
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
        <select
          value={level}
          onChange={(e) => onLevelChange(e.target.value)}
          className="rounded-lg border border-gray-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
        >
          <option value="">全部級別</option>
          {Object.entries(SCHOOL_LEVEL_LABELS).map(([k, v]) => (
            <option key={k} value={k}>{v}</option>
          ))}
        </select>
        <select
          value={district}
          onChange={(e) => onDistrictChange(e.target.value)}
          className="rounded-lg border border-gray-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
        >
          <option value="">全部地區</option>
          {DISTRICT_LIST.map((d) => (
            <option key={d} value={d}>{d}</option>
          ))}
        </select>
        <select
          value={schoolType}
          onChange={(e) => onTypeChange(e.target.value)}
          className="rounded-lg border border-gray-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
        >
          <option value="">全部類型</option>
          {Object.entries(SCHOOL_TYPE_LABELS).map(([k, v]) => (
            <option key={k} value={k}>{v}</option>
          ))}
        </select>
      </div>
    </div>
  );
}
