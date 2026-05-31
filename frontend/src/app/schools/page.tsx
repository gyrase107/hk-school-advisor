"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { School } from "@/types";
import SchoolCard from "@/components/schools/SchoolCard";
import SchoolFilters from "@/components/schools/SchoolFilters";

export default function SchoolsPage() {
  const [schools, setSchools] = useState<School[]>([]);
  const [loading, setLoading] = useState(true);
  const [level, setLevel] = useState("");
  const [district, setDistrict] = useState("");
  const [schoolType, setSchoolType] = useState("");
  const [query, setQuery] = useState("");

  useEffect(() => {
    setLoading(true);
    const params: Record<string, string> = {};
    if (level) params.level = level;
    if (district) params.district = district;
    if (schoolType) params.school_type = schoolType;
    if (query) params.q = query;

    api.schools.list(params).then((data) => {
      setSchools(data);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, [level, district, schoolType, query]);

  return (
    <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
      <h1 className="text-2xl font-bold text-gray-900">學校搜尋</h1>
      <p className="mt-1 text-sm text-gray-600">搜尋香港幼稚園及小學資訊</p>

      <div className="mt-6">
        <SchoolFilters
          level={level} district={district} schoolType={schoolType} query={query}
          onLevelChange={setLevel} onDistrictChange={setDistrict}
          onTypeChange={setSchoolType} onQueryChange={setQuery}
        />
      </div>

      <div className="mt-6">
        {loading ? (
          <p className="text-center text-gray-500 py-12">載入中...</p>
        ) : schools.length === 0 ? (
          <p className="text-center text-gray-500 py-12">沒有符合條件的學校</p>
        ) : (
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {schools.map((school) => (
              <SchoolCard key={school.id} school={school} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
