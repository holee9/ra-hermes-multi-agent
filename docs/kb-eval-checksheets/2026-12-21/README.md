# KB Eval Checklists - 2026-12-21

This folder stores human review checksheets generated from the current RA knowledge base.
Checked boxes are kept in git as audit history and can later be converted into Honcho `score_given` feedback.

- Iterations: 1
- Cases per agent per iteration: 5
- Expected total cases: 15
- Latest generation mode: random

Files:

- [Iteration 01](iteration-01.md)

## 운영 가드 사전 판정 (2026-12-21)
**Yellow 0/15** — 캡처 15/15 OK, C3 린트 1건(eu-001 — **이번엔 실결함**: IIb를 52(3)로 오배치 포착), MFMF 0건.

## 가채점 결과 (2026-12-21) — 세션 1차 (v4 11회차, shadow 18차 대기)
- **3점 12 · 2점 3 · 1점 0** — 3회 연속 무예외, 3점 12는 종합 최다(12-18과 타이)

## 효과 판정 (세션 1차 기준) — 보류 3건 전부 소멸
- ✅ **QMSR 폐지조항 잔존 0건 — 종결** (12-18 키워드 트리거 즉효: §820.30/§820.180 전부 '(now ISO 13485 §…)' 전환 표기, 설계관리=§7.3 전건 정확). 페르소나-시딩 수명주기 13번째 사례
- ✅ **GSPR §20 정확 사용**(eu-003 '§20 Mechanical risks') — 12-18 오배치 1회차 소멸
- ✅ **무근거 기한형 0건** — '48시간' 계열 미재발
- ✅ 종결 유지: '510(k) supplement'(us-002 'not a supplement' SOUL 원문 반영까지 관측)·제13조·시행령 날짜

## 신규 결함(1회차)
- 'Art. 52(3)로 IIb 오배치'(eu-001 — C3 린트 포착, 사실표 52(4)=IIb에도)
- 'IEC 60601-2-54 §16.1-16.2'(eu-004 — GSPR 하위조항을 IEC 규격 조항으로 오결합)
- 'Annex IX 유일 경로' 과잉 단정(eu-005)·'MDR Article 57/58'(EUDAMED 확립 표기와 불일치, eu-005)
- (미세) 'Device Management Report'(us-005 MDR 오칭)·ISO 27001 A.9/A.12 2013판(kr-004)

## 최종 결과 (2026-12-21) — shadow 18차 이의 심사 반영
- **3점 4 · 2점 11 · 1점 0** (세션 1차 3점 12·2점 3·1점 0 → 수용 하향 8·기각 3[us-002·eu-002·kr-005 — SOUL 앵커 선례]·합치 4·파싱실패 0)
- **1점 0 — 3회 연속 무예외, 자동 ingest 15건**
- 효과 판정 확정: ✅ QMSR 폐지조항 종결(키워드 트리거 즉효 — 페르소나-시딩 13번째) · ✅ §20 정상 사용 · ✅ 무근거 기한 0건
- **🔴 SOUL 오류 발견(us-005 경유)**: ra-us SOUL 'internal audit / management review → ISO 13485 §9.2/§9.3' — ISO 13485:2016에 조항 9 없음(내부감사=§8.2.4·경영검토=§5.6). 12-09 QMSR 확장 때 ISO 9001 번호 체계를 잘못 이식 — 정정 필요
- shadow 18차 관찰: 수용 8/11(최다) — PCCP 구조·RA 번호 창작·GSPR 오배치 등 실질 결함 다수. C3 린트가 실결함(IIb→52(3)) 포착
