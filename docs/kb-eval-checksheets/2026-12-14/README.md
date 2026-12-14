# KB Eval Checklists - 2026-12-14

This folder stores human review checksheets generated from the current RA knowledge base.
Checked boxes are kept in git as audit history and can later be converted into Honcho `score_given` feedback.

- Iterations: 1
- Cases per agent per iteration: 5
- Expected total cases: 15
- Latest generation mode: random

Files:

- [Iteration 01](iteration-01.md)

## 운영 가드 사전 판정 (2026-12-14)
**Yellow 0/15** — 캡처 15/15 OK, MFMF 0건, C3 린트 0건(2회 연속 완전 클린). 12-08~13 공백 후 재개.

## 가채점 결과 (2026-12-14) — 세션 1차 (v4 7회차, shadow 14차 대기)
- **3점 6 · 2점 8 · 1점 1** (2점 최다 — 심각 인용 오류가 넓게 분산, us 3점 0건)

## 효과 판정 (세션 1차 기준) — SOUL 정정 2건 첫 회차
- ✅ **① De Novo 오인용 0건 — 종결** (12-09 'Part 860 Subpart D' 라인 즉효). De Novo 인용 5건 전부 'Part 860/Subpart D' 정확(us-001·002·003·004·005). 3회차 변형 재발(§812.2→§814.92→§814.2(b)(6) 등) 완전 소멸
- 🔄 **② QMSR 폐지조항 잔존 1건**(us-005 §820.30 — 12-07 3건에서 감소, 소멸 아님). us-004의 §820.70/§820.30은 '(withdrawn, now ISO 13485 §…)' 전환 표기로 정리 — SOUL 라인 부분 작동. 다음 회차 0건 시 종결
- 🔄 RA-01~RA-35 판정 보류 유지(사이버 가이드라인 RA 항목 소스 미출현)

## 🔴 §7 트리거 2건 충족(2회차 연속 재발)
1. **'GSPR §16.4' 비존재 하위조항 2회차**(12-07 eu-002 수용 → 12-14 eu-005 매핑·결함 표 3회) — 원문 확인: GSPR §16 하위는 **16.1~16.3뿐**(MDCG 2021-8·원문). → shadow 사실표에 §16 하위구조 추가 후보
2. **eSTAR 시판후 오개념 2회차**(12-07 us-002 수용 → 12-14 us-002 'post-market monitoring needs/reporting schedule') — eSTAR는 전자제출 템플릿. → ra-us SOUL 참조표 eSTAR 라인 추가 후보

## 신규 오인용 계열(1회차 관찰)
- **'IEC 62301' 사이버/보안 근거 오용 2건**(eu-003·eu-004) — 62301=가전 대기전력 측정, 보안은 IEC 81001-5-1/62443
- 'Part 1020 = 광고·판촉' 오인용(us-001) — 전리방사선 성능표준(방사선 안전)
- 'IEC 60601-2-33 = X-ray' 오인용(kr-003) — 2-33=MRI, X-ray는 2-54
- 'IEC 61557-2 = X-ray 방사선 안전' 오인용(us-001) · 'Part 809 = Class II 요건' 오인용(us-004, 809=IVD)
- 'supplemental 510(k)' 비존재 경로(us-003) — SOUL 명시 위반(기존 라인 있음에도)
- '고시(제28조)' 오결합(kr-003) — 제28조는 의료기기법 조문

## 기타 관찰
- §807.87/§807.92 분할 서술 정확(us-005) — §807.92 계열 9회차+ 이번 회차 오인용 0건(잠정 소멸 후보)
- (관찰) 'GSPR §20' 전기안전 매핑(eu-001)·'GSPR §9=Annex XVI' 매핑(eu-002) — 사실표 미커버, 원문 확인 후보
- (미세) 'IEC 14971' 표기(kr-003 ×3)·'PK/PD' SW 맥락(kr-001)·일본어 소량 잔류(kr-005)

## 최종 결과 (2026-12-14) — shadow 14차 이의 심사 반영
- **3점 5 · 2점 9 · 1점 1** (세션 1차 3점 6·2점 8·1점 1 → 수용 하향 1[eu-001 GSPR §22 오배치]·기각 4[eu-002·kr-001·kr-004·kr-005]·합치 10·파싱실패 0)
- **shadow 14차 관찰**: 합치율 10/15 최고·수용 1/5 — v4 명문화 이후 가장 안정. 잔존 반복 지식 오류: 'Is/Im/Ir 경로의 Annex IX Chapter III는 행정 조항' 주장 3회차(12-07·12-14 eu 계열) — MDR 52(7) 원문은 Chapters I & III 명시 → 사실표에 Is/Im/Ir 경로 라인 추가 가치 있음
- **1점 1건(us-001) 예외 발동 — ingest 승인 대기** · §7 트리거 2건(§16.4 비존재·eSTAR 오개념) 정정 승인 대기
- 효과 판정 확정: ① De Novo 종결 ✅ ② QMSR 잔존 1건(보류) · RA-01~RA-35 보류
