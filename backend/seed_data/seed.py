import asyncio
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from datetime import date, timedelta
from sqlalchemy import delete, select
from app.core.database import async_session_factory, engine, Base
from app.models.school import School
from app.models.timeline import TimelineEvent
from app.models.guide import Guide


async def seed():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session_factory() as session:
        # Clear existing data for idempotent re-seed
        await session.execute(delete(TimelineEvent))
        await session.execute(delete(Guide))
        await session.execute(delete(School))
        await session.commit()

        # === SCHOOLS ===
        schools_file = Path(__file__).parent / "schools.json"
        with open(schools_file, encoding="utf-8") as f:
            schools_data = json.load(f)

        school_objects = []
        for data in schools_data:
            school = School(**data)
            session.add(school)
            school_objects.append(school)
        await session.flush()

        school_map = {s.name_en: s.id for s in school_objects}

        # === TIMELINE EVENTS (2026/27 cycle) ===
        edb_events = [
            TimelineEvent(
                school_id=0, event_type="application_start",
                title_en="K1 Admission: Registration Certificate (RC) Application Opens",
                title_zh="K1收生：申請註冊證（RC）開始",
                event_date=date(2026, 9, 1), is_edb=True,
                url="https://www.edb.gov.hk",
            ),
            TimelineEvent(
                school_id=0, event_type="application_deadline",
                title_en="K1 Admission: RC Application Deadline",
                title_zh="K1收生：註冊證申請截止",
                event_date=date(2026, 11, 30), is_edb=True,
                url="https://www.edb.gov.hk",
            ),
            TimelineEvent(
                school_id=0, event_type="application_start",
                title_en="P1 Discretionary Places (Stage 1) Application Opens",
                title_zh="小一自行分配學位申請開始",
                event_date=date(2026, 9, 21), is_edb=True,
            ),
            TimelineEvent(
                school_id=0, event_type="application_deadline",
                title_en="P1 Discretionary Places Application Deadline",
                title_zh="小一自行分配學位申請截止",
                event_date=date(2026, 9, 27), is_edb=True,
            ),
            TimelineEvent(
                school_id=0, event_type="result_release",
                title_en="P1 Discretionary Places Results Released",
                title_zh="小一自行分配學位公布結果",
                event_date=date(2026, 11, 23), is_edb=True,
            ),
            TimelineEvent(
                school_id=0, event_type="registration_day",
                title_en="P1 Discretionary Places Registration",
                title_zh="小一自行分配學位註冊",
                event_date=date(2026, 11, 25), is_edb=True,
            ),
            TimelineEvent(
                school_id=0, event_type="application_start",
                title_en="P1 Central Allocation (Stage 2) Choice Submission Opens",
                title_zh="小一統一派位選校開始",
                event_date=date(2027, 1, 18), is_edb=True,
            ),
            TimelineEvent(
                school_id=0, event_type="application_deadline",
                title_en="P1 Central Allocation Choice Submission Deadline",
                title_zh="小一統一派位選校截止",
                event_date=date(2027, 1, 24), is_edb=True,
            ),
            TimelineEvent(
                school_id=0, event_type="result_release",
                title_en="P1 Central Allocation Results Released",
                title_zh="小一統一派位公布結果",
                event_date=date(2027, 6, 2), is_edb=True,
            ),
            TimelineEvent(
                school_id=0, event_type="registration_day",
                title_en="P1 Central Allocation Registration",
                title_zh="小一統一派位註冊",
                event_date=date(2027, 6, 3), is_edb=True,
            ),
        ]
        for e in edb_events:
            session.add(e)

        # School-specific events
        school_events_data = [
            # Keen Mind Kindergarten (Shatin)
            {"name": "Keen Mind Kindergarten (Shatin)", "events": [
                ("open_day", "Open Day", "開放日", date(2026, 10, 18), "10:00-13:00"),
                ("application_start", "K1 Application Opens", "K1收生開始", date(2026, 9, 15), None),
                ("application_deadline", "K1 Application Deadline", "K1收生截止", date(2026, 11, 15), None),
                ("interview", "K1 Interview Day", "K1面試日", date(2026, 12, 5), "09:00-16:00"),
                ("result_release", "K1 Result Release", "K1結果公布", date(2026, 12, 19), None),
                ("registration_day", "K1 Registration Day", "K1註冊日", date(2027, 1, 8), "09:00-17:00"),
            ]},
            # CCC Kei Sum Kindergarten
            {"name": "CCC Kei Sum Kindergarten", "events": [
                ("open_day", "Open Day", "開放日", date(2026, 10, 25), "10:00-12:30"),
                ("application_start", "K1 Application Opens", "K1收生開始", date(2026, 9, 20), None),
                ("application_deadline", "K1 Application Deadline", "K1收生截止", date(2026, 11, 10), None),
                ("interview", "K1 Interview", "K1面試", date(2026, 11, 29), "09:00-12:00"),
                ("result_release", "K1 Results", "K1結果公布", date(2026, 12, 12), None),
            ]},
            # HKBU Affiliated School Wong Kam Fai (through-train)
            {"name": "HKBU Affiliated School Wong Kam Fai Secondary and Primary School", "events": [
                ("open_day", "Primary Admission Talk", "小一入學簡介會", date(2026, 7, 12), "14:00-16:00"),
                ("application_start", "P1 Application Opens", "小一收生開始", date(2026, 7, 15), None),
                ("application_deadline", "P1 Application Deadline", "小一收生截止", date(2026, 10, 4), None),
                ("interview", "P1 Interview", "小一面試", date(2026, 10, 25), "09:00-17:00"),
                ("result_release", "P1 Results Released", "小一結果公布", date(2026, 11, 15), None),
            ]},
            # St. Catherine's International Kindergarten
            {"name": "St. Catherine's International Kindergarten", "events": [
                ("open_day", "School Visit", "校園參觀", date(2026, 9, 20), "09:30-11:30"),
                ("application_start", "K1 Online Application Opens", "K1網上申請開始", date(2026, 9, 1), None),
                ("application_deadline", "K1 Application Deadline", "K1申請截止", date(2026, 10, 15), None),
                ("interview", "K1 Interview Week", "K1面試週", date(2026, 11, 2), "09:00-17:00"),
                ("result_release", "K1 Results by Email", "K1電郵結果", date(2026, 12, 1), None),
            ]},
            # Victoria Educational Organisation
            {"name": "Victoria Educational Organisation (Harbour Green)", "events": [
                ("open_day", "IB Curriculum Info Session", "IB課程簡介會", date(2026, 9, 12), "10:00-12:00"),
                ("application_start", "K1 Application Opens", "K1申請開始", date(2026, 9, 1), None),
                ("application_deadline", "K1 Application Deadline", "K1申請截止", date(2026, 10, 31), None),
                ("interview", "K1 Play Visit", "K1遊戲觀察", date(2026, 11, 15), "09:00-15:00"),
            ]},
            # St. Paul's Co-educational College (Primary)
            {"name": "St. Paul's Co-educational College (Primary Section)", "events": [
                ("open_day", "P1 Admission Briefing", "小一入學簡介會", date(2026, 8, 30), "14:00-17:00"),
                ("application_start", "P1 Online Application", "小一網上申請", date(2026, 9, 1), None),
                ("application_deadline", "P1 Application Deadline", "小一申請截止", date(2026, 9, 30), None),
                ("interview", "P1 First Interview", "小一第一次面試", date(2026, 10, 18), "09:00-16:00"),
                ("interview", "P1 Second Interview (Parents)", "小一第二次面試（家長）", date(2026, 11, 8), "09:00-17:00"),
                ("result_release", "P1 Results Released", "小一結果公布", date(2026, 11, 29), None),
            ]},
            # Diocesan Boys' School (Primary)
            {"name": "Diocesan Boys' School (Primary Division)", "events": [
                ("open_day", "School Open Day", "學校開放日", date(2026, 9, 6), "10:00-16:00"),
                ("application_start", "P1 Application Opens", "小一申請開始", date(2026, 9, 1), None),
                ("application_deadline", "P1 Application Deadline", "小一申請截止", date(2026, 10, 6), None),
                ("interview", "P1 Interview", "小一面試", date(2026, 11, 1), "08:30-14:00"),
                ("result_release", "P1 Results", "小一結果", date(2026, 12, 6), None),
            ]},
            # Maryknoll Convent School (Primary) - aided, follow POA
            {"name": "Maryknoll Convent School (Primary Section)", "events": [
                ("open_day", "School Information Day", "學校資訊日", date(2026, 9, 13), "09:00-12:00"),
            ]},
            # St. Paul's Primary Catholic School - aided, follow POA
            {"name": "St. Paul's Primary Catholic School", "events": [
                ("open_day", "School Open Day", "學校開放日", date(2026, 9, 20), "10:00-13:00"),
            ]},
            # ESF Bradbury School
            {"name": "ESF Bradbury School", "events": [
                ("open_day", "ESF Central Application Info", "英基中央申請簡介", date(2026, 8, 15), "10:00-11:30"),
                ("application_start", "P1 Central Application Opens", "小一中央申請開始", date(2026, 9, 1), None),
                ("application_deadline", "P1 Central Application Deadline", "小一中央申請截止", date(2026, 9, 30), None),
                ("interview", "P1 Assessments", "小一評估", date(2026, 11, 1), "09:00-16:00"),
                ("result_release", "P1 Offer Release", "小一取錄結果", date(2027, 2, 15), None),
            ]},
            # Creative Kindergarten (Tseung Kwan O)
            {"name": "Creative Kindergarten (Tseung Kwan O)", "events": [
                ("open_day", "Open Day & Trial Class", "開放日暨試堂", date(2026, 10, 11), "10:00-12:00"),
                ("application_start", "K1 Application Opens", "K1收生開始", date(2026, 9, 15), None),
                ("application_deadline", "K1 Application Deadline", "K1收生截止", date(2026, 11, 20), None),
                ("interview", "K1 Interview", "K1面試", date(2026, 12, 6), "09:00-12:00"),
            ]},
            # Tsing Yi Baptist Kindergarten
            {"name": "Tsing Yi Baptist Kindergarten", "events": [
                ("application_start", "Nursery Application Opens", "N班收生開始", date(2026, 10, 1), None),
                ("application_deadline", "Nursery Application Deadline", "N班收生截止", date(2026, 12, 15), None),
                ("interview", "Nursery Interview", "N班面試", date(2027, 1, 10), "09:00-12:00"),
            ]},
            # HKUGA Primary School
            {"name": "HKUGA Primary School", "events": [
                ("open_day", "P1 Admission Talk", "小一入學講座", date(2026, 7, 5), "14:00-16:00"),
                ("application_start", "P1 Application Opens", "小一申請開始", date(2026, 7, 8), None),
                ("application_deadline", "P1 Application Deadline", "小一申請截止", date(2026, 9, 15), None),
                ("interview", "P1 Interview", "小一面試", date(2026, 10, 4), "09:00-15:00"),
                ("result_release", "P1 Results", "小一結果", date(2026, 11, 1), None),
            ]},
            # Good Hope Primary School (through-train)
            {"name": "Good Hope Primary School (Cum Aula)", "events": [
                ("open_day", "School Open Day", "學校開放日", date(2026, 10, 4), "09:00-13:00"),
                ("application_start", "K1 & P1 Application Opens", "K1及小一申請開始", date(2026, 9, 1), None),
                ("application_deadline", "K1 & P1 Application Deadline", "K1及小一申請截止", date(2026, 10, 31), None),
                ("interview", "K1 Interview", "K1面試", date(2026, 11, 22), "09:00-12:00"),
                ("interview", "P1 Interview", "小一面試", date(2026, 11, 29), "09:00-15:00"),
            ]},
            # TWGHs Ko Ho Ning Kindergarten
            {"name": "TWGHs Ko Ho Ning Kindergarten", "events": [
                ("application_start", "K1 Application Opens", "K1收生開始", date(2026, 10, 1), None),
                ("application_deadline", "K1 Application Deadline", "K1收生截止", date(2026, 12, 1), None),
                ("interview", "K1 Interview", "K1面試", date(2026, 12, 13), "09:00-11:00"),
            ]},
        ]

        events_added = 0
        for entry in school_events_data:
            sid = school_map.get(entry["name"])
            if not sid:
                continue
            for ev in entry["events"]:
                session.add(TimelineEvent(
                    school_id=sid,
                    event_type=ev[0],
                    title_en=ev[1],
                    title_zh=ev[2],
                    event_date=ev[3],
                    event_time=ev[4],
                ))
                events_added += 1

        # === GUIDES ===
        sample_guides = [
            Guide(
                slug="portfolio-tips-2026",
                title_en="Portfolio Tips for K1 & P1 Applications (2026)",
                title_zh="2026年幼稚園及小一入學 Portfolio 製作貼士",
                category="portfolio",
                content_en="## Portfolio Tips\n\n1. **Keep it concise** – 8-12 pages for K1, 2-6 for P1 knocking.\n2. **Focus on interactions** – Use photos showing your child engaging, not staged poses.\n3. **Include key sections** – Basic info, growth record, learning achievements, 2-3 awards max.\n4. **Design tools** – Canva or PowerPoint. Compress PDF to under 5MB.\n5. **Print quality** – Use quality paper, no fancy binding.\n",
                content_zh="## Portfolio 製作貼士\n\n1. **保持簡潔** – K1 8-12頁，小一叩門 2-6頁。\n2. **注重互動** – 使用孩子投入活動的照片，避免擺拍。\n3. **包含關鍵部分** – 基本資料、成長記錄、學習成果、最多2-3項獎項。\n4. **設計工具** – Canva 或 PowerPoint，PDF壓縮至5MB以下。\n5. **印刷品質** – 使用優質紙張，無需花巧釘裝。\n",
                excerpt_en="Practical tips for creating a standout portfolio for Hong Kong school applications.",
                excerpt_zh="香港學校申請Portfolio製作實用貼士。",
                is_published=True,
            ),
            Guide(
                slug="interview-prep-2026",
                title_en="Interview Preparation Guide",
                title_zh="面試準備指南",
                category="interview",
                content_en="## Interview Preparation\n\n### K1 Interviews\n- Play-based group activities\n- Parent-child interaction observation\n- Basic cognitive tasks (colors, shapes, puzzles)\n- Self-care skills (putting on shoes)\n\n### P1 Interviews\n- Individual and group interviews\n- Basic literacy and numeracy assessment\n- Parent interviews are common\n\n### General Tips\n- Don't over-practice; schools value natural responses\n- Know why you chose the school\n- Describe your child's personality honestly\n",
                content_zh="## 面試準備\n\n### K1面試\n- 遊戲小組活動\n- 親子互動觀察\n- 基本認知任務（顏色、形狀、拼圖）\n- 自理能力（穿鞋）\n\n### 小一面試\n- 個人及小組面試\n- 基本語文及算術評估\n- 家長面試常見\n\n### 一般貼士\n- 不要過度操練，學校重視自然反應\n- 了解為何選擇該校\n- 如實描述孩子個性\n",
                excerpt_en="Comprehensive guide to K1 and P1 interviews in Hong Kong.",
                excerpt_zh="香港幼稚園K1及小一面試全面指南。",
                is_published=True,
            ),
            Guide(
                slug="school-selection-strategy",
                title_en="School Selection Strategy: DSS vs Aided vs Private",
                title_zh="選校策略：直資 vs 資助 vs 私立",
                category="school_selection",
                content_en="## School Selection Strategy\n\n### Understand the 3-Stage System\n1. **Discretionary Places (自行分配)** – 50% of places, apply to 1 school\n2. **Central Allocation (統一派位)** – 50% of places, Part A (3 cross-net) + Part B (30 in-net)\n3. **Knocking (叩門)** – After results, approach schools with vacancies\n\n### School Types\n- **DSS** – More flexibility, moderate fees, independent admissions\n- **Aided** – Free, follow EDB curriculum, part of POA system\n- **Private** – Full fees, independent admissions, more curriculum freedom\n- **International** – Non-local curricula, high fees\n\n### Key Considerations\n- Match school philosophy to your child's personality\n- Consider feeder/through-train schools\n- Build a shortlist of 5-8 schools across different types\n",
                content_zh="## 選校策略\n\n### 了解三階段系統\n1. **自行分配學位** – 50%學額，選1間學校\n2. **統一派位** – 50%學額，甲部（3個跨網）+ 乙部（30個本網）\n3. **叩門** – 公布結果後，到仍有學額的學校申請\n\n### 學校類型\n- **直資** – 較大彈性，中等學費，獨立招生\n- **資助** – 免費，跟教育局課程，參與派位\n- **私立** – 全費，獨立招生，課程彈性大\n- **國際** – 非本地課程，學費高\n\n### 重點考慮\n- 配對學校理念與孩子個性\n- 考慮一條龍學校\n- 建立5-8間學校的清單\n",
                excerpt_en="How to choose between DSS, aided, private, and international schools.",
                excerpt_zh="如何選擇直資、資助、私立及國際學校。",
                is_published=True,
            ),
            Guide(
                slug="knocking-tips-2026",
                title_en="The Ultimate Knocking (叩門) Guide for P1 2026",
                title_zh="2026年小一叩門終極指南",
                category="school_selection",
                content_en="## Knocking (叩門) Guide\n\n### What is Knocking?\nAfter P1 Central Allocation results are released, parents can approach schools directly for remaining vacancies.\n\n### Key Steps\n1. **Prepare portfolio** – 2-6 pages max, focus on achievements\n2. **Target schools** – Visit 2-3 schools on results day\n3. **Submit applications** – Schools set their own timelines\n4. **Interviews** – May include written test for P1\n\n### Tips\n- Start preparing portfolio months in advance\n- Know the school's philosophy and values\n- Don't apply to too many schools; focus on quality\n",
                content_zh="## 叩門指南\n\n### 什麼是叩門？\n小一統一派位結果公布後，家長可直接到尚有學額的學校申請。\n\n### 關鍵步驟\n1. **準備Portfolio** – 最多2-6頁，重點展示成就\n2. **目標學校** – 放榜日到2-3間學校叩門\n3. **遞交申請** – 各校自訂時間表\n4. **面試** – 可能包括筆試\n\n### 貼士\n- 提前數月準備Portfolio\n- 了解學校理念及價值\n- 不要叩太多學校，重質不重量\n",
                excerpt_en="Everything you need to know about P1 knocking in Hong Kong.",
                excerpt_zh="香港小一叩門必讀攻略。",
                is_published=True,
            ),
        ]
        for guide in sample_guides:
            session.add(guide)

        await session.commit()
        print(f"Seeded {len(schools_data)} schools, {events_added} timeline events, {len(sample_guides)} guides, and {len(edb_events)} EDB events.")


if __name__ == "__main__":
    asyncio.run(seed())
