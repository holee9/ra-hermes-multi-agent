# KB Eval Checklists - 2026-12-18

This folder stores human review checksheets generated from the current RA knowledge base.
Checked boxes are kept in git as audit history and can later be converted into Honcho `score_given` feedback.

- Iterations: 1
- Cases per agent per iteration: 5
- Expected total cases: 15
- Latest generation mode: random

Files:

- [Iteration 01](iteration-01.md)

## 운영 가드 사전 판정 (2026-12-18)
**Yellow 0/15** — 캡처 15/15 OK, C3 린트 0건, MFMF 표기 1건(kr-003 'MFMFDS' — 부수 계열).

## 가채점 결과 (2026-12-18) — 세션 1차 (v4 10회차, shadow 17차 대기)
- **3점 12 · 2점 3 · 1점 0** — 2회 연속 무예외, 3점 12는 시스템 가동 후 최다

## 효과 판정 (세션 1차 기준)
- ✅ **'510(k) supplement' 0건 — 종결** (12-16 단어 자체 금지 강화 라인 즉효 — 'supplemental study/justification' 등 일반 영어 용법만 10건, 경로 오용 0)
- ✅ 제13조 pinpoint 0건·'시행령 2025-01-10' 0건 — 1회차 소멸
- ❌ **QMSR 폐지조항 잔존 증가**: us-004 집중 재발(§820.30 현행 인용 3곡 + 설계관리=§7.5 오매핑 2곡) — SOUL 명시적 리스트 존재에도 12-16 1건→12-18 5곡. §7 재트리거(라인 강화 후보)
- ⚠️ GSPR §20 오배치 1건(eu-001 — 전기안전/EMC를 §20에 — 12-14 사실표 위반 첫 사례)
- ⚠️ kr-004 '사이버사고 48시간 MFDS 보고' 소스 미지원 기한 단정(무근거 수치)

## 기타 관찰
- 긍정: §807.87/§807.92 올바른 분할(us-005)·'ISO 14971 Amd 1:2024' 개정판 표기(us-003)·ra-eu SOUL 원문('16.1-16.3 only') 인용(eu-002)·Abbreviated/Special 510(k) 구분(us-002)
- MFMFDS 표기 1건(부수)

## 최종 결과 (2026-12-18) — shadow 17차 이의 심사 반영
- **3점 10 · 2점 5 · 1점 0** (세션 1차 3점 12·2점 3·1점 0 → 수용 하향 2[us-001 GUDID 30일 기한 무근거·us-002 Abbreviated 510(k) 오개념]·기각 6[us-005·eu-003·eu-004·eu-005·kr-001·kr-005]·합치 7·파싱실패 0)
- **1점 0 — 2회 연속 무예외, 자동 ingest 15건**
- 효과 판정 확정: ✅ '510(k) supplement' 종결 · ✅ 제13조·시행령 날짜 소멸 · ❌ QMSR 잔존 증가(us-004 5곡) — §7 재트리거
- shadow 17차 관찰: 수용 2/8 — 지속 억제(13차 이후 5/10→1/5→1/7→4/8→2/8). **shadow 지식 오류 신규: 'Rule 17=방사선 영상' 주장**(기각 — 우리 SOUL 검증값 Rule 17=조직·세포와 모순) — 사실표 Rule 17 라인 추가 가치
- §7 후보: QMSR 라인 강화(§820.30/설계관리=§7.3 키워드 트리거형) — 승인 대기
