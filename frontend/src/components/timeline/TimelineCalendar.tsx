"use client";

import { EVENT_TYPE_LABELS } from "@/types";
import type { TimelineEvent } from "@/types";

function getEventColor(type: string): string {
  switch (type) {
    case "open_day": return "border-l-blue-500 bg-blue-50";
    case "application_start": return "border-l-green-500 bg-green-50";
    case "application_deadline": return "border-l-red-500 bg-red-50";
    case "interview": return "border-l-amber-500 bg-amber-50";
    case "result_release": return "border-l-purple-500 bg-purple-50";
    case "registration_day": return "border-l-teal-500 bg-teal-50";
    default: return "border-l-gray-400 bg-gray-50";
  }
}

export default function TimelineCalendar({ events }: { events: TimelineEvent[] }) {
  if (events.length === 0) {
    return (
      <div className="rounded-xl border border-dashed border-gray-300 p-12 text-center text-gray-500">
        暫無時間表事件
      </div>
    );
  }

  const grouped = events.reduce<Record<string, TimelineEvent[]>>((acc, ev) => {
    const key = ev.event_date;
    if (!acc[key]) acc[key] = [];
    acc[key].push(ev);
    return acc;
  }, {});

  const sortedDates = Object.keys(grouped).sort();

  return (
    <div className="space-y-6">
      {sortedDates.map((date) => (
        <div key={date}>
          <h3 className="mb-3 text-sm font-semibold text-gray-900">
            {date}
          </h3>
          <div className="space-y-2">
            {grouped[date].map((ev) => (
              <div
                key={ev.id}
                className={`rounded-r-lg border-l-4 p-4 ${getEventColor(ev.event_type)}`}
              >
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <p className="font-medium text-gray-900">{ev.title_zh}</p>
                    <p className="text-sm text-gray-500">{ev.title_en}</p>
                  </div>
                  <span className="shrink-0 rounded-full bg-white px-2 py-0.5 text-xs font-medium shadow-sm">
                    {EVENT_TYPE_LABELS[ev.event_type] || ev.event_type}
                  </span>
                </div>
                {ev.event_time && (
                  <p className="mt-1 text-xs text-gray-500">時間：{ev.event_time}</p>
                )}
                {ev.is_edb && (
                  <p className="mt-1 text-xs font-medium text-blue-600">教育局統一安排</p>
                )}
              </div>
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}
