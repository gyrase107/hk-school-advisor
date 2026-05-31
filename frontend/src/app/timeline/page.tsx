"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { TimelineEvent } from "@/types";
import TimelineCalendar from "@/components/timeline/TimelineCalendar";

export default function TimelinePage() {
  const [events, setEvents] = useState<TimelineEvent[]>([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState("");

  useEffect(() => {
    setLoading(true);
    const params: Record<string, string> = {};
    if (filter) params.event_type = filter;

    api.timeline.list(params).then((data) => {
      setEvents(data);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, [filter]);

  const eventTypes = [
    { value: "", label: "全部事件" },
    { value: "open_day", label: "開放日" },
    { value: "application_start", label: "開始報名" },
    { value: "application_deadline", label: "報名截止" },
    { value: "interview", label: "面試" },
    { value: "result_release", label: "公布結果" },
    { value: "registration_day", label: "註冊日" },
  ];

  return (
    <div className="mx-auto max-w-4xl px-4 py-8 sm:px-6 lg:px-8">
      <h1 className="text-2xl font-bold text-gray-900">升學時間表</h1>
      <p className="mt-1 text-sm text-gray-600">追蹤各校開放日、報名及面試日期</p>

      <div className="mt-6">
        <select
          value={filter}
          onChange={(e) => setFilter(e.target.value)}
          className="rounded-lg border border-gray-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
        >
          {eventTypes.map((t) => (
            <option key={t.value} value={t.value}>{t.label}</option>
          ))}
        </select>
      </div>

      <div className="mt-6">
        {loading ? (
          <p className="text-center text-gray-500 py-12">載入中...</p>
        ) : (
          <TimelineCalendar events={events} />
        )}
      </div>
    </div>
  );
}
