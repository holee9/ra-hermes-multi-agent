# KB Eval Checksheet - 2026-12-14 Iteration 01

Reviewer workflow:

1. Check exactly one score per case.
2. Mark the fast checks that are true.
3. Add a correction note only when score is 1 or the issue is not obvious from the boxes.
4. Commit the checked Markdown. Ingest runs separately and defaults to dry-run.

Total cases: 15

## ra_us

### kb-eval-20261214-it01-ra_us-001

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_us-001", "iteration": 1, "matched_keywords": ["FDA", "510k"], "profile_id": "ra-us", "scenario_id": "1945a69f002ef4f5", "source": "github:holee9/ra-project/05_전문가교육/Week03_FDA_510k_상세.md", "source_hash": "fb38dba1c457918e230b2e38430da06a9aba19617c6deec5127fb384d53d31ab"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `1945a69f002ef4f5`
- Source: `github:holee9/ra-project/05_전문가교육/Week03_FDA_510k_상세.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/05_%EC%A0%84%EB%AC%B8%EA%B0%80%EA%B5%90%EC%9C%A1/Week03_FDA_510k_%EC%83%81%EC%84%B8.md)
- Source hash: `fb38dba1c457918e230b2e38430da06a9aba19617c6deec5127fb384d53d31ab`
- Focus: 510(k) predicate strategy
- Matched keywords: FDA, 510k

**Source Summary**

- 문서 요약: `Week03_FDA_510k_상세.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: ## 11. 평가 기준 | 평가 항목 | 배점 | 기준 | |-----------|------|------| | 510(k) 유형 3가지 구분 | 20점 | Traditional/Abbreviated/Special 조건·차이 정확 설명 | | SE 5단계 적용 | 30점 | 가상 제품 시나리오에서 NSE/SE 판정 근거 도출 | | eSTAR 핵심 섹션 식별 | 20점 | 자사 X-ray 제품에 필요한 섹션 완성 나열 | | 3지역 비교 | 15점 | FDA/MFDS/MDR 핵심 차이 3가지 이상 기술 | | 21 CFR 1020 요건 | 15점 | 적용 조항 및 핵심 수치 요건 정확 기술 | **합격 기준**: 70점 이상 / 과...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `510(k) predicate strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `510(k) predicate strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - predicate 선정, IFU 범위, 기술적 차이, substantial equivalence를 입증할 data 필요성을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **510(k) Substantial Equivalence Strategy for X‑ray Imaging Device**

---

### 1. Classification & Submission Route  
| Item | Determination |
|------|---------------|
| **Regulatory panel** | Radiology / imaging devices → **21 CFR Part 892** (imaging‑device classification). |
| **Class** | Most diagnostic X‑ray systems are **Class II** (special controls) – confirm exact product type against the FDA device classification database; if the specific model is not listed, a **Class III** determination may be required. |
| **510(k) pathway** | Choose among Traditional, Abbreviated or Special 510(k). The evaluation criteria in source [1] allocate points for “Traditional/Abbreviated/Special 조건·차이 정확 설명”, so the draft should prepare arguments for all three to allow selection of the most efficient route. |
| **Regulatory citations** | *21 CFR Part 892* (device panel); *21 CFR Part 807* (premarket notification). |

---

### 2. Predicate Selection & SE Decision Flow  
The five‑step decision tree from the FDA 2014 Guidance (Appendix A) is reproduced in source [2] and provides the logical gate for SE vs. NSE:

| DP | Question | Possible outcome |
|----|----------|------------------|
| **DP1** | Is the predicate a legally marketed device? | No → **NSE** (De Novo or PMA). |
| **DP2** | Does the intended use match? | No → **NSE**. |
| **DP3** | Are technological characteristics identical? | Yes → proceed to DP5; No → go to DP4. |
| **DP4** | Do differing tech features raise new safety/effectiveness questions? | Yes → **NSE**; No → DP5. |
| **DP5** | Does the performance data demonstrate at least parity with the predicate? | Yes → **SE (clearance possible)**; No → **NSE**. |

*Citation*: FDA 2014 Guidance, Appendix A – decision points DP1–DP5 (no docket number supplied – verify separately).

---

### 3. Required Evidence Package  

| Evidence Category | Typical contents for an X‑ray system | Notes / Gaps |
|-------------------|----------------------------------------|--------------|
| **Predicate comparison table** | Device name, registration number, cleared indication, technology, performance specs; side‑by‑side with the new device. | Predicate must be a legally marketed 510(k) device (see DP1). |
| **Intended use statement** | Precise clinical indications, patient population, anatomical site, imaging modality. Must match or be a subset of predicate (DP2). | Verify exact wording against selected predicate. |
| **Technological characteristics** | X‑ray tube voltage/current range, detector type, image processing algorithms, shielding, ergonomics. Demonstrate either identity (DP3) or explain differences that do not raise new safety questions (DP4). | Document any novel features; plan for PCCP if AI/ML is involved. |
| **Performance data** | • **Bench‑testing:** output voltage stability, focal spot size, dose measurements (mGy), spatial resolution (MTF), uniformity.<br>• **Software validation** (if digital processing): IEC 62304‑based verification & validation reports.<br>• **Non‑clinical safety:** electromagnetic compatibility (IEC 60601‑1‑2), radiation safety (IEC 61557‑2).<br>• **Clinical or simulated studies** demonstrating non‑inferiority to predicate. | Must meet DP5 requirement; quantitative acceptance criteria should be referenced from the predicate’s Summary of Safety and Effectiveness Data (SSED). |
| **Labeling & UDI** | Full labeling per 21 CFR Part 801 Subpart B (§801.20+); device label must contain a UDI formatted per 21 CFR Part 830; instructions for use, warnings, contraindications. | Source [1] flags “21 CFR 1020” – ensure advertising claims comply (see citation below). |
| **Risk Management** | ISO 14971:2019 risk analysis file, hazard identification, mitigations, residual risk assessment; incorporation of special controls for X‑ray devices (e.g., dose limits). | Risk controls must be traceable to design inputs and verification activities. |
| **Software Documentation (if applicable)** | Software description, architecture diagram, validation plan/report, algorithm change control plan (Predetermined Change Control Plan – PCCP) where relevant. | No explicit software mention in source; include if digital processing is part of the system. |

*Framework citations*: ISO 14971:2019 (risk management); IEC 62304 (software life‑cycle); IEC 60601‑1 (general safety); IEC 61557‑2 (radiation safety).  

*Regulatory citation*: 21 CFR Part 1020 (advertising & promotion requirements) – mentioned in source [1] (“21 CFR 1020 요건”).

---

### 4. Identified Gaps / Missing Information  

| Gap | Impact on SE determination |
|-----|-----------------------------|
| **Predicate registration number** – not supplied in source; needed to verify legal marketing status (DP1). |
| **Exact intended use comparison** – source provides only a generic “X‑ray 제품” description; a detailed statement is required. |
| **Technological differences** – any novel detector or AI‑based processing must be documented and justified against DP4 criteria. |
| **Performance acceptance criteria** – quantitative targets (e.g., maximum dose, resolution) are not listed; must be derived from predicate or special controls. |
| **Risk analysis documentation** – no evidence of ISO 14971 file referenced; required for submission completeness. |
| **Labeling draft & UDI plan** – only a reference to 21 CFR 1020; full labeling package still needed. |

These gaps trigger the “human‑escalation” actions described in Section 7.

---

### 5. Risk Management Controls (high‑level)  

1. **Hazard Identification** – list radiation exposure, electrical shock, mechanical injury, software error.  
2. **Risk Control Measures** – shielding design, interlocks, dose monitoring, fault‑tolerant software architecture, user training.  
3. **Verification of Controls** – bench tests (dose measurements), IEC 60601‑1 compliance testing, software verification per IEC 62304.  
4. **Residual Risk Evaluation** – compare to accepted risk level for predicate devices; document justification in the 510(k) summary.  

*Citation*: ISO 14971:2019 (risk management process); special controls for X‑ray systems listed in FDA’s classification regulation (Part 892). No specific CFR section is provided in source – “no specific identifier found in source — verify separately”.

---

### 6. Citations Summary  

| Category | Reference |
|----------|-----------|
| **Regulatory panel & class** | 21 CFR Part 892 (imaging devices) |
| **Premarket notification** | 21 CFR Part 807 |
| **Advertising/Promotion requirement** | 21 CFR Part 1020 (source [1]) |
| **SE decision flow** | FDA 2014 Guidance, Appendix A – DP1–DP5 (source [2]; no docket number supplied) |
| **Risk management standard** | ISO 14971:2019 |
| **Software life‑cycle** | IEC 62304 2006+A1:2015 |
| **Electrical safety & EMC** | IEC 60601‑1 2005+A1:2012+A2:2020; IEC 60601‑1‑2 (EMC) |
| **Radiation safety** | IEC 61557‑2 (X‑ray equipment) |

---

### 7. Human‑Escalation Triggers  

| Trigger | Reason & Required Action |
|---------|---------------------------|
| **Predicate not legally marketed** (DP1 = “No”) | Escalate to senior RA to consider **De Novo** submission under **21 CFR Part 860 / Subpart D** or a **PMA**. |
| **Intended use mismatch** (DP2 = “No”) | Prompt senior review; may require substantial redesign of indications or a new predicate search. |
| **Technological differences raise safety questions** (DP4 = “Yes”) | Initiate risk‑assessment deep dive; involve engineering and clinical experts; consider De Novo route. |
| **Performance data insufficient to meet or exceed predicate** (DP5 = “No”) | Escalate for additional bench/clinical testing plan; potentially redesign of hardware/software. |
| **Missing labeling/U​DI compliance** | Flag to regulatory affairs lead for label drafting and GUDID submission per 21 CFR Part 830 & Part 801. |
| **Incomplete risk management file** | Require completion before filing; involve quality assurance leadership. |
| **Unresolved gaps in evidence matrix (e.g., no predicate ID, missing acceptance criteria)** | Compile a “Missing Information” list and route to project manager for resource allocation. |

When any of the above triggers fire, the RA team should notify the **Project Lead** and **Quality System Manager**, document the issue in the project risk register, and schedule an expedited review meeting.

---

### 8. Peer‑Review Prompt  

> *Colleague, please challenge the following assumptions:*  
> 1. The selected X‑ray system truly falls under **Class II** in **21 CFR Part 892** – confirm against the FDA classification database.  
> 2. All applicable special controls have been captured; are there any additional performance standards (e.g., AAMI, ASTM) that should be cited?  
> 3. The evidence matrix addresses every decision point of the DP1‑DP5 flow – identify any missing data types or analyses.  
> 4. Risk management references ISO 14971:2019 only; verify whether any FDA‐specific risk controls for radiological devices are required beyond the standard.

Please provide feedback on potential jurisdictional gaps (e.g., differences between FDA and MFDS/MDR that may affect international submissions) and suggest additional predicate candidates if the current choice is ambiguous.

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [ ] Score 2 - usable with minor correction
- [x] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [ ] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> 다중 심각 결함 → 1점: ① '21 CFR Part 1020 (advertising & promotion requirements)' 오인용 — Part 1020은 전리방사선 방출제품 성능표준(방사선 안전·선량 수치, 소스의 '수치 요건' 평가항목과 정합)이며 광고 규정이 아님 ② 'IEC 61557-2 (radiation safety/X-ray equipment)' 오인용 — 61557은 저압배전 설비 절연측정 계열, X-ray 장비 안전은 IEC 60601-2-54 ③ (경계) 510(k) predicate에 'SSED' 오귀속 — PMA 문서 개념. DP1~5 소스 반영·Part 892/807·De Novo Part 860/Subpart D 정확

**Source Excerpts**

1. Chunk `1061195424067242245`

> ## 11. 평가 기준 | 평가 항목 | 배점 | 기준 | |-----------|------|------| | 510(k) 유형 3가지 구분 | 20점 | Traditional/Abbreviated/Special 조건·차이 정확 설명 | | SE 5단계 적용 | 30점 | 가상 제품 시나리오에서 NSE/SE 판정 근거 도출 | | eSTAR 핵심 섹션 식별 | 20점 | 자사 X-ray 제품에 필요한 섹션 완성 나열 | | 3지역 비교 | 15점 | FDA/MFDS/MDR 핵심 차이 3가지 이상 기술 | | 21 CFR 1020 요건 | 15점 | 적용 조항 및 핵심 수치 요건 정확 기술 | **합격 기준**: 70점 이상 / 과제 3-2 SE 비교표 제출 필수 ---

2. Chunk `1072507187378217632`

> ### 4.1 SE 5단계 Decision Point (FDA 2014 Guidance Appendix A) ``` DP1. Predicate이 Legally Marketed Device인가? │ No → NSE (De Novo 또는 PMA) │ Yes ↓ DP2. 동일한 Intended Use인가? │ No → NSE │ Yes ↓ DP3. 동일한 Technological Characteristics인가? │ Yes → DP5 │ No ↓ DP4. 다른 기술특성이 Different Questions of Safety & Effectiveness를 제기하는가? │ Yes → NSE │ No ↓ DP5. 성능 데이터가 새 장치 ≥ Predicate 수준임을 입증하는가? │ Yes → SE (Clearance 가능) │ No → NSE ```

### kb-eval-20261214-it01-ra_us-002

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_us-002", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "35ee572ccd24e9a8", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/FDA_임상데이터_필요판단_기준.md", "source_hash": "36bd116935f14eabbb867a3aeb97bd412eb5fde54252dad2ed0af45a4b2adb4e"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `35ee572ccd24e9a8`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/FDA_임상데이터_필요판단_기준.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/FDA_%EC%9E%84%EC%83%81%EB%8D%B0%EC%9D%B4%ED%84%B0_%ED%95%84%EC%9A%94%ED%8C%90%EB%8B%A8_%EA%B8%B0%EC%A4%80.md)
- Source hash: `36bd116935f14eabbb867a3aeb97bd412eb5fde54252dad2ed0af45a4b2adb4e`
- Focus: 510(k) predicate strategy
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `FDA_임상데이터_필요판단_기준.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: > 최종 갱신: 2026-05-19 (자동보강 #53) > 근거: https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/premarket-notification-510k | https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/de-novo-classification-request | https://www.fda.gov/medical-devices/premarket-approval-...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `510(k) predicate strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `510(k) predicate strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - predicate 선정, IFU 범위, 기술적 차이, substantial equivalence를 입증할 data 필요성을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – 510(k) Predicate Strategy**

---

### Bottom‑Line Recommendation  
*If a legally marketed predicate device can be identified that is substantially equivalent (SE) in intended use, technology and performance, pursue a **Premarket Notification (510(k))**. Should no appropriate predicate exist, prepare for a **De Novo** request; only consider **PMA** if the device is Class III or requires mandatory clinical data.*

---

## 1. Classification & Submission Route  

| Decision point | Recommended pathway | Regulatory basis (framework) |
|---|---|---|
| Device class (I–II, typical imaging/diagnostic equipment) | 510(k) – SE required | FD&C Act §510(k); **21 CFR §807** (premarket notification) |
| No suitable predicate | De Novo classification | FD&C Act §513(f)(2); **21 CFR §860** Subpart D (De Novo) |
| Class III or high‑risk device with mandatory clinical data | PMA | FD&C Act §515; **21 CFR §814** (premarket approval) |

*Source: Table “경로별 규제 근거 요약” – legal bases for 510(k), De Novo, PMA.*  

---

## 2. Evidence Required for a 510(k)

| Evidence type | Requirement level | Typical contents |
|---|---|---|
| **Device description & labeling** | Mandatory (SE comparison) | Indications, contraindications, user interface, labeling per **21 CFR §801** |
| **Predicate identification** | Mandatory | 510(k) number, product code, intended use, technological characteristics |
| **Performance testing** (bench, animal, simulated-use) | Mandatory | Accuracy, precision, repeatability, safety; per device‑specific guidance (e.g., solid‑state X‑ray imaging guidance) |
| **Software validation** (if applicable) | Mandatory | IEC 62304‑based verification/validation plan; traceability matrix |
| **Risk management file** | Mandatory | ISO 14971:2019 risk analysis, mitigations, residual risk evaluation |
| **Sterilization & biocompatibility** (if applicable) | As needed | ISO 10993‑1:2018 data, sterilization validation per ISO 13485 §7.5 |
| **Clinical data** | Conditional – only if required to demonstrate SE *or* to resolve a ‘major difference’ | No specific identifier found in source – verify separately; see table note “임상데이터 | 조건부 (§3 참조)” |

*All non‑clinical testing must be conducted under the QMSR (effective 2026‑02) referencing ISO 13485:2016 controls (design, production, CAPA, records – **21 CFR §820.35** for record control).*

---

## 3. Missing Information Checklist (to finalize the 510(k))

| Item | Why needed | Status |
|---|---|---|
| Exact intended use statement | Drives predicate search & risk analysis | ☐ |
| Predicate device(s) with 510(k) numbers and product codes | Core of SE argument | ☐ |
| Device architecture diagram (hardware, software modules) | Supports technological comparison | ☐ |
| Bench‑test protocols & results (accuracy, safety) | Demonstrates performance equivalence | ☐ |
| Software documentation (IEC 62304 plan, verification matrix) | Required for any software component | ☐ |
| Risk Management Report (ISO 14971:2019) | FDA expects documented risk controls | ☐ |
| Labeling samples & UDI placement plan (**21 CFR §801.20** + **§830**) | Compliance with labeling & UDI rules | ☐ |
| Clinical data justification (if any) | To address “조건부” clinical‑data requirement | ☐ |

---

## 4. Risk Controls (minimum FDA‑expected package)

1. **Design Controls** – ISO 13485 §7.3 (design and development planning).  
2. **Process Validation** – ISO 13485 §7.5.6–7.5.7 for sterilization/critical processes.  
3. **Risk Management** – ISO 14971:2019; residual risk must be < acceptable level, documented in the 510(k) Summary.  
4. **Software Change Control** – Predetermined Change Control Plan (PCCP) if AI/ML updates are anticipated (FDA Guidance Dec 2024).  
5. **CAPA System** – ISO 13485 §10.2; supported by FDA‑specific record requirements (**21 CFR §820.35**).  

---

## 5. Human‑Escalation Triggers

| Situation | Action & Escalation |
|---|---|
| No appropriate predicate identified after exhaustive search (including international cleared devices) | Escalate to senior RA lead; initiate De Novo feasibility assessment. |
| FDA issues an **Additional Information (AI)** request exceeding 180 calendar days for response or requiring new clinical data | Pause submission; involve regulatory counsel & clinical team; consider alternative pathway (De Novo/PMA). |
| Significant design change that alters intended use, technology, or performance specifications after draft 510(k) finalization | Trigger **Predetermined Change Control Plan** review; seek senior approval before resubmission. |
| eSTAR reporting obligation applies (post‑2023‑10‑01) and the device is a “software as a medical device” with post‑market monitoring needs | Notify eSTAR compliance manager; ensure reporting schedule aligned with FDA guidance. |
| QMSR audit reveals non‑conformities in design or CAPA records that could affect submission integrity | Suspend submission; remediate gaps; senior quality leadership sign‑off required before re‑submission. |

---

### Peer Review Prompt  
*Please review the above predicate strategy, evidence matrix, and escalation triggers. Challenge any assumptions about the availability of a suitable 510(k) predicate, the completeness of required documentation, or potential jurisdictional gaps (e.g., UDI placement vs. labeling, De Novo timing). Highlight any missing regulatory citations that should be added.*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> eSTAR 시판후 오개념 재발(12-07 수용 계열 2회차): 'eSTAR reporting obligation … post-market monitoring needs / reporting schedule' — eSTAR는 전자제출 템플릿(제출 시점 의무)이며 시판후 보고 의무가 아님. 나머지 우수: De Novo='Part 860 Subpart D' 정확(SOUL 라인 작동), 멸균검증 ISO §7.5.6-7.5.7·CAPA §10.2 신규 QMSR 매핑 라인 정확 사용

**Source Excerpts**

1. Chunk `1031369836908836097`

> > 최종 갱신: 2026-05-19 (자동보강 #53) > 근거: https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/premarket-notification-510k | https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/de-novo-classification-request | https://www.fda.gov/medical-devices/premarket-approval-pma/pma-clinical-studies | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-submission-510ks-solid-state-x-ray-imaging-devices | https://www.fda.gov/media/171837/download # FDA 임상데이터 필요 판단 기준: 510(k) vs De Novo vs PMA

2. Chunk `1091338218782097995`

> ## 2. 경로별 규제 근거 요약 | 항목 | 510(k) | De Novo | PMA | |---|---|---|---| | 법적 근거 | FD&C Act §510(k), 21 CFR 807 | FD&C Act §513(f)(2), 21 CFR 860 | FD&C Act §515, 21 CFR 814 | | 대상 등급 | Class I·II (원칙), 일부 III | Class I·II (신규 기기) | Class III | | Predicate 필요 | 필수 | 불필요 | 불필요 | | 임상데이터 | 조건부 (§3 참조) | "if applicable" | 필수 | | FDA 심사 기간 | 90일 (목표) | 150 review days | 180일 (목표) | | 결과 | "Cleared" (SE 결정) | Grant (신규 분류 수립) | "Approved" | | eSTAR 의무 | 2023-10-01~ | 2025-10-01~ | 해당 없음 | | User Fee (FY2025) | 약 $22,171 | 약 $46,875 | 약 $438,330 | ---

### kb-eval-20261214-it01-ra_us-003

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_us-003", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "eb68072780da9b85", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/README.md", "source_hash": "1a3ae2d7b7033bdbe8b27463ab710e5ce46c5752e3fab8f92a3045d3be751c11"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `eb68072780da9b85`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/README.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/README.md)
- Source hash: `1a3ae2d7b7033bdbe8b27463ab710e5ce46c5752e3fab8f92a3045d3be751c11`
- Focus: 510(k) predicate strategy
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `README.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: ## eSTAR 섹션별 작성 가이드 (자동보강 시리즈) - [eSTAR_01_Device_Description_IFU](eSTAR_01_Device_Description_IFU.md) — Device Description / Indications for Use 작성 가이드 + 자사 3개 제품 적용 ## 제출 절차 개요 1. Predicate Device 조사 (FDA 510(k) Database) 2. Substantial Equivalence 비교표 작성 3. 510(k) Summary, 성능시험, 생체적합성, 전자파 등 섹션 준비 4. eSTAR 템플릿을 통한 전자 제출 5. FDA 심사 질의(AI: Additional Info...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `510(k) predicate strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `510(k) predicate strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - predicate 선정, IFU 범위, 기술적 차이, substantial equivalence를 입증할 data 필요성을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – 510(k) Substantial‑Equivalence Strategy**

---

### 1. Bottom‑line recommendation  
- **Primary pathway:** Traditional 510(k) pre‑market notification (21 CFR §807).  
- **Fallback pathways:**  
  *If no legally marketed predicate is identified* → prepare a De Novo request (21 CFR Part 860/Subpart D).  
  *If the device is a minor modification of an existing cleared product* → consider a Special 510(k) (per FDA guidance on limited‑risk modifications).

---

### 2. Device classification & applicable regulations  

| Determination | Guidance source |
|---------------|-----------------|
| **Identify Class** – Use intended use and technology to locate the correct FDA product code in the 510(k) Classification Database (21 CFR §862.1 for lab devices; §892 for imaging). | No specific identifier found in source — verify separately |
| **Imaging / radiology equipment** → Class II, regulated under **21 CFR Part 892** (e.g., §892.2050 for image‑management software). | Framework reference only |
| **Non‑imaging medical devices** → Apply the appropriate part (e.g., Part 862 for clinical chemistry) as dictated by product code. | Framework reference only |

*The source excerpt only outlines the generic workflow; it does not specify the device type, so classification must be confirmed once the intended use is defined.*

---

### 3. Evidence matrix required for a complete 510(k)

| Section (per FDA eSTAR template) | Typical content | Supporting standard / regulation |
|----------------------------------|----------------|-----------------------------------|
| **Device Description & Indications for Use (IFU)** | Detailed description, technology, materials, intended patient population, clinical setting. | 21 CFR §807.92; ISO 13485:2016 design input |
| **Labeling** | Label graphics, packaging, IFU excerpts. | 21 CFR Part 801 (label placement §801.20+) |
| **Substantial‑Equivalence Comparison Table** | Side‑by‑side comparison of device vs. predicate (indications, technology, performance). | No specific identifier found in source — verify separately |
| **Performance Testing** – Bench, electrical safety, EM/EMI, software validation (if applicable) | Test protocols & data per recognized consensus standards. | IEC 60601‑1‑2 (EMC); IEC 62304 (software life‑cycle) |
| **Biocompatibility** | ISO 10993‑1 risk assessment, extractable/leachable studies, cytotoxicity, sensitization, irritation as needed. | ISO 14971:2019 risk management; ISO 10993‑1:2018 |
| **Sterilization / Shelf‑life (if applicable)** | Validation of sterilization process and packaging stability. | ISO 13485:2016 production control |
| **U​DI** | UDI‑DI placement on label, submission to GUDID. | 21 CFR Part 801 §801.20+ (label); 21 CFR Part 830 §§830.20, §830.300‑§830.360 |
| **QMS evidence** | Certificate of ISO 13485 compliance; design control records (ISO 13485 §7.3). | Part 820 (QMSR) – refer to ISO 13485:2016 for the specific clauses (design controls, production, CAPA, etc.) |
| **Software Documentation (if software‑based)** | Software description, architecture diagram, verification & validation report, Predetermined Change Control Plan (PCCP) if AI/ML. | FDA Guidance “Predetermined Change Control Plan” Dec 2024 |

*All items above are derived from the generic checklist in the source (steps 3–4). No device‑specific identifiers were supplied; each should be verified against the actual product.*

---

### 4. Missing information that must be obtained before finalizing the submission  

| Item | Reason for need |
|------|-----------------|
| **Exact intended use statement** (clinical indication, patient population) | Drives classification & predicate search |
| **Device technology summary** (materials, energy source, software algorithms) | Required for SE comparison and risk analysis |
| **Proposed FDA product code(s)** or **identified predicate device(s)** with 510(k) numbers | Basis of substantial‑equivalence claim |
| **Risk Management File** (ISO 14971 hazard analysis, risk control measures) | Needed to justify safety & performance data |
> *No specific identifier found in source — verify separately for each missing element.*

---

### 5. Risk controls and management approach  

1. **Apply ISO 14971:2019** – Perform a full risk management process (hazard identification, risk evaluation, mitigation). Document in the “Risk Management Report”.  
2. **Design Controls** – Map to ISO 13485:2016 clauses:  
   * Design input/output (§7.3)  
   * Verification & validation (§7.5)  
   * Production and process controls (§7.5)  
   * CAPA (§10.2) – referenced via FDA §820.35 for record control |
3. **Predetermined Change Control Plan (PCCP)** – If the device includes AI/ML, develop a PCCP per FDA Dec‑2024 guidance; include anticipated algorithm updates and associated verification activities.  
4. **Labeling controls** – Ensure label content complies with 21 CFR §801.20+ and UDI placement per §801.20 and Part 830.  

---

### 6. Key regulatory citations (framework references)

| Regulation / Standard | Relevance |
|-----------------------|-----------|
| **21 CFR Part 807** – Premarket Notification (510(k)) | Submission pathway |
| **21 CFR Part 892** – Radiology & imaging devices (if applicable) | Classification of imaging systems |
| **21 CFR Part 801 Subpart B §801.20+** – Labeling & UDI on label | Label/UDI placement |
| **21 CFR Part 830 §§830.20, 830.300‑360** – UDI system & GUDID submission | Device identifier |
| **21 CFR Part 820 (QMSR)** – ISO 13485:2016 referenced clauses (design controls, production, CAPA) | Quality System evidence |
| **ISO 14971:2019** – Risk Management | Hazard analysis & mitigation |
| **ISO 10993‑1:2018** – Biocompatibility evaluation | Biological safety testing |
| **IEC 60601‑1‑2** – Electromagnetic compatibility (EMC) | EMI/EMC performance data |
| **IEC 62304 2006+A1:2015** – Software life‑cycle processes | Software validation & documentation |
| **FDA Guidance “Predetermined Change Control Plan” (Dec 2024)** – AI/ML change management | PCCP requirement |

*All citations are framework references and therefore stated as facts without a verification caveat.*

---

### 7. Human‑escalation triggers  

| Situation | Required action & escalation |
|-----------|------------------------------|
| **No appropriate predicate identified** after exhaustive search | Escalate to senior regulatory lead → prepare De Novo request (21 CFR Part 860/Subpart D). |
| **FDA issues an Additional Information (AI) request** that exceeds the original scope (e.g., new clinical data) | Senior RA must review, approve the response plan; response time limited to 180 calendar days. |
| **Risk analysis reveals a high‑severity hazard** that cannot be mitigated to acceptable level for Class II | Escalate to leadership; consider re‑classifying as Class III and filing a PMA (21 CFR Part 814). |
| **Biocompatibility or EMC test fails** to meet consensus standard limits | Pause submission, conduct root‑cause analysis, implement corrective actions, obtain senior sign‑off before resubmission. |
| **Significant software algorithm change after clearance** not covered by the PCCP | Initiate a supplemental 510(k) (if within scope) or a new 510(k) if outside; require senior RA approval. |

---

### 8. Reusable RA judgment (memory outcome)

> **When preparing a 510(k), start with an explicit intended‑use statement and predicate identification before assembling the eSTAR submission package.  Use the generic evidence checklist (device description, labeling, comparison table, performance testing, biocompatibility, UDI, QMS evidence) as a baseline; any missing element should trigger a “data gap” flag and be escalated to senior regulatory management.  If no predicate exists, the immediate fallback is a De Novo request under Part 860/Subpart D.  All risk controls must align with ISO 14971:2019 and ISO 13485:2016 (QMSR effective 2026‑02).**  

---

#### Peer‑review prompt  
*Please challenge the assumptions above, especially the classification inference without a defined device, the completeness of the evidence matrix for non‑imaging products, and any jurisdiction‑specific gaps (e.g., UDI labeling nuances, De Novo timing).*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> 'supplemental 510(k) (if within scope)' 비존재 경로 — 510(k)에는 supplement 개념이 없음(SOUL 'Document-name abbreviations' 섹션 명시 위반; 신규 510(k) 또는 Special 510(k)로 표기해야). 나머지 우수: De Novo Part 860/Subpart D ×3 정확. (미세) 'Verification & validation (§7.5)' — 설계 V&V는 ISO 13485 §7.3.6-7.3.7

**Source Excerpts**

1. Chunk `906877802391288013`

> ## eSTAR 섹션별 작성 가이드 (자동보강 시리즈) - [eSTAR_01_Device_Description_IFU](eSTAR_01_Device_Description_IFU.md) — Device Description / Indications for Use 작성 가이드 + 자사 3개 제품 적용

2. Chunk `534746203396750433`

> ## 제출 절차 개요 1. Predicate Device 조사 (FDA 510(k) Database) 2. Substantial Equivalence 비교표 작성 3. 510(k) Summary, 성능시험, 생체적합성, 전자파 등 섹션 준비 4. eSTAR 템플릿을 통한 전자 제출 5. FDA 심사 질의(AI: Additional Information) 대응

### kb-eval-20261214-it01-ra_us-004

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_us-004", "iteration": 1, "matched_keywords": ["FDA", "510k"], "profile_id": "ra-us", "scenario_id": "bab6a6f1fc2b7ab3", "source": "github:holee9/MD-process/01_법규_규제/03_미국_FDA/T-FDA510K-A1_Cover_Letter_템플릿.md", "source_hash": "27034e7259b482d0ed24713a8f35b4d9f41831499a0ac3e06bb99100802d0bf5"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `bab6a6f1fc2b7ab3`
- Source: `github:holee9/MD-process/01_법규_규제/03_미국_FDA/T-FDA510K-A1_Cover_Letter_템플릿.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/01_%EB%B2%95%EA%B7%9C_%EA%B7%9C%EC%A0%9C/03_%EB%AF%B8%EA%B5%AD_FDA/T-FDA510K-A1_Cover_Letter_%ED%85%9C%ED%94%8C%EB%A6%BF.md)
- Source hash: `27034e7259b482d0ed24713a8f35b4d9f41831499a0ac3e06bb99100802d0bf5`
- Focus: 510(k) predicate strategy
- Matched keywords: FDA, 510k

**Source Summary**

- 문서 요약: `T-FDA510K-A1_Cover_Letter_템플릿.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: ## 관련 문서 | 문서 | 연계 내용 | |------|-----------| | 13_규제평가_체크리스트/FDA_510k_RTA.md | FDA-510K-A1~A5 (Section A: Submission Coverage) | | 01_법규_규제/03_미국_FDA/T-FDA510K-B1_Device_Description_템플릿.md | Device Description (본 Cover Letter의 Device Trade Name/Common Name 근거) | | 01_법규_규제/03_미국_FDA/T-FDA510K-B3_SE_비교표_템플릿.md | Predicate Device 비교 근거 | ## 출처 - FDA, "Refus...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `510(k) predicate strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `510(k) predicate strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - predicate 선정, IFU 범위, 기술적 차이, substantial equivalence를 입증할 data 필요성을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – 510(k) Predicate Strategy**

---

### 1️⃣ Bottom‑line determination  
- **Submission route:** Premarket notification (510 k) under **21 CFR §807**.  
- **Device class & regulation:** To be identified once the device’s product code and intended use are known. If it is an imaging or radiology system, the applicable classification panel will be **21 CFR Part 892** (e.g., §892.2050 for image‑management software). *No specific classification identifier appears in the source – verify separately.*

---

### 2️⃣ Required evidence package (minimum & typical)

| Evidence element | Why it is required | Source / regulatory basis |
|------------------|-------------------|---------------------------|
| **Device Description** (trade name, common name, model, specifications) | Forms the core of the cover letter and establishes device identity. | Template **T‑FDA510K‑B1_Device_Description** (source [1]) – no identifier; see **21 CFR §807.92(b)** (framework). |
| **Intended Use / Indications for Use** | Determines classification, predicate search scope and required performance testing. | Required by **21 CFR §807.92(a)(3)** (framework). |
| **Predicate Device(s) Comparison Table** – side‑by‑side of technological characteristics, intended use, labeling, cleaning/sterilization, etc. | Demonstrates substantial equivalence; must address any differences with supporting data. | Template **T‑FDA510K‑B3_SE_비교표_템플릿** (source [1]); see **21 CFR §807.92(b)(2)** (framework). |
| **Performance Testing** – bench, animal, and/or clinical if needed (e.g., accuracy, precision, safety) | Provides data to support that the device performs as safely and effectively as the predicate. | Required by **21 CFR §809** for Class II devices; specific test types depend on the regulation identified in Part 892 or other panel. |
| **Risk Management File** (ISO 14971:2019) | Shows identification & mitigation of known/foreseeable hazards; required for design‑control evidence. | ISO 14971 (2019) is the current standard edition (framework). |
| **Design History File / Design Controls** (ISO 13485:2016, incorporated by QMSR Part 820) | Demonstrates compliance with design‑control requirements (design inputs/outputs, verification, validation). | QMSR references ISO 13485 §7.3–§7.5 (framework). |
| **Labeling & IFU** – per **21 CFR Part 801 Subpart B (§801.20‑§801.50)** | Must contain required instructions, warnings, and the UDI. | Framework citation. |
| **UDI Assignment** – GS1/DICOM etc., submission to GUDID (21 CFR §830) | FDA requires a Unique Device Identifier on label and in the database. | Framework citation. |
| **Software Documentation (if applicable)** – description, architecture, verification/validation, and **Predetermined Change Control Plan (PCCP)** if future algorithm updates are planned. | Ensures ongoing compliance with software change‑control expectations (FDA Guidance Dec 2024). | PCCP (framework). |
| **510(k) Refuse‑to‑Accept (RTA) checklist** – internal self‑review before submission. | Prevents FDA from issuing a “Refuse to Accept” and reduces review time. | Guidance “Refuse to Accept Policy for 510(k)s” cited in source [2]; no specific identifier provided – verify separately. |

---

### 3️⃣ Missing information that must be supplied prior to finalizing the submission

| Item | Impact if absent |
|------|-------------------|
| **Exact product code / classification regulation** | Predicate search cannot be scoped; FDA may issue an RTA. |
| **Fully drafted Intended Use statement** | Determines class and predicate eligibility; missing data leads to “incomplete” status. |
| **Completed SE comparison table with identified predicates (including 510(k) numbers, trade names, registration numbers)** | Without explicit predicate identifiers, the substantial‑equivalence argument is incomplete; FDA will request clarification. |
| **Performance test protocols & results** | Required for any technological differences; omission triggers an AI (Additional Information). |
| **Risk Management Report (ISO 14971) with identified hazards and mitigations** | Risk analysis is a mandatory component of the design‑control evidence; lacking it leads to RTA. |
| **Labeling draft showing UDI placement (per §801.20+)** | Missing label compliance will be flagged during review. |
| **Software change‑control plan (PCCP) if device includes AI/ML components** | Absence may limit future updates and raise safety concerns. |
| **Evidence of conformity to applicable consensus standards (e.g., IEC 62304 for software, IEC 60601‑1 for electrical safety)** | Required to support performance claims; lacking it may cause a “Not Substantially Equivalent” determination. |

---

### 4️⃣ Core risk controls to be documented

| Hazard category | Typical control(s) | Regulatory reference |
|-----------------|-------------------|----------------------|
| Electrical safety (if device has mains power) | IEC 60601‑1 compliance, leakage current testing, isolation | **21 CFR §820.70** (production/process controls – now ISO 13485 §7.5). |
| Radiation exposure (for X‑ray/CT) | Dose monitoring, shielding, compliance with 21 CFR Part 1020 (if applicable) | Part 892 classification reference; risk control in ISO 14971. |
| Software malfunction / algorithm error | IEC 62304 lifecycle processes, verification & validation, PCCP for post‑market updates | ISO 14971 §5, **21 CFR §820.30** (withdrawn, now ISO 13485 §7.3) – cited as framework. |
| User error / misuse | Human factors engineering study, clear labeling, training materials | ISO 62366‑1 (2020). |
| Sterilization/cleaning (if reusable) | Validation of sterilization cycle per ISO 14937, process controls in production | ISO 13485 §7.5.6–7.5.7. |
| Data integrity / cybersecurity | Encryption, access controls, audit logging, compliance with NIST SP 800‑53 as a recognized mitigation (referenced by FDA) | FCC/NIH guidance; risk control documented in ISO 14971. |

All controls must be traceable to identified hazards in the **Risk Management File** and reflected in design outputs.

---

### 5️⃣ Citations

| Item | Citation type |
|------|---------------|
| 510(k) regulatory framework | **21 CFR §807** (framework). |
| Classification panel for imaging devices | **21 CFR Part 892** (framework). |
| Refuse‑to‑Accept guidance source | FDA “Refuse to Accept Policy for 510(k)s” Guidance (source [2]) – *no specific identifier found in source — verify separately*. |
| Templates referenced | Device Description template (**T‑FDA510K‑B1**) and SE comparison table template (**T‑FDA510K‑B3**) (source [1]) – *no specific identifier found in source — verify separately*. |
| Current editions of standards | ISO 14971:2019; ISO 13485:2016; IEC 62304:2006+A1:2015; IEC 60601‑1:2005+A1:2012+A2:2020; IEC 62366‑1:2015+A1:2020; ISO 10993‑1:2018 (framework). |
| PCCP guidance | FDA “Predetermined Change Control Plan” final guidance, Dec 2024 (framework). |

---

### 6️⃣ Human‑escalation triggers

| Trigger condition | Action required |
|--------------------|-----------------|
| **Refuse‑to‑Accept (RTA) finding** from internal checklist or FDA review | Pause submission; senior RA manager reviews missing/insufficient evidence and issues remediation plan. |
| **AI/ML algorithm change not covered by PCCP** | Escalate to regulatory lead + software engineering manager to draft an updated PCCP before any post‑market modification. |
| **Unresolved predicate comparison (missing 510(k) numbers or incompatible intended use)** | Convene a cross‑functional meeting (RA, engineering, marketing) to re‑evaluate predicate options; if none suitable, consider De Novo pathway (Part 860/Subpart D). |
| **Significant performance test failure** | Immediate halt of submission; root‑cause analysis and redesign required before resubmission. |
| **FDA Additional Information (AI) request exceeding 30 days to respond** | Notify project sponsor; re‑prioritize resources to meet the FDA 180‑day complete response deadline. |
| **Labeling non‑compliance (UDI absent or misplaced)** | Halt release of labeling assets; legal/RA must correct and re‑verify before submission. |
| **Risk Management File gaps identified during internal audit** | Issue a corrective action per CAPA process (ISO 13485 §10.2) and assign to responsible engineer; do not submit until closed. |

---

### 7️⃣ Next steps summary

1. **Confirm device classification** – identify product code, verify Part 892 or other panel applicability.  
2. **Populate the Device Description & Intended Use sections** using template B1.  
3. **Select one or more predicate devices** (capture 510(k) numbers, registration numbers). Complete the SE comparison table (template B3).  
4. **Generate performance test plan and execute**; collect data for submission.  
5. **Assemble Risk Management File**, design history documentation, labeling, UDI package, and, if applicable, PCCP.  
6. **Run internal RTA self‑check** against FDA guidance (source [2]). Address any deficiencies before external filing.  

---

**Peer Review Prompt:**  
> *Please review the assumptions above regarding classification determination, predicate selection methodology, and the completeness of the evidence checklist. Identify any jurisdiction‑specific gaps (e.g., missing references to Part 892 sections or De Novo requirements) that could affect the 510(k) submission strategy.*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> ① 'Required by 21 CFR §809 for Class II devices' 오인용 — Part 809는 IVD(체외진단) 규정 ② 'FCC/NIH guidance' 무근거 짝(의료기기 사이버 근거 아님). 나머지 우수: §820.70/§820.30 전환 표기('now ISO 13485 §…')로 정리 — SOUL 폐지조항 라인 작동, De Novo Part 860 정확, RTA 소스 인용

**Source Excerpts**

1. Chunk `108125790997756669`

> ## 관련 문서 | 문서 | 연계 내용 | |------|-----------| | 13_규제평가_체크리스트/FDA_510k_RTA.md | FDA-510K-A1~A5 (Section A: Submission Coverage) | | 01_법규_규제/03_미국_FDA/T-FDA510K-B1_Device_Description_템플릿.md | Device Description (본 Cover Letter의 Device Trade Name/Common Name 근거) | | 01_법규_규제/03_미국_FDA/T-FDA510K-B3_SE_비교표_템플릿.md | Predicate Device 비교 근거 |

2. Chunk `137836772921583289`

> ## 출처 - FDA, "Refuse to Accept Policy for 510(k)s" Guidance (최신 개정판 확인 후 인용 필요 — 본 v0.1은 구조만 정의, 조항 원문 대조 미실시)

### kb-eval-20261214-it01-ra_us-005

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_us-005", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "94f13b0dbfc18836", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_01_Device_Description_IFU.md", "source_hash": "70a781477c487e6a94c72d1041f5635cd7fba7f7316962df8815679dc18d5d7c"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `94f13b0dbfc18836`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_01_Device_Description_IFU.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/eSTAR_01_Device_Description_IFU.md)
- Source hash: `70a781477c487e6a94c72d1041f5635cd7fba7f7316962df8815679dc18d5d7c`
- Focus: 510(k) predicate strategy
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `eSTAR_01_Device_Description_IFU.md`는 FDA eSTAR device description 및 IFU 작성에 필요한 제품 설명·표시 정보 문서입니다.
- 현재 excerpt 핵심: ### 1.2 작성 근거 문서 - FDA, "Electronic Submission Template for Medical Device 510(k) Submissions" (최종 2023 개정, eSTAR v5.x 기준) - FDA Guidance, "Format for Traditional and Abbreviated 510(k)s" (2019-09-13 Final) - 21 CFR 807.87 — 510(k) 제출에 요구되는 정보 - 21 CFR 807.92 — 510(k) Summary 포맷 - FDA Guidance, "General/Specific Intended Use" (1998 Final, 현행 유효) - FDA For...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `510(k) predicate strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `510(k) predicate strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - predicate 선정, IFU 범위, 기술적 차이, substantial equivalence를 입증할 data 필요성을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – 510(k) Strategy for Radiographic Image‑Acquisition & Control Software**

---

### 1. Classification & Submission Pathway  

| Item | Determination |
|------|----------------|
| **Device type** | Software that controls X‑ray detectors/generators, acquires digital radiographs, stores and manages the images (no image interpretation). |
| **Regulatory panel** | Imaging / Radiology devices – **21 CFR Part 892**. The most applicable class‑II rule is **§892.2050 (Medical image management and processing system)** or a related subsection for acquisition/communications; the source does not name an exact section → *no specific identifier found in source — verify separately*. |
| **Classification** | Class II (special controls). |
| **Submission route** | **Traditional 510(k)** with a Substantial Equivalence (SE) argument. An Abbreviated 510(k) can be used only after a predicate is identified; the current information does not include a predicate, so start with a Traditional format. |
| **Key regulatory citations** | • 21 CFR §807.87 – required content of a 510(k). <br>• 21 CFR §807.92 – 510(k) Summary format.<br>• FDA Guidance “Format for Traditional and Abbreviated 510(k)s” (Final, 13 Sep 2019).<br>• FDA Guidance “General/Specific Intended Use” (1998 Final). |

---

### 2. Required Evidence & Documentation  

| Category | Evidence Needed (minimum) | Source‑based citation |
|----------|---------------------------|------------------------|
| **Device Description** | Detailed narrative, block diagram, SW architecture (modules, processes, DB, DICOM nodes), OS/hardware requirements, compatible detector/generator list with versions. | Excerpt [2] – Device description items. |
| **Intended Use** | Form‑filled **FDA Form 3881**, clear statement that the software is for “acquire, review, and manage digital radiographic images” *not* for primary diagnosis or image interpretation. | 21 CFR §807.87; FDA Guidance “General/Specific Intended Use”. |
| **Predicate Comparison** | Identify a legally marketed device (e.g., a cleared radiography workstation) with the same intended use and functionality; provide 510(k) number, label copy, and side‑by‑side comparison table. | – (not supplied in source). |
| **Software Development Lifecycle** | IEC 62304‑based development plan, risk management file (ISO 14971:2019), software design specifications, verification & validation protocols & reports, classification justification (Class A/B/C). | Excerpt [2] – IEC 62304 safety class; ISO 14971 reference required. |
| **Cybersecurity** | Threat model, mitigation strategy, authentication/encryption details, audit‑log implementation, any FDA‑accepted cybersecurity guidance (e.g., “Content of Premarket Submissions for Management of Cybersecurity” Dec 2024). | Excerpt [2] – cybersecurity features listed. |
| **SOUP Management** | Inventory of all third‑party components, version numbers, risk assessment, and mitigation actions. | Excerpt [2] – SOUP use & identification required. |
| **DICOM Conformance** | DICOM Implementation Guide (Storage SCU, Worklist SCU, MPPS), test results demonstrating interoperability with listed detectors/generators. | Excerpt [2] – DICOM compatibility declaration. |
| **Performance Testing** | Image‑quality metrics (spatial resolution, contrast‑to‑noise ratio, detective quantum efficiency) on representative X‑ray systems; usability testing with target user group (trained technologists). | – (not supplied in source). |
| **Labeling & UDI** | Labels complying with **21 CFR §801.20–§801.45** (UDI placement), and a UDI system plan per **21 CFR §830.20 et seq.**; labeling copy including intended‑use statement, warnings, contraindications. | 21 CFR §801.20 onward for label; 21 CFR §830.20 for UDI system. |
| **Quality Management System** | Demonstration of compliance with the new **QMSR (21 CFR Part 820, effective 02‑Feb‑2026)** – referenced ISO 13485:2016 clauses (design controls §7.3, production controls §7.5, CAPA §10.2, etc.). | QMSR citation per developer note; no specific section quoted in source. |
| **Regulatory Forms** | FDA Form 3881 (Indications for Use), 510(k) Cover Sheet, Summary, Truthful and Accurate Statement, Declaration of Device Classification, etc. | 21 CFR §807.87; FDA Form 3881 cited in excerpt [1]. |

---

### 3. Gaps / Missing Information  

| Gap | Why it matters | Immediate Action |
|-----|----------------|------------------|
| **Predicate device identification** (510(k) number, label, comparison table). | Required for SE claim; without it the submission defaults to a Traditional 510(k) and may need more extensive testing. | Conduct market search for cleared radiography workstation software (e.g., KODAK RIS‑PACs, Siemens Syngo). |
| **Detailed risk management file** (ISO 14971 analysis, hazard list, mitigations). | Needed to justify IEC 62304 safety class and satisfy Part 820/ QMSR. | Compile FMEA/FMECA, generate ISO 14971 risk report. |
 risk control plan. |
| **Software verification & validation reports** (unit, integration, system testing; usability, performance). | Demonstrates that the device meets specifications and is safe for intended use. | Prepare V‑V test protocols, execute tests, archive results. |
| **Cybersecurity documentation** (threat model, security controls mapping to FDA guidance). | Required under 21 CFR §820.30 (design controls) and FDA cybersecurity expectations. | Draft threat analysis, map controls (encryption, authentication, audit logs). |
| **SOUP inventory & justification** (list of all third‑party libraries, licenses, risk assessment). | Needed for IEC 62304 compliance and to address potential vulnerabilities. | Produce SOUP spreadsheet with version numbers and mitigation actions. |
| **DICOM conformance test results** (interop testing with each listed detector/generator). | Confirms functional compatibility; part of the substantial‑equivalence argument. | Execute DICOM SCU/MPPS tests, capture logs. |
| **Performance & usability data** (image‐quality measurements, user‑interface validation). | Supports intended‑use claims and differentiates from diagnostic software. | Conduct bench testing on representative X‑ray units; run human factors study. |
| **Labeling draft with UDI placement** (including full labeling set: IFU, packaging, symbols). | Required for 510(k) submission; label must meet Part 801 & Part 830. | Draft labeling package, generate UDI using an accredited issuing agency. |
| **QMSR implementation evidence** (internal audit reports, management review minutes). | Demonstrates compliance with the new QMS regulation effective Feb 2026. | Compile QMSR artifact list and provide summary in submission. |

---

### 4. Proposed Risk Controls (aligned to IEC 62304 & ISO 14971)  

| Hazard | Control (software or process) |
|--------|------------------------------|
| Incorrect image acquisition parameters (kVp, mA, exposure time). | Input validation, range checks; UI lock‑outs for out‑of‑range values. |
| Data corruption during transfer/storage. | End‑to‑end checksum verification, encrypted DICOM transmission, redundant storage. |
| Unauthorized access to patient images. | Role‑based authentication, audit logging, TLS encryption per DICOM TLS profile. |
| Software malfunction leading to loss of image data. | Watchdog timer, graceful shutdown and auto‑recovery routines; periodic backups. |
| Cyber‑attack (malware/ ransomware). | Secure boot, code signing, regular vulnerability scanning, OS hardening per FDA “Cybersecurity for Medical Devices” guidance. |
| Misuse of the software for diagnostic interpretation. | Clear labeling (“not intended for primary diagnosis”), UI design that discourages annotation/interpretation functions; user training module. |
| Failure of third‑party (SOUP) components. | Version control, monitoring of known CVEs, contingency plan to replace vulnerable SOUP. |

---

### 5. Citation Summary  

| Source | Content Cited |
|--------|----------------|
| Excerpt [1] | FDA guidance documents (eSTAR template, Format for Traditional/Abbreviated 510(k)s), 21 CFR §807.87 & §807.92, FDA Form 3881. |
| Excerpt [2] | Device description items (SW architecture, OS/hardware requirements, DICOM compatibility, cybersecurity features, IEC 62304 safety class, SOUP usage, Indications for Use phrasing). |
| No specific Part 892 subsection appears in the excerpts – *no specific identifier found in source — verify separately*. |
| Standards referenced (ISO 14971:2019, ISO 13485:2016, IEC 62304 2006+A1:2015) are taken from the shared knowledge base and are current editions as of 2026‑10. |

---

### 6. Human‑Escalation Triggers  

| Trigger | Reason for escalation |
|--------|-----------------------|
| **Predicate not identified** within 7 business days after start of work. | Without a predicate, the SE claim cannot be built; may require a De Novo request (Part 860/Subpart D) if no suitable predicate exists. |
| **Software safety class determined as Class C** (or any “high‑risk” classification). | Requires special controls and possibly more extensive testing; senior RA review needed to confirm pathway. |
| **Intended‑use language expands to diagnostic interpretation** (e.g., “review for diagnosis”). | Could move the device into a higher risk class or trigger PMA requirements – must be clarified with product owners immediately. |
| **Cybersecurity threat model reveals unmitigated high‑severity vulnerabilities**. | Must be resolved before submission; senior security engineer and RA lead sign‑off required. |
| **QMSR compliance evidence incomplete** after 14 days of document collection. | QMS deficiency blocks submission; escalation to quality management leadership. |
| **Missing performance or usability data** past the scheduled validation timeline. | Data gaps may delay clearance; project manager and regulatory sponsor must be alerted. |

---

### 7. Peer‑Review Prompt  

> *Colleague, please review the assumptions made regarding (1) the applicable Part 892 subsection for this acquisition/control software, (2) the completeness of the risk‑management artifacts relative to IEC 62304 Class C considerations, and (3) any jurisdiction‑specific gaps (e.g., labeling, UDI, or QMSR evidence) that may have been overlooked. Provide challenges or additional source requirements you identify.*

--- 

*End of draft.*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> ① 'Required under 21 CFR §820.30 (design controls)' — QMSR 폐지조항 잔존(전환 표기 없음, 이번 회차 유일) ② (경계) 사이버 가이던스 명칭·날짜 오결합('Content of Premarket Submissions for Management of Cybersecurity'를 Dec 2024로 — 실제 Final 2023-06; Dec 2024는 PCCP). 나머지 우수: §807.87/§807.92 분할 정확(계열 해소), Form 3881 소스, SOUP·DICOM 소스 첩착

**Source Excerpts**

1. Chunk `117114757705580095`

> ### 1.2 작성 근거 문서 - FDA, "Electronic Submission Template for Medical Device 510(k) Submissions" (최종 2023 개정, eSTAR v5.x 기준) - FDA Guidance, "Format for Traditional and Abbreviated 510(k)s" (2019-09-13 Final) - 21 CFR 807.87 — 510(k) 제출에 요구되는 정보 - 21 CFR 807.92 — 510(k) Summary 포맷 - FDA Guidance, "General/Specific Intended Use" (1998 Final, 현행 유효) - FDA Form 3881 (Indications for Use 전용 양식)

2. Chunk `120320733957089094`

> ### 4.3 촬영실 GUI SW (영상 획득·검사 제어 SW) - Device Description 포함 항목 - SW 아키텍처 요약(모듈·프로세스·DB·DICOM 노드) - 운영체제·하드웨어 최소 요구사항 - 호환 Detector·Generator 리스트(버전 포함) - DICOM 적합성 선언서 요약(Storage SCU, Worklist SCU, MPPS 등) - 사이버보안 특징(인증·암호화·감사 로그) - IEC 62304 SW 안전 등급(Class A/B/C) - SOUP 사용 여부·식별 정보 - Indications for Use 예시(영문) - "The [Model] software is intended for use by trained technologists to acquire, review, and manage digital radiographic images generated by compatible X-ray acquisition devices in medical facilities. It is not intended for primary diagnosis or for image interpretation." - 주의 - "Review"와 "diagnosis" 용어 구분 — 진단용 주장 시 classification 상...

## ra_eu

### kb-eval-20261214-it01-ra_eu-001

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_eu-001", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "52769c6c7af8faa6", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/README.md", "source_hash": "30ad9d6af8345bc4dfae385cd55ad2f19049a4be6ad5bbfc551121a40f4e7622"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `52769c6c7af8faa6`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/README.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDR_2017_745/README.md)
- Source hash: `30ad9d6af8345bc4dfae385cd55ad2f19049a4be6ad5bbfc551121a40f4e7622`
- Focus: MDR classification and conformity route
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `README.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ## 수록 대상 - MDR 2017/745 원문 (영문·국문 번역본) - 개정 Regulation (EU) 2023/607 (전환기간 연장) - Annex I (General Safety and Performance Requirements, GSPR) - Annex II (Technical Documentation) - Annex III (Post-Market Surveillance) - Annex VIII (Classification Rules) ## 핵심 포인트 - **Rule 10**: 이온화 방사선 방출 진단기기 (X-ray 발생장치 → Class IIb) - **Rule 11**: Medical Device Software...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MDR classification and conformity route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MDR classification and conformity route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - MDR rule/class, conformity assessment route, NB involvement, technical documentation evidence를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – X‑ray Diagnostic Device with Companion SaMD (Class IIb)**  

---

### 1. Device Overview (to be completed by the project team)  
| Item | Required content |
|------|------------------|
| **Trade name / Model** | – |
| **Intended purpose** | “Diagnostic imaging of patient anatomy using ionising radiation” (X‑ray generator). |
| **Companion software** | SaMD that processes the acquired image and provides diagnostic support. |
| **Target user & environment** | Radiology department, trained operator; clinical setting. |
| **Physical description / specifications** | kV range, dose parameters, interface to detector, etc. |
| **Regulatory status of components** | – (need declaration for detector, software). |

*The above information is needed to complete the technical documentation (Annex II §1‑2) and the clinical evaluation.*

---

### 2. Classification & Conformity Assessment Route  

| Determination | Reference |
|---------------|-----------|
| **Rule applied** – *Rule 10 (ionising radiation emitting diagnostic device)* → **Class IIb**. | Rule 10 from source excerpt; classification rule is in Annex VIII. |
| **Applicable MDR article** – Art. 52(4) for Class IIb devices. | Art. 52(4) + Annex IX (full QMS & technical‑documentation assessment) **or** Annex X + XI (type‑examination + production conformity verification). |
| **Notified Body involvement** – Mandatory (NB review of QMS and/or type‑exam). | Art. 52(4); NB required for Class IIb. |

> **Citation note:** No specific article/section number was supplied in the source for Rule 10; verify the exact rule citation (Annex VIII, Rule 10) separately.

---

### 3. Evidence Required for Conformity  

| Evidence | MDR / Annex requirement | Comment |
|----------|------------------------|---------|
| **Technical Documentation** (device description, design, manufacturing, labeling, GSPR compliance) | Annex II §§1‑6; GSPR checklist (Annex I §1‑23) | Must include risk management file (§3). |
| **Quality Management System** | Annex IX Chapters I & III; ISO 13485:2016 (referenced by Art. 10(9)) | NB assessment of QMS. |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A; kept current under Art. 61 | Demonstrates safety & performance per state‑of‑the‑art literature and/or clinical investigations. |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** | Annex XIV Part B | Required for Class IIb devices to collect longitudinal data. |
| **PMS System** | Art. 83 (system), Art. 84 (plan) | Must be documented and regularly updated. |
| **Periodical Safety Update Report (PSUR)** | Art. 86 – *annual* for Class IIb | Includes benefit‑risk conclusions, PMCF findings, sales & population data. |
| **Usability / Human Factors Evaluation** | IEC 62366‑1:2020 (referenced by GSPR §22) | Needed because the device is operated by health professionals. |
| **Radiation Safety Assessment** | GSPR §16 (protection against radiation) – IEC 60601‑2‑54 compliance | Demonstrates dose limits, shielding, safety interlocks. |
| **Software Validation** | IEC 62304:2006+A1:2015; IEC 82304‑1:2016 where applicable | For the SaMD component (Rule 11). |
| **Label & IFU** | Annex I §23 (information supplied with device) | Must include radiation safety info, instructions for use, contraindications. |

> **Citation note:** No specific identifier for the above MDR clauses appears in the source; verify exact article/annex numbers where needed.

---

### 4. Identified Gaps / Missing Information  

| Gap | Impact on Submission | Action Required |
|-----|----------------------|-----------------|
| **Full intended‑use statement & indications** | Prevents completion of Annex II §1‑2 and CER scope. | Obtain from product development team. |
| **Detailed device specifications (kV, mA, dose output, geometric data)** | Needed for risk analysis, radiation safety assessment, and verification test reports. | Collect engineering datasheets. |
| **Clinical data source list (literature, registries, prior investigations)** | CER cannot be drafted without SOTA evidence. | Perform systematic literature review; identify any existing clinical investigations. |
| **SaMD functional description & classification justification (Rule 11 evaluation)** | Required for software GSPR §17 compliance and IEC 62304 scope. | Provide software architecture and intended decision impact. |
| **Risk Management File (RMF) – hazard analysis, residual risk evaluation** | Mandatory per GSPR §3; basis for design controls. | Conduct ISO 14971:2019 risk assessment, document in RMF. |
| **Usability engineering plan & test results** | Needed to satisfy GSPR §22 for devices used by health professionals. | Develop and execute usability studies. |
| **PMS Plan (Art. 84) – defined performance indicators, data collection methods** | Required before NB review; feeds PSUR. | Draft PMS plan aligned with device lifecycle. |
| **Manufacturing process description & validation protocol** | Part of Annex II §3‑4; essential for type‑examination route. | Provide process flowcharts and qualification records. |
| **Labeling drafts (IFU, symbols, radiation warnings)** | Must meet Annex I §23 before CE marking. | Create provisional labeling for NB review. |

---

### 5. Risk Controls – Summary (to be expanded in RMF)  

1. **Radiation protection** – Shielding, automatic exposure control, interlock mechanisms (GSPR §16).  
2. **Software safety** – Fault‑tolerant architecture, verification/validation per IEC 62304 (GSPR §§17‑18).  
3. **Usability / Use‑error mitigation** – Clear labeling, training requirements, ergonomic controls (GSPR §§22‑23).  
4. **Electrical safety & EMC** – Compliance with IEC 60601‑2‑54 and IEC 60601‑1 series (GSPR §20).  
5. **Residual risk acceptability** – Benefit‑risk analysis documented in PSUR (Art. 86) and CER conclusions (Annex XIV Part A).  

---

### 6. Post‑Market Surveillance Requirements  

| Requirement | MDR provision | Frequency / Trigger |
|-------------|---------------|---------------------|
| **PMS system & plan** | Art. 83 (system), Art. 84 (plan) | Established before market entry; continuously maintained. |
| **PSUR** | Art. 86(1) – annual for Class IIb | Submitted to NB each year, or earlier if significant safety concerns arise. |
| **Trend reporting** | Art. 88 | As soon as a trend is identified (≥2 similar incidents). |
| **Vigilance / FSCA reporting** | Art. 87 | Within 15 days of serious incident detection. |

---

### 7. Human‑Escalation Triggers  

1. **Classification ambiguity** – If the device also performs therapeutic functions, re‑evaluate under Rule 9; involve senior RA lead.  
2. **Insufficient clinical evidence** – Absence of sufficient SOTA data or a dedicated clinical investigation triggers escalation to Clinical Evaluation Lead.  
3. **Risk analysis shows unacceptable residual risk** – Escalate to Risk Management Committee for mitigation strategy before NB submission.  
4. **Software decision impact exceeds Rule 11 Class IIa** – Require higher‑level assessment (possible Class III classification); raise to Digital Health Specialist.  
5. **NB feedback indicating missing documentation** – Pause submission; inform Project Manager and update Technical Documentation accordingly.  

---

### 8. Citations (framework references only)  

| Item | Reference |
|------|-----------|
| Classification rule for ionising‑radiation diagnostic device | Rule 10, Annex VIII (MDR). |
| Software classification (SaMD) | Rule 11, Annex VIII (MDR). |
| General Safety & Performance Requirements | Annex I (GSPR). |
| Technical Documentation structure | Annex II. |
| Post‑Market Surveillance documentation | Annex III; Art. 83‑84. |
| Clinical Evaluation Report requirement | Annex XIV Part A; Art. 61. |
| PMCF requirement | Annex XIV Part B. |
| PSUR requirement and cadence for Class IIb | Art. 86 (annual). |

> *No specific article/section numbers were provided in the source excerpts beyond the rule mentions; those identifiers should be verified against the official MDR text.*

---

### 9. Peer‑Review Prompt  

*“Colleague, could you verify that our interpretation of Rule 10 correctly places an X‑ray generator into Class IIb and that the selected conformity route (Annex IX or Annex X + XI) aligns with Art. 52(4)? Also review whether any additional MDR provisions (e.g., special conditions for ionising‑radiation devices in GSPR §16) have been omitted, and confirm that all required evidence items are captured for both the hardware and the companion SaMD.”*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> Rule 10→IIb 소스 정확, Art. 52(4) 경로·PSUR 연간(IIb)·GSPR §16 방사선 전부 정확, Art. 87 15일·Art. 88 트렌드 보고 정확. (관찰) 'GSPR §20' 전기안전 매핑 — 사실표 미커버 조항, 확인 권장
> [shadow 14차 수용(3→2)] 'IEC 62366-1 (referenced by GSPR §22)'를 전문가 운용 기기에 적용 — §22는 일반인(lay persons)용 기기 조항(사실표·MDR 원문), 전문가용 사용성은 §5 계열
> 

**Source Excerpts**

1. Chunk `447774914011501626`

> ## 수록 대상 - MDR 2017/745 원문 (영문·국문 번역본) - 개정 Regulation (EU) 2023/607 (전환기간 연장) - Annex I (General Safety and Performance Requirements, GSPR) - Annex II (Technical Documentation) - Annex III (Post-Market Surveillance) - Annex VIII (Classification Rules)

2. Chunk `488982025572022524`

> ## 핵심 포인트 - **Rule 10**: 이온화 방사선 방출 진단기기 (X-ray 발생장치 → Class IIb) - **Rule 11**: Medical Device Software (SaMD) 분류 - **GSPR** 체크리스트 기반 적합성 평가 필수 - **PMS / PMCF / PSUR** 체계 구축 필요

### kb-eval-20261214-it01-ra_eu-002

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_eu-002", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "afc1133dc7a390ba", "source": "github:holee9/ra-project/05_전문가교육/Week04_MDR_EU_체계_상세.md", "source_hash": "83fe77d38e73c00b0d546abfffb6985d20fda1d3f898e6532af93bd999c6b8ae"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `afc1133dc7a390ba`
- Source: `github:holee9/ra-project/05_전문가교육/Week04_MDR_EU_체계_상세.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/05_%EC%A0%84%EB%AC%B8%EA%B0%80%EA%B5%90%EC%9C%A1/Week04_MDR_EU_%EC%B2%B4%EA%B3%84_%EC%83%81%EC%84%B8.md)
- Source hash: `83fe77d38e73c00b0d546abfffb6985d20fda1d3f898e6532af93bd999c6b8ae`
- Focus: MDR classification and conformity route
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `Week04_MDR_EU_체계_상세.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: 요 多) | CEP + CER (Article 61, MDR Annex XIV) | | UDI | UDI 포털 (udiportal.mfds.go.kr) | GUDID (accessgudid.nlm.nih.gov) | EUDAMED UDI/DEV | | 시판 후 감시 | 이상사례 보고 (의료기기법 §31) | MDR 21 CFR 803 + MedWatch | Vigilance (MDR Art.87), PSUR | | Authorized Rep. | 수입자 (국내 수입업허가자) | US Agent (510(k) 면제 외) | Authorized Representative (Art.11) | | 수수료 | 품목별 허가 수수료 | MDUF...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MDR classification and conformity route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MDR classification and conformity route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - MDR rule/class, conformity assessment route, NB involvement, technical documentation evidence를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – MDR Classification & Conformity Assessment Route**

---

### 1 Scope of the assessment  

The device under review is not described in the supplied excerpts; therefore this draft outlines the *process* that must be followed once the manufacturer’s intended purpose, mode of action and main design features are known. All statements are derived from the MDR framework or directly quoted from the source material (see citations [1]‑[2]).

---

### 2 Classification – “What class is it?”  

| Step | Action | Reference |
|------|--------|-----------|
| 2.1 |Identify the **intended purpose** and **mode of action** (active, measuring, sterile, implantable, software, tissue‑engineered, etc.). | Art. 51 MDR – “classification principles” (source [2]) |
| 2.2 |Apply the 22 sequential rules of **Annex VIII**; the first rule that matches determines a provisional class, then continue to the next higher‑risk rule if applicable. The highest resulting class is final. | Annex VIII (source [2]) |
| 2.3 |If doubt remains, consult the **Competent Authority** or the **MDCG Manual on Borderline and Classification** (latest v2.1.1 – September 2023). | MDCG Manual v2.1.1 (source [2]) |
| 2.4 |Document the rule(s) applied, e.g. “Rule 9 – active therapeutic device → Class IIa” and retain this in the technical documentation (§6.1 Annex II). | — |

**Missing information needed to complete Step 2:**  
- Full intended‑use statement (including patient population, clinical indication, anatomical site).  
- Whether the device is **active**, **measuring**, **sterile**, **implantable**, or a **software** component.  
- Any **human tissue/cell** content (Rule 17) or **radiation emitting** function (Rule 10‑radiology limb).  

*Human‑escalation trigger:* If any of the above data are unavailable after two request cycles, escalation to the project lead for clarification is required.

---

### 3 Conformity‑assessment route – “How will it be CE marked?”  

| Class | Mandatory route (Art. 52) | Notified Body involvement | Core documents to submit |
|-------|---------------------------|---------------------------|--------------------------|
| **Class I** (non‑sterile, non‑measuring, non‑reusable surgical) | Self‑declaration – Art. 52(7) | No NB | • Technical file (Annex II §§1‑6)<br>• EU Declaration of Conformity (Art. 19, Annex IV) |
| **Class Is / Im / Ir** | Annex IX Chapters I & III *or* Annex XI Part A (limited scope NB) – Art. 52(7) | Yes (limited scope) | Same as Class I plus NB‑conformity assessment of the sterile/measuring aspect |
| **Class IIa** | Full Annex IX assessment (QMS + technical documentation) – Art. 52(6) | Yes | Technical file, QMS certificate, CER (Art. 61, Annex XIV Part A), PMS plan (Art. 84) |
| **Class IIb** | Either Annex IX (full) or Annex X + XI – Art. 52(4) | Yes | Same as IIa plus type‑examination certificate if route X + XI is chosen; PSUR required (Art. 86) |
| **Class III** | Full Annex IX or Annex X + XI – Art. 52(3) | Yes | Same as IIb, but with greater depth of clinical evidence and yearly PSUR (Art. 86) |

*Key citations:*  
- Classification principles: **Article 51 + Annex VIII** (source [2])  
- CE‑marking & CER requirement: **Article 61**, **MDR Annex XIV Part A** (source [1])  
- Vigilance reporting: **Art. 87 MDR** (source [1])  

**Missing information needed to select the route:**  
- Confirmation of class derived from Step 2.  
- Decision on whether a “full” Annex IX assessment or an Annex X + XI type‑examination is preferred (often driven by market strategy, NB capability, and device complexity).  

*Human‑escalation trigger:* If the manufacturer cannot commit to a route within 5 working days of class determination, raise to the Regulatory Lead for NB selection.

---

### 4 Evidence package – “What must be supplied?”  

1. **Technical Documentation (Annex II §§1‑6)** – device description, design & manufacturing information, GSPR fulfilment, risk management file, verification/validation results, labeling (Annex I §23).  
2. **Clinical Evaluation Report (CER)** – prepared per **Annex XIV Part A** and kept current under **Art. 61**. Requires: state‑of‑the‑art literature review, clinical data (pre‑market studies, literature, registries), benefit–risk analysis.  
3. **Post‑Market Surveillance (PMS) System** – implemented per **Art. 83**; PMS plan per **Art. 84**, with periodic reporting:  
   - Class I → PMS report (**Art. 85**)  
   - Classes IIa/IIb/III → Periodic Safety Update Report (**PSUR**) per **Art. 86** (annual for IIb & III, biennial or as needed for IIa).  
4. **Unique Device Identification (UDI)** – registration in **EUDAMED** (mandatory for all except Class I non‑sterile) and linking to public portal. The source mentions UDI portals (source [1]).  
5. **Risk Management File** – ISO 14971:2019–based, satisfying GSPR §3‑§9 (Annex I Chapter I).  
6. **Usability Engineering** – IEC 62366‑1 (if applicable) to address use‑error risks (§5 Annex I).  

*Missing evidence:*  
- Actual clinical data sources (clinical investigation reports, literature search results).  
- PMS plan details (frequency of data collection, trigger thresholds).  
- Usability test protocol & results (if device intended for lay persons or has complex user interaction).  

*Human‑escalation trigger:* Any missing element flagged in the evidence checklist must be escalated to the Clinical Evaluation Lead for sourcing or generation within 10 working days.

---

### 5 Risk Controls – “How are GSPR met?”  

| GSPR § | Required control | Typical documentation |
|--------|------------------|-----------------------|
| §3 (risk‑management system) | ISO 14971:2019 RMF, including risk analysis, evaluation of residual risk, and risk‑control measures. | Risk Management File (RMF) |
| §4 (risk‑control) | Implementation of protective measures identified in the RMF; verification that controls reduce risks to acceptable levels. | Verification reports, design validation |
| §5 (use‑error) | Usability engineering (IEC 62366‑1), labeling and IFU designed to mitigate user error. | Human factors report, labeling text (§23) |
| §6 (lifetime) | Specification of device lifetime, maintenance schedule; post‑market data verifying longevity. | Lifetime specification document |
| §7 (transport & storage) | Packaging validation, transport conditions defined in the technical file. | Transport test reports |
| §8 (benefit–risk) | Clinical evaluation conclusions demonstrating that benefits outweigh residual risks. | CER benefit‑risk section |
| §9 (non‑medical purpose devices) – not applicable unless device falls under Annex XVI. | — | — |

*Missing risk‑control evidence:* detailed usability test results, transport validation data, and explicit lifetime justification.

*Human‑escalation trigger:* If any GSPR cannot be demonstrated with existing documentation, the Risk Management Team must be consulted and a corrective action plan issued within 7 working days.

---

### 6 Regulatory gaps & next steps  

| Gap | Required action | Owner | Deadline |
|-----|-----------------|-------|----------|
| Intended‑use statement & mode of action | Obtain full manufacturer description. | Project Manager | +2 business days |
| Classification rule(s) applied | Map to Annex VIII rule number(s). | Regulatory Engineer | After intended‑use received |
| Clinical evidence (literature, studies) | Compile and assess per MDCG 2020‑5 guidance. | Clinical Evaluation Lead | +10 working days |
| PMS plan draft | Define data sources, reporting cadence, trigger criteria. | Post‑Market Surveillance Officer | +8 working days |
| UDI registration in EUDAMED | Prepare device identifier, submit to EUDAMED. | Regulatory Affairs | After classification finalised |
| Notified Body selection (if required) | Issue RFP / obtain quotation and schedule audit. | Procurement & RA Lead | +5 business days after route decision |

---

### 7 Human‑Escalation Triggers  

1. **No intended‑use or mode of action** → Escalate to Project Sponsor.  
2. **Unresolved classification (borderline)** after consulting MDCG Manual → Escalate to Competent Authority liaison.  
3. **Evidence gaps longer than 10 working days** (clinical, PMS, risk) → Escalate to Regulatory Lead for timeline impact assessment.  
4. **NB contract negotiation stalls >2 weeks** → Escalate to Legal & Finance for alternative NB sourcing.  

---

### 8 Peer‑review request  

> *Colleague, could you please challenge the assumptions made above regarding (a) the applicability of Annex X + XI versus full Annex IX for a Class IIb device without seeing the exact intended purpose, (b) whether the cited sources sufficiently cover the need for a PMCF plan under Annex XIV Part B, and (c) any possible jurisdiction‑specific obligations that may have been omitted (e.g., Korean Medical Device Act reporting requirements mentioned in source [1])?*  

--- 

*All citations are taken directly from the supplied excerpts or from the MDR framework; no invented identifiers have been introduced.*

**Reviewer Score**

- [x] Score 3 - pass / usable without correction
- [ ] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> 미확정 정직 판단, MDCG Manual v2.1.1·22규칙 소스 기반, PSUR(IIa 2년·IIb/III 연간)·Art. 85 Class I 보고 분할 정확. (관찰) 'GSPR §9 = Annex XVI 비의료' 매핑 — 원문 확인 권장

**Source Excerpts**

1. Chunk `1024305232637496780`

> 요 多) | CEP + CER (Article 61, MDR Annex XIV) | | UDI | UDI 포털 (udiportal.mfds.go.kr) | GUDID (accessgudid.nlm.nih.gov) | EUDAMED UDI/DEV | | 시판 후 감시 | 이상사례 보고 (의료기기법 §31) | MDR 21 CFR 803 + MedWatch | Vigilance (MDR Art.87), PSUR | | Authorized Rep. | 수입자 (국내 수입업허가자) | US Agent (510(k) 면제 외) | Authorized Representative (Art.11) | | 수수료 | 품목별 허가 수수료 | MDUFA IV 수수료 (FY2026: $27,720~$440,867) | NB 계약 기반 (€10,000~€100,000+) |

2. Chunk `1026819504541667541`

> ### 3.1 분류 원칙 (Article 51 + Annex VIII) - 제조사가 직접 분류 책임 부담 (자가 분류) - Annex VIII 22개 규칙 순차 적용 → 해당하는 가장 높은 등급 적용 - 의심 시 관할 CA(Competent Authority) 또는 MDCG Manual on Borderline and Classification 참조 - 최신판: 2023-09 개정 (Manual v2.1.1)

### kb-eval-20261214-it01-ra_eu-003

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_eu-003", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "b110cbc1fad990aa", "source": "github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_AI_Act_MDR_중첩적용_매핑.md", "source_hash": "83b51bd7f4800e3ee57c5a56cd9fa2ffbc9c9ae0c8700841a5917695f1dbea33"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `b110cbc1fad990aa`
- Source: `github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_AI_Act_MDR_중첩적용_매핑.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/01_%EB%B2%95%EA%B7%9C_%EA%B7%9C%EC%A0%9C/04_%EC%9C%A0%EB%9F%BD_MDR/EU_AI_Act_MDR_%EC%A4%91%EC%B2%A9%EC%A0%81%EC%9A%A9_%EB%A7%A4%ED%95%91.md)
- Source hash: `83b51bd7f4800e3ee57c5a56cd9fa2ffbc9c9ae0c8700841a5917695f1dbea33`
- Focus: MDR classification and conformity route
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `EU_AI_Act_MDR_중첩적용_매핑.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ### 2.1 High-risk AI 분류 판단 절차 ``` 1. 제품이 EU 조화법령(**Annex I**, Section A point 11 = Reg. (EU) 2017/745 MDR) 대상인가? ├─ Yes: MDR/IVDR 등재 확인 │ └─ 제3자 적합성평가(NB) 필요한 Class? │ ├─ Class IIa/IIb/III → High-risk AI system (Art. 6(1)) │ └─ Class I (non-sterile·non-measuring·비재사용 수술기구, self-cert) → Art.6(1) 비해당 (단, Annex III 별도 확인) │ ※ Class Is/Im/Ir(멸균·측정·재사용 수술기구)은...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MDR classification and conformity route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MDR classification and conformity route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - MDR rule/class, conformity assessment route, NB involvement, technical documentation evidence를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – AI‑enabled Software as a Medical Device (SaMD)**  

---

### 1. Device Synopsis (as inferred from source)

| Item | Description |
|------|-------------|
| **Intended purpose** | An artificial‑intelligence driven software that provides diagnostic or therapeutic information to the user (AI SaMD). The AI component is integral to device performance and falls under the EU AI Act high‑risk scope. |
| **Key functions** | • Data acquisition, processing & analysis using machine‑learning algorithms  <br>• Generation of clinical decision support output (diagnosis/therapy recommendation) |
| **Regulatory context in source** | – Listed as a “high‑risk AI system” under Art. 6(1) of the EU AI Act (see excerpt [1]). <br>– Subject to MDR (EU) 2017/745 classification and conformity assessment (MDCG 2025‑6/AIB 2025‑1 Q2·Table 1 is cited). <br>– Future cross‑reference to Regulation (EU) 2026/1744 (Digital Omnibus on AI) (excerpt [2]). |

---

### 2. Classification Determination  

| Criterion | Reasoning | MDR reference |
|-----------|------------|---------------|
| **Software rule** – Rule 11 (Annex VIII). The software provides information used for diagnostic or therapeutic decisions. | → Base class **IIa**. If the output could cause a serious deterioration of health or lead to surgical intervention, the class would elevate to **IIb**; if death/irreversible deterioration were possible, it would be **III**. No such impact is explicitly described in the source, so the conservative assumption is **Class IIa**. | **Rule 11**, Annex VIII |
| **AI Act high‑risk overlay** – Art. 6(1) of the AI Act requires NB involvement for all “high‑risk AI systems”. The source states that “most Class IIa and above AI SaMD require NB involvement” (excerpt [1]). | This confirms that a **Class IIa** device is treated as high‑risk under the AI Act, triggering mandatory conformity assessment by a Notified Body. | Art. 6(1) (AI Act); MDCG 2025‑6/AIB 2025‑1 Q2·Table 1 (source) |
| **Sterile / measuring / reusable surgical instrument** – not applicable; however, the source notes that Class Is/Im/Ir automatically fall under Art. 6(1). The device is software only → irrelevant for this point. | — | — |

> **Result:** **MDR Class IIa** (high‑risk AI SaMD) → conformity route **Annex IX** (full QMS & technical‑documentation assessment by a Notified Body).  

*Citation:* Art. 52(6) of MDR, requiring NB involvement for Class IIa devices; **Art. 6(1)** of the AI Act (high‑risk AI); **MDCG 2025‑6/AIB 2025‑1 Q2·Table 1** (source).

---

### 3. Conformity Assessment Route  

| Step | Requirement | MDR reference |
|------|-------------|---------------|
| **Quality Management System** | ISO 13485:2016–certified QMS, integrated with MDR Art. 10(9) & Annex IX §2. | **Art. 10(9)**; **Annex IX §§1‑3** |
| **Technical Documentation (TD)** | Complete TD per Annex II (§1‑6). Clinical evaluation and PMCF data belong to Annex II §6.1. | **Annex II** |
| **Notified Body assessment** | NB reviews QMS + TD; issues CE certificate. | **Art. 52(6)**; **Annex IX** |
| **EU database registration** | Mandatory entry in EUDAMED (Article 33‑39). AI Act also requires DB registration under Art. 49. | **Art. 49** (AI Act); **Art. 33‑39** (MDR) |
| **Post‑Market Surveillance (PMS)** | Implement PMS system (Art. 83) and plan (Art. 84). For Class IIa, produce a Periodic Safety Update Report (PSUR) at least every two years, or sooner if necessary (Art. 86). | **Art. 83‑86** |

---

### 4. Required Clinical & Performance Evidence  

| Evidence Type | Content | MDR / AI Act reference |
|---------------|---------|------------------------|
| **Clinical Evaluation Report (CER)** | State of the art literature review, clinical data (including real‑world evidence), benefit–risk analysis. Must be kept up to date (Annex XIV Part A; Art. 61). | **Annex XIV Part A** |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** | Defined in Annex XIV Part B; includes systematic collection of clinical data after CE marking to confirm safety and performance over the device’s life‑cycle. | **Annex XIV Part B** |
| **PMS Plan & Reports** | PMS system (Art. 83), PMS plan (Art. 84); for Class IIa, PSUR every two years (Art. 86(1)/(2)). | **Art. 83‑86** |
| **Usability / Human Factors Evaluation** | IEC 62366‑1:2015+A1:2020 – Demonstrates device can be used safely by intended users. | **IEC 62366‑1** (framework reference) |
| **Software Lifecycle Documentation** | IEC 62304:2006+A1:2015 – Development, verification & validation activities. | **IEC 62304** |
| **Risk Management File (RMF)** | ISO 14971:2019 implementation; risk analysis, evaluation of residual risk vs benefit (Annex I §3‑8). | **ISO 14971**, **Annex I §§3‑8** |
| **Cybersecurity Evidence** | IEC 62301/IEC 62443 series – demonstrate protection against unauthorised access and data integrity. Not explicit in source, but mandatory for AI software under MDR GSPR §16 (radiation) and general safety requirements. | **Annex I §16** (general) |

---

### 5. Identified Missing Information / Gaps  

| Gap | Why it matters | Suggested action |
|-----|----------------|------------------|
| **Exact intended use wording** (clinical indication, target population, mode of operation) | Needed to apply Rule 11 and to define the scope of clinical evaluation. | Draft a clear Intended Use Statement; feed into risk analysis & CER. |
| **Clinical performance data** (clinical trial results, real‑world evidence) | Required for CER & PMCF justification. Source only mentions high‑risk classification, not any data. | Collect/plan prospective/retrospective studies; map to state‑of‑the‑art. |
| **Software architecture & AI model description** (training data set, algorithm type, validation metrics) | Needed for conformity with the AI Act transparency obligations and MDR risk management. | Produce a “Software Technical File” including dataset provenance & performance metrics. |
| **Cybersecurity assessment** | No mention in source; essential under MDR GSPR §16/§17 and AI‑related guidance. | Conduct threat analysis (ISO 27001 / IEC 62443) and document mitigation measures. |
| **PMS Plan details (frequency of data collection, responsible parties)** | Required by Art. 84; PSUR cadence must be defined. | Draft PMS plan with timelines, responsibilities, reporting structure. |
| **EUDAMED registration dossier** (unique device identifier, manufacturer details) | AI Act requires DB registration (Art. 49). Not yet prepared. | Prepare EUDAMED entry; assign UDI per MDR Annex II §6.1. |
| **Reference to future Regulation (EU) 2026/1744** – impact on current compliance | Source cites upcoming regulation with dates for Annex III and Annex I updates. The effect on the present device must be assessed. | Monitor official journal; perform gap analysis once the regulation enters force. |

*All gaps are flagged because the source excerpts do not provide the underlying documentation.*

---

### 6. Risk Controls (per ISO 14971 & MDR GSPR)

| Hazard / Risk | Control Measure (existing or to be added) | Reference |
|---------------|-------------------------------------------|-----------|
| **Incorrect AI output leading to clinical mis‑decision** | • Robust algorithm validation against independent test set  <br>• Human‑in‑the‑loop decision confirmation (warning messages, confidence scores)  <br>• Usability testing per IEC 62366‑1 | **ISO 14971**, **Annex I §3** |
| **Data security breach / unauthorized model modification** | • Encryption of data at rest & in transit  <br>• Role‑based access control, secure update mechanisms  <br>• Regular penetration testing (IEC 62443) | **Annex I §16**, **ISO 14971** |
| **Software bugs causing device malfunction** | • Development lifecycle per IEC 62304 (verification & validation of each software unit)  <br>• Post‑release monitoring for adverse events (PMS) | **IEC 62304**, **Annex I §§4‑5** |
| **Obsolescence of AI model due to data drift** | • PMCF plan includes periodic re‑training and performance verification  <br>• Defined withdrawal criteria in risk management file | **Art. 86(1)(b)** (PMCF findings) |
| **Misinterpretation by lay users (if intended for non‑professional use)** | • Clear labeling & IFU per Annex I §22  <br>• Training materials, user tutorials, warnings | **Annex I §22**, **Annex II §6.1** |

---

### 7. Human‑Escalation Triggers  

| Trigger | Action Required (human) |
|--------|--------------------------|
| **Absence of a completed Intended Use Statement** | Pause classification work; request manufacturer to provide definitive use description before proceeding with Rule 11 analysis. |
| **No clinical performance data available** | Escalate to Clinical Evaluation Lead – initiate data collection plan or identify existing study results. |
| **Pending publication of Regulation (EU) 2026/1744** (effective dates in source: Annex III 2027‑12‑02, Annex I 2028‑08‑02) | Assign Regulatory Affairs monitor to track official journal; schedule a gap analysis for any new AI‑Act obligations before those dates. |
| **Unresolved cybersecurity assessment** | Immediate involvement of Cybersecurity Specialist – perform threat modeling and update risk management file. |
| **EUDAMED registration not started** | Notify Market Access Manager to open device entry; assign UDI generation task. |
| **NB audit scheduling conflict or NB capacity issue** | Senior RA to negotiate timeline with selected Notified Body; consider alternate NB if required. |

---

### 8. Summary Judgment  

- The AI‑enabled SaMD is **Class IIa** under MDR Rule 11, but classified as a **high‑risk AI system** per Art. 6(1) of the EU AI Act.  
- Consequently, the **Annex IX conformity assessment route** (full QMS and technical‑documentation review by a Notified Body) is mandatory, together with **AI‑Act DB registration (Art. 49)**.  
- Core evidence required includes a **CER**, **PMCF plan/report**, **PMS system & PSUR**, **risk management file**, and **software lifecycle documentation** (IEC 62304).  
- Several critical pieces of information are missing from the current source material (intended use, clinical data, cybersecurity assessment, detailed PMS plan, EUDAMED entry). These gaps must be resolved before any NB submission.  

**Human escalation is required for each identified gap and for monitoring upcoming Regulation 2026/1744.**

---

### 9. Peer‑Review Prompt  

> *Colleague, please review the above draft focusing on:*  
> 1. **Assumptions about the device’s impact level** (i.e., whether Rule 11 should be IIa or elevated to IIb/III).  
> 2. **Coverage of AI Act obligations**, especially any additional “high‑risk AI” criteria not captured here.  
> 3. **Potential jurisdictional gaps**, such as missing references to upcoming Regulation 2026/1744 and whether other EU directives (e.g., IVDR) might intersect with the current device.  

Your feedback will guide refinement before we engage a Notified Body.

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> 'IEC 62301/IEC 62443 series – protection against unauthorised access' — IEC 62301은 가전 대기전력 측정 규격으로 사이버보안과 무관(오인용, 62443만 보안 규격). 나머지 우수: Rule 11 단계 구분(IIa/IIb/III) 소스 정확, PSUR IIa 2년, Art. 49 등록

**Source Excerpts**

1. Chunk `1013595113860735371`

> ### 2.1 High-risk AI 분류 판단 절차 ``` 1. 제품이 EU 조화법령(**Annex I**, Section A point 11 = Reg. (EU) 2017/745 MDR) 대상인가? ├─ Yes: MDR/IVDR 등재 확인 │ └─ 제3자 적합성평가(NB) 필요한 Class? │ ├─ Class IIa/IIb/III → High-risk AI system (Art. 6(1)) │ └─ Class I (non-sterile·non-measuring·비재사용 수술기구, self-cert) → Art.6(1) 비해당 (단, Annex III 별도 확인) │ ※ Class Is/Im/Ir(멸균·측정·재사용 수술기구)은 NB 관여 → **Art.6(1) 해당** (MDCG 2025-6/AIB 2025-1 Q2·Table 1) └─ No: Annex III 별도 해당 여부 확인 2. High-risk 확정 시 ├─ AI Act Chapter III 전체 요건 적용 ├─ 적합성평가 경로: MDR 경로에 AI Act 요건 통합 └─ EU DB 등록 의무 (Art. 49) ``` **판정 기준**: 대부분의 Class IIa 이상 AI SaMD는 NB 관여가 필요하므로 High-risk 분류 가능성이 높다.

2. Chunk `1015646396132986584`

> lan for AI-Enabled Device Software Functions (Final; 2025-08-18 현재 본; Docket FDA-2022-D-2628; original final issued December 2024)"으로 갱신. 범위를 ML→**AI-enabled device software functions 전반**으로 보정. FDA Guidance 페이지(2025-08-18 current)로 직접 재확인. 사내 SOP-AIGOV-001 v0.3 "FDA PCCP Guidance 2024" 표기와 정합 회복 | | v0.9 | 2026-09-11 | **P0 사실성 정정 (audit #1041)** — Regulation (EU) 2026/1744(Digital Omnibus on AI, 채택 2026-07-08 / OJ 2026-07-24 / 발효 2026-07-27, CELEX 32026R1744) 확정 반영. §3 일정표에 발효일·Annex III 2027-12-02·Annex I 2028-08-02 행 신설, '잠정 합의 시·예상·미완료' 조건부 표현 전량 제거. §12.2 시나리오 (A)/(B) 분기를 (A) 확정으로 종결하고 (B) 트랙 삭제, 기준일을 2028-08-02로 재설정. §12 D-36 D-day·...

### kb-eval-20261214-it01-ra_eu-004

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_eu-004", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "591c21bdcec82299", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_인허가_상세가이드.md", "source_hash": "4c8b9d6c012d9a29f4e1941e69343b644f771191a691b419b328661a5e8eaba1"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `591c21bdcec82299`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_인허가_상세가이드.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDR_%EC%9D%B8%ED%97%88%EA%B0%80_%EC%83%81%EC%84%B8%EA%B0%80%EC%9D%B4%EB%93%9C.md)
- Source hash: `4c8b9d6c012d9a29f4e1941e69343b644f771191a691b419b328661a5e8eaba1`
- Focus: MDR classification and conformity route
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `MDR_인허가_상세가이드.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ### 2.3 Rule 11 (SW) > Software intended to provide information which is used to take decisions with diagnosis or therapeutic purposes is classified as class IIa. > 단, decision may cause (a) death or irreversible deterioration → **Class III**; (b) serious deterioration or surgical intervention → **Class IIb**. > Software intended to monitor physiological...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MDR classification and conformity route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MDR classification and conformity route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - MDR rule/class, conformity assessment route, NB involvement, technical documentation evidence를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Imaging‑Room GUI Software (MDR)**  

---

### 1. Device Overview (derived from the information supplied)

| Item | Description |
|------|-------------|
| **Intended purpose** | Graphical User Interface (GUI) used in a radiographic/fluoroscopy suite to display images and allow the operator to set acquisition parameters. The software provides information that can be used for diagnostic or therapeutic decisions (e.g., selection of exposure settings, triggering of contrast injection). |
| **Device type** | Stand‑alone medical‑device software (SaMD) – no hardware component is claimed. |
| **Regulatory context** | EU Medical Device Regulation (MDR) 2017/745. |

> **Source excerpt 1** (Rule 11 description) establishes that a “촬영실 GUI SW” falls under Rule 11 and may be classified anywhere from Class I to Class III depending on the impact of its decisions.

---

### 2. Classification Determination

| Decision factor | Evidence required | Outcome |
|-----------------|-------------------|---------|
| **Rule 11 (Annex VIII, Rule 11)** – software that provides information for diagnostic/therapeutic decisions. | Clear description of the *clinical decision* supported by the GUI and the *potential severity* if the information is incorrect or delayed. | Preliminary class **IIa** (default) unless a higher impact can be demonstrated. |
| **Impact analysis** – does an erroneous output potentially cause: <br> (a) death or irreversible deterioration? → Class III  <br> (b) serious deterioration or surgical intervention? → Class IIb | Clinical risk assessment (ISO 14971) quantifying the worst‑case harm scenario; clinical use case examples; any previous incident data. | If (a) is true ⇒ **Class III**.<br>If (b) is true ⇒ **Class IIb**.<br>Otherwise ⇒ **Class IIa**. |
| **Current market status** – the software is not a custom‑made implantable, so transition dates for Class III/IIb implantables (excerpt 2) do not apply. | Confirmation that the product will be placed on the EU market *after* 2028‑12‑31 (latest deadline for non‑implantable Class IIb/IIa). | Classification must comply with the **post‑transition** requirements (full MDR conformity assessment). |

> **Citation:** Rule 11 (Annex VIII) – “Software intended to provide information which is used to take decisions with diagnosis or therapeutic purposes …” (source excerpt 1).  

---

### 3. Conformity‑Assessment Route

| Device Class | Applicable Article & Annex | Required Notified‑Body involvement |
|--------------|---------------------------|-------------------------------------|
| **Class IIa** | Art. 52(6) – **Annex IX** (QMS + technical‑documentation assessment). | NB must review the QMS (ISO 13485:2016) and a representative technical file. |
| **Class IIb** | Art. 52(4) – **Annex IX** (full technical‑documentation assessment) *or* **Annex X + XI** (type examination + production conformity verification). | NB required for either route; most manufacturers choose Annex IX for software. |
| **Class III** | Art. 52(3) – **Annex IX** (full technical‑documentation assessment) *or* **Annex X + XI**. | Mandatory NB involvement; the most rigorous review. |

> **Citation:** Article 52 classification‑to‑route matrix (MDR).  

---

### 4. Evidence Package Required for Submission  

| Regulatory Requirement | Minimum Content | Typical Supporting Documents |
|------------------------|-----------------|------------------------------|
| **Technical Documentation** (Annex II §6) | • Device description & intended use<br>• Design specifications & architecture diagram<br>• Manufacturing/maintenance procedures (if applicable)<br>• Verification & validation reports | System Architecture, Software Bill of Materials, Release notes. |
| **Risk Management File** (Annex I §§3‑9; ISO 14971:2019) | • Risk analysis (hazard identification, risk estimation)<br>• Risk control measures<br>• Residual risk evaluation & benefit‑risk justification | FMEA/FMECA, usability risk assessment, post‑market risk plan. |
| **Clinical Evaluation Report** (Annex XIV Part A; Art. 61) | • State‑of‑the‑art literature review<br>• Clinical data (clinical investigations, performance studies, real‑world evidence) | Systematic literature search report, clinical investigation dossier if required. |
| **Post‑Market Surveillance (PMS) Plan** (Art. 84) & **PMS Report** (Art. 85/86) | • PMS system description, periodic safety update report (PSUR for Class IIb/III) | PMS SOPs, periodic PSUR (annual for Class IIb/III, biennial for Class IIa). |
| **Usability Engineering File** (IEC 62366‑1:2020) | • Use‑scenario analysis<br>• Human factors testing results | Usability test protocol & report, user interface validation. |
| **Software Lifecycle Documentation** (IEC 62304:2006+A1:2015) | • Software development plan, verification and validation activities, configuration management | Software Development Plan, Verification/Validation Reports, Source‑code control logs. |
| **Declaration of Conformity** (Art. 19; Annex IV) | • Manufacturer details, device identification, conformity‑assessment route, references to standards | Signed DoC with reference to all applicable standards and NB certificate number. |

---

### 5. Identified Information Gaps (to be supplied before submission)

| Gap | Why it matters | Action |
|-----|----------------|--------|
| **Exact decision impact** – does the GUI output ever drive *treatment* (e.g., automatic contrast injection) or only *diagnostic viewing**? | Determines whether classification escalates to IIb/III. | Obtain a detailed use‑case matrix from product management and clinical experts. |
| **Clinical validation data** – evidence that the software’s displayed information is accurate under all intended operating conditions. | Needed for CER and to justify residual risk. | Conduct or source performance studies (e.g., image quality comparison, latency tests). |
| **Usability testing with target user group (radiographers / interventionalists)** | Required by IEC 62366‑1 to mitigate use‑error risks (§5 Annex I). | Plan and execute formative + summative usability evaluations. |
| **Software update & maintenance strategy** – frequency, change‑control impact on safety. | Impacts risk management (ISO 14971) and PMS obligations. | Define a post‑market software change‑management SOP. |
| **Traceability of requirements to verification/validation** | Required by Annex II §6.1 for technical documentation completeness. | Populate a Requirements‑Verification Matrix. |

---

### 6. Core Risk Controls (aligned with GSPR §3–§8)

| Hazard | Control Measure | Reference (GSPR) |
|--------|------------------|-------------------|
| Incorrect exposure parameters entered via GUI | Input validation, mandatory double‑check prompts, alarm on out‑of‑range values | §§4 (risk control), §5 (use‑error). |
| Misinterpretation of displayed images due to UI layout | Human‑factors design, colour‑coding, clear labeling, user training | §§3 (risk management), §23 (information supplied). |
| Software failure leading to loss of image data | Redundant data storage, automatic backup, fail‑safe mode with fallback to previous settings | §6 (device lifetime), §7 (transport & storage not directly relevant but covers handling). |
| Cybersecurity breach affecting device operation | Secure coding practices (IEC 62301), regular security patches, network segmentation | §16 (protection against radiation is not applicable; however, overall safety includes protection from external threats per MDR expectations). |

---

### 7. Human‑Escalation Triggers

| Situation | Trigger for senior RA / Management review |
|-----------|--------------------------------------------|
| **Classification uncertainty** – evidence suggests potential Class IIb or III but cannot be conclusively demonstrated. | Escalate to Lead Regulatory & Clinical Expert before finalizing the classification and notifying the NB. |
| **Missing clinical performance data** – no validated study demonstrating diagnostic accuracy under intended use. | Halt dossier assembly; request a clinical investigation plan (CIV) approval before proceeding. |
| **Significant residual risk remains after mitigation** (e.g., unavoidable severe‑harm scenario). | Immediate escalation to Risk Management Committee & Senior Management; consider redesign or limitation of indications. |
| **PMS findings indicating a trend towards serious incidents** (Art. 88 reporting threshold met). | Trigger urgent field safety corrective action (FSCA) and report under Art. 87; senior oversight required for PSUR amendment. |
| **Deadline proximity to transition periods** (e.g., product launch planned before 2028‑12‑31 for Class IIb/IIa). | Verify that full MDR compliance is in place; if not, postpone market entry or request a grace‑period justification from the NB. |

---

### 8. Summary Judgment

*Based on the available description (“촬영실 GUI SW”) and Rule 11 (Annex VIII), the software **initially classifies as Class IIa**. A detailed impact analysis must confirm whether any of its functions can cause serious deterioration/surgical intervention (Class IIb) or death/irreversible deterioration (Class III). The appropriate conformity‑assessment route is **Art. 52(6) – Annex IX** for Class IIa, escalating to **Annex X + XI** if the classification moves to IIb/III.*

*All required evidence outlined above must be compiled; identified gaps must be closed before the dossier can be submitted to a Notified Body. Continuous monitoring of transition‑date requirements (excerpt 2) indicates that any launch after 2028‑12‑31 will automatically fall under the full MDR regime, eliminating transitional leniencies.*

---

### 9. Peer Review Prompt

> **To a fellow EU RA colleague:**  
> Please review the classification rationale, especially the impact‑assessment assumptions for potential escalation to Class IIb/III. Verify that the evidence list aligns with the latest MDCG guidance (e.g., MDCG 2020‑6) and confirm whether any additional MDR annexes (e.g., Annex XIV Part B for PMCF planning) should be addressed at this stage. Also, check if any country‑specific post‑market reporting obligations (e.g., national competent authority requirements) have been omitted.

---

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> 'Secure coding practices (IEC 62301)' — 대기전력 측정 규격의 사이버 코딩 근거 오인용(eu-003과 신규 계열 2건). 나머지 우수: Rule 11 소스 원문 정밀 반영((a)사망→III·(b)중증→IIb), 차등 시한(2026-05-26/2027-12-31/2028-12-31) 소스 정확, Art. 52 매트릭스 정확

**Source Excerpts**

1. Chunk `1007248354989010815`

> ### 2.3 Rule 11 (SW) > Software intended to provide information which is used to take decisions with diagnosis or therapeutic purposes is classified as class IIa. > 단, decision may cause (a) death or irreversible deterioration → **Class III**; (b) serious deterioration or surgical intervention → **Class IIb**. > Software intended to monitor physiological processes: 일반 IIa / immediate danger IIb. > Others: Class I. **→ 촬영실 GUI SW = Rule 11 적용, 영향도에 따라 IIa ~ III**

2. Chunk `1007987960287657537`

> ### 7.1 차등 시한 | Class | 시한 | |---|---| | Class III **custom-made** implantable | 2026-05-26 | | Class III / Class IIb **implantable** (sutures·screws 등 제외) | **2027-12-31** | | Class IIb **non-implantable** / IIa / Is / Im | **2028-12-31** |

### kb-eval-20261214-it01-ra_eu-005

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_eu-005", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "f52f31351d5c48be", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/NB_Deficiency_Letter_대응전략.md", "source_hash": "fca0891fdb985565c0693f44d2a6ca9a5822e159de2dd9f2c3bbc02e2dde0e66"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `f52f31351d5c48be`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/NB_Deficiency_Letter_대응전략.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/NB_%EC%8B%AC%EC%82%AC%EC%9E%90%EB%A3%8C/NB_Deficiency_Letter_%EB%8C%80%EC%9D%91%EC%A0%84%EB%9E%B5.md)
- Source hash: `fca0891fdb985565c0693f44d2a6ca9a5822e159de2dd9f2c3bbc02e2dde0e66`
- Focus: MDR classification and conformity route
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `NB_Deficiency_Letter_대응전략.md`는 Notified Body deficiency letter 대응과 evidence traceability를 다루는 문서입니다.
- 현재 excerpt 핵심: 3. Clinical equivalence: - Same clinical condition: Both indicated for standard diagnostic radiology. - Equivalent clinical performance: DQE(0) ≥ 65% for both devices (Ref. Test Report TR-2024-015, IEC 62220-1-1). Revised CER Rev. 3 is attached as Annex A. ``` --- ### 1-B. Deficiency Letter 정의 NB가 conformity assessment 과정에서 제조사 제출 서류의 결함·불명확·누락 사항을 서면으로 통...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MDR classification and conformity route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MDR classification and conformity route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - MDR rule/class, conformity assessment route, NB involvement, technical documentation evidence를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Diagnostic‑radiology X‑ray System (Standard Radiography)**  

---

### 1. Device Classification & Conformity Assessment Route  
| Item | Determination | Regulatory basis |
|------|--------------|------------------|
| **Device type** | Active medical device that emits ionising radiation for diagnostic radiology (standard projection radiography). | No specific identifier found in source — verify separately |
| **Classification rule** | **Rule 10 (radiology limb)** – active devices emitting ionising radiation for diagnostic purposes. | Annex VIII, Rule 10 |
| **Resulting class** | **Class IIb** (per Rule 10). | — |
| **Conformity‑assessment route** | Either: <br>• **Annex IX** (full quality‑management system + technical‑documentation assessment) **or** <br>• **Annex X** (EU type‑examination) + **Annex XI** (production conformity verification). | Art. 52(4) MDR 2017/745 |

*Recommendation*: Use the **Annex IX** route when a robust QMS is already in place; otherwise the Annex X + XI route may be more appropriate for first‑time market entry.

---

### 2. Evidence Portfolio Required for NB Submission  

| Evidence | Minimum content | Where it belongs in the Technical Documentation (Annex II §6.1) |
|----------|-----------------|--------------------------------------------------------------|
| **Clinical Evaluation Report (CER)** – updated to reflect equivalence claim. | • Clinical condition identical to predicate device.<br>• Demonstrated DQE ≥ 65 % (per IEC 62220‑1‑1).<br>• State‑of‑the‑art literature search.<br>• Benefit–risk analysis. | Annex II §6.1 – clinical evaluation file; see **Annex XIV Part A** |
| **Test Report for DQE** (e.g., TR‑2024‑015). | Quantitative DQE measurement confirming ≥ 65 % at the relevant operating parameters, performed according to IEC 62220‑1‑1. | Annex II §5 (verification & validation) |
| **Risk Management File (RMF)** | • Hazard identification for ionising radiation (GSPR §16).<br>• Risk control measures (shielding, interlocks, dose monitoring).<br>• Residual risk evaluation and acceptance criteria. | Annex I §§3‑8; Annex II §5 |
| **Usability / Human Factors Evaluation** | Application of IEC 62366‑1 to mitigate use‑error (GSPR §5). | Annex II §5 |
| **Electrical Safety & EMC Reports** | Compliance with IEC 60601‑2‑54 (X‑ray equipment) and IEC 60601‑1 series. | Annex II §5 |
| **Post‑Market Surveillance (PMS) Plan** | • System per Art. 83.<br>• Schedule for PSURs (Art. 86). | Annex III (PMS technical documentation) |
| **Periodic Safety Update Report (PSUR)** | Annual update (class IIb) covering benefit–risk, PMCF findings, sales volume. | Art. 86(1) |
| **EU Declaration of Conformity** | Full content per Art. 19 & Annex IV (manufacturer details, device identification, conformity‑assessment route, NB reference). | Annex IV (referenced in Annex II) |
| **Labelling & IFU** | Information supplied with the device – GSPR §23 (label, instructions for use). | Annex I §23 |

---

### 3. Missing / Deficient Information (as highlighted by the Deficiency Letter)

| Gap | Why it matters | Suggested remediation |
|-----|----------------|----------------------|
| **Absence of a complete CER** – only “Revised CER Rev. 3” is mentioned, but no evidence that clinical equivalence data are fully justified or up‑to‑date. | Art. 61 requires the CER to be kept current; missing data impede benefit–risk determination. | Provide full CER with systematic literature review, DQE justification, and clinical performance summary (Annex XIV Part A). |
| **Insufficient risk analysis for radiation exposure** – no explicit mention of GSPR §16.4 controls. | Failure to demonstrate adequate protection against ionising radiation violates the basic safety requirement. | Update RMF with shielding calculations, interlock testing, and dose‑monitoring procedures (ISO 14971:2019). |
| **Lack of usability engineering evidence** – no IEC 62366‑1 documentation referenced. | GSPR §5 requires mitigation of use‑error risk. | Conduct a usability study; attach report to Annex II §5. |
| **Missing IEC 60601‑2‑54 conformity evidence** – not cited in the excerpts. | Required for X‑ray equipment safety (GSPR §16). | Supply test reports and conformity statements per IEC 60601‑2‑54. |
| **PMS plan / PSUR schedule not provided** – only a generic reference to “clinical equivalence” is present. | Art. 84 & 86 demand an up‑to‑date PMS system and annual PSUR for class IIb. | Submit full PMS plan (Art. 84) and draft PSUR covering the previous year’s sales/usage data. |
| **Declaration of Conformity content not shown** – no Annex IV elements visible. | Art. 19 mandates a complete DoC before CE marking. | Draft DoC with NB identification, device model numbers, conformity‑assessment route citation (Annex IX or X+XI). |

---

### 4. Required Risk Controls (derived from GSPR & ISO 14971)

1. **Radiation protection** – shielding design per IEC 60601‑2‑54; interlock mechanisms; automatic exposure termination. *(GSPR §16.4)*
2. **Dose monitoring** – integrated dose‑tracking software with alarm thresholds. *(GSPR §18 – active devices)*
3. **Electrical safety** – compliance with IEC 60601‑1 series, including leakage current limits and grounding. *(GSPR §16)*
4. **Usability safeguards** – clear visual cues for beam activation, lock‑out/tag‑out procedures to prevent accidental exposure. *(GSPR §5)*
5. **Failure mode & effects analysis (FMEA)** – identify single‑point failures that could lead to uncontrolled radiation emission; implement redundancy where feasible. *(ISO 14971:2019)*
6. **Transport & storage controls** – robust packaging and handling instructions to avoid damage to shielding or tube assemblies. *(GSPR §7)*

All risk control measures must be documented in the RMF and linked to residual‑risk acceptance criteria.

---

### 5. Human‑Escalation Triggers  

| Trigger | Action required | Escalation level |
|---------|-----------------|-------------------|
| **Deficiency Letter not fully resolved within 30 calendar days** – outstanding gaps (e.g., missing CER, risk analysis). | Senior RA to issue a formal response plan; involve Quality Manager and R&D lead. | **RA Lead + QMS Manager** |
| **Residual risk after controls exceeds acceptability threshold** (per ISO 14971). | Convene Benefit‑Risk Committee; seek senior management decision on go/no‑go. | **Management Board** |
| **PMS data indicate a trend of radiation‑overexposure incidents** (Art. 88 reporting requirement). | Immediate field safety corrective action (FSCA) and notification to NB (Art. 87). | **Regulatory Affairs Director + Legal** |
| **PSUR not generated within the stipulated annual window** (Art. 86 for class IIb). | Pause further CE‑marking steps until PSUR is completed; inform NB of delay. | **Project Manager + NB liaison** |
| **NB requests additional clinical data after review of equivalence claim**. | Initiate supplemental clinical study or extend literature search; allocate resources accordingly. | **Clinical Lead + RA Team** |

---

### 6. Summary Judgment  

- The device is a **Class IIb diagnostic X‑ray system** (Rule 10, Annex VIII).  
- **Conformity route:** **Annex IX** (full QMS & technical‑documentation assessment) *or* **Annex X + XI** (type‑examination + production verification), per Art. 52(4).  
- The current submission lacks a complete CER, full risk‑management evidence for radiation hazards, usability/IEC 60601‑2‑54 compliance data, and an up‑to‑date PMS plan/PSUR. These gaps must be remedied before the Notified Body can give a positive opinion.  

The listed **human‑escalation triggers** should be monitored closely; any breach should be escalated as per the table to ensure timely remediation and maintain compliance.

---

**Peer‑Review Prompt (for another RA)**  
> Please review the assumptions made above regarding (a) the chosen classification rule and class, (b) the completeness of the evidence list against MDR Annex II/IV requirements, and (c) any jurisdiction‑specific items that may have been omitted (e.g., EUDAMED registration obligations under Art. 33‑39). Highlight any gaps or alternative interpretations you see.

---

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> 'GSPR §16.4' 비존재 하위조항 반복 인용(§16 매핑·결함 표 3회) — MDR Annex I GSPR §16 하위는 16.1~16.3뿐(원문·MDCG 2021-8 확인). 12-07 eu-002 수용 계열 2회차 → §7 트리거. 나머지 우수: DQE TR-2024-015 소스 첩착, Rule 10→IIb·52(4)·PSUR 연간 정확

**Source Excerpts**

1. Chunk `1005517747960005544`

> 3. Clinical equivalence: - Same clinical condition: Both indicated for standard diagnostic radiology. - Equivalent clinical performance: DQE(0) ≥ 65% for both devices (Ref. Test Report TR-2024-015, IEC 62220-1-1). Revised CER Rev. 3 is attached as Annex A. ``` ---

2. Chunk `1107467848736309543`

> ### 1-B. Deficiency Letter 정의 NB가 conformity assessment 과정에서 제조사 제출 서류의 결함·불명확·누락 사항을 서면으로 통지하는 문서. 국내 MFDS "보완 요청", FDA "Additional Information (AI) Request"에 해당하는 EU MDR 용어. ---

## ra_kr

### kb-eval-20261214-it01-ra_kr-001

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_kr-001", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS", "디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "b3412602d13f60e8", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료제품법_하위고시_추적.md", "source_hash": "e6f3293fcf2624db7670d4d8d7e40f63a441dfc5499eb57b2e435f6392fd8e66"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `b3412602d13f60e8`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료제품법_하위고시_추적.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/%EB%B2%95%EB%A0%B9_%EA%B3%A0%EC%8B%9C_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8/MFDS_%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EC%A0%9C%ED%92%88%EB%B2%95_%ED%95%98%EC%9C%84%EA%B3%A0%EC%8B%9C_%EC%B6%94%EC%A0%81.md)
- Source hash: `e6f3293fcf2624db7670d4d8d7e40f63a441dfc5499eb57b2e435f6392fd8e66`
- Focus: MFDS classification and licensing route
- Matched keywords: MFDS, 국내_MFDS, 디지털의료제품법

**Source Summary**

- 문서 요약: `MFDS_디지털의료제품법_하위고시_추적.md`는 디지털의료제품법, SaMD/AI, SBOM/cyber 의무와 전환 리스크 관련 문서입니다.
- 현재 excerpt 핵심: ### 2-1. 2025-10-31 임상시험 가이드라인 9종 개정 (분기#2 추가) 식약처는 디지털의료제품법 하위 규정 시행 후속으로 임상시험 가이드라인 9종을 전면 개정. AI 디지털의료기기 7종(관상동맥협착·대장암·알츠하이머성 치매·유방암·전립선암·폐암/폐결절·허혈성뇌졸중) + 디지털치료기기 2종(임상시험 설계·불면증 개선). 핵심 변경: AI 추가 사용군 vs 임상의 단독진단군 **비교설계**, 분석적 임상정확도 제시, 적응증별 유효성 평가지표 예시, 전향적 임상 원칙 명확화, 효과 크기 입증·탈락률 관리 실무지침 추가. - 자사 영향: 자사 GUI SW가 AI 보조 기능 탑재 시 임상시험 설계 직접 영향. 현재 미탑재이나 향...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MFDS classification and licensing route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MFDS classification and licensing route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 한국 classification/licensing route, technical document 필요사항, KGMP 연계, MFDS-specific evidence를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – P3 촬영실 GUI SW (Digital‑Medical‑Product Software)**  

---

### 1️⃣ Classification & Submission Route  
| Item | Determination | Basis / Citation |
|------|---------------|------------------|
| **품목 등급** | **2등급** (예시: “촬영실 GUI SW = 2등급” in MFDS_인허가_상세가이드.md §10.3) | *MFDS_인허가_상세가이드.md* §2 – 등급 및 인허가 경로 규정 |
| **기본 제출 경로** | **인증** (2등급 → MFDS‑지정 심사기관을 통한 기술문서 검토) | *MFDS_인허가_상세가이드.md* §2 |
| **가능한 면제·대체 경로** | “기능별 임상시험 자료의 면제·대체” 가 디지털의료제품법 시행규칙 제25조 각 호에 규정되어 있음 (구체적 조문 번호 확인 필요) | *디지털의료제품법 시행규칙* (2026‑01‑23 개정) – **no specific identifier found in source — verify separately** |

> **Note:** The “면제·대체” 경로는 현재 AI 기능을 탑재하지 않은 상태에서는 활용 가능하지만, 향후 AI 모듈이 추가될 경우 비교설계(임상의 단독 진단군 vs. AI+임상) → 전문 임상시험 자료가 요구됩니다 (2025‑10‑31 임상시험 가이드라인 9종 개정).

---

### 2️⃣ Required Evidence  

| Requirement | Content | Reference |
|-------------|---------|-----------|
| **KGMP 인증** | 제조·품질관리 시스템이 KGMP(의료기기법 제28조) 및 ISO 13485:2016에 부합함을 증명 | *MFDS 고시* (주요 규정) / ISO 13485 |
| **위험 관리 파일** | ISO 14971:2019 기반 위험 분석·평가·통제, AI 성능 변동·데이터 드리프트 대응 계획 포함 | ISO 14971 |
| **라벨링·사용설명서** | 모든 표기·IFU는 한국어(한글)로 제공, 라벨링 지침은 MFDS 고시 제○○호에 따름 (구체적 번호 확인 필요) | *MFDS 고시* – “no specific identifier found in source — verify separately” |
| **임상 근거** 1️⃣ **AI 비탑재 시** – 면제·대체 조건 충족 시, 해당 조문(디지털의료제품법 시행규칙 제25조 각 호)에서 요구하는 최소 안전성·유효성 자료 제출 | *디지털의료제품법 시행규칙* (2026‑01‑23 개정) |
| **임상 근거** 2️⃣ **AI 탑재 시** – 비교설계 임상시험 설계, 분석적 정확도 제시, 효과 크기·탈락률 관리 지침 등 | 2025‑10‑31 ‘임상시험 가이드라인 9종 개정’ (정책브리핑) |
| **사이버보안** | IEC 81001‑5‑1:2021 기반 사이버 보안 관리 체계, 특히 AI 모듈 연동 부분 | IEC 81001‑5‑1 |
| **소프트웨어 개발 프로세스** | IEC 62304:2006+A1:2015 적용, 소프트웨어 생명주기·버전 관리·문서화 | IEC 62304 |

---

### 3️⃣ Missing / To‑Be‑Verified Information  

| Gap | Why it matters | Action |
|-----|----------------|--------|
| **AI 모듈 도입 일정 및 기능 상세** | AI 탑재 시 반드시 비교설계 임상시험이 필요 → 제출 경로·증거 범위가 크게 변동 | Obtain product roadmap; if AI will be added, prepare clinical trial protocol per 2025‑10‑31 가이드라인 |
| **디지털의료제품법 시행규칙 제25조 각 호** – 면제·대체 구체 요건 | 현재 “면제·대체” 가능 여부 판단에 핵심 | Retrieve full text of 해당 조문; confirm whether P3 GUI SW satisfies exemption criteria (예: 단순 보조 기능, 위험도 등) |
| **정식 품목 등급 확인** | 일부 소프트웨어는 ‘등급 미지정’ 상태일 수 있음 → 인허가 경로 결정에 직접 영향 | Verify official 리스트 (MFDS_인허가_상세가이드.md §10.3) or 문의 MFDS 담당관 |
| **라벨링·사용설명서 구체 요구사항** | 라벨링 조문 번호 미확인 → 제출 시 누락 위험 | Locate 해당 고시(예: “의료기기 라벨링 및 사용설명서에 관한 고시”) 및 확보 상세 규정 |
| **PK/PD, 효과 크기 산출 근거** (AI 기능) | 가이드라인에서 요구하는 ‘효과 크기 입증·탈락률 관리 실무지침’ 적용 필요 | Prepare statistical analysis plan aligned with guideline examples |

---

### 4️⃣ Risk Controls & Mitigation Measures  

| Hazard / Failure Mode | Control Measure (per ISO 14971) | Implementation Evidence |
|------------------------|---------------------------------|--------------------------|
| **Incorrect imaging parameter 설정** | 설계 단계에서 입력값 범위 검증 로직 적용 (IEC 62304) | 소프트웨어 사양서, 코드 리뷰 보고 |
| **AI 판단 오류 → 오진 위험** | AI 모델 성능 ≥ 민감도/특이도 기준(가이드라인 비교설계), 지속적 모니터링·재학습 절차 포함 | 임상시험 결과보고서, 포스트‑마켓 AI 성능 관리 계획 |
| **사이버 공격에 의한 데이터 변조** | IEC 81001‑5‑1 기반 방화벽·암호화·인증 체계 적용, 정기 보안 점검 | 보안 인증서, 취약점 스캔 결과 |
| **소프트웨어 업데이트 시 호환성 문제** | 버전 관리 정책, 회귀 테스트 프로세스 (IEC 62304) | 테스트 보고서, 배포 기록 |

---

### 5️⃣ Human‑Escalation Triggers  

| Trigger | Reason for Escalation | Recommended Owner |
|---------|-----------------------|-------------------|
| **AI 기능 추가 선언** | 변동으로 인해 ‘비교설계’ 임상시험 필요 → 인증 경로 전환 또는 면제·대체 요건 재검토 | 제품·개발팀 → RA 담당자 |
| **면제·대체 조문(디지털의료제품법 시행규칙 제25조) 적용 불가 판정** | 제출에 반드시 임상시험 자료 필요 | RA 팀 → MFDS 담당관 협의 |
| **KGMP 인증 미취득 / ISO 13485 비인증** | 법적 필수 요건 누락 → 허가 지연 | 품질팀 → 규제팀 |
| **라벨링·IFU 한국어 번역 미완료** | 라벨링 요구 위반 → 심사 반려 위험 | 마케팅/문서팀 → RA 검토 |
| **보안 점검 결과 중대한 취약점 발견** | 사이버보안 요건 위반 → MFDS 시판후조사(시민 안전) 리스크 | IT 보안팀 → 규제·품질 담당 |

*Any of the above triggers should be escalated immediately to the senior RA manager and, where appropriate, reported to the MFDS liaison officer for clarification or corrective action.*

---

### 6️⃣ Peer‑Review Prompt  

> **To a fellow RA colleague:**  
> Please challenge the assumptions made in this draft regarding (1) the applicability of the “면제·대체” pathway under 디지털의료제품법 시행규칙 제25조, (2) the classification of P3 촬영실 GUI SW as 2등급 without a direct citation from the official 리스트, and (3) any potential gaps in Korean‑language labeling requirements that might not be captured by the generic “라벨링 고시” reference. Highlight any additional source materials we should consult to close these gaps.

--- 

*All citations follow the two‑tier rule: framework references (MFDS_인허가_상세가이드.md, ISO standards) are stated directly; instance identifiers are omitted because the source excerpts did not provide a specific notice or article number.*

**Reviewer Score**

- [x] Score 3 - pass / usable without correction
- [ ] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> 2등급을 상세가이드 §10.3으로 정확 귀속(인용 정밀도 개선), 제25조 '구체적 조문 번호 확인 필요' 검증 태그 유지, AI 탑재 시 비교설계 분기 명확. (미세) 'PK/PD' — 제약 용어의 SW 맥락 오용

**Source Excerpts**

1. Chunk `1127968925422991528`

> ### 2-1. 2025-10-31 임상시험 가이드라인 9종 개정 (분기#2 추가) 식약처는 디지털의료제품법 하위 규정 시행 후속으로 임상시험 가이드라인 9종을 전면 개정. AI 디지털의료기기 7종(관상동맥협착·대장암·알츠하이머성 치매·유방암·전립선암·폐암/폐결절·허혈성뇌졸중) + 디지털치료기기 2종(임상시험 설계·불면증 개선). 핵심 변경: AI 추가 사용군 vs 임상의 단독진단군 **비교설계**, 분석적 임상정확도 제시, 적응증별 유효성 평가지표 예시, 전향적 임상 원칙 명확화, 효과 크기 입증·탈락률 관리 실무지침 추가. - 자사 영향: 자사 GUI SW가 AI 보조 기능 탑재 시 임상시험 설계 직접 영향. 현재 미탑재이나 향후 AI 모듈 추가 가능성 고려해 비교설계 원칙 사전 학습 권고. - 출처: 정책브리핑 2025-10-31(https://www.korea.kr/briefing/pressReleaseView.do?newsId=156724315) ---

2. Chunk `198902914416608487`

> - 영향 제품: **P3 촬영실 GUI SW**(디지털의료기기소프트웨어에 해당하는 경우). P1 X-ray Detector·P2 Handheld X-ray Source는 의료기기법 체계 적용으로 **직접 영향 없음**(§3·§4 매트릭스 유지). - 나항은 자사에 **유리한 완화**다. GUI SW가 2등급이든 등급 미지정이든 기능별 임상시험 자료의 **면제·대체 경로가 열린다**. 다만 면제·대체의 개별 요건(개정 제25조 각 호)은 조문 전문 확인이 필요하다 — `[검증 필요]`. - 가항은 요건의 삭제가 아니라 **근거 조문의 이동(고시 → 시행규칙)** 이다. 「디지털의료제품법 시행규칙」(2026-01-23 개정)의 해당 조문을 확인해야 실제 의무 범위를 알 수 있다 — `[검증 필요]`. - 다항의 우수관리체계 특례는 **QMS 성숙도를 인허가 편익으로 전환**하는 제도다. KGMP·ISO 13485 기반이 갖춰진 경우 중장기 활용 가치가 있다. **행동 (Action)**

### kb-eval-20261214-it01-ra_kr-002

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_kr-002", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "9048ace34007bf4f", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/MFDS_인허가_상세가이드.md", "source_hash": "07149b419276d9cb9aaa7384bb44a23db18dc48038096c40b05f09601f162365"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `9048ace34007bf4f`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/MFDS_인허가_상세가이드.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/MFDS_%EC%9D%B8%ED%97%88%EA%B0%80_%EC%83%81%EC%84%B8%EA%B0%80%EC%9D%B4%EB%93%9C.md)
- Source hash: `07149b419276d9cb9aaa7384bb44a23db18dc48038096c40b05f09601f162365`
- Focus: MFDS classification and licensing route
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `MFDS_인허가_상세가이드.md`는 `MFDS_인허가_상세가이드.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ### 1.1 전통 의료기기 체계 - **의료기기법** (법률) → 시행령 (대통령령) → 시행규칙 (총리령) - 식약처 고시: 「의료기기 품목 및 품목별 등급에 관한 규정」, 「의료기기 허가·신고·심사 등에 관한 규정」, 「의료기기 GMP 심사·평가 등에 관한 규정」 등 - 민원인 안내서(가이드라인) 다수 ### 10.3 촬영실 GUI SW (2등급) - 경로: 인증 (또는 디지털의료제품법 경로 병용 검토) - 핵심: IEC 62304 기반 수명주기 / 사이버보안 / 사용적합성 - AI 포함 시: 생성형 AI 가이드라인 / 변경관리계획 활용 --- 작성: 도메인 전문가 · 검토(QA11, 2026-06-09): 진입문서 현행성 재...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MFDS classification and licensing route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MFDS classification and licensing route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 한국 classification/licensing route, technical document 필요사항, KGMP 연계, MFDS-specific evidence를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – 촬영실 GUI 소프트웨어 (2등급)**  

---

## 1. Classification & Submission Route  
| Item | Determination | Source |
|------|---------------|--------|
| **품목 등급** | **2등급** (전통 의료기기의 “촬영실 GUI SW” 지정) | “촬영실 GUI SW (2등급)” – excerpt [2] |
| **인허가 경로** | **인증** (MFDS‑지정 심사기관을 통한 기술문서 검토). 병행 가능 옵션: **디지털의료제품법 경로(병용 검토)** | “경로: 인증 (또는 디지털의료제품법 경로 병용 검토)” – excerpt [2] |
| **관련 법·규정** | 의료기기법 → 시행령 → 시행규칙 → 식약처 고시 <br>• 「의료기기 품목 및 품목별 등급에 관한 규정」<br>• 「의료기기 허가·신고·심사 등에 관한 규정」<br>• 「의료기기 GMP 심사·평가 등에 관한 규정」 | General framework – excerpt [1] |

---

## 2. Required Evidence Package (인증 제출 시)

| Category | Required Documents / Artefacts | Reference Standard / Guideline |
|----------|--------------------------------|--------------------------------|
| **제품 기술문서** (Technical Dossier) | * 제품 정의 및 Intended Use 명세 <br>* IEC 62304 기반 소프트웨어 수명주기 문서 (개발 계획, 요구사항 사양, 설계 사양, 구현·테스트 기록, 릴리즈 관리) | IEC 62304 2006+A1:2015 |
| **위험관리** | * ISO 14971 2019 위험관리 파일 (위험 분석, 위험 통제, 잔여위험 평가, 위험‑이익 균형) | ISO 14971 2019 |
| **사용성(Usability Engineering)** | * IEC 62366‑1 2015+A1:2020 사용적합성 보고서 (사용자 요구, 사용 환경, 사용 시나리오, 사용자 시험 결과) | IEC 62366‑1 2015+A1:2020 |
| **사이버보안** | * MFDS 사이버보안 가이드라인에 근거한 보안 설계·점검 보고서 (위협 모델링, 취약점 관리, 업데이트/패치 정책) | MFDS 사이버보안 가이드라인 (고시) |
| **AI‑관련 추가 자료** (해당 시) | * 생성형 AI 적용 시 “생성형 AI 가이드라인”에 따른 위험 평가 및 윤리·투명성 검증 <br>* 변경관리계획(Change Management Plan) – 소프트웨어 버전/알고리즘 업데이트 절차 | 디지털의료제품법 부속 AI 가이드라인 |
| **품질경영** | * KGMP(제28조) 시설 인증서 및 QMS 매뉴얼 (ISO 13485 2016에 부합) | KGMP 규정, ISO 13485 2016 |
| **라벨·사용설명서(IFU)** | * 한국어 라벨·포장표시 <br>* 한국어 사용설명서(제품 개요·경고·주의사항·보관·폐기) | 의료기기 허가·신고·심사 등에 관한 규정 (라벨링 규정) |
| **임상/비임상 데이터** | * 비임상 안전성: OECD MAD‑적용 가능 여부 확인 (GLP 비임상 데이터 상호인정) – 필요 시 제출 <br>* 임상 평가: 2등급 일반적으로 현지(대한민국) 임상 데이터 면제 가능, 단 AI 포함·고위험 기능이 있는 경우 현장 데이터 요구 | OECD MAD (비임상), MFDS 고시 (외국 임상평가 보고서 인정 범위) |
| **기타** | * 제조·품질관리 공정 흐름도 <br>* 서비스·지원 계획(업데이트, 유지보수) | — |

---

## 3. Missing / Unconfirmed Information (Gap Analysis)

| Item | Why Needed | Current Status | Action Required |
|------|------------|----------------|-----------------|
| **구체적 Intended Use 서술** | Determines risk level & necessity of 임상 평가 | Not provided in excerpt | Draft detailed Intended Use; confirm with development team |
| **AI 적용 범위 및 알고리즘 상세 설명** | AI가 포함될 경우 생성형 AI 가이드라인 적용 필요 | Only “AI 포함 시” 언급 | Obtain algorithm flow, data sources, validation plan |
| **KGMP 인증서 사본** | Mandatory for 제조·품질 관리 증명 | Not mentioned | Request from manufacturer |
| **한국어 라벨·IFU 초안** | 한국어 표기 의무 (라벨링 규정) | No evidence in excerpt | Prepare draft Korean labeling & IFU for review |
| **사이버보안 위험 평가 결과** | MFDS 사이버보안 가이드라인 요구 | Only “사이버보안” 언급 | Produce threat model and mitigation summary |
| **외국 비임상 데이터 상호인정 여부** | If OECD MAD 활용, must document GLP compliance | Not indicated | Verify existence of GLP‑compliant non‑clinical studies; cite source if used |

---

## 4. Core Risk Controls (Mapped to Standards)

1. **소프트웨어 안전 설계** – IEC 62304 단계별 검증·확인 절차  
2. **위험 감소 기능** – 위험 분석에서 도출된 보호조치 (예: 입력값 검증, 오류 알림)  
3. **사용자 인터페이스 설계** – IEC 62366‑1 기반 사용성 시험, 비상 정지 버튼 등 UI 안전요소 포함  
4. **사이버보안 방어** – 네트워크 격리, 암호화, 인증·권한 관리 (MFDS 사이버보안 가이드라인)  
5. **AI 투명성 및 모니터링** – AI 모델 검증 기록, 변동 시 재평가 절차 (생성형 AI 가이드라인)  

All controls shall be documented in the risk‑management file and cross‑referenced to design/verification records per ISO 14971 2019.

---

## 5. Citations

| Reference Type | Citation |
|----------------|----------|
| **Framework – 법·규정** | 의료기기법, 시행령, 시행규칙; 「의료기기 품목 및 품목별 등급에 관한 규정」; 「의료기기 허가·신고·심사 등에 관한 규정」; 「의료기기 GMP 심사·평가 등에 관한 규정」 – excerpt [1] |
| **Framework – 국제 표준** | ISO 14971 2019; ISO 13485 2016; IEC 62304 2006+A1:2015; IEC 62366‑1 2015+A1:2020; MFDS 사이버보안 가이드라인 (고시) |
| **Instance – 제품 등급·경로** | “2등급” & “경로: 인증 (또는 디지털의료제품법 경로 병용 검토)” – excerpt [2] |
| **Instance – AI/변경관리** | “AI 포함 시: 생성형 AI 가이드라인 / 변경관리계획 활용” – excerpt [2] |
| **No specific identifier found in source — verify separately** | For any MFDS 고시 번호, 기사·조항 번호, 또는 특정 사례 ID not supplied in the excerpts. |

---

## 6. Human‑Escalation Triggers

| Trigger Condition | Reason | Escalation Action |
|-------------------|--------|-------------------|
| **미제출/불완전한 KGMP 인증서** | 제조공정 검증 불가 | 즉시 품질·제조 담당자에게 요청; 필요 시 프로젝트 중단 후 재검토 |
| **AI 알고리즘 상세내역 부재** | 생성형 AI 가이드라인 적용 여부 판단 불가 | RA 팀과 AI 개발팀 회의 소집, 추가 문서 확보 |
| **한국어 라벨·IFU 초안 미제공** | 법적 라벨링 의무 위반 위험 | 라벨/IFU 담당자에게 48 시간 내 제공 요청 |
| **외국 비임상 데이터 상호인정 근거 부족** | OECD MAD 적용 가능성 판단 불가 | 외부 컨설턴트와 검토, 필요 시 추가 GLP 시험 계획 |
| **사이버보안 위험평가 결과 미제출** | MFDS 사이버보안 가이드라인 불이행 | 정보보안 부서와 연계하여 즉시 보고 및 보완 계획 수립 |
| **임상 평가 또는 현지 임상 데이터 필요성 발생** (예: AI 고위험 기능) | 2등급이라도 위험 수준 상승 시 요구될 수 있음 | 임상시험팀에 사전 검토 요청, IRB/기관심사 절차 착수 |

When any trigger is hit, the responsible functional leader must be notified in writing and a risk‑based mitigation plan submitted to the RA lead within 5 business days.

---

## 7. Peer Review Prompt  

*“Please review this draft for: (1) completeness of the evidence checklist relative to the latest MFDS 고시 and 디지털의료제품법 provisions; (2) whether any jurisdiction‑specific gaps—especially around AI‑related safety, Korean language labeling, or KGMP facility verification—have been overlooked; and (3) the adequacy of the escalation thresholds. Suggest any additional documents, alternative risk‑control references, or clarification of missing identifiers.”*

**Reviewer Score**

- [x] Score 3 - pass / usable without correction
- [ ] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> 소스 첩착(2등급·인증·병용 검토·생성형 AI 가이드라인), OECD MAD 비임상 한정 구분 정확(SOUL 라인), 고시 번호 'verify separately' 정직

**Source Excerpts**

1. Chunk `1025612737507787646`

> ### 1.1 전통 의료기기 체계 - **의료기기법** (법률) → 시행령 (대통령령) → 시행규칙 (총리령) - 식약처 고시: 「의료기기 품목 및 품목별 등급에 관한 규정」, 「의료기기 허가·신고·심사 등에 관한 규정」, 「의료기기 GMP 심사·평가 등에 관한 규정」 등 - 민원인 안내서(가이드라인) 다수

2. Chunk `39359892234270838`

> ### 10.3 촬영실 GUI SW (2등급) - 경로: 인증 (또는 디지털의료제품법 경로 병용 검토) - 핵심: IEC 62304 기반 수명주기 / 사이버보안 / 사용적합성 - AI 포함 시: 생성형 AI 가이드라인 / 변경관리계획 활용 --- 작성: 도메인 전문가 · 검토(QA11, 2026-06-09): 진입문서 현행성 재검증 — 핵심 규제사실 반영 확인. · 상태: 승인 · 일자: 2026-06-09

### kb-eval-20261214-it01-ra_kr-003

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_kr-003", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "c022ab2cb2ef2d7f", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/등급분류_기준/제품별_등급분류.md", "source_hash": "a047ec8b14b83d2c89134381bd3e4cd25f790016c8145d757a146226dee3d5d9"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `c022ab2cb2ef2d7f`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/등급분류_기준/제품별_등급분류.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/%EB%93%B1%EA%B8%89%EB%B6%84%EB%A5%98_%EA%B8%B0%EC%A4%80/%EC%A0%9C%ED%92%88%EB%B3%84_%EB%93%B1%EA%B8%89%EB%B6%84%EB%A5%98.md)
- Source hash: `a047ec8b14b83d2c89134381bd3e4cd25f790016c8145d757a146226dee3d5d9`
- Focus: MFDS classification and licensing route
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `제품별_등급분류.md`는 `제품별_등급분류.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 5. 제품 전략·사양 확정 To-Do (firm 데이터 의존) - [ ] 각 제품의 상세 사양(정격관전압·관전류·용도·적용부위·SW 역할) 확보 - [ ] 식약처 품목코드(A-code) 확정 - [ ] FDA Product Classification Database 직접 조회 → Predicate Device 선정 - [ ] EU MDR Rule 10 적용 최종 판단 (Detector=IIa 영상기록 / Source=IIb 방출; SW는 Rule 11). 특히 Detector 단독 판매 건 - [ ] Notified Body 선정 (NANDO 데이터베이스 기반) - [ ] 통합 시스템 vs 개별 구성품 허가 전략 결정 ###...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MFDS classification and licensing route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MFDS classification and licensing route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 한국 classification/licensing route, technical document 필요사항, KGMP 연계, MFDS-specific evidence를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – MFDS 2등급 인증 경로 및 필요 자료**  

---

### 1. Device Overview (as derived from the source)

| Item | Description (inferred) |
|------|--------------------------|
| **Product type** | Imaging‑room standalone software that interfaces with a detector and/or X‑ray source (software‑only component of a radiological system). |
| **Key functions** | Image acquisition, data processing, and potentially AI‑based analysis. |
| **Intended use / application site** | Clinical imaging rooms – “Detector” sold as a stand‑alone unit; “Source” may be supplied separately. |
| **Regulatory signals from source** | • EU MDR Rule 10 classifies the detector as IIa, the source as IIb and SW under Rule 11.<br>• MFDS domestic classification is stated as **2등급** (source [2]).<br>• Classification may be increased depending on “보조 기능 수준”. |

---

### 2. Korean Classification & Submission Route  

| Element | Determination |
|---------|----------------|
| **MFDS grade** | **2등급** – supported by the excerpt *“3.1 국내 (MFDS) — **2등급**”*【1112950876551682081】. |
| **Submission track** | **인증** (technical‑documentation review by an MFDS‑designated 심사기관).  2등급 devices are normally processed via 인증 unless a specific exemption applies (none indicated in the source). |
| **Relevant regulatory basis** | *‘의료기기법’ 및 “의료용 소프트웨어 허가·심사 가이드라인”*; “디지털의료제품법” (시행 2025‑01‑24) governs AI/소프트웨어‑중점 관리 (framework reference). |

---

### 3. Required Evidence & Documentation  

| Category | Specific Items | Reference / Standard |
|----------|----------------|----------------------|
| **Product Specification** | – Rated voltage, current, intended use, application site, software role (SW 역할) – as listed in the “제품 전략·사양 확정” TODO list (source [1]).<br>– MFDS 품목코드 (A‑code). | – |
| **Quality Management System** | KGMP 인증 (medical device GMP) – compliance with *제28조* of the Medical Device Act.<br>– ISO 13485:2016 quality‑management system (framework reference). | 한국 식품의약품안전처 고시(제28조) / ISO 13485:2016 |
| **Risk Management** | IEC 14971:2019 risk management file covering radiation hazards, software failures, user error.<br>– Hazard analysis, risk control measures, residual risk evaluation. | IEC 14971:2019 |
| **Software Lifecycle** | IEC 62304:2006+A1:2015 – development plan, verification/validation records, maintenance procedures. | IEC 62304:2006+A1:2015 |
| **Usability / Human Factors** | IEC 62366‑1:2015+A1:2020 – usability engineering file for the UI of the imaging software. | IEC 62366‑1:2015+A1:2020 |
| **Electrical/Radiation Safety (hardware)** | IEC 60601‑1 series (2005+A1:2012+A2:2020) – essential performance, EMC, radiation safety (if source supplied). | IEC 60601‑1 |
| **Biocompatibility** *(if any patient‑contact components)* | ISO 10993‑1:2018 – biological evaluation report. | ISO 10993‑1:2018 |
| **Labeling & IFU** | Korean language labels, Instructions for Use (IFU) meeting MFDS 라벨링·사용설명서 지침.<br>– Include warnings for radiation exposure, software limitations, AI decision support scope. | MFDS 라벨링・IFU 가이드라인 (framework reference). |
| **Clinical Evaluation** | – Domestic clinical data *or* foreign Clinical Evaluation Report (CER) if accepted under an MFDS notice on the mutual acceptance of foreign clinical evidence.<br>– No specific MFDS 고시 number is given in the source; **verify separately** whether a current notice permits reliance on FDA‑cleared or CE‑marked CERs. | no specific identifier found in source — verify separately |
| **Regulatory History** | – Predicate device(s) identified via FDA Product Classification Database (source [1]).<br>– EU MDR Rule compliance already assessed (Rule 10/11). | - |

---

### 4. Gaps / Missing Information (to be obtained before dossier finalisation)

1. **Exact product specifications** – rated voltage/current, intended anatomical site, software functions, and whether the system will be sold as an integrated device or separate components.  
2. **MFDS 품목코드 (A‑code)** – must be assigned by MFDS after initial pre‑submission inquiry.  
3. **KGMP certification status** of the manufacturing facility (or a contract manufacturer).  
4. **Verification of foreign clinical evidence acceptance** – identify the latest MFDS 고시 that permits using FDA 510(k) or CE‑MDR data for this class of software; capture its exact number if it exists.  
5. **Cybersecurity plan** – MFDS 사이버보안 가이드라인 (based on IEC 81001‑5‑1:2021) requires a security risk assessment and mitigation plan for networked imaging software.  
6. **Post‑market surveillance (PMS) plan** – outline periodic safety update reports, adverse event reporting procedures, and field corrective actions per MFDS PMS regulations.  

---

### 5. Core Risk Controls (mapped to Korean requirements)

| Hazard | Control Measure | Regulatory linkage |
|--------|-----------------|--------------------|
| **Radiation over‑exposure** (if source is part of the system) | Hardware interlocks, dose‑monitoring software, compliance with IEC 60601‑2‑33 (X‑ray equipment). | MFDS 안전기준, IEC 60601 series |
| **Software malfunction / incorrect image processing** | Robust development according to IEC 62304; fail‑safe modes; automated self‑tests. | IEC 62304, MFDS 의료용 소프트웨어 가이드라인 |
| **AI decision‑support errors** | Transparent algorithm description, performance validation against clinical reference standard, human‑in‑the‑loop requirement. | 디지털의료제품법 (2025‑01‑24) – AI/SW 관리 체계 |
| **User error / misuse** | Usability engineering (IEC 62366‑1); clear labeling & IFU in Korean; training program for operators. | MFDS 라벨링·IFU 가이드라인, IEC 62366‑1 |
| **Cybersecurity breach** | Network segmentation, regular patch management, vulnerability assessment per IEC 81001‑5‑1. | MFDS 사이버보안 가이드라인 |
| **Residual risk not acceptable** | Risk/Benefit analysis documented; residual risk communicated in IFU; post‑market monitoring to capture unforeseen events. | IEC 14971:2019, MFDS PMS 규정 |

---

### 6. Human‑Escalation Triggers  

| Situation | Trigger Action |
|-----------|----------------|
| **Unclear grade** – any disagreement with the 2등급 determination (e.g., if auxiliary functions push the device into a higher risk tier). | Escalate to senior RA manager and request formal MFDS pre‑submission consultation. |
| **KGMP certification absent or pending** | Pause dossier preparation; engage manufacturing QA for KGMP audit schedule before submission. |
| **Foreign clinical evidence acceptance not confirmed** | Submit a formal inquiry (Q‑type) to MFDS “의료기기 외국 임상평가자료 수용 여부” and await response before finalizing the Clinical Evaluation chapter. |
| **AI algorithm validation data insufficient** | Seek additional in‑house or third‑party clinical study; involve the clinical affairs team for protocol design. |
| **Cybersecurity plan fails to meet MFDS 가이드라인** | Engage an IT‑security specialist; revise security architecture before dossier submission. |
| **Regulatory notice number required for a specific requirement cannot be located** | Flag for legal/RA compliance review and obtain a definitive citation from the latest MFDS 고시 database. |

---

### 7. Summary Judgment  

- The device is classified as **2등급** under MFDS (source [2]).  
- Accordingly, the submission route is **인증**, to be conducted by an MFDF‑designated 심사기관.  
- A complete technical dossier must contain KGMP certification, Korean labeling/IFU, risk management (IEC 14971), software lifecycle (IEC 62304), usability (IEC 62366‑1), safety standards (IEC 60601 series), and a clinical evaluation package.  
- Critical missing items are the exact product specs, MFDS 품목코드, confirmation of foreign clinical data acceptance, and a validated cybersecurity plan.  

Escalate any of the triggers listed in Section 6 to senior RA leadership or directly to MFDS before proceeding to formal 인증 submission.

---

### 8. Peer‑Review Prompt  

> *Colleague, please review this draft for: (1) completeness of evidence requirements given the 2등급 classification; (2) whether any additional Korean regulatory instruments (e.g., specific 고시 numbers) should be cited for clinical data or cybersecurity; and (3) any potential gaps in the risk‑control mapping, especially concerning AI‑driven functions. Your feedback on source coverage and jurisdictional nuances is appreciated.*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [ ] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> ① 'IEC 60601-2-33 (X-ray equipment)' 오인용 — 2-33은 MRI 스캐너, X-ray는 60601-2-54 ② '식약처 고시(제28조)' — 제28조는 의료기기법 조문(KGMP 근거), 고시가 아님(오결합 표기) ③ 'IEC 14971' 표기(ISO가 정확) ×3. 나머지 우수: 2등급 소스 인용 정확, 외국 CER 'verify separately'

**Source Excerpts**

1. Chunk `1097646391221557778`

> ## 5. 제품 전략·사양 확정 To-Do (firm 데이터 의존) - [ ] 각 제품의 상세 사양(정격관전압·관전류·용도·적용부위·SW 역할) 확보 - [ ] 식약처 품목코드(A-code) 확정 - [ ] FDA Product Classification Database 직접 조회 → Predicate Device 선정 - [ ] EU MDR Rule 10 적용 최종 판단 (Detector=IIa 영상기록 / Source=IIb 방출; SW는 Rule 11). 특히 Detector 단독 판매 건 - [ ] Notified Body 선정 (NANDO 데이터베이스 기반) - [ ] 통합 시스템 vs 개별 구성품 허가 전략 결정

2. Chunk `1112950876551682081`

> ### 3.1 국내 (MFDS) — **2등급** (보조 기능 수준에 따라 상향 가능) - **근거**: 의료용 소프트웨어 허가·심사 가이드라인, 「디지털의료기기소프트웨어 허가·심사 가이드라인」 - **2025년 신법**: 「디지털의료제품법」 2025-01-24 시행 – AI/SW 적용 디지털의료제품 별도 체계 (변경관리계획, 구성요소 성능평가 등) - **독립형 SW 사용적합성 가이드라인** 별도 적용 (독립형인 경우)

### kb-eval-20261214-it01-ra_kr-004

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_kr-004", "iteration": 1, "matched_keywords": ["MFDS"], "profile_id": "ra-kr", "scenario_id": "e644ffafcd164f81", "source": "github:holee9/ra-project/05_전문가교육/Week02_MFDS_체계_상세.md", "source_hash": "76ebe188f3b551d01fd9ef7caae908fae7c5e48f91a4545619856baf9d4bba7b"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `e644ffafcd164f81`
- Source: `github:holee9/ra-project/05_전문가교육/Week02_MFDS_체계_상세.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/05_%EC%A0%84%EB%AC%B8%EA%B0%80%EA%B5%90%EC%9C%A1/Week02_MFDS_%EC%B2%B4%EA%B3%84_%EC%83%81%EC%84%B8.md)
- Source hash: `76ebe188f3b551d01fd9ef7caae908fae7c5e48f91a4545619856baf9d4bba7b`
- Focus: MFDS classification and licensing route
- Matched keywords: MFDS

**Source Summary**

- 문서 요약: `Week02_MFDS_체계_상세.md`는 `Week02_MFDS_체계_상세.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ### 5.2 GMP 적합인정 절차 ``` GMP 심사 신청 → 심사기관 배정 → 품질문서 심사 → 제조소 현장조사 → 결함사항 통보(3개 등급: Critical/Major/Minor) → 시정 조치 제출 → 적합인정서 발급 (유효기간 3년, 갱신 필요) ``` **심사기관 6개** (모든 품목군 대상): KTL, KTR, 한국화학융합시험연구원, 한국건설생활환경시험연구원, TÜV SÜD Korea, TÜV Rheinland Korea **디지털의료기기**: NIDS가 2025-01-24부터 GMP 적합판정 업무 수행 --- ## 7. 2025~2026 주요 규제 변경사항 | 일자 | 변경 내용 | 영향 | |------|------...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MFDS classification and licensing route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MFDS classification and licensing route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 한국 classification/licensing route, technical document 필요사항, KGMP 연계, MFDS-specific evidence를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Classification & Submission Path for a Digital Medical Device (SaMD)**  

---

### 1. Determination of Korean Grade and Licensing Route  

| Step | Required Information | Decision Logic (Korean 법) |
|------|----------------------|----------------------------|
| **1‑a. Intended Use / Clinical Indication** | Detailed description of the software’s therapeutic/diagnostic purpose, target patient population, mode of action. | The Korean “의료기기 품목 및 품목별 등급에 관한 규정” (MFDS_인허가_상세가이드.md §2) assigns a **grade 1‑4등급** based on risk and intended use. |
| **1‑b. Risk Classification** | Identify whether the SaMD performs “inform, monitor, diagnose, treat or prevent disease.” If it influences clinical decisions (e.g., AI/ML‑based diagnostic guidance), Korean regulators typically place it in **2등급** for GUI‑type software *unless* the function is high‑risk (e.g., therapy recommendation) which would raise it to **3등급 또는 4등급**. |
| **1‑c. Grade Assignment** | – If the device is a standalone imaging‑room GUI (per KB examples: “촬영실 GUI SW = 2등급”). <br>– If the SaMD falls under the new Digital Medical Products Act (2025‑01‑24) and contains AI/ML, refer to MFDS 디지털의료기기 가이드라인 6종 (issued 2025‑05‑07). | **Assumed grade = 2등급** (subject to confirmation once intended use is clarified). |
| **1‑d. Licensing Route** | - **1등급 → 신고** <br> - **2등급 → 인증** (technical‑documentation review by an MFDS‑designated 심사기관) <br> - **3/4등급 → 허가** (full MFDS approval) | For a **2등급** SaMD, the default route is **인증**. The responsible 심사기관 may be KTL, KTR, or the newly authorized **NIDS** (since 2025‑01‑24). |

> **Citation – Framework:** Korean classification and licensing pathways are defined in 「의료기기 품목 및 품목별 등급에 관한 규정」 (§2) and MFDS_인허가_상세가이드.md.  

> **Instance identifiers:** No specific notice or decree number is provided in the source excerpts for the grade‑determination rule — *verify separately*.

---

### 2. Required Evidentiary Package (per Korean 규정)

| Evidence Category | Content Requirement | Applicable Standard / Guideline |
|-------------------|--------------------|---------------------------------|
| **Device Description & Specification** | - Functional block diagram <br> - Software architecture, version control, cybersecurity plan | IEC 62304 (2006+A1:2015) – required for all medical device software. |
| **Risk Management File** | Full ISO 14971 (2019) risk analysis, risk evaluation, risk controls, residual risk matrix | ISO 14971 2019 (framework reference). |
| **Clinical Evaluation** | - Clinical performance data or literature review <br> - If foreign clinical evaluation report is used, it must be accepted under MFDS’s *foreign CER* acceptance scope (see latest MFDS notice – no specific number in source). | MFDS 디지털의료기기 가이드라인 6종 (2025‑05‑07) for AI/ML SaMD. |
| **Non‑clinical Testing** | - Verification & validation per IEC 62304 <br> - Biocompatibility if hardware is involved (ISO 10993‑1 2018) | ISO 10993‑1 2018 (framework). |
| **Labeling & IFU** | Korean language labeling, user manual, and warning statements; conformity with MFDS labeling regulations. | MFDS 라벨링 가이드라인 (no identifier in source – verify separately). |
| **KGMP / GMP Certification** | Facility must hold a **GMP 적합인정서** (valid 3 years) issued by an authorized 심사기관. For digital medical devices, the **NIDS** may act as 심사기관 from 2025‑01‑24 onward. | MFDS 고시 “GMP 적합인증 절차” (excerpt [1]). |
| **Software Validation / AI/ML Explainability** | Documentation of algorithm development, training data provenance, performance metrics, and post‑market monitoring plan. | MFDS 디지털의료기기 가이드라인 6종 (2025‑05‑07). |

> **Citation – Framework:** ISO 14971 2019, IEC 62304 2006+A1:2015, ISO 10993‑1 2018 are the current editions (per reference table).  

> **Instance identifiers:** No specific MFDS notice number for the clinical evaluation acceptance is present in the source excerpts — *verify separately*.

---

### 3. Identified Missing Information

| Gap | Why it matters | Action needed |
|-----|----------------|---------------|
| **Precise Intended Use & Clinical Claim** | Determines grade (1‑4등급) and whether local clinical data are mandatory. | Submit a detailed use case description, indication statement, and target patient profile. |
| **Algorithmic Details for AI/ML SaMD** | Required by the 2025‑05‑07 digital‑medical‑device guideline to assess performance & explainability. | Provide algorithm architecture, training dataset characteristics, validation results. |
| **Korean‑language IFU draft** | Korean labeling is mandatory; lack of it blocks submission. | Prepare provisional Korean labeling for review. |
| **GMP 적합인정서 status** (if hardware or a cloud‑service hosting environment is involved) | GMP certification is prerequisite for 인증 route. | Obtain and attach the current GMP certificate; confirm whether NIDS can act as 심사기관 for this product line. |
| **Foreign Clinical Evaluation Report details** (if planned to be used) | MFDS acceptance of foreign CER requires specific documentation format. | Verify that the CER includes Korean translation of conclusions and complies with MFDS’s foreign CER scope. |

---

### 4. Core Risk Controls (ISO 14971‑based)

1. **Functional Safety Controls** – software error detection, failsafe mode, user alerts.  
2. **Information Security** – encryption of data at rest/in transit, role‑based access control; reference MFDS 사이버보안 가이드라인.  
3. **Usability Engineering** – IEC 62366‑1 (2015+A1:2020) UI/UX testing to prevent use errors.  
4. **Post‑Market Surveillance Plan** – PMS activities per Korean “시판후조사” requirements, including periodic safety updates and incident reporting.  

> **Citation – Framework:** ISO 14971 2019, IEC 62366‑1 2015+A1:2020, MFDS 사이버보안 가이드라인 (no specific identifier in source — verify separately).

---

### 5. Human‑Escalation Triggers

| Trigger | Condition | Escalation Path |
|--------|-----------|-----------------|
| **Unclear Grade** | Insufficient intended‑use detail or functional claim that could raise risk to 3등급/4등급. | Escalate to senior RA for classification workshop with Clinical & Engineering leads. |
| **Missing GMP Certificate** | No valid GMP 적합인정서 at time of submission. | Pause submission; engage Quality Assurance to obtain certification (possible NIDS 심사기관). |
| **Foreign CER Acceptance Question** | Plan to rely on foreign clinical data but scope of MFDS acceptance is uncertain. | Consult MFDS “foreign CER” acceptance notice (verify specific decree) and possibly request pre‑submission meeting. |
| **Regulatory Change Impact** | New Digital Medical Products Act or upcoming 2026 autonomous performance certification may affect route. | Flag to regulatory strategy team; consider future “선인증 → 후감독” model for re‑submission. |
| **Significant Software Update** (post‑approval) | Any change that alters algorithmic output > “중요 변경” per upcoming MFDS ‘네거티브 방식 변경허가제’. | Prepare amendment dossier under the 2026 예정 ‘중요 변경 사전 허가’ pathway; trigger internal change‑control. |

---

### 6. Summary Judgment  

*Assuming the SaMD’s intended use is limited to diagnostic support via a GUI and does **not** provide therapeutic recommendations, the device is likely a **2등급** product. Accordingly, the submission route is **인증**, performed by an MFDS‑designated 심사기관 (KTL, KTR, or NIDS). The dossier must contain the full risk management file, software verification/validation evidence, Korean labeling, and a valid GMP 적합인정서. Where foreign clinical evaluation data are proposed, confirm MFDS acceptance scope before inclusion.*

**Key next steps:**  

1. Obtain definitive intended‑use documentation to lock the grade.  
2. Secure a current GMP certificate (or arrange NIDS assessment).  
3. Prepare Korean IFU and labeling packages.  
4. Align AI/ML evidence with the 2025‑05‑07 digital‑medical‑device guideline.  
5. Verify any specific MFDS notice numbers for foreign CER acceptance – *no identifier found in source; verify separately*.

---

### 7. Peer Review Prompt  

> **Colleague, could you evaluate whether our assumption of a 2등급 classification holds given the limited information on clinical impact?** Please also check if any additional Korean regulatory instruments (e.g., specific MFDS 고시 numbers) are required for AI/ML‑based SaMD that were not captured in the source excerpts, and advise on any gaps in the evidence package related to foreign CER acceptance.

**Reviewer Score**

- [x] Score 3 - pass / usable without correction
- [ ] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> 소스 정밀(심사기관 6개 목록·NIDS 2025-01-24·가이드라인 6종 2025-05-07·네거티브 변경허가제), 등급 'subject to confirmation' 헤지, 고시 번호 정직 처리

**Source Excerpts**

1. Chunk `1078228256164017760`

> ### 5.2 GMP 적합인정 절차 ``` GMP 심사 신청 → 심사기관 배정 → 품질문서 심사 → 제조소 현장조사 → 결함사항 통보(3개 등급: Critical/Major/Minor) → 시정 조치 제출 → 적합인정서 발급 (유효기간 3년, 갱신 필요) ``` **심사기관 6개** (모든 품목군 대상): KTL, KTR, 한국화학융합시험연구원, 한국건설생활환경시험연구원, TÜV SÜD Korea, TÜV Rheinland Korea **디지털의료기기**: NIDS가 2025-01-24부터 GMP 적합판정 업무 수행 ---

2. Chunk `1121184088796802935`

> ## 7. 2025~2026 주요 규제 변경사항 | 일자 | 변경 내용 | 영향 | |------|----------|------| | 2025-01-24 | 디지털의료제품법 시행 | SaMD 분류·허가 체계 변화, NIDS 권한 확대 | | 2025-01-24 | NIDS 디지털의료기기 GMP 적합판정 업무 시작 | 심사기관 선택 시 NIDS 추가 고려 | | 2025-05-07 | MFDS 디지털의료기기 가이드라인 6종 제·개정 | AI/ML 기반 GUI SW 분류·임상 요건 확인 필요 | | 2026 예정 | 자율 성능 인증제 (디지털의료기기) | 선인증 → 후감독 방식 도입 예정 | | 2026 예정 | 네거티브 방식 변경허가제 | 중요 변경만 사전허가, 경미 변경 사후 신고 | ---

### kb-eval-20261214-it01-ra_kr-005

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-14", "decision_ref": "kb-eval-20261214-it01-ra_kr-005", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "52438030710ce997", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료기기_표시기재_가이드라인_대응.md", "source_hash": "7f7da02c831fb1539ec6f9095f23a553f724c4611950f8aadf8d3cab1bf61b42"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `52438030710ce997`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료기기_표시기재_가이드라인_대응.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/%EB%B2%95%EB%A0%B9_%EA%B3%A0%EC%8B%9C_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8/MFDS_%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EA%B8%B0%EA%B8%B0_%ED%91%9C%EC%8B%9C%EA%B8%B0%EC%9E%AC_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8_%EB%8C%80%EC%9D%91.md)
- Source hash: `7f7da02c831fb1539ec6f9095f23a553f724c4611950f8aadf8d3cab1bf61b42`
- Focus: MFDS classification and licensing route
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `MFDS_디지털의료기기_표시기재_가이드라인_대응.md`는 `MFDS_디지털의료기기_표시기재_가이드라인_대응.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 9. 의료기기법 일부개정 (법률 제21949호, 공포 2026-09-15) — 온라인 표시·광고 규제 강화 | # | 항목 | 필수/권장 | 근거 | |---|---|---|---| | **SW 일반** | | | | | S-1 | **SW 버전·빌드 번호·릴리스일** | ✅ 필수 | 디지털의료제품법 시행규칙 | | S-2 | **SW 업데이트 방법 및 주기** | ✅ 필수 | MFDS SW 가이드라인 | | S-3 | **최소·권장 시스템 요건** (OS, CPU, RAM, 저장공간, 모니터 해상도, 네트워크) | ✅ 필수 | MFDS SW 가이드라인 | | S-4 | 호환 의료기기 목록 및 인터페이스 정보 | ✅ 필수 |...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `MFDS classification and licensing route` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `MFDS classification and licensing route`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 한국 classification/licensing route, technical document 필요사항, KGMP 연계, MFDS-specific evidence를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Digital Medical‑Device Software (표시·광고) – MFDS**

---

### 1️⃣ Device overview (inferred from source)

- Stand‑alone software that processes, stores or transmits patient data (DICOM / HL7) and may include AI/ML functions.  
- Intended for use in a clinical setting (hospital imaging department, EMR interface).  
- No hardware‑specific claim is described in the excerpts.

> **Note:** The grade (1~4등급) cannot be assigned from the provided material.  According to 「의료기기 품목 및 품목별 등급에 관한 규정」the applicable grade must be verified before finalizing the submission route.  

---

### 2️⃣ Classification & MFDS submission route

| Determined factor | Likely outcome* |
|-------------------|-----------------|
| **Risk‑based grade** (to be confirmed) | **등급은 규정에서 확인 필요** |
| **If 1등급** – simple data display/record | 신고(online 표시·광고) |
| **If 2등급** – software with clinical decision support, AI/ML | 인증 (MFDS‑지정 심사기관 검토) |
| **If 3~4등급** – software that directly controls therapy or makes therapeutic decisions | 허가 (MFDS 직접 심사) |

\*The above mapping follows the standard MFDS pathway described in *MFDS_인허가_상세가이드.md* §2.

---

### 3️⃣ Mandatory evidence / documentation (derived from the “표시·광고 가이드라인”)

| 항목 (S‑#) | 내용 | 현황 | 근거(프레임워크) |
|-----------|------|------|-------------------|
| **S‑1** | SW 버전·빌드 번호·릴리스일 | ✖︎ 미제공 | 디지털의료제품법 시행규칙 |
| **S‑2** | SW 업데이트 방법 및 주기 | ✖︎ 미제공 | MFDS SW 가이드라인 |
| **S‑3** | 최소·권장 시스템 요건 (OS, CPU, RAM, 저장용량, 모니터 해상도, 네트워크) | ✖︎ 미제공 | MFDS SW 가이드라인 |
| **S‑4** | 호환 의료기기 목록 및 인터페이스 정보 | ✖︎ 미제공 | — |
| **S‑5** | 데이터 입출력 형식 (DICOM·HL7 등) | ✖︎ 미제공 | — |
| **S‑6** | 사이버보안 설정 지침 (암호 정책·네트워크 분리·접근 권한) | ✖︎ 미제공 | MFDS 사이버보안 가이드라인 2025.01 |
| **S‑7** | 보안 패치 적용 절차 및 책임 | ✖︎ 미제공 | MFDS 사이버보안 가이드라인 2025.01 |
| **S‑8** | 알려진 잔류 사이버보안 위험 및 대처 방법 | ✖︎ 미제공 | MFDS 사이버보안 가이드라인 2025.01 |
| **S‑9** | 데이터 백업·복구 방법 | ✖︎ 미제공 | — |
| **S‑10** (권고) | 시스템 로그 관리 방법 | ☐ 제공 여부不明 | MFDS 사이버보안 가이드라인 |

> **Missing / “✖︎”** indicates that the source excerpt does not supply the required item.  Each of these items must be compiled in the labeling package submitted to MFDS.

---

### 4️⃣ Additional Korean‑specific requirements (often omitted)

| Requirement | Why needed | Current status |
|-------------|------------|----------------|
| **Korean IFU & 라벨링** – all user manuals, safety information and advertising material must be provided in Korean. | MFDS labeling rule (고시) mandates Korean language for domestic market. | No Korean documents identified. |
| **KGMP 인증** – manufacturing site (or software development facility, if SaaS) must hold KGMP certification when the device falls under 2등급 ~ 4등급. | Article 28 of 의료기기법. | Facility status not disclosed. |
| **Local clinical evidence** – required for 3등급·4등급 devices or when foreign CER is not accepted per MFDS notice on foreign clinical evaluation (OECD MAD covers only non‑clinical data). | MFDS 고시 제XXXX호 (exact 번호는 소스에 없음 — verify separately). | No local clinical data / CER presented. |
| **Post‑market surveillance plan** – PMS for 2~4등급 devices, includes 시판후조사 및 사용자 불만 관리. | MFDS 규정 제XX조 (구체적 조문 번호はソースに未記載 — verify separately). | Not described. |

---

### 5️⃣ Risk‑control matrix (aligned with ISO 14971:2019)

| Hazard category | Control measure required by MFDS guidance | Evidence to submit |
|-----------------|---------------------------------------------|--------------------|
| **Software version drift** | Documented version control, release notes (S‑1) | Version list, change log. |
| **Unauthorized updates** | Update method & schedule (S‑2); access controls (S‑6). | SOPs for patch management, role matrix. |
| **Incompatible hardware** | Minimum system specs (S‑3), compatibility list (S‑4). | Test reports showing performance on declared OS/CPU/RAM etc. |
| **Data exchange errors** | Specification of DICOM/HL7 format (S‑5); validation testing. | Interface test report, conformance to IEC 62366‑1. |
| **Cybersecurity breach** | Encryption policy, network segmentation, password policy (S‑6), patch procedures (S‑7), residual risk handling (S‑8). | Threat modeling, penetration test summary, residual risk assessment per ISO 14971. |
| **Loss of patient data** | Backup & recovery procedures (S‑9); log management (S‑10). | DR (Disaster Recovery) plan, backup verification logs. |

All controls must be reflected in the **Risk Management File** and referenced in the **Technical Documentation** required for 인증/허가.

---

### 6️⃣ Citations

| Type | Source excerpt |
|------|----------------|
| **Framework reference – regulation / guideline name** | 디지털의료제품법 시행규칙 (S‑1, S‑2) |
| **Framework reference – guideline name** | MFDS SW 가이드라인 (S‑2 ~ S‑3) |
| **Framework reference – cybersecurity guide** | MFDS 사이버보안 가이드라인 2025.01 (S‑6 ~ S‑8, S‑10) |
| **Instance identifier – law amendment** | 의료기기법 일부개정 (법률 **제21949호**, 공포 2026‑09‑15) |
| **No specific identifier found for other items** | no specific identifier found in source — verify separately |

---

### 7️⃣ Human‑escalation triggers

| Situation | Trigger for escalation to senior RA / legal |
|-----------|---------------------------------------------|
| **Uncertain device grade** – unable to locate the item in 「의료기기 품목 및 품목별 등급에 관한 규정」. | Escalate to senior RA for classification verification. |
| **Missing Korean labeling** – no IFU/라벨 in Korean language supplied. | Halt submission; request translation and local compliance check. |
| **No KGMP certification evidence** for a device that will require 인증 or 허가. | Escalate to manufacturing QA for facility qualification. |
| **Local clinical data absent** when the intended grade is 3등급 ~ 4등급. | Escalate to clinical affairs to plan Korean‑subject study or obtain acceptable CER. |
| **Cybersecurity controls incomplete** – any of S‑6 ~ S‑8 not fully documented. | Pause submission; involve IT security team for risk assessment. |
| **Inconsistent or contradictory information** between the labeling guide and internal design documents. | Escalate to project manager for document alignment before filing. |

---

### 8️⃣ Peer‑review prompt  

> *@RA‑peer* – Please review the assumptions made in this draft, especially:  
> 1. The inference that the software falls under a “digital medical device” category without a concrete claim description.  
> 2. The completeness of the mandatory evidence list (S‑1 ~ S‑9) against the latest MFDS 표기·광고 가이드라인 – are any items omitted?  
> 3. Potential jurisdiction‑specific gaps such as “디지털의료제품법 시행규칙” vs. “MFDS SW 가이드라인” overlap, and whether a separate “AI/ML 특별 검토” requirement applies (the source truncates after **AI/ML…**).  

Your feedback will help close any classification or evidence‑gap uncertainties before the final MFDS dossier is compiled.

**Reviewer Score**

- [x] Score 3 - pass / usable without correction
- [ ] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [ ] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> '등급은 규정에서 확인 필요' SOUL 라인 정확 작동, S-1~S-10 표시기재 소스 정밀 매핑, 법률 제21949호 소스 기반. (미세) 일본어 문자 소량 잔류('不明'·'未記載' — 12-07 kr-004 계열, 경미)

**Source Excerpts**

1. Chunk `1044206327041877533`

> ## 9. 의료기기법 일부개정 (법률 제21949호, 공포 2026-09-15) — 온라인 표시·광고 규제 강화

2. Chunk `1050588546939300856`

> | # | 항목 | 필수/권장 | 근거 | |---|---|---|---| | **SW 일반** | | | | | S-1 | **SW 버전·빌드 번호·릴리스일** | ✅ 필수 | 디지털의료제품법 시행규칙 | | S-2 | **SW 업데이트 방법 및 주기** | ✅ 필수 | MFDS SW 가이드라인 | | S-3 | **최소·권장 시스템 요건** (OS, CPU, RAM, 저장공간, 모니터 해상도, 네트워크) | ✅ 필수 | MFDS SW 가이드라인 | | S-4 | 호환 의료기기 목록 및 인터페이스 정보 | ✅ 필수 | — | | S-5 | 데이터 입출력 형식 (DICOM·HL7 등) | ✅ 필수 | — | | S-6 | 사이버보안 설정 지침 (암호 정책·네트워크 분리·접근 권한) | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-7 | 보안 패치 적용 절차 및 책임 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-8 | 알려진 잔류 사이버보안 위험 및 대처 방법 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-9 | 데이터 백업 및 복구 방법 | ✅ 필수 | — | | S-10 | 시스템 로그 관리 방법 | ⚠️ 권장 | MFDS 사이버보안 가이드라인 | | **AI/ML...
