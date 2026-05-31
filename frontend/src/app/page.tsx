import Link from "next/link";

export default function Home() {
  return (
    <div className="mx-auto max-w-7xl px-4 py-16 sm:px-6 lg:px-8">
      <div className="text-center">
        <h1 className="text-4xl font-bold tracking-tight text-gray-900 sm:text-5xl">
          HK School Advisor
        </h1>
        <p className="mt-4 text-lg text-gray-600">
          香港幼稚園及小學升學攻略與資訊整合平台
        </p>
      </div>

      <div className="mt-16 grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
        <Link href="/schools" className="group rounded-xl border border-gray-200 bg-white p-8 shadow-sm transition-all hover:shadow-md">
          <div className="text-3xl">🏫</div>
          <h2 className="mt-4 text-xl font-semibold text-gray-900 group-hover:text-blue-600">
            學校搜尋
          </h2>
          <p className="mt-2 text-sm text-gray-600">
            按地區、類型、學費搜尋香港幼稚園及小學
          </p>
        </Link>
        <Link href="/timeline" className="group rounded-xl border border-gray-200 bg-white p-8 shadow-sm transition-all hover:shadow-md">
          <div className="text-3xl">📅</div>
          <h2 className="mt-4 text-xl font-semibold text-gray-900 group-hover:text-blue-600">
            升學時間表
          </h2>
          <p className="mt-2 text-sm text-gray-600">
            追蹤各校開放日、報名及面試日期
          </p>
        </Link>
        <Link href="/guides" className="group rounded-xl border border-gray-200 bg-white p-8 shadow-sm transition-all hover:shadow-md sm:col-span-2 lg:col-span-1">
          <div className="text-3xl">📖</div>
          <h2 className="mt-4 text-xl font-semibold text-gray-900 group-hover:text-blue-600">
            攻略指南
          </h2>
          <p className="mt-2 text-sm text-gray-600">
            收生貼士、面試準備、Portfolio製作指南
          </p>
        </Link>
      </div>
    </div>
  );
}
