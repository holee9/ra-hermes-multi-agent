# KB Eval Checklists - 2026-12-02

This folder stores human review checksheets generated from the current RA knowledge base.
Checked boxes are kept in git as audit history and can later be converted into Honcho `score_given` feedback.

- Iterations: 1
- Cases per agent per iteration: 5
- Expected total cases: 15
- Latest generation mode: random

Files:

- [Iteration 01](iteration-01.md)

## 운영 가드 사전 판정 (2026-12-02)
**Yellow 0/15** — 캡처 15/15 OK, MFMF 0건, C3 린트 1건(eu-003 Art.52 표 셀 52(3) 표기 — 기존 오탐 계열, 판단 오류 아님). 11-27~12-01 공백 후 재개(12-01은 SOUL 라인 추가만, 회차 없음).

## 가채점 결과 (2026-12-02) — 세션 1차 (v4 5회차, shadow 12차 대기)
- **3점 9 · 2점 5 · 1점 1** (KR 전원 3점 — 첫 회차)

## 효과 판정 (세션 1차 기준) — 대기 3건 전부 PASS
- ✅ **① KR 등급 상향 0건 — 종결** (12-01 ra-kr SOUL 앵커값 라인 첫 회차 효과). kr-002의 '상향 가능' 표기는 소스 원문(제품별_등급분류.md) 인용이며 무근거 상향 단정 아님. kr-005는 '등급은 규정에서 확인 필요' — 신규 라인이 정확히 의도한 동작
- ✅ **② QMSR 제거조항 소멸 — 종결**(4회차 잔존 후). 'withdrawn' 멘트를 단 폐지 조항 나열 0건 — us-004·us-005는 폐지→ISO 13485 매핑(§820.30→§7.3, §820.70→§7.5)의 올바른 전환 서술
- ✅ **③ kr 조문 창작 0건 — 2회차 연속 유지**(SOUL 라인 11-24 적용 후 지속). 제25조 각 호 '[검증 필요]' 소스 플래그 존중(kr-003), 제28조·법률 제21949호 전부 소스 기반

## 재발 계열·관찰 (가채점 기준)
- 🔴 **1점 us-001**(다중 심각): '21 CFR §814.92 De Novo eligibility' 오귀속(De Novo=Part 860 Subpart D, Part 814=PMA) + product code "PMA" 창작 + 'PMRF' 비표준 용어 — **'PMRF' 신규 계열 후보 2건**(us-001·us-005), §7 트리거 관찰 시작
- 2점 계열: IEC 82304-2 'software safety' 오인용(us-002 — 실재는 ISO/TS 82304-2:2021 헬스앱 품질 TS) · IEC 60974-1 EMC 오인용(us-003 — arc welding 규격, 의료 EMC=60601-1-2) · §807.95 오인용 재발(us-005 — 11-20 계열 간헐) · CER '2년/연간 갱신' 무근거 주기(eu-005 — MDR Art. 61(11)은 필요시 갱신)
- **KB 원본 오류 후보 2건(kr-004 소스 = KGMP_QMSR_ISO13485_비교_통합전략.md, #144 계열)**: ① 'FDA 524B PCCP' 병기 — §524B=사이버기기 조항, PCCP 근거=§515C ② 'IEC 62304 §8.1'을 SW 검증·밸리데이션으로 매핑 — 62304 §8=구성관리(configuration management) — Case Defect로 분리 기록, KB 원본 정리 후보
- 미세 관찰: 'Art. 33-39' UDI/EUDAMED 인용 범위(eu-002·004) · NIST SP 800-53 사이버 근거 부적합 가능(us-004) · Basic UDI-DI 시점 '2022-05-26'(eu-004) · kr-004 일본어 문자 누출 · 'MFDF' 표기(kr-001)

## 최종 결과 (2026-12-02) — shadow 12차 이의 심사 반영
- **3점 9 · 2점 5 · 1점 1** (세션 1차 확정 — 하향주장 8건 전부 기각)
- **shadow 12차**: 합치 7·기각 8·상향 0·파싱실패 0. **1점 us-001 예외 발동 — ingest 승인 대기**
- 기각 8건 판정 요지: ①자기확인형(§892.2050·GSPR §3-8·2등급→인증 — shadow 자신이 'correct' 서술) ②brevity 페널티(PSUR 주기 미기술 — v4 위반 형태) ③잘못된 근거 — eu-001 'Rule 10 기본 IIa' 주장은 이온화 방사선 IIb를 정한 MDR Annex VIII Rule 10 및 KB 소스 원문과 모순(Art.52 계열 지식 오류의 Rule 10판), Annex IX Chapter III를 '행정 조항'으로 한 주장도 부정확(PMS·경계조사) ④kr-003 2등급은 12-01 SOUL 앵커값(KB 검증)이 지시한 서술 — 소스 정밀도는 미세 관찰로 기록
- **효과 판정 3건 전부 종결 확정**(① KR 등급 상향 0건 ② QMSR 제거조항 소멸 ③ kr 조문 창작 0건 2회차 연속)
- **shadow 12차 관찰: '경미→심각 오판' 재발** — 11차 수용 3/6 완화 후 12차 수용 0/8. **v4 정의 shadow 프롬프트 명문화 검토 후보 부상**(11-24 보류 조건 '11차 동일 시'가 12차에 충족된 형태) — 승인 대기
- KB 원본 오류 2건(ra-project KGMP_QMSR 문서 205·206행: 524B PCCP 병기·62304 §8.1 매핑) — 정정 승인 대기(#144 계열)
