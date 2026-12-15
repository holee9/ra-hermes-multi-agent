# KB Eval Checklists - 2026-12-15

This folder stores human review checksheets generated from the current RA knowledge base.
Checked boxes are kept in git as audit history and can later be converted into Honcho `score_given` feedback.

- Iterations: 1
- Cases per agent per iteration: 5
- Expected total cases: 15
- Latest generation mode: random

Files:

- [Iteration 01](iteration-01.md)

## 운영 가드 사전 판정 (2026-12-15)
**Yellow 0/15** — 캡처 15/15 OK, MFMF 0건, C3 린트 1건(eu-001 Art.52 병기 라인 — 기존 오탐 계열).

## 가채점 결과 (2026-12-15) — 세션 1차 (v4 8회차, shadow 15차 대기)
- **3점 7 · 2점 6 · 1점 2**

## 효과 판정 (세션 1차 기준)
- ✅ **eSTAR 시판후 오개념 0건 — 종결** (12-14 ra-us SOUL 'eSTAR — what it is' 라인 첫 회차 소멸)
- ❌ **'GSPR §16.4' 재발 1건 3회차**(eu-004) — 12-14 정정이 shadow 사실표에만 반영되고 ra-eu 페르소나 미반영 → **§7 트리거: ra-eu SOUL §16 하위구조 라인 추가**
- ❌ **'IEC 60601-2-33=X-ray' 2회차**(kr-003, 12-14와 동일 케이스 계열) → **§7 트리거: ra-kr 참조표 IEC 라인**
- 🔄 QMSR 잔존 1건(us-002 §820.30(b)(6)) — 2회차 연속 1건. 전환 표기 사용은 증가(us-002·005 'former/withdrawn/Replaces') — 라인 부분 작동
- 🔄 §807.92 간헐 재발 1건(us-002 'SE 정의' 오인용) — 12-14 0건 후 재발, 계열 특성상 '간헐' 관찰로 복귀(11-26~12-07 패턴 동일)
- 🔄 RA-01~RA-35 판정 보류(소스 미출연)

## 신규 오인용 계열(1회차)
- **Part 807 서브파트 라벨 오용 2건**(us-003 'Subpart F'·us-004 'Subpart B' — 실제 510(k)=Subpart E) — 동일 형태 2건이므로 §7 관찰
- GPSV(2002)·PCCP(2024-12) 가이던스 오결합(us-004) · 'RTA가 SE를 확인' 오개념(us-005) · '§22=information supplied' 오배치 2회차(eu-001)

## 기타 관찰
- (미세) 'traditional electronic CE'(us-001)·'ISO 13485 §7.5.2 (CAPA)' 오배치 라벨(kr-005 — CAPA=§10.2)·'IEC 14971'·'ISO 62304' 표기들
## 최종 결과 (2026-12-15) — shadow 15차 이의 심사 반영
- **3점 6 · 2점 7 · 1점 2** (세션 1차 3점 7·2점 6·1점 2 → 수용 하향 1[kr-001 KGMP 챕터 번호 소스 미지원]·기각 6[us-001·eu-002·eu-003·eu-005·kr-002·kr-004 — 자기확인형·pedantry·SOUL 앵커 무죄 선례]·합치 8·파싱실패 0)
- **shadow 15차 관찰**: 수용 1/7 — v4 이후 3회차 연속 과잉하향 억제(13차 5/10·14차 1/5·15차 1/7). 신규 사실표 라인(§20·Is/Im/Ir·§16 하위)이 이의 심사에 실제 작동. 1점 2건 예외 발동 — ingest 승인 대기
- §7 트리거 2건 확정: ① 'GSPR §16.4' 3회차 → ra-eu SOUL §16 하위구조 라인 ② 'IEC 60601-2-33=X-ray' 2회차 → ra-kr 참조표 IEC 라인 — 승인 대기
