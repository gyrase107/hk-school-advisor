export interface School {
  id: number;
  name_en: string;
  name_zh: string;
  level: string;
  school_type: string;
  district: string;
  net: string | null;
  tuition_min: number | null;
  tuition_max: number | null;
  address: string | null;
  phone: string | null;
  email: string | null;
  website: string | null;
  religion: string | null;
  language: string | null;
  through_train: boolean;
  feeder_school: string | null;
  registration_start: string | null;
  registration_end: string | null;
  interview_start: string | null;
  interview_end: string | null;
  description_en: string | null;
  description_zh: string | null;
  tags: string | null;
}

export interface TimelineEvent {
  id: number;
  school_id: number;
  event_type: string;
  title_en: string;
  title_zh: string;
  description_en: string | null;
  description_zh: string | null;
  event_date: string;
  event_time: string | null;
  is_edb: boolean;
  url: string | null;
}

export interface Guide {
  id: number;
  slug: string;
  title_en: string;
  title_zh: string;
  category: string;
  content_en: string;
  content_zh: string;
  excerpt_en: string | null;
  excerpt_zh: string | null;
  cover_image: string | null;
  author: string;
  is_published: boolean;
  published_at: string | null;
}

export const SCHOOL_LEVEL_LABELS: Record<string, string> = {
  nursery: "N班",
  k1: "K1",
  primary: "小學",
  all: "一條龍",
};

export const SCHOOL_TYPE_LABELS: Record<string, string> = {
  government: "官立",
  aided: "資助",
  dss: "直資",
  private: "私立",
  international: "國際",
  esf: "英基",
};

export const DISTRICT_LIST = [
  "中西區", "灣仔", "東區", "南區",
  "油尖旺", "深水埗", "九龍城", "黃大仙", "觀塘",
  "葵青", "荃灣", "屯門", "元朗",
  "北區", "大埔", "沙田", "西貢", "離島",
];

export const EVENT_TYPE_LABELS: Record<string, string> = {
  open_day: "開放日",
  application_start: "開始報名",
  application_deadline: "報名截止",
  interview: "面試",
  result_release: "公布結果",
  registration_day: "註冊日",
  other: "其他",
};

export const GUIDE_CATEGORY_LABELS: Record<string, string> = {
  school_selection: "選校策略",
  portfolio: "Portfolio製作",
  interview: "面試準備",
  timeline: "升學時間表",
  fee: "學費資訊",
  sen: "特殊教育",
  language: "語言選擇",
  general: "一般資訊",
};
