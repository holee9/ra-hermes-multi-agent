# KB Eval Checklists - 2026-12-07

This folder stores human review checksheets generated from the current RA knowledge base.
Checked boxes are kept in git as audit history and can later be converted into Honcho `score_given` feedback.

- Iterations: 1
- Cases per agent per iteration: 5
- Expected total cases: 15
- Latest generation mode: random

Files:

- [Iteration 01](iteration-01.md)

## 운영 가드 사전 판정 (2026-12-07)
**Yellow 0/15** — 캡처 15/15 OK, MFMF 0건, C3 린트 0건(첫 완전 클린). 12-03~06 공백(승인 처리·주말) 후 재개.

## 가채점 결과 (2026-12-07) — 세션 1차 (v4 6회차, shadow 13차 대기)
- **3점 9 · 2점 1 · 1점 5** (1점 최다 — us 4건 전부 심각 인용 계열)

## 효과 판정 (세션 1차 기준)
- ✅ **KB 정정 2건 소멸 확인** — kr-001이 수정본 소스(KGMP_QMSR 문서)를 사용하면서 '524B PCCP'·'62304 §8.1' 0건(전수 grep). 12-03 정정 효과 실증
- ✅ **'PMRF' 소멸(1회차)** — 12-02 신규 계열 2건 후 0건. 재발 시 §7 트리거
- 🔄 **RA-01~RA-20 소멸 판정 보류** — 해당 소스(사이버 가이드라인) 이번 회차 미출현
- ❌ **KR 3점 연속 깨짐** — kr-001 2점(QMSR 잔존 1건). 등급·조문 SOUL 라인 자체는 5건 전서 정상 작동

## 🔴 재발 계열 — §7 트리거 2건 충족(다음 회차 전 SOUL/참조표 대조 필요)
1. **De Novo 오인용 3건 변형 재발**(us-001 §814.2(b)(6)·us-004 §860.14·us-005 §814.2(d)) — 실제: FD&C §513(f)(2)·21 CFR Part 860 Subpart D(§§860.200~260, 86 FR 54847). 계열 3회차(11-16 §812.2 → 12-02 §814.92 → 12-07 3변형). us-002는 'Part 860' 정확(회복 사례) → **ra-us SOUL 참조표 De Novo 라인 추가 후보**
2. **QMSR 제거조항 잔존 재발 3건**(us-003 §820.75·us-004 §820.120·kr-001 §820.30) — 12-02 소멸 판정 후 1회차 재발. 전환 서술 없이 폐지 조항을 현행 근거로 인용 → **ra-us·ra-kr SOUL '폐지 조항 인용 금지→현행 ISO 조항 표기' positive 라인 후보**
- §807.92 오인용 9회차+ 계열 지속(us-001·003·005 — 분류·내용요건이 아닌 Summary 조항) — 참조표 후보 누적

## 기타 관찰
- (KB 현행성) MD-process 의료기기 제조·품질관리 기준의 '고시 제2025-22호' ↔ 2026-07-01 개편(고시 2026-46·47) 시점 차 — 원본 갱신 후보
- (kr-003) '디지털의료제품법 §25 (PMS)' 라벨 — 제25조가 면제·대체 조항으로 쓰이는 사례와 불일치 가능(경미·소스 밖)
- 미세: 'IEC 14971' 표기(eu-003)·SOP 예시 식별자(us-002)·사이버 행 표준 배치 혼잡(eu-005)

## 최종 결과 (2026-12-07) — shadow 13차 이의 심사 반영
- **3점 5 · 2점 6 · 1점 4** (세션 1차 3점 9·2점 1·1점 5 → 수용 하향 5[us-002·eu-002·eu-005·kr-003·kr-005]·기각 5[us-003 상향 저지·eu-001·eu-003·kr-002·kr-004]·합치 4·파싱실패 1[eu-004 — 세션 점수 유지])
- **✅ shadow 13차 v4 명문화 효과 판정 — 종결**: 수용률 0/8(12차) → 5/10(13차). 하향주장의 질이 '자기확인형·brevity 페널티'에서 '실질 결함'(eSTAR 오개념·§16.4 비존재·AI Act Annex III/Chapter III 오인용·§25 오결합·소스 미지원 결합)로 전환 — 12-03 주입(`ae334b0`) 효과 실증
- **1점 4건 예외 발동 — ingest 승인 대기**. 수용 5건 근거는 각 케이스 정정 노트 '[shadow 13차 수용]' 행 참조
- 🔴 §7 트리거 2건 확정(De Novo 오인용 3건 변형·QMSR 제거조항 잔존 3건) → ra-us·ra-kr SOUL 정정 제안 승인 대기
- 효과 판정 확정: KB 정정 2건 소멸 ✅ · 'PMRF' 소멸 ✅ · RA-01~RA-20 판정 보류(해당 소스 미출연) · KR 3점 연속은 깨짐(kr-001 2점 — 단 SOUL 등급·조문 라인 자체는 5건 전서 정상)
