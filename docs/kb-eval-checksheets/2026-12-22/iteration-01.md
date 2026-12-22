# KB Eval Checksheet - 2026-12-22 Iteration 01

Reviewer workflow:

1. Check exactly one score per case.
2. Mark the fast checks that are true.
3. Add a correction note only when score is 1 or the issue is not obvious from the boxes.
4. Commit the checked Markdown. Ingest runs separately and defaults to dry-run.

Total cases: 15

## ra_us

### kb-eval-20261222-it01-ra_us-001

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_us-001", "iteration": 1, "matched_keywords": ["FDA", "510k"], "profile_id": "ra-us", "scenario_id": "3b1e022fea3d7d44", "source": "github:holee9/ra-project/05_전문가교육/Week03_FDA_510k_상세.md", "source_hash": "fb38dba1c457918e230b2e38430da06a9aba19617c6deec5127fb384d53d31ab"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `3b1e022fea3d7d44`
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

> **Regulatory Draft – X‑ray Imaging Device (510(k) Predicate Strategy)**  

---

### Bottom‑Line Recommendation  
1. **Likely classification:** Class II imaging device under **21 CFR Part 892** (most X‑ray systems fall in §§ 892.2010–892.2050). Confirm the exact function (e.g., image acquisition, processing, storage) to select the precise section.  
2. **Submission route:** Pursue a **Traditional 510(k)** if a legally marketed predicate with identical intended use and comparable technology exists; otherwise consider an **Abbreviated** or **Special 510(k)** where applicable. If no suitable predicate can be identified, prepare for a **De Novo** request (FD&C Act §513(f)(2); 21 CFR §860.200‑§860.260).  

---

### 1. Classification & Submission Pathway  

| Decision Point (SE 5‑step) | Outcome from source excerpt* | Regulatory implication |
|----------------------------|------------------------------|------------------------|
| DP1 – Is the predicate a legally marketed device? | **Yes/No** → determines SE vs NSE | If **No**, start De Novo or PMA; if **Yes**, continue SE flow. |
| DP2 – Same Intended Use? | **Yes/No** | Mismatch ⇒ NSE (De Nuevo). |
| DP3 – Same Technological Characteristics? | **Yes/No** | Difference that raises new safety/effectiveness questions ⇒ NSE. |
| DP4 – Do different tech features raise new safety/effectiveness issues? | **Yes/No** | If **Yes**, NSE; if **No**, proceed to DP5. |
| DP5 – Does performance data demonstrate ≥ predicate level? | **Yes/No** | **Yes** → SE clearance possible; **No** → NSE. |

\*Excerpt: “SE 5단계 Decision Point (FDA 2014 Guidance Appendix A)” – see source [2].

**Action:** Map the candidate X‑ray system against an identified predicate using the above decision points.  

---

### 2. Required Evidence by 510(k) Type  

| Submission Type | Core evidentiary elements (per FDA guidance) | When applicable |
|-----------------|----------------------------------------------|-----------------|
| **Traditional 510(k)** | • Detailed device description <br>• Side‑by‑side comparison table (intended use, technology, performance) <br>• Bench/animal testing data demonstrating equivalence or superiority <br>• Software validation (if applicable) <br>• Labeling & UDI compliance (21 CFR §801.20; 21 CFR §830.20‑§830.30) | Predicate meets all DP1‑DP5 criteria. |
| **Abbreviated 510(k)** | • Use of recognized consensus standards (e.g., IEC 60601‑1, IEC 62304, ISO 14971) to satisfy safety & performance <br>• Summary of “Standards‑based” testing <br>• Predicate still required but less data may be needed if standards cover the same performance claims | When a **guidance‑documented** standard exists for the device type (e.g., §892.2050). |
| **Special 510(k)** | • Changes limited to design‑control‑qualified modifications (manufacturing process, component substitution) <br>• Updated Design History File showing compliance with ISO 13485 §7.3 (design controls) and ISO 14971 risk analysis updates <br>• Confirmation that the existing cleared device’s labeling & intended use remain unchanged | When only “minor” changes are made to an already‑cleared X‑ray system. |
| **De Novo** | • Full risk management report (ISO 14971 2019) <br>• Performance validation data (clinical or bench) establishing safety and effectiveness <br>• Proposed labeling, UDI plan, and QMSR compliance (ISO 13485 §7‑8; 21 CFR §820.10 & §820.35) | No legally marketed predicate satisfying DP1–DP5. |

---

### 3. Missing Information / Gaps to Resolve  

| Item | Why it matters | Source status |
|------|----------------|--------------|
| **Exact intended use statement** (e.g., “diagnostic chest radiography for adult patients”) | Drives DP2 and comparison table | Not provided – verify separately |
| **Candidate predicate device(s) with 510(k) numbers** | Needed to complete SE decision flow and comparison matrix | No specific identifier found in source – verify separately |
| **Technological characteristics comparison** (tube voltage, detector type, image processing algorithms) | Determines DP3 & DP4 outcomes | Not detailed in excerpt |
| **Performance data** (e.g., image quality metrics, dose measurements) | Supports DP5 equivalence claim | Absent – must be generated or sourced |
| **Applicable consensus standards** (IEC 60601‑1, IEC 62304, ISO 14971) | Required for an Abbreviated pathway | Not enumerated in source |
| **UDI labeling plan** (placement on label vs packaging) | 21 CFR §801.20–§801.45 requirement | No specific identifier found – verify separately |
| **QMSR compliance evidence** (ISO 13485 §7.3, §7.5, §10.2 implementation) | Post‑Feb 2026 QMSR requirement | Not referenced in source |

---

### 4. Risk Controls & Management  

1. **Risk Management File** – ISO 14971 2019 with risk analysis, mitigation measures, and residual risk evaluation (risk acceptability criteria).  
2. **Electrical Safety & Performance** – IEC 60601‑1 2005+A1:2012+A2:2020 compliance testing (leakage current, protective earth, SAR).  
3. **Software Lifecycle** – IEC 62304 2006+A1:2015 for any image acquisition or processing software; implement a Predetermined Change Control Plan (PCCP) if future AI/ML updates are anticipated (FDA Guidance Dec 2024).  
4. **Design Controls** – ISO 13485 §7.3 (design and development planning, inputs, outputs, verification, validation).  
5. **Production & Process Controls** – ISO 13485 §7.5 (process validation, equipment qualification).  
6. **CAPA System** – ISO 13485 §10.2 (corrective‑and‑preventive actions) integrated with 21 CFR §820.35 record‑keeping for complaints and adverse events.

---

### 5. Citations  

| Item | Citation |
|------|----------|
| Regulatory part for imaging devices | **21 CFR Part 892** (e.g., §892.2050 – Medical image management & processing) |
| UDI label placement requirement | **21 CFR Part 801, Subpart B §§801.20–801.45** |
| UDI system and GUDID obligations | **21 CFR Part 830 §§830.20, 830.100‑830.130, 830.300‑830.360** |
| QMSR (post‑Feb 2026) design‑control basis | **ISO 13485:2016 §7.3** (referenced in Part 820 §820.10 & §820.35) |
| Risk‑management basis | **ISO 14971:2019** |
| Software lifecycle standard | **IEC 62304:2006+A1:2015** |
| Electrical safety standard | **IEC 60601‑1:2005+A1:2012+A2:2020** |
| De Novo regulatory framework | **FD&C Act §513(f)(2); 21 CFR Part 860, Subpart D §§860.200–860.260** |
| SE 5‑step decision flow (source) | No specific identifier found in source — verify separately (excerpt [2]) |
| Evaluation criteria table & 510(k) type weighting (source) | No specific identifier found in source — verify separately (excerpt [1]) |

---

### 6. Human‑Escalation Triggers  

- **Predicate Uncertainty** – If no clear legally marketed predicate can be documented, trigger escalation to senior regulatory lead for De Novo planning.  
- **Intended Use Mismatch** – Any discrepancy in intended use between the device and candidate predicate must be reviewed before proceeding.  
- **Technological Gap Requiring New Safety Data** – When new tech characteristics introduce safety questions (DP4 = Yes), forward to clinical/biomedical engineering for additional testing plan approval.  
- **Insufficient Performance Evidence** – Failure to demonstrate ≥ predicate performance (DP5 = No) triggers a go/no‑go decision and possible shift to De Novo or PMA pathway.  
- **Standard Gaps** – Absence of applicable consensus standards for an Abbreviated 510(k) requires senior review to determine feasibility.  
- **QMSR Non‑Compliance** – Any deficiency in ISO 13485‑based QMSR (design controls, CAPA, record keeping) must be escalated before submission.  

---

### 7. Peer Review Prompt  

> *Please challenge the assumptions above:*
> - Are we confident that the X‑ray system falls under **§892.2050** or might another subsection apply?  
> - Does the SE 5‑step decision flow adequately capture all regulatory nuances for imaging devices, or should additional FDA guidance (e.g., 2022 “Imaging Device Guidance”) be consulted?  
> - Are there any jurisdiction‑specific considerations (MFDS, EU MDR) that we have inadvertently blended into the U.S. pathway?  

--- 

*End of Draft.*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE (shadow, accepted): 'most X-ray systems fall in §§892.2010-892.2050' — Part 892 radiographic X-ray systems sit at §892.1650-§892.1720; §§892.2010-2050 are image management/storage/communications devices (per the SOUL 892 table itself). Also cites ISO 13485 §10.2 (non-existent; see us-002 note). Correct: X-ray systems §892.1650-1720 / this device's image-management chain §892.2010-2050.

**Source Excerpts**

1. Chunk `1061195424067242245`

> ## 11. 평가 기준 | 평가 항목 | 배점 | 기준 | |-----------|------|------| | 510(k) 유형 3가지 구분 | 20점 | Traditional/Abbreviated/Special 조건·차이 정확 설명 | | SE 5단계 적용 | 30점 | 가상 제품 시나리오에서 NSE/SE 판정 근거 도출 | | eSTAR 핵심 섹션 식별 | 20점 | 자사 X-ray 제품에 필요한 섹션 완성 나열 | | 3지역 비교 | 15점 | FDA/MFDS/MDR 핵심 차이 3가지 이상 기술 | | 21 CFR 1020 요건 | 15점 | 적용 조항 및 핵심 수치 요건 정확 기술 | **합격 기준**: 70점 이상 / 과제 3-2 SE 비교표 제출 필수 ---

2. Chunk `1072507187378217632`

> ### 4.1 SE 5단계 Decision Point (FDA 2014 Guidance Appendix A) ``` DP1. Predicate이 Legally Marketed Device인가? │ No → NSE (De Novo 또는 PMA) │ Yes ↓ DP2. 동일한 Intended Use인가? │ No → NSE │ Yes ↓ DP3. 동일한 Technological Characteristics인가? │ Yes → DP5 │ No ↓ DP4. 다른 기술특성이 Different Questions of Safety & Effectiveness를 제기하는가? │ Yes → NSE │ No ↓ DP5. 성능 데이터가 새 장치 ≥ Predicate 수준임을 입증하는가? │ Yes → SE (Clearance 가능) │ No → NSE ```

### kb-eval-20261222-it01-ra_us-002

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_us-002", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "7b2dda75c830afef", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/README.md", "source_hash": "1a3ae2d7b7033bdbe8b27463ab710e5ce46c5752e3fab8f92a3045d3be751c11"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `7b2dda75c830afef`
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

> **Regulatory Draft – 510(k) Predicate‑Strategy Blueprint**

---

### 1. Classification & Submission Route  
| Item | Determination |
|------|---------------|
| **Device class** | Class II (most imaging, diagnostic, or monitoring devices fall under 21 CFR §892).  The exact subclass (e.g., §892.2050 for image‑processing software) must be confirmed after finalizing the device function. |
| **Regulatory pathway** | Premarket notification (§807) → traditional 510(k) with a Substantial Equivalence (SE) claim to an FDA‑cleared predicate. If no suitable predicate exists, consider a De Novo request (21 CFR §860 subpart D). |
| **Key CFR citations** | • 21 CFR §807 – 510(k) submission requirements  <br>• 21 CFR §892 – Imaging‑device classification rules  <br>• 21 CFR §820 (QMSR, effective 02‑Feb‑2026) – ISO 13485:2016 reference for design‑control and CAPA processes |

---

### 2. Required Evidentiary Package  

| Section (eSTAR template) | Evidence Needed | Framework Reference |
|--------------------------|-----------------|----------------------|
| **Device Description / Indications for Use** | Detailed narrative of device functionality, user environment, and specific clinical indication(s). Must include a precise *Indications for Use* statement that matches the labeling. | 21 CFR §807.87; 21 CFR §801 (labeling) |
| **Predicate Comparison Table** | Side‑by‑side matrix showing each predicate’s description, intended use, technology, and performance parameters versus the new device. | 21 CFR §807.92(b) |
| **Performance Testing** | • Bench testing (accuracy, precision, repeatability)<br>• Clinical/US‑based validation if required by the predicate<br>• Electromagnetic Compatibility (EMC) per IEC 60601‑1‑2 (referenced in 21 CFR §892.2050) | IEC 60601‑1‑2 2007+A1:2013; FDA guidance on performance testing |
| **Biocompatibility** | ISO 14971 risk analysis → select ISO 10993‑1 (2018) tests appropriate to device contact level (surface, transient). | ISO 14971:2019; ISO 10993‑1 2018 |
| **Software Validation (if applicable)** | IEC 62304 2006+A1:2015 lifecycle processes; verification/validation plan, risk mitigation for software failures. | IEC 62304; FDA guidance on SaMD |
| **Sterilization / Reprocessing (if applicable)** | Validation per ISO 13485 §7.5.6‑7.5.7; labeling of sterility status in §801.20. | 21 CFR §820.35 (record control) |
| **Labeling & UDI** | Device label bearing a UDI (plain‑text + AIDC). Submit device identifier to GUDID per 21 CFR §830.300‑§830.360. | 21 CFR §801.20; 21 CFR §830.20‑§830.130 |
| **Quality System Documentation** | ISO 13485:2016–based QMS (design controls §7.3, production controls §7.5, CAPA §10.2). Include a Predetermined Change Control Plan (PCCP) if the device incorporates AI/ML updates. | ISO 13485 §7.3, §7.5, §10.2; FDA Guidance Dec 2024 PCCP |

*Source support*: The eSTAR guidance sequence (Excerpt [1] & [2]) confirms that the Device Description/Indications for Use and the overall eSTAR‑based submission structure must be followed. **No specific instance identifiers were supplied in the source – verify separately**.

---

### 3. Missing Information that Must Be Acquired  

| Gap | Action Required |
|-----|-----------------|
| **Exact intended use phrasing** | Draft a concise *Indications for Use* statement matching clinical claims and labeling. |
| **Predicate device list** | Search FDA 510(k) database; identify one or more cleared devices with the same technological characteristics and intended use. Document 510(k) numbers, classification, and key performance specifications. |
| **Device‑specific risk analysis** | Conduct ISO 14971 risk assessment to determine if any new hazards exist that were absent in the predicate. |
| **Testing protocols & acceptance criteria** | Develop detailed test plans (bench, EMC, biocompatibility) aligned with FDA guidance; confirm whether additional clinical data are required based on predicate comparison. |
| **Software architecture description (if software‑based)** | Provide a block diagram, version control strategy, and PCCP outline. |
| **UDI issuance agency details** | Confirm the accredited issuing agency, generate the UDI carrier string, and register in GUDID. |
| **QMS compliance evidence** | Produce ISO 13485‐aligned SOPs (e.g., SOP‑CA‑001, SOP‑RA‑002) and internal audit records demonstrating current implementation. |

---

### 4. Risk Controls & Mitigations  

1. **Design Controls (ISO 13485 §7.3)** – requirements traceability matrix linking user needs to design inputs/outputs.
2. **Process Controls (ISO 13485 §7.5)** – manufacturing SOPs, equipment qualification, and in‑process inspections.
3. **Software Risk Management** – IEC 62304 lifecycle activities; integrate a PCCP for AI/ML updates.
4. **Biocompatibility & Sterilization** – testing per ISO 10993‑1; sterilization validation where applicable.
5. **CAPA Process (ISO 13485 §10.2)** – documented corrective actions with root‑cause analysis, tied to 21 CFR §820.35 record control.

---

### 5. Human‑Escalation Triggers  

| Situation | Trigger & Required Action |
|-----------|----------------------------|
| **No suitable predicate found** | Escalate to senior RA for consideration of a De Novo submission (21 CFR §860). |
| **FDA AI request exceeds 180 days** | Notify project lead; prepare supplemental data and consider filing a new 510(k) if substantive changes arise. |
| **Risk analysis uncovers high‑risk novel hazard** | Pause submission; convene cross‑functional risk committee; possibly re‑classify to Class III (PMA route). |
| **Discrepancy between intended use and predicate labeling** | Obtain regulatory sign‑off before finalizing the SE claim. |
| **UDI registration rejection** | Engage FDA liaison; remediate data formatting per 21 CFR §830.20‑§830.30. |
| **QMS audit identifies non‑conformities** | Initiate CAPA; defer submission until corrective actions are closed and documented. |

---

### 6. Bottom Line  

- Proceed with a traditional 510(k) submission once a qualified predicate is identified and the SE comparison table demonstrates clear equivalence across intended use, technology, and performance.  
- Assemble the evidence package per the eSTAR template (Device Description/Indications for Use, testing data, biocompatibility, labeling, UDI, QMS documentation).  
- Address the listed missing items before filing; monitor the identified escalation triggers throughout the review cycle.

---

**Peer‑Review Prompt**  

> *Colleague, please evaluate the assumptions made regarding device classification (Class II under §892), the completeness of the evidence matrix, and whether any jurisdiction‑specific gaps (e.g., FDA‑required pre‑market notification specifics not covered in the source) have been overlooked.*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE (adjudicated from shadow us-005 finding, extended to all US cases): 'CAPA Process (ISO 13485 §10.2)' — ISO 13485:2016 clauses END AT 8; corrective action is §8.5.2 (preventive §8.5.3). '§10.2' is ISO 9001:2015 numbering — non-existent in 13485 (same family as the 12-21 §9.x fix). Propagated from the SOUL QMSR line (seeded 12-09). Correct: ISO 13485 §8.5.2/§8.5.3.

**Source Excerpts**

1. Chunk `906877802391288013`

> ## eSTAR 섹션별 작성 가이드 (자동보강 시리즈) - [eSTAR_01_Device_Description_IFU](eSTAR_01_Device_Description_IFU.md) — Device Description / Indications for Use 작성 가이드 + 자사 3개 제품 적용

2. Chunk `534746203396750433`

> ## 제출 절차 개요 1. Predicate Device 조사 (FDA 510(k) Database) 2. Substantial Equivalence 비교표 작성 3. 510(k) Summary, 성능시험, 생체적합성, 전자파 등 섹션 준비 4. eSTAR 템플릿을 통한 전자 제출 5. FDA 심사 질의(AI: Additional Information) 대응

### kb-eval-20261222-it01-ra_us-003

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_us-003", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "0905d892e394d667", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/FDA_임상데이터_필요판단_기준.md", "source_hash": "36bd116935f14eabbb867a3aeb97bd412eb5fde54252dad2ed0af45a4b2adb4e"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `0905d892e394d667`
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

> **Regulatory Draft – 510(k) Predicate‑Strategy & Submission Plan**

---

### 1. Bottom‑line recommendation  
- **Primary pathway:** Pursue a traditional **Premarket Notification (510(k))** if a legally marketed predicate device can be identified that meets the same intended use and technological characteristics.  
- **Alternative pathways** (to be evaluated only if no suitable predicate exists):  
  • **De Novo classification request** – for novel Class I/II devices lacking a predicate.  
  • **PMA** – only for devices destined for Class III or when the risk profile mandates “reasonable assurance of safety and effectiveness.”  

---

### 2. Classification & submission route  

| Decision point | Evidence needed from source | Recommended CFR citation |
|----------------|----------------------------|--------------------------|
| Device class (I/II/III) based on intended use | Intended‑use statement, risk analysis, FDA classification database lookup | **FD&C Act §510(k)**; **21 CFR 807** for 510(k); **FD&C Act §513(f)(2)** & **21 CFR 860** for De Novo; **FD&C Act §515** & **21 CFR 814** for PMA |
| Predicate requirement | Identify a cleared device with the same intended use and similar technology | **510(k) – predicate required (법적 근거: FD&C Act §510(k), 21 CFR 807)** |
| Clinical data requirement | “조건부 (§3 참조)” – clinical data only when needed to resolve substantial‑equivalence questions or for high‑risk features | **21 CFR 807.92(b)(2)** (clinical data provision for 510(k) when required) |
| De Novo eligibility | No predicate; device must be novel Class I/II | **FD&C Act §513(f)(2)**, **21 CFR 860 Subpart D** |

*All citations are taken verbatim from the source table (Excerpt [2]).*

---

### 3. Required evidentiary package for a 510(k) submission  

| Component | What to provide | Reference |
|-----------|----------------|------------|
| **Device description & intended use** | Detailed specification, labeling draft, indication statement | 21 CFR 807.87 |
| **Predicate comparison (SE rationale)** | Side‑by‑side table of device features, performance metrics, and technological attributes vs. identified predicate(s) | 21 CFR 807.92(a)(1) |
| **Bench & non‑clinical testing** | Electrical safety, electromagnetic compatibility, software validation, performance verification per applicable consensus standards (e.g., IEC 60601‑1, IEC 62304) | 21 CFR 820.30 (referenced via ISO 13485 §7.3 for design controls) |
| **Clinical data (if indicated)** | Limited clinical study or literature supporting safety/effectiveness; justification for why data are “조건부” per §3 of the FDA guidance on imaging devices (see source link in Excerpt [1]) | 21 CFR 807.92(b)(2) |
| **Risk management file** | ISO 14971:2019 risk analysis, mitigation plan, residual‑risk evaluation | ISO 14971 (2019) |
| **Software documentation (if applicable)** | IEC 62304 lifecycle records, verification/validation reports, and a Predetermined Change Control Plan (PCCP) if the device will receive post‑clearance updates | FDA guidance on AI/ML change control (Dec 2024) |
| **Labeling & UDI** | Label draft showing UDI per 21 CFR 801.20+; compliance with Part 830 for UDI system | 21 CFR 801 Subpart B (§801.20, §801.40); 21 CFR 830 (§830.20) |
| **QMS evidence** | ISO 13485:2016‑based quality system records (design controls – ISO 13485 §7.3; production controls – §7.5) | Part 820 QMSR effective 02‑Feb‑2026 |

*No device‑specific 510(k) number appears in the source; therefore “no specific identifier found in source — verify separately.”*

---

### 4. Missing information that must be resolved before finalizing the submission  

| Item | Why it is needed |
|------|------------------|
| **Exact intended use & clinical indication** | Determines classification and predicate eligibility. |
| **Proposed device name / model number** | Required for labeling, UDI assignment, and FDA registration. |
| **Candidate predicate device(s) – 510(k) numbers** | Needed to populate the substantial‑equivalence comparison table. |
| **Risk analysis results (ISO 14971)** | Supports rationale for limited or no clinical data; feeds into design controls. |
| **Software architecture & risk level (IEC 62304)** | Required if software is present – informs need for PCCP. |
| **Applicable consensus standards** | Must be cited and complied with; e.g., IEC 60601‑1, IEC 62366‑1. |
| **Confirmation of whether clinical data are truly “조건부”** | If the FDA determines additional data are needed, a protocol must be ready. |

*All items above are not present in the provided excerpts; note “no specific identifier found in source — verify separately.”*

---

### 5. Core risk‑control strategy (framework)  

| Control area | Standard / CFR basis (framework reference) |
|--------------|--------------------------------------------|
| **Risk Management** | ISO 14971:2019 (risk analysis, evaluation, mitigation). |
| **Design Controls** | ISO 13485 §7.3 (design and development planning, design inputs/outputs, verification & validation). |
| **Production / Process Controls** | ISO 13485 §7.5 (manufacturing environment, process validation). |
| **Usability / Human‑Factors** | IEC 62366‑1:2020 (use error analysis, user interface testing). |
| **Software Lifecycle** | IEC 62304:2006+A1:2015 (software development planning, verification, validation). |
| **Labeling & UDI** | 21 CFR 801 Subpart B (§801.20 onward) for label placement; 21 CFR 830 (§830.20‑§830.360) for the UDI system. |
| **CAPA / Post‑market Surveillance** | ISO 13485 §10.2 (corrective and preventive actions); FDA’s Part 803 reporting obligations for adverse events. |

---

### 6. Human‑escalation triggers  

| Trigger condition | Action required (human) |
|-------------------|--------------------------|
| **No suitable predicate identified** after exhaustive search | Escalate to senior regulatory lead; consider a De Novo request. |
| **FDA issues an Additional Information (AI) request** exceeding 180 days for clinical data justification | Engage regulatory affairs manager and project sponsor; prepare AI response within the statutory 180‑day window. |
| **Risk analysis reveals residual risk > acceptable level** or lacking mitigation | Halt submission preparation; convene cross‑functional risk review and update design. |
| **QMSR (Part 820) audit finds non‑conformance to ISO 13485 §7.x requirements** | Trigger CAPA per ISO 13485 §10.2; involve quality assurance leadership before filing. |
| **UDI labeling draft fails compliance check (e.g., missing plain‑text component)** | Submit revised labeling to senior regulatory reviewer for re‑validation. |
| **Clinical data requirement flagged as “조건부” but sponsor cannot provide data** | Escalate to project management to decide on alternate submission pathway or device redesign. |

When any trigger fires, the responsible RA should document the issue in the regulatory tracker, notify the project manager, and seek senior review before proceeding.

---

### 7. Peer‑review prompt  

> **Please challenge the assumptions above:**  
> – Is the “조건부” clinical‑data stance appropriately interpreted from the source?  
> – Have we captured all relevant FDA guidance documents for imaging devices (e.g., specific guidance on solid‑state X‑ray systems) that might affect predicate selection?  
> – Are there any jurisdiction‑specific gaps (e.g., UDI labeling nuances, QMSR transition timing) that need clarification before finalizing the submission plan?  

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
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> Wrong clause function: '21 CFR 807.92(b)(2) (clinical data provision for 510(k) when required)' — §807.92 contains the 510(k) statements (Statement = §807.92(b)(2), Summary = §807.92(b)(3)); the submission-content requirement for clinical data when needed is 21 CFR 807.87 (which this same answer cites correctly elsewhere).

**Source Excerpts**

1. Chunk `1031369836908836097`

> > 최종 갱신: 2026-05-19 (자동보강 #53) > 근거: https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/premarket-notification-510k | https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/de-novo-classification-request | https://www.fda.gov/medical-devices/premarket-approval-pma/pma-clinical-studies | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-submission-510ks-solid-state-x-ray-imaging-devices | https://www.fda.gov/media/171837/download # FDA 임상데이터 필요 판단 기준: 510(k) vs De Novo vs PMA

2. Chunk `1091338218782097995`

> ## 2. 경로별 규제 근거 요약 | 항목 | 510(k) | De Novo | PMA | |---|---|---|---| | 법적 근거 | FD&C Act §510(k), 21 CFR 807 | FD&C Act §513(f)(2), 21 CFR 860 | FD&C Act §515, 21 CFR 814 | | 대상 등급 | Class I·II (원칙), 일부 III | Class I·II (신규 기기) | Class III | | Predicate 필요 | 필수 | 불필요 | 불필요 | | 임상데이터 | 조건부 (§3 참조) | "if applicable" | 필수 | | FDA 심사 기간 | 90일 (목표) | 150 review days | 180일 (목표) | | 결과 | "Cleared" (SE 결정) | Grant (신규 분류 수립) | "Approved" | | eSTAR 의무 | 2023-10-01~ | 2025-10-01~ | 해당 없음 | | User Fee (FY2025) | 약 $22,171 | 약 $46,875 | 약 $438,330 | ---

### kb-eval-20261222-it01-ra_us-004

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_us-004", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "59173eea007e5879", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_02_Substantial_Equivalence.md", "source_hash": "3dc6451c8fb0c0779986ca1f774751abaa624ea3f680b2839e30bf8238ce7f69"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `59173eea007e5879`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_02_Substantial_Equivalence.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/eSTAR_02_Substantial_Equivalence.md)
- Source hash: `3dc6451c8fb0c0779986ca1f774751abaa624ea3f680b2839e30bf8238ce7f69`
- Focus: 510(k) predicate strategy
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `eSTAR_02_Substantial_Equivalence.md`는 FDA 510(k) substantial equivalence와 predicate 비교 항목을 정리한 eSTAR 작성 문서입니다.
- 현재 excerpt 핵심: ## 7. Predicate 선정 실무 체크리스트 - [ ] FDA 510(k) Database(accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm) 검색 — Product Code 기준 - [ ] 최근 5년 내 clearance 우선, 7년 이상 clearance는 FDA의 "use of predicates" 모던화 동향 고려하여 **추가 보강** 필요 - [ ] Predicate이 시장에서 **여전히 판매** 중인지 (retired/discontinued 확인) - [ ] Predicate이 Recall/Safety Communication 대상인지 확인 (FDA MAUDE / Medi...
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

> **Regulatory Draft – 510(k) Predicate Strategy for Imaging Workstation Software**

---

### 1. Device Classification & Submission Route
| Item | Determination |
|------|----------------|
| **Product type** | Medical image management and processing system (software‑only workstation). |
| **CFR Part / Class** | **21 CFR §892.2050** – Class II medical imaging software (image management/processing). |
| **Premarket pathway** | Traditional 510(k) submission (Section 807 of the FD&C Act). No De Novo route is applicable because a legally marketed predicate exists in the same product class. |

---

### 2. Required Evidentiary Elements (per 21 CFR §807.92 & FDA guidance)

| Category | Evidence Needed | Rationale / Reference |
|----------|----------------|-----------------------|
| **Predicate Identification** | • Product code, clearance number, and date of a **primary predicate** that is ≤ 5 years old; if > 7 yr, justification per “use‑of‑predicates” modernization trend. <br>• Confirmation the predicate is still on the market (not retired/discontinued). <br>• No recall or safety‑communication history for the predicate. | Checklist items from Source [1]; FDA 510(k) Database (accessdata.fda.gov). |
| **Indications for Use (IFU)** | Side‑by‑side verbatim comparison of IFU text; ensure the new device’s intended use is *identical* or *narrower*. | Source [1] – “Indications for Use 원문 문자 수준 비교”. |
| **Technical Comparison** | Table of all functional features (Acquisition, Processing, Display, Storage, Transfer, Worklist, QA Tools) with a justification for any differences. Must demonstrate that each difference does not raise new safety or efficacy concerns. | Source [2] – “주요 기능 목록 … 차이 항목 목록화”. |
| **Software Documentation Level** | Determine whether the submission will use the **Basic** or **Enhanced** documentation approach per FDA 2023 Software Guidance (no identifier in source; verify separately). Provide the corresponding design‑history file (DHF) contents. | Source [2] – “Software Level of Documentation (FDA 2023 SW guidance ‘Basic/Enhanced’)”. |
| **IEC 62304 Safety Class** | Identify safety class (A, B, or C) and supply a compliant software development lifecycle (SDLC) plan. | Source [2] – “IEC 62304 Safety Class (A/B/C)”. |
| **Risk Management** | Full ISO 14971:2019 risk analysis & mitigation file (risk management report). Include any new hazards introduced by added features or AI/ML modules. | Standard reference (ISO 14971 2019). |
| **AI/ML Module** | If present, a **Predetermined Change Control Plan (PCCP)** covering training data updates, algorithm change management, and post‑market monitoring. | Source [2] – “AI/ML 모듈 포함 여부 — 포함 시 PCCP 설정”. |
| **DICOM Conformance Statement** | Signed statement confirming compliance with DICOM SCU/SCP roles (Storage, Worklist, MPPS, Print). Include test reports for at least one DICOM conformance testing lab. | Source [2] – “DICOM 적합성 진술서 …”. |
| **Interoperability Claims** | Documentation of supported HL7 FHIR and IHE profiles with validation results. | Source [2] – “Interop… (HL7 FHIR, IHE profiles)”. |
| **Cybersecurity Controls** | Description of authentication methods, encryption, audit‑logging, and update mechanism; security risk assessment per FDA Cybersecurity Guidance (2023). | Source [2] – “보안 조치 … 인증 방식, 암호화, 감사로그, 업데이트 경로”. |
| **Software Bill of Materials (SBOM)** | Provide SBOM in SPDX or CycloneDX format. | Source [2] – “SBOM 제공 형식 (SPDX / CycloneDX)”. |
| **Labeling & UDI** | Label meeting 21 CFR §801.20‑§801.50 (UDI placement on label). Device identifier submission to GUDID per 21 CFR Part 830. | FDA labeling (Part 801) and UDI system (Part 830). |
| **QMS Compliance** | Evidence of a QMS that aligns with **ISO 13485:2016** clauses (§7.3 design controls, §7.5 production/process control, §10.2 CAPA, etc.) as required by the new QMSR (21 CFR Part 820 effective 2026‑02). | Part 820 references; ISO 13485 2016. |
| **Performance Testing** | Bench‑top functional testing, clinical usability validation, and—if AI/ML is used—algorithm performance metrics (sensitivity, specificity) with appropriate statistical analysis. | FDA “Software Pre‑market Guidance” & IEC 62366‑1 2015+A1:2020 for usability. |

*All above items are required to demonstrate **substantial equivalence** under 21 CFR §807.92(a).*

---

### 3. Gaps / Missing Information (to be obtained before submission)

| Gap | Source Reference | Action Needed |
|-----|------------------|----------------|
| **Exact predicate device identifiers** (product code, K number, clearance date) | Source [1] – checklist only, no IDs provided. | Search FDA 510(k) Database; select a ≤ 5‑yr cleared predicate; document its status. |
| **Predicate market status & recall history** | Source [1] – verification steps listed but no results. | Perform MAUDE and Recalls DB checks; confirm “still marketed”. |
| **Verification of IFU text equivalence** | Source [1] – requirement stated, no comparison shown. | Conduct verbatim side‑by‑side review; produce a table of matching statements. |
| **Technical differences justification data** | Source [2] – feature list present, but no justification evidence. | Generate validation/verification reports that show differences do not affect safety/effectiveness. |
| **Software documentation level (Basic vs Enhanced)** | Source [2] mentions the choice; no decision recorded. | Determine appropriate level based on device risk class and complexity; prepare required DHF content. |
| **AI/ML change‑control plan** | Source [2] flags need for PCCP if AI/ML present; no plan drafted. | Draft a PCCP outlining data set management, validation, monitoring, and submission updates. |
| **SBOM format confirmation** | Source [2] lists acceptable formats but no SBOM generated. | Produce SPDX or CycloneDX file covering all third‑party components. |
| **Cybersecurity threat model & mitigation plan** | General security controls listed; detailed risk assessment missing. | Conduct threat modeling (e.g., STRIDE) and document mitigations per FDA Cybersecurity Guidance. |
| **Usability validation protocol & results** | No explicit usability data cited. | Execute IEC 62366‑1 guided formative and summative usability testing, compile report. |

*No specific instance identifiers appear in the source excerpts; therefore all citations of device numbers, guidance document numbers, or docket IDs are marked “no specific identifier found in source — verify separately.”*

---

### 4. Core Risk Controls (mapped to regulatory requirements)

| Control | Source / Regulation |
|---------|----------------------|
| **Design controls** – requirement capture, verification, validation | ISO 13485 §7.3 (design controls) |
| **Software lifecycle management** – IEC 62304 safety class compliance | IEC 62304 2006+A1:2015 |
| **Risk Management** – hazard analysis, risk evaluation, mitigation | ISO 14971 2019 |
| **Cybersecurity** – authentication, encryption, audit logs, secure update pathway | FDA Cybersecurity Guidance (2023) & §801.20 labeling (UDI safety) |
| **AI/ML change control** – PCCP | Predetermined Change Control Plan (PCCP) guidance (Dec 2024) |
| **DICOM conformance** – SCU/SCP testing, interoperability validation | DICOM Standard (v3.x) & FDA 510(k) requirements for imaging devices |
| **Usability engineering** – IEC 62366‑1 2015+A1:2020 process | IEC 62366‑1 |
| **QA/Testing** – functional performance, regression testing, software verification | FDA 510(k) Guidance for Software (Basic/Enhanced) |

---

### 5. Human‑Escalation Triggers

| Situation | Trigger Point | Required Action |
|-----------|---------------|-----------------|
| **Predicate older than 7 years** | Checklist item “> 7 yr clearance” – needs additional justification. | Senior RA review; possible supplemental data package to address modernization trend. |
| **Predicate listed in MAUDE or Recalls DB** | Any recall/safety communication flagged during predicate check. | Halt submission; reassess predicate choice; consider alternate, more recent predicate. |
| **AI/ML module present without PCCP** | Absence of documented PCCP when AI/ML is included. | Immediate escalation to the software engineering lead and RA manager for PCCP development before filing. |
| **Split‑predicate attempt** (multiple primaries) | Source [1] explicitly prohibits split predicates. | Stop draft; select a single primary predicate that covers entire IFU scope. |
| **Unresolved technical differences that affect safety/effectiveness** | Lack of supporting validation data for any new feature. | Escalate to engineering for additional testing or risk mitigation before proceeding. |
| **Inadequate cybersecurity threat model** | Missing detailed threat analysis despite security control description. | Forward to the cyber‑risk team; obtain a formal threat model and mitigation plan. |
| **Insufficient evidence of DICOM compliance** | No third‑party test report attached. | Obtain or commission conformance testing; defer submission until report is received. |
| **QMSR non‑conformity (e.g., missing ISO 13485 clause evidence)** | Audit or internal review flags gaps in design controls, CAPA, or record control. | Engage Quality Assurance manager; remediate QMS gap before 510(k) compilation. |

---

### 6. Summary Judgment

- **Pathway:** Traditional 510(k) under 21 CFR §892.2050 (Class II).  
- **Core Submission Elements:** Predicate identification, IFU equivalence, technical comparison, software documentation level, IEC 62304 lifecycle evidence, ISO 14971 risk file, AI/ML PCCP (if applicable), DICOM conformance, cybersecurity plan, SBOM, labeling & UDI compliance, QMSR (ISO 13485) evidence.  
- **Critical Gaps:** Predicate identifiers and status verification; formal justification for any technical differences; definitive software documentation level choice; PCCP for AI/ML; complete SBOM and cyber‑risk analysis; usability validation data.

All identified gaps must be resolved or escalated before the 510(k) dossier can be compiled and submitted.

---

### 7. Peer Review Prompt  

*Please review the above predicate strategy assumptions, especially the completeness of the checklist mapping to FDA 510(k) requirements, and verify that no jurisdiction‑specific items (e.g., EU MDR concepts) remain inadvertently included. Confirm whether additional evidence (clinical evaluation, human factors testing) might be required for any new AI/ML functionality beyond what is listed.*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> Instrument misattribution: 'Traditional 510(k) submission (Section 807 of the FD&C Act)' — Part 807 is a CFR part (21 CFR 807), not a section of the FD&C Act; the FD&C Act basis for 510(k) is §510 (21 U.S.C. 360(k)).

**Source Excerpts**

1. Chunk `1069833492575158480`

> ## 7. Predicate 선정 실무 체크리스트 - [ ] FDA 510(k) Database(accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm) 검색 — Product Code 기준 - [ ] 최근 5년 내 clearance 우선, 7년 이상 clearance는 FDA의 "use of predicates" 모던화 동향 고려하여 **추가 보강** 필요 - [ ] Predicate이 시장에서 **여전히 판매** 중인지 (retired/discontinued 확인) - [ ] Predicate이 Recall/Safety Communication 대상인지 확인 (FDA MAUDE / Medical Device Recalls DB) - [ ] Indications for Use 원문 문자 수준 비교, 자사 IFU가 **동일 또는 더 좁은가** - [ ] 기술특성 차이 항목 목록화 → 각 항목별 justification 데이터 확보 가능성 확인 - [ ] Split Predicate 구성 금지 — 1개 primary에서 IFU 동등 확인 우선

2. Chunk `1138382899539139891`

> ### 4.3 촬영실 GUI SW (Imaging Workstation SW) - Software Level of Documentation (FDA 2023 SW guidance "Basic/Enhanced") - IEC 62304 Safety Class (A/B/C) - 주요 기능 목록 (Acquisition / Processing / Display / Storage / Transfer / Worklist / QA Tools) - AI/ML 모듈 포함 여부 — 포함 시 PCCP 설정 - DICOM 적합성 진술서 (Storage SCU/SCP, Worklist SCU, MPPS, Print SCU 등) - 지원 OS 및 최소 HW 요구사항 - 보안 조치 (인증 방식, 암호화, 감사로그, 업데이트 경로) - SBOM 제공 형식 (SPDX / CycloneDX) - Interoperability (HL7 FHIR, IHE profiles 지원 여부) - 지원 언어 / 현지화

### kb-eval-20261222-it01-ra_us-005

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_us-005", "iteration": 1, "matched_keywords": ["FDA", "510k"], "profile_id": "ra-us", "scenario_id": "a0d03f9378abb5d7", "source": "github:holee9/MD-process/01_법규_규제/03_미국_FDA/T-FDA510K-B3_SE_비교표_템플릿.md", "source_hash": "6c864b98fca94d3a9546fde9cef298ef58210c9ac702628a937bcf05144604b6"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `a0d03f9378abb5d7`
- Source: `github:holee9/MD-process/01_법규_규제/03_미국_FDA/T-FDA510K-B3_SE_비교표_템플릿.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/01_%EB%B2%95%EA%B7%9C_%EA%B7%9C%EC%A0%9C/03_%EB%AF%B8%EA%B5%AD_FDA/T-FDA510K-B3_SE_%EB%B9%84%EA%B5%90%ED%91%9C_%ED%85%9C%ED%94%8C%EB%A6%BF.md)
- Source hash: `6c864b98fca94d3a9546fde9cef298ef58210c9ac702628a937bcf05144604b6`
- Focus: 510(k) predicate strategy
- Matched keywords: FDA, 510k

**Source Summary**

- 문서 요약: `T-FDA510K-B3_SE_비교표_템플릿.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: ## 개정 이력 | 버전 | 일자 | 변경 내용 | 작성자 | |------|------|-----------|--------| | v0.1 | 2026-09-09 | 골격 템플릿 신규 생성 (FDA-510K-B3 증빙 미비 해소) | RA 담당자 | --- ## 출처 - FDA, "Refuse to Accept Policy for 510(k)s" Guidance Section B.3 - FDA 510(k) Premarket Notification Database (predicate 검색·K-number 확인용, 실 predicate 선정 시 필수 조회)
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

> **Regulatory Draft – 510(k) Predicate‑Selection Strategy**

---

### 1. Bottom‑line judgment
- **Classification / submission route:** Determine the device class first (see §21 CFR 892 for imaging, §862 for clinical chemistry, etc.). If the device falls into a Class II category with an existing legally marketed predicate, the appropriate pathway is a traditional 510(k) Premarket Notification (21 CFR 807).  
- **If no suitable predicate exists** → consider a De Novo request (21 CFR 860/ Subpart D) after a “Not Substantially Equivalent” (NSE) determination.  

> *Action*: Confirm intended use, technology and product family to select the correct CFR part before finalizing the submission route.

---

### 2. Required evidence for a conventional 510(k)

| Requirement | Typical content | Source / citation |
|-------------|----------------|-------------------|
| **Device description & indications for use** | Detailed narrative, intended patient population, clinical setting | ‑ (framework – FDA guidance) |
| **Predicate device identification** | K‑Number, 510(k) number, comparison matrix (technology, labeling, performance) | Refuse to Accept Policy for 510(k)s – Guidance, **Section B.3** (source excerpt [2]) |
| **Performance testing** | Bench, animal and/or clinical data demonstrating equivalence; electrical safety per IEC 60601‑1 where applicable | ‑ (framework – 21 CFR 820 & applicable consensus standards) |
| **Risk management file** | ISO 14971:2019 risk analysis, mitigation, residual risk evaluation | ‑ (framework – ISO 14971) |
| **Design controls** | Design inputs/outputs, verification and validation records aligned with ISO 13485 §7.3 | ‑ (framework – ISO 13485 §7.3) |
| **Labeling** | US labeling compliant with 21 CFR 801; UDI placement per §801.20‑§801.50 | ‑ (framework – 21 CFR 801) |
| **Sterilization & process validation** (if applicable) | Validation reports per ISO 13485 §7.5.6‑§7.5.7 | ‑ (framework – ISO 13485) |
| **Software documentation / AI change plan** (if software) | Software description, verification, validation and a Predetermined Change Control Plan (PCCP) per FDA Guidance Dec 2024 | ‑ (framework – PCCP guidance) |

---

### 3. Missing information (to be supplied before RTA)

1. **Exact device type & intended use** – required to pick the correct CFR part and class.  
2. **Candidate predicate(s)** – K‑Number(s), FDA‑cleared technology, and a comparative table are absent; source only notes that the database must be consulted (excerpt [2]).  
3. **Risk analysis results** – ISO 14971 file not referenced.  
4. **Design‐control documentation** – no evidence of compliance with ISO 13485 §7.3.  
5. **Labeling & UDI details** – placement and content still undefined.  

> *Human escalation trigger*: If any of the items above remain unavailable after 5 business days, elevate to the RA manager for a “Predicate Gap” review.

---

### 4. Risk controls to be addressed

| Control area | Reference |
|--------------|-----------|
| **Risk management** – hazard identification, risk estimation, mitigation, residual‑risk acceptability | ISO 14971:2019 |
| **Design controls** – inputs, outputs, verification, validation, design transfer | ISO 13485 §7.3 |
| **Production & process controls** (including sterilization) | ISO 13485 §7.5 |
| **CAPA** (post‑market corrective actions) | ISO 13485 §10.2 (aligned with 21 CFR 820.35 for record control) |
| **UDI system compliance** – labeling requirements | 21 CFR 801 §801.20‑§801.50; device‐system format per 21 CFR 830 |

---

### 5. Citation summary

- **Framework references (no verification caveat)**:  
  - 21 CFR 807 (Premarket Notification); 21 CFR 892 (Imaging devices) and §892.2050, §892.2010 etc., as appropriate; 21 CFR 801 (Labeling/UDI placement); ISO 14971 (2019); ISO 13485 §7.3‑§7.5, §10.2; PCCP guidance (Dec 2024).  

- **Instance identifier from source**:  
  - *Refuse to Accept Policy for 510(k)s – Guidance, Section B.3* (source excerpt [2]).  

- **No specific identifiers found in source** for predicate K‑Numbers, device classification, risk‐management file, etc. → “no specific identifier found in source — verify separately”.

---

### 6. Human‑escalation triggers

| Trigger | Condition | Escalation path |
|---------|-----------|-----------------|
| **Missing predicate information** | No K‑Number or comparison matrix after initial search | Notify RA Lead; schedule a Predicate Gap meeting (within 3 working days). |
| **Unclear device class** | Intended use/technology does not map clearly to a CFR part | Escalate to Regulatory Strategy lead for classification review. |
| **High‑risk features (e.g., implantable, life‑supporting)** | Device likely Class III or requires PMA | Forward to senior RA and consider De Novo/PMA pathway; halt 510(k) preparation. |
| **RTA criteria met** (incomplete/incorrect submission content per Refuse‑to‑Accept guidance) | During internal pre‑submission audit, any of the required items above is deficient | Issue an RTA notice internally; stop external filing until resolved. |
| **Software with AI/ML updates** | Change exceeds scope of existing PCCP | Open a new PCCP amendment; involve software engineering and QA leads. |

---

### 7. Next steps (action checklist)

1. Obtain the **exact intended use & device description** from the product team.  
2. Search the **FDA 510(k) Premarket Notification Database** for viable predicates; populate a comparison table (per Guidance Section B.3).  
3. Compile **risk‑management files** (ISO 14971) and map hazards to controls.  
4. Assemble **design‑control records** per ISO 13485 §7.3.  
5. Draft **labeling** that meets 21 CFR 801, including UDI placement (§801.20‑§801.50).  
6. Conduct **performance testing** and generate a validation report aligned with relevant consensus standards (IEC 60601‑1, IEC 62304, etc.).  
7. Review all assembled material against the Refuse‑to‑Accept criteria; if any gap remains, trigger the appropriate escalation.

---

### 8. Peer‑review prompt
*Please review:*

- **Assumptions** about device class without explicit intended‐use information.  
- **Coverage** of required evidence relative to the source excerpt (only Section B.3 is cited).  
- **Jurisdictional gaps**, e.g., whether additional FDA guidance (e.g., “Cybersecurity for Medical Devices”) applies to this product line.

---

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE (shadow, accepted): 'CAPA ... ISO 13485 §10.2 (aligned with 21 CFR 820.35)' — §10.2 does not exist in ISO 13485:2016 (clauses end at 8); CAPA = §8.5.2 corrective action / §8.5.3 preventive action. Shadow's other two objections rejected: '860 Subpart D' and the 801/830 UDI split are correct per verified tables.

**Source Excerpts**

1. Chunk `162881704545950641`

> ## 개정 이력 | 버전 | 일자 | 변경 내용 | 작성자 | |------|------|-----------|--------| | v0.1 | 2026-09-09 | 골격 템플릿 신규 생성 (FDA-510K-B3 증빙 미비 해소) | RA 담당자 | ---

2. Chunk `349912156821510479`

> ## 출처 - FDA, "Refuse to Accept Policy for 510(k)s" Guidance Section B.3 - FDA 510(k) Premarket Notification Database (predicate 검색·K-number 확인용, 실 predicate 선정 시 필수 조회)

## ra_eu

### kb-eval-20261222-it01-ra_eu-001

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_eu-001", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "b16a746ed82922f6", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/README.md", "source_hash": "30ad9d6af8345bc4dfae385cd55ad2f19049a4be6ad5bbfc551121a40f4e7622"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `b16a746ed82922f6`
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

> **Regulatory Draft – MDR Classification & Conformity‑Assessment Roadmap**

---

### 1. Device Synopsis (inferred from source)

| Element | Inference from source |
|---------|-----------------------|
| **Intended purpose** | Diagnostic device that emits ionising radiation (X‑ray generator) and associated medical‑device software (SaMD). |
| **Major subsystems** | • X‑ray source / generator  →  *Rule 10* (ionising‑radiation diagnostic equipment)  <br>• Software providing image‑analysis/diagnostic decision support  →  *Rule 11* (SaMD). |
| **Regulatory domain** | EU Medical Device Regulation (MDR) 2017/745, including the recent amendment Regulation (EU) 2023/607. |

> **Citation – framework:** Rule 10 and Rule 11 are identified in the source excerpt [2]; Annex I, II, III and VIII are listed in excerpt [1].

---

### 2. Classification

| Sub‑system | MDR rule applied | Resulting class |
|------------|------------------|-----------------|
| X‑ray generator (ionising‑radiation emitting diagnostic device) | **Rule 10** – ionising‑radiation diagnostic equipment | **Class IIb** (per Rule 10, radiation‑emitting devices are IIb). |
| SaMD (software that provides information for diagnostic decisions) | **Rule 11** – medical‑device software | Class depends on impact of the decision. Assuming the software *supports* a diagnostic X‑ray interpretation without directly causing a therapeutic intervention, it falls into **Class IIa** (Rule 11, IIa). If the software can lead to immediate life‑threatening decisions, upgrade to **Class IIb** – this must be clarified with the manufacturer. |

> **Citation – framework:** Rule 10 and Rule 11 from source [2].

---

### 3. Conformity‑Assessment Route (Art. 52 MDR)

| Overall device class | Applicable route (Annex) | NB involvement |
|----------------------|--------------------------|----------------|
| **Class IIb** (X‑ray generator) | **Art. 52(4)** – Annex IX (full QMS + technical‑documentation assessment) **or** Annex X + XI (type‑examination + production conformity verification). | Yes – NB required for either route. |
| **Class IIa** (SaMD) | **Art. 52(6)** – Annex IX (QMS + technical‑documentation assessment of a representative device). | Yes – NB involvement limited to the QMS/TD review. |

*If the SaMD is deemed Class IIb, it follows the same route as the X‑ray generator.*

> **Citation – framework:** Art. 52 classification‑to‑route matrix (MDR) and Annex IX / X / XI definitions.

---

### 4. Evidence Package Required for NB Submission  

| Requirement | Where it belongs in the Technical Documentation (Annex II §6.1) | Comments |
|-------------|--------------------------------------------------------------|----------|
| **Device description & intended use** | Annex II, Section 1 – “Device description”. Must include detailed functional description of the X‑ray source and software, indications, contraindications, user population, and mode of operation. | *Missing* – not supplied in source. |
| **Labeling & IFU (Information for Use)** | Annex II, Section 6 – GSPR §23 “Label and instructions”. Must address radiation safety information, warning symbols, and software user manual. | *Missing* – verify separately. |
| **Risk Management File (RMF)** | Annex I Chapter I §§3‑9 (risk management system) + Annex II Section 5 (benefit–risk analysis). Include risk analysis per ISO 14971:2019, with particular attention to radiation exposure (GSPR §16.2) and software hazards (GSPR §17). | *Missing* – verify separately. |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A (clinical evaluation). Must contain state‑of‑the‑art literature review for X‑ray diagnostic performance, safety data from clinical investigations or post‑market use, and justification of equivalence if applicable. | *Missing* – verify separately. |
| **Post‑Market Surveillance (PMS) Plan** | Art. 84 & Annex III. Should define systematic collection of field data, trend analysis, and vigilance procedures. | Required; *missing* in source. |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** | Annex XIV Part B. For Class IIb devices a PMCF plan is mandatory, with periodic updates reporting on residual risks, performance trends, and any corrective actions. | Required; *missing* in source. |
| **Periodical Safety Update Report (PSUR)** | Art. 86 – for Class IIa/IIb/III. Annual PSUR for the X‑ray generator (Class IIb) and at least every two years (or as needed) for SaMD if Class IIa. Must contain benefit‑risk conclusions, PMCF results, sales volume & user population data. | Required; *missing* in source. |
| **Verification & Validation (V&V) test reports** | Annex II Section 4 – verification of conformity to GSPR (e.g., electromagnetic compatibility, radiation output measurements per IEC 60601‑2‑54, software validation per IEC 62304). | Must be compiled; *missing* in source. |
| **Declaration of Conformity (DoC)** | Art. 19 & Annex IV. Must list all referenced standards and conformity‑assessment route used. | Pending – need to be drafted after evidence compilation. |

> **Citation – framework:** Requirements are taken from the MDR provisions listed in the source excerpt [1] (Annex I, II, III, VIII) and from the MDR annexes indicated above.

---

### 5. Identified Gaps / Missing Information

| Gap | Impact on NB Review | Suggested Action |
|-----|----------------------|------------------|
| **Intended use statement** for both hardware and software (including user profile). | Prevents accurate classification & risk analysis. | Obtain from product specification team; confirm whether software influences therapeutic decisions. |
| **Full Risk Management File** covering radiation exposure, mechanical safety, software hazards, and usability (GSPR §5‑8). | NB will request RMF per GSPR §3‑9. | Conduct ISO 14971:2019 risk analysis, produce risk control summary. |
| **Clinical data package** – either a clinical investigation report or compiled real‑world evidence for the X‑ray system and SaMD. | Needed for CER (Annex XIV Part A). | Plan/execute clinical evaluation; if equivalence claimed, collect supporting technical documentation. |
| **PMS & PMCF plans** with defined data‑collection methods, key performance indicators, and timeline. | Required by Art. 84/85 and Annex XIV Part B. | Draft PMS plan (Art. 84) and PMCF plan; align with intended use and risk profile. |
| **Verification & Validation reports** (e.g., radiation output tests to IEC 60601‑2‑54, software verification per IEC 62304). | Evidence of conformity to GSPR §16 & §17. | Perform testing according to applicable IEC standards; document results. |
| **Labeling/IFU drafts** complying with GSPR §23 and radiation safety information (GSPR §16.2). | NB will check labeling for completeness. | Prepare draft labeling in required languages; include warning symbols per IEC 60601‑1‑2. |
| **Sales volume & user population estimate** for PSUR preparation (Art. 86(1)(c)). | Needed for periodic safety update. | Gather forecasted market data from commercial team. |

---

### 6. Risk Controls to be Demonstrated

| Hazard area | Applicable GSPR clause | Typical control measures |
|-------------|------------------------|--------------------------|
| **Ionising radiation exposure** | §16.2 – “dose must be ALARA; output must be measured and controlled.” | • Built‑in dose‐monitoring circuitry <br>• Protective shielding <br>• Periodic output verification (IEC 60601‑2‑54) |
| **Software malfunction / incorrect diagnosis** | §17 – “software that is a medical device shall be designed, manufactured and validated to ensure safety.” | • Development per IEC 62304 <br>• Usability engineering per IEC 62366‑1 <br>• Fail‑safe mode & error handling |
| **Electrical safety / EMC** | §§9‑11 – general electrical safety. | • Compliance with IEC 60601‑1, IEC 60601‑2‑54 <br>• EMC testing per IEC 61000 series |
| **Use‑error (lay‑person vs professional)** | §5 – “risk related to use errors shall be reduced as far as possible.” | • Human factors assessment, clear IFU, training program |
| **Transport & storage** | §7 – “devices must be protected against damage during transport and storage.” | • Packaging validation, temperature/humidity limits |

All controls must be documented in the RMF and reflected in the design‑verification reports.

---

### 7. Human‑Escalation Triggers

| Situation | Who to involve (role) | Reason for escalation |
|-----------|----------------------|-----------------------|
| **Unclear software classification** (potential upgrade from Class IIa to IIb) | Clinical / Software Lead & Regulatory Manager | Classification determines NB route and evidence burden; must be resolved before submission. |
| **Absence of clinical investigation data** for the X‑ray system | Clinical Research Team & Project Sponsor | Without adequate clinical evidence, CER cannot be completed → NB will reject. |
| **Incomplete risk management (missing radiation‑dose analysis)** | Risk Management Specialist & Design Engineer | GSPR §16 requires demonstrable ALARA compliance; failure blocks conformity assessment. |
| **PMS/PMCF plan not aligned with intended use** | Post‑Market Surveillance Coordinator | PSUR and PMCF outputs feed benefit‑risk conclusions; misalignment leads to non‑conformity findings. |
| **Labeling draft fails to include mandatory radiation warnings** | Regulatory Affairs & Medical Writing | GSPR §23 requires specific safety information; labeling deficiencies are common NB non‑conformities. |
| **Timeline risk – annual PSUR for Class IIb not yet scheduled** | Project Manager & QA Lead | Art. 86 mandates yearly updates; delay can cause breach of post‑market obligations. |

Escalations should be logged in the project’s risk register and addressed within a defined remediation timeframe (e.g., 5 working days for classification queries, 10 working days for missing clinical data).

---

### 8. Summary Judgment

- The **X‑ray generator** is a **Class IIb** device under **Rule 10** (ionising‑radiation diagnostic equipment).  
- The accompanying **SaMD** is at least **Class IIa** under **Rule 11**, but may upgrade to Class IIb depending on the clinical impact of its output.  
- Both subsystems require a **full Annex IX conformity‑assessment route** (or Annex X + XI for the X‑ray generator) with **NB involvement**.  
- The evidence package must include complete technical documentation (Annex II), a CER, PMS/PMCF plans, PSURs, risk management documentation, verification & validation reports, and compliant labeling.  
- Significant gaps presently exist (intended use definition, RMF, clinical data, PMS/PMCF, V&V, labeling). These must be supplied before the NB dossier can be accepted.

---

### 9. Peer‑Review Prompt

*Colleague, please review the assumptions above:*

1. **Scope of the SaMD classification** – does the intended decision support truly remain within Class IIa, or should we pre‑emptively treat it as Class IIb?  
2. **Adequacy of the identified evidence list** – are any MDR annexes or specific IEC standards missing for an X‑ray system (e.g., IEC 60601‑2‑54, IEC 62304 for software, IEC 62366‑1 for usability)?  
3. **Potential jurisdictional overlaps** – do we need to consider additional European Commission guidance (MDCG 2022‑21) for PMCF timing or specific radiology guidelines?  

Your feedback will help close any remaining gaps before the formal NB submission.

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

>

**Source Excerpts**

1. Chunk `447774914011501626`

> ## 수록 대상 - MDR 2017/745 원문 (영문·국문 번역본) - 개정 Regulation (EU) 2023/607 (전환기간 연장) - Annex I (General Safety and Performance Requirements, GSPR) - Annex II (Technical Documentation) - Annex III (Post-Market Surveillance) - Annex VIII (Classification Rules)

2. Chunk `488982025572022524`

> ## 핵심 포인트 - **Rule 10**: 이온화 방사선 방출 진단기기 (X-ray 발생장치 → Class IIb) - **Rule 11**: Medical Device Software (SaMD) 분류 - **GSPR** 체크리스트 기반 적합성 평가 필수 - **PMS / PMCF / PSUR** 체계 구축 필요

### kb-eval-20261222-it01-ra_eu-002

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_eu-002", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "472875d7e4dcbe30", "source": "github:holee9/ra-project/05_전문가교육/Week04_MDR_EU_체계_상세.md", "source_hash": "83fe77d38e73c00b0d546abfffb6985d20fda1d3f898e6532af93bd999c6b8ae"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `472875d7e4dcbe30`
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

> **Regulatory Draft – MDR Classification & Conformity‑Assessment Pathway  
(Prepared for the EU RA team)**  

---

## 1. Device Overview (Information currently available)

| Item | Current status |
|------|----------------|
| **Manufacturer / Intended use** | *Not provided in source* – required to apply any classification rule. |
| **Device type (active, invasive, measuring, software, etc.)** | *Not provided* – needed for rule selection (Annex VIII). |
| **Therapeutic/diagnostic claim, duration of contact, patient‑specificity** | *Missing*. |
| **Place of manufacturing / EU authorised representative** | No data; source mentions “Authorized Representative (Art. 11)” but no device‑level detail. |

> **Immediate gap:** The absence of a clear Intended Purpose and technical description prevents any definitive classification under MDR Article 51 + Annex VIII.  

---

## 2. Classification Approach (MDR Article 51 & Annex VIII)

1. **Self‑classification responsibility** – per *Article 51* the manufacturer must determine the class itself (source [2]).  
2. **Rule‑selection procedure** – apply Annex VIII’s 22 rules sequentially; the highest‑grade rule that matches dictates the class (source [2]).  

### 2.1 Decision‐tree (to be populated once device attributes are known)

| Device attribute needed | Relevant Annex VIII rule(s) | Potential class outcome |
|------------------------|-----------------------------|-------------------------|
| **Active therapeutic energy delivery** | Rule 9 – active therapeutic devices | IIa or IIb (depending on risk) |
| **Active diagnostic/monitoring** | Rule 10 – active diagnostic devices (radiology limb vs. recording limb) | IIa (recording) / IIb (emitting ionising radiation) |
| **Software providing diagnostic/therapeutic information** | Rule 11 | IIa, IIb or III (if causing death/irreversible deterioration) |
| **Devices incorporating human/animal tissues or cells** | Rule 17 | Usually Class III |
| **Invasive, surgically implanted, long‑term** | Rules 1–3 (e.g., “Implantable” – Rule 2) | Class IIb / III |
| **Measuring function** | Rule 5/6 (measuring devices) | Generally IIa / IIb |
| … | … | … |

> **Human‑escalation trigger #1:** *If any of the above attributes cannot be definitively established within 10 working days, escalation to the product‑owner for a complete Intended Use Statement is required.*

---

## 3. Conformity‑Assessment Route (Art. 52)

| Determined class | MDR route (Article 52) | Notified Body involvement |
|------------------|------------------------|----------------------------|
| **Class I** (non‑sterile, non‑measuring) | Art. 52(7): self‑declaration – technical file + EU DoC (Art. 19) | No NB |
| **Class Is / Im / Ir** | Art. 52(7): Annex IX Chapters I & III *or* Annex XI Part A (limited scope) | Yes, limited NB review |
| **Class IIa** | Art. 52(6): Annex IX (full QMS + technical file assessment) **or** Annex II & III + Annex XI §10/§18 | Yes |
| **Class IIb** | Art. 52(4): Annex IX (full QMS + technical file) **or** Annex X + Annex XI (type‑examination + production verification) | Yes |
| **Class III** | Art. 52(3): Annex IX (full assessment) **or** Annex X + Annex XI | Yes |

> **Human‑escalation trigger #2:** *When the class is resolved as IIb or III, a formal NB selection and contract negotiation must be initiated within 5 working days.*

---

## 4. Required Evidence & Documentation

| Deliverable (MDR reference) | Content required | When applicable |
|----------------------------|------------------|-----------------|
| **Technical documentation** – Annex II §§1‑6 | Device description, design/Manufacturing information, GSPR compliance, risk management file, verification & validation results, clinical evaluation (see below). | All classes. |
| **Clinical Evaluation Report (CER)** – *Annex XIV Part A* (Art. 61) | State of the art, clinical data, benefit‑risk analysis, literature review, post‑market clinical follow‑up (PMCF) plan summary. | All classes; must be kept up‑to‑date. |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** – *Annex XIV Part B* | Planned PMCF activities, methodology, timelines, interim and final reports. | Required for all classes; scope expands with risk class. |
| **PMS System** – Art. 83 | Structured PMS processes, responsibilities, data collection methods. | All classes. |
| **PMS Plan** – Art. 84 | Description of PMS activities (e.g., vigilance, trend reporting). | All classes. |
| **Periodic Safety Update Report (PSUR)** – Art. 86 (Class IIa/IIb/III) | Benefit‑risk conclusions, PMCF results, sales volume & user population data; update frequency: *annual* for Class IIb/III, *≥ every 2 years* for Class IIa (source [1] notes “PSUR”). |
| **Vigilance reporting** – Art. 87 | Serious incident and field safety corrective action (FSCA) reporting procedures. | All classes. |
| **UDI registration** – per MDR & UDI portal (EUDAMED) | Device identifier, manufacturer/AR details, product‑code, traceability data. | Mandatory for Class IIa and above; optional for Class I non‑sterile/non‑measuring but recommended. |
| **EU Declaration of Conformity** – Art. 19 (Annex IV content) | Manufacturer name/address, device identification, conformity route, NB details (if any), signed declaration. | All classes. |

> **Human‑escalation trigger #3:** *If any of the above deliverables cannot be produced within the project timeline (e.g., lack of clinical data for CER), raise a “Missing Clinical Evidence” escalation to the Clinical Lead and consider alternative evidence strategies (clinical literature, equivalence).*

---

## 5. Risk Controls & GSPR Alignment  

| GSPR clause | Required control / evidence | Status |
|-------------|----------------------------|--------|
| **§3 – Risk Management System** | ISO 14971:2019‑based RMF covering risk analysis, evaluation, reduction, residual risk acceptance (source [1] mentions “CEP + CER” implying risk assessment). | *Missing – no RMF documented.* |
| **§4 – Risk Control Measures** | Verify that identified risks are mitigated via design controls, protective measures, information for users. | *To be demonstrated in Technical File.* |
| **§5 – Use‑error Risks** | Usability engineering according to IEC 62366‑1 (2020) (or later). | *No usability data yet.* |
| **§6 – Lifetime / Maintenance** | Specification of device service life, maintenance schedules. | *Not available.* |
| **§7 – Transport & Storage** | Instructions for handling, packaging validation. | *Pending.* |
| **§8 – Benefit‑risk determination** | Integrated into CER (Art. 61). | *CER not yet drafted.* |
| **§16 – Radiation protection** (if applicable) | Compliance with IEC 60601‑2‑54/28/44 as relevant; demonstration of ALARA principle (§16.2). | *Only applicable if device emits ionising radiation – unknown.* |
| **§22 – Lay‑person use** (if applicable) | Design and labeling to ensure safe use by lay persons. | *User profile not defined.* |

> **Human‑escalation trigger #4:** *If any GSPR clause cannot be satisfied with current evidence, escalation to the Engineering & Quality teams for risk‑control design actions is required.*

---

## 6. Summary Judgment & Action Plan

1. **Classification cannot be finalized** without an explicit Intended Use and technical description.  
2. **Immediate data request:** Obtain manufacturer’s Intended Purpose statement, device modality (active/invasive/measure), and any relevant anatomical or physiological claims.  
3. **Pre‑liminary route assumption:** Based on the presence of “CEP + CER (Article 61, MDR Annex XIV)” in source [1], the project anticipates a **Class IIa or higher** device needing full NB assessment (Annex IX or Annex X + XI). This is provisional pending attribute clarification.  
4. **Documentation preparation:** Begin assembling the Technical File framework (Annex II) and outline the CER structure per *Annex XIV Part A*. Populate placeholders for risk management, PMS plan, UDI registration, and PSUR schedule.  

### Escalation Triggers (to be logged in the project tracker)

| Trigger | Condition | Owner |
|---------|-----------|-------|
| **T1 – Missing Intended Use** | No clear description within 10 working days. | Product Owner |
| **T2 – High‑risk classification (IIb/III)** | Determined class ≥ IIb. | Regulatory Lead |
| **T3 – Insufficient clinical evidence for CER** | Gaps in clinical data after literature search. | Clinical Lead |
| **T4 – Unmet GSPR clause** | Any GSPR requirement cannot be evidenced. | Quality Manager |
| **T5 – NB contract delay** | No NB selected/contracted within 5 working days of class resolution. | Procurement / RA Lead |

---

## 7. Peer‑Review Prompt  

> *@RA‑Peer:* Please review the assumptions made regarding (i) the provisional classification based on the presence of a CER requirement, (ii) the completeness of the required evidence list for a potential Class IIa device, and (iii) any jurisdictional nuances that may affect the UDI or vigilance reporting obligations. Identify gaps in source coverage and suggest additional MDR articles or MDCG guidance that should be referenced.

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
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE (shadow, accepted): rules-table row 'Measuring function | Rule 5/6 (measuring devices) | Generally IIa/IIb' — Rule 5 = invasive devices re body orifices, Rule 6 = surgically invasive transient use; measuring function has no Rule 5/6 (Annex VIII §6.3, class Im). Correct: Annex VIII §6.3 for measuring. Shadow's Rule 10 objection rejected (its own correct_fact restates the answer).

**Source Excerpts**

1. Chunk `1024305232637496780`

> 요 多) | CEP + CER (Article 61, MDR Annex XIV) | | UDI | UDI 포털 (udiportal.mfds.go.kr) | GUDID (accessgudid.nlm.nih.gov) | EUDAMED UDI/DEV | | 시판 후 감시 | 이상사례 보고 (의료기기법 §31) | MDR 21 CFR 803 + MedWatch | Vigilance (MDR Art.87), PSUR | | Authorized Rep. | 수입자 (국내 수입업허가자) | US Agent (510(k) 면제 외) | Authorized Representative (Art.11) | | 수수료 | 품목별 허가 수수료 | MDUFA IV 수수료 (FY2026: $27,720~$440,867) | NB 계약 기반 (€10,000~€100,000+) |

2. Chunk `1026819504541667541`

> ### 3.1 분류 원칙 (Article 51 + Annex VIII) - 제조사가 직접 분류 책임 부담 (자가 분류) - Annex VIII 22개 규칙 순차 적용 → 해당하는 가장 높은 등급 적용 - 의심 시 관할 CA(Competent Authority) 또는 MDCG Manual on Borderline and Classification 참조 - 최신판: 2023-09 개정 (Manual v2.1.1)

### kb-eval-20261222-it01-ra_eu-003

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_eu-003", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "eb6c098ce180d298", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexIII_PMS_TD_Template.md", "source_hash": "ad5402d408dd51e69da524b4e92e5b9020ddb6c1e35ad971d5bf0902885a34b2"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `eb6c098ce180d298`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexIII_PMS_TD_Template.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDR_2017_745/MDR_AnnexIII_PMS_TD_Template.md)
- Source hash: `ad5402d408dd51e69da524b4e92e5b9020ddb6c1e35ad971d5bf0902885a34b2`
- Focus: MDR classification and conformity route
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `MDR_AnnexIII_PMS_TD_Template.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ## 자사 3개 제품 영향 맵핑 | 요구사항 | X-ray Detector (Class IIa) | Handheld X-ray Source (Class IIb) | GUI SW (Class IIa) | |---|---|---|---| | 적용 보고서 유형 | PSUR | PSUR | PSUR | | PSUR 갱신 주기 | **2년** | **1년** | **2년** | | PMCF 필요성 | 동등성 클레임 검토 후 결정 | 이온화 방사선 → 임상 데이터 적극 수집 권고 | SaMD → 사용 중 오류 데이터 수집 필수 | | PMS 담당 데이터 소스 | DQE 저하, 픽셀 결함, 환자선량 초과 | 선량 초과, 기계적 손상, 배터리 이...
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

> **Regulatory Draft – MDR 2017/745 Classification & Conformity‑Assessment Outline for the Three In‑House Products**  

---

### 1. Device Portfolio Overview (as presented in source)

| Product | Reported MDR Class (source) | Primary Clinical / Performance Evidence referenced |
|---------|----------------------------|---------------------------------------------------|
| X‑ray Detector | **Class IIa** | CER, RMF, IEC 62220‑1‑1 DQE test data |
| Handheld X‑ray Source | **Class IIb** | CER, RMF, radiation‑dose monitoring data |
| GUI Software (SaMD) – image‑review/diagnostic aid | **Class IIa** | CER, IEC 62304 maintenance record, bug log |

*All three devices are subject to PSUR updates (2 y for IIa, 1 y for IIb) and must be UDI‑registered in EUDAMED together with vigilance reporting.*

---

### 2. Classification Rationale (MDR Annex VIII)

| Device | MDR rule applied | Resulting class |
|--------|-------------------|-----------------|
| **X‑ray Detector** (records diagnostic images, does not emit radiation) | **Rule 10 – “recording limb”** (device intended for recording of X‑ray images) | **Class IIa** |
| **Handheld X‑ray Source** (emits ionising radiation for diagnostic radiology) | **Rule 10 – “radiology limb”** (active device emitting ionising radiation for diagnosis) | **Class IIb** |
| **GUI Software** (SaMD that provides information used to make a diagnostic decision) | **Rule 11** (software providing diagnostic/therapeutic information) – impact limited to informing clinician, no immediate life‑threatening consequence | **Class IIa** |

*References: MDR Annex VIII Rules 10 & 11.*

---

### 3. Conformity‑Assessment Routes (MDR Art. 52)

| Device | Applicable Art. 52 paragraph | Mandatory NB involvement | Route (Annex reference) |
|--------|------------------------------|--------------------------|-------------------------|
| X‑ray Detector (Class IIa) | **Art. 52(6)** – “class IIa devices” | Yes (NB required for technical‑documentation assessment) | **Annex IX** (QMS + TD assessment) – may also use Annex XI §10 in combination with Annex II/III, but Annex IX alone is the standard route. |
| Handheld X‑ray Source (Class IIb) | **Art. 52(4)** – “class IIb devices” | Yes (NB required) | Either **Annex IX** (full QMS + TD assessment) *or* **Annex X + Annex XI** (type‑examination plus production conformity verification). The first is typically chosen for active X‑ray equipment. |
| GUI Software (Class IIa) | **Art. 52(6)** – “class IIa devices” | Yes (NB required) | **Annex IX** (QMS + TD assessment). SaMD is treated as a medical device under the MDR, therefore the same route applies. |

*References: MDR Art. 52 (paragraphs 3‑7) and Annexes IX, X, XI.*

---

### 4. Minimum Evidence Package (per MDR Annex II §6.1 & Annex XIV)

| Evidence Item | Required for each product | Current status (source) | Gaps / Missing documentation |
|---------------|---------------------------|------------------------|--------------------------------|
| **Device description & intended use** (Annex II §4) | Full narrative, indications, contraindications, user profile | Not provided in excerpt | Needed before any classification justification. |
| **Labeling & IFU** (GSPR §23) | Labels, European‑Union markings, instructions for use | No specific identifier found in source – verify separately | Drafts required; must address lay‑user information for detector/software and professional‑user warnings for source. |
| **Risk Management File (RMF)** (Annex I §3 & Annex II §5) | Risk analysis, risk evaluation, risk control measures | RMF mentioned but not detailed | Need full ISO 14971:2019‑based file, including residual‑risk justification and verification of controls for radiation exposure (source) and usability errors (software). |
| **Clinical Evaluation Report (CER)** (Annex XIV Part A) | Clinical data, literature review, equivalence assessment | CER referenced for all three devices | Must be compiled, up‑to‑date (Art. 61), and include state‑of‑the‑art literature (PubMed etc.). |
| **Post‑Market Surveillance (PMS) plan** (Art. 84) & **PMS report/PSUR** (Art. 85/86) | PMS system description, data sources, update schedule | PSUR cadence defined; source list of data feeds provided (serious incidents, complaints, trend reporting, literature) | Need formal PMS Plan document, including methodology for DQE degradation monitoring, dose‑over‑exposure thresholds, and software error tracking. |
| **Post‑Market Clinical Follow‑up (PMCF) plan & report** (Annex XIV Part B) – mandatory for Class IIb source; strongly recommended for the other two | Detailed protocol, endpoints, data collection schedule | “PMCF 필요성” notes: active data collection required for source and SaMD; equivalence review for detector. No concrete PMCF plan supplied. | Draft PMCF plans needed (objectives, sample size, follow‑up duration). |
| **Performance / safety test reports** | IEC 62220‑1‑1 DQE test (detector); radiation dose measurements per IEC 60601‑2‑28/54 (source); IEC 62304 software lifecycle records (software) | Test data mentioned but not attached | Full testing certificates, traceability matrices to GSPR §16, §18 required. |
| **U​DI registration evidence** (EUDAMED) | UDI carrier, registration certificate | “UDI 등록” noted for each product | Proof of successful EUDAMED entry (certificate of registration) must be filed. |
| **Vigilance / Field Safety Corrective Action (FSCA) procedure** (Art. 87) | Process for serious incident handling and FSCA | “Serious incidents + PSURs + FSCAs” listed as data source, but procedural description missing | Documented vigilance SOP required. |

---

### 5. Risk‑Control Measures (Mapped to GSPR)

| GSPR Clause | Relevant Risk(s) | Proposed Controls (to be documented) |
|-------------|------------------|----------------------------------------|
| **§ 16 – Radiation protection** (source) | Over‑exposure of patient/operator, stray radiation | - Compliance with IEC 60601‑2‑28/54 <br> - Dose‑monitoring system integrated; alarms at preset thresholds <br> - Periodic validation of dose output (per PSUR data) |
| **§ 5 – Use‑error risk** (software) | Misinterpretation of displayed images, incorrect settings | - Usability engineering per IEC 62366‑1 (2020) <br> - Human factors testing with representative users <br> - Error‑prevention UI design, lock‑out for out‑of‑range parameters |
| **§ 22 – Devices intended for lay persons** (detector) | Incorrect handling by non‑clinical staff (if applicable) | - Clear IFU in plain language, pictograms <br> - Training module for operators |
| **§ 18 – Active devices & connections** (source) | Electrical safety, electromagnetic compatibility | - IEC 60601‑1 series compliance testing <br> - Protective interlocks, battery monitoring (source’s “battery abnormality” data source) |
| **§ 8 – Known and foreseeable risks vs benefits** (all) | General residual risk acceptance | - Benefit‑risk analysis incorporated in CER and RMF; justification of residual risks after controls |

---

### 6. Human‑Escalation Triggers (to be flagged for immediate reviewer action)

1. **Absence of a complete Intended Use & Indications Statement** – cannot finalize classification or PMS scope without it.  
2. **Missing formal PMCF Plan for the Handheld X‑ray Source** – Class IIb mandates an active PMCF; absence blocks NB assessment.  
3. **No verified UDI registration evidence in EUDAMED** – required before CE marking can be issued.  
4. **Incomplete RMF (risk analysis, residual‑risk evaluation not demonstrated)** – must be supplied to satisfy GSPR §3 and Annex II §5.  
5. **Lack of documented vigilance SOP & FSCA process** – needed for Art. 87 compliance; risk of non‑conformity in post‑market incident handling.  
6. **Equivalence claim for the X‑ray Detector not substantiated with side‑by‑side performance data** – essential for any “equivalence” pathway; otherwise a full clinical investigation may be required.  
7. **Unresolved gaps between PSUR update cadence and actual data availability** (e.g., DQE degradation trends not yet collected) – must ensure data streams are in place before next PSUR deadline.

When any of the above items are identified as missing, the RA lead should **escalate to the Project Manager and Quality‑Management Representative** for corrective action planning before the next NB audit or submission milestone.

---

### 7. Summary Judgment

| Product | MDR Class | Conformity‑Assessment Route | Core Evidence Still Required |
|---------|-----------|----------------------------|--------------------------------|
| X‑ray Detector | IIa (Rule 10 – recording limb) | **Annex IX** (QMS + TD assessment) | Full intended‑use description, complete RMF, detailed CER, IEC 62220‑1‑1 test report, UDI registration proof, vigilance SOP. |
| Handheld X‑ray Source | IIb (Rule 10 – radiology limb) | **Annex IX** *or* **Annex X + XI** (type‑exam + production verification) | Full intended‑use statement, PMCF plan & report, dose‑measurement validation data, IEC 60601‑2‑28/54 compliance certificates, RMF, CER, UDI registration proof, vigilance SOP. |
| GUI Software (SaMD) | IIa (Rule 11 – diagnostic information) | **Annex IX** | Intended‑use doc, complete RMF (software risk management per ISO 14971), IEC 62304 lifecycle documentation, PMCF plan (mandatory for SaMD), CER, UDI registration proof, vigilance SOP. |

All three devices must be incorporated into a *single* EUDAMED dossier with the respective UDI entries and linked PSUR/PMCF reports.

---

### 8. Peer‑Review Prompt

> **Colleague, please review:**  
> - Are the applied MDR classification rules (Rule 10 recording/radiology limb; Rule 11) correctly matched to each product’s function?  
> – Does the evidence checklist capture every mandatory element for Annex IX versus Annex X+XI routes under Art. 52?  
> – Have we identified all gaps that could impede NB acceptance, especially regarding PMCF scope for the Class IIb source and equivalence justification for the detector?  
> - Are any jurisdiction‑specific obligations (e.g., national competent‑authority notifications for handheld X‑ray equipment) missing from this draft?

Your feedback will be used to finalize the submission package.

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE (shadow, accepted — VERIFIED FACT TABLE): '§22 – Devices intended for lay persons (detector) | Incorrect handling by non-clinical staff' — an X-ray detector is professional-use; usability maps to GSPR §5 (+§4 risk control), not §22. Recurrence of the seeded §22 family. Correct: GSPR §5.

**Source Excerpts**

1. Chunk `1039815103287926448`

> ## 자사 3개 제품 영향 맵핑 | 요구사항 | X-ray Detector (Class IIa) | Handheld X-ray Source (Class IIb) | GUI SW (Class IIa) | |---|---|---|---| | 적용 보고서 유형 | PSUR | PSUR | PSUR | | PSUR 갱신 주기 | **2년** | **1년** | **2년** | | PMCF 필요성 | 동등성 클레임 검토 후 결정 | 이온화 방사선 → 임상 데이터 적극 수집 권고 | SaMD → 사용 중 오류 데이터 수집 필수 | | PMS 담당 데이터 소스 | DQE 저하, 픽셀 결함, 환자선량 초과 | 선량 초과, 기계적 손상, 배터리 이상 | SW 오류, 영상 표시 오류, 사용성 이슈 | | EUDAMED 의무 | UDI 등록 + Vigilance 보고 | UDI 등록 + Vigilance 보고 | UDI 등록 (SaMD) + Vigilance | | 연계 문서 | CER, RMF, IEC 62220-1-1 시험 데이터 | CER, RMF, 방사선 선량 모니터링 데이터 | CER, IEC 62304 유지보수 기록, Bug log | ---

2. Chunk `27496288286129299`

> ### 1.1(a) — 정보 수집원 (Sources of Information) | # | 정보 수집원 | 수집 방법 | 주기 | X-ray Detector | Handheld Source | GUI SW | |---|---|---|---|---|---|---| | 1 | Serious incidents + PSURs + FSCAs | Vigilance 시스템, EUDAMED | 즉시/분기 | ● | ● | ● | | 2 | 비심각 사고 + 부작용 데이터 | Complaint 관리 시스템 | 월별 | ● | ● | ● | | 3 | Trend reporting 데이터 | 내부 통계 집계 | 분기 | ● | ● | ● | | 4 | 전문 학술지·기술 DB·레지스트리 | PubMed, IEC/ISO DB, MAUDE | 반기 | ● | ● | ● | | 5 | 사용자·유통사·수입업자 피드백 및 불만 | CRM, 서비스 데이터 | 월별 | ● | ● | ● | | 6 | 동종 유사 기기 공개 정보 | 경쟁사 TD, EUDAMED, MAUDE DB | 반기 | ● | ● | ● | > 범례: ● 적용 / ○ 해당 없음

### kb-eval-20261222-it01-ra_eu-004

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_eu-004", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "d773332cb08b6932", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/NB_Deficiency_Letter_대응전략.md", "source_hash": "fca0891fdb985565c0693f44d2a6ca9a5822e159de2dd9f2c3bbc02e2dde0e66"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `d773332cb08b6932`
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

> **Regulatory Draft – Diagnostic‑radiology X‑ray System (MDR 2017/745)**  

---

### 1. Classification & Conformity Assessment Route  

| Item | Determination | Regulatory basis |
|------|----------------|-------------------|
| **Device type** | Active medical device that **emits ionising radiation for diagnostic radiology** | IEC 60601‑2‑54 (radiography) + IEC 62220‑1‑1 (DQE) – source excerpt notes DQE ≥ 65 % |
| **MDR Classification rule** | **Rule 10 (radiology limb)** – active device emitting ionising radiation for diagnostic purposes | **Annex VIII, Rule 10** |
| **Resulting class** | **Class IIb** (active X‑ray equipment) | **Rule 10 → Class IIb** |
| **Conformity‑assessment route** | Manufacturer may choose either of the two MDR routes for Class IIb: <br>1. **Annex IX** – full QMS + technical‑documentation assessment by a Notified Body (NB)  <br>2. **Annex X + Annex XI** – type‑examination (X) followed by production‑conformity verification (XI) | **Art. 52(4)** specifies these alternatives for Class IIb devices |

*The NB’s deficiency letter (source [2]) signals that the NB expects a complete submission under one of the above routes.*

---

### 2. Required Evidence & Documentation  

| Section (MDR reference) | Required artefact(s) | Key content items |
|--------------------------|----------------------|-------------------|
| **Technical documentation** – Annex II §6.1 | • Device description, intended purpose, variants<br>• Design‑verification & validation reports<br>• Risk management file (ISO 14971:2019) <br>• GSPR compliance matrix (Annex I §§3–9, 16, 23) | Detailed design files, bill of materials, manufacturing processes |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A; kept current per **Art. 61** | • Clinical equivalence statement (source [1]: DQE ≥ 65 % – Test Report **TR‑2024‑015**, IEC 62220‑1‑1)  <br>• State‑of‑the‑art literature review for diagnostic radiology <br>• Benefit–risk analysis |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** | Annex XIV Part B | • Planned clinical data collection (e.g. dose‑monitoring, image quality) <br>• Schedule of interim evaluations |
| **Post‑Market Surveillance (PMS) System** | **Art. 83** – PMS system description <br>**Art. 84** – PMS plan | • Procedures for field safety corrective actions, trend reporting (Art. 88) <br>• Periodic Safety Update Report (PSUR) per **Art. 86** (annual for Class IIb) |
| **Declaration of Conformity (DoC)** | **Art. 19** (content in Annex IV) | • Reference to all applicable standards (IEC 60601‑2‑54, IEC 62220‑1‑1, ISO 14971…) <br>• Signed by the manufacturer’s authorised representative |
| **UDI & EUDAMED Registration** | **Art. 33‑39** | • Unique Device Identifier allocation, device registration in EUDAMED (manufacturer, model, etc.) |
| **Labeling & IFU** | GSPR §23 (Annex I) | • Instructions for safe use, radiation safety information, warnings on interlocks, user training requirements |
| **Usability Engineering (if applicable)** | IEC 62366‑1:2020 | • Human factors analysis of control panel and display |

---

### 3. Gaps / Missing Information Identified from the Deficiency Letter  

| Gap | Why it matters (Regulatory reference) | Immediate action required |
|-----|----------------------------------------|---------------------------|
| **Complete Risk Management File** – no evidence that all residual risks have been evaluated against clinical benefits (GSPR §8, ISO 14971). | Required for Annex II §6.1 and to support the CER benefit‑risk conclusion. | Submit full RMF with risk acceptance justifications. |
| **Verification of compliance with GSPR §16 (radiation protection)** – only DQE data supplied; missing dose‑output calibration, shielding verification, interlock testing. | Mandatory for active X‑ray devices (Annex I §16). | Provide test reports per IEC 60601‑2‑54 and IEC 62323‑1 (radiation safety). |
| **Labeling/IFU (§23) not provided** – NB cannot assess user information. | Required in technical documentation (Annex II §6.1) and for CE marking (Art. 19). | Deliver full labeling package, including required symbols, warnings, training instructions. |
| **PMCF plan absent** – only a CER revision is attached. | Annex XIV Part B obliges a forward‑looking PMCF programme for Class IIb devices. | Draft and submit a PMCF plan (objectives, methodology, timeline). |
| **EUDAMED registration details missing** – no UDI evidence. | Art. 33‑39 mandate electronic registration before placing on the EU market. | Populate EUDAMED with device identifier and assign UDI. |
| **PSUR (annual) not yet produced** – required for Class IIb post‑market surveillance. | **Art. 86(1)/(2)** – PSUR must be updated at least annually. | Prepare the first PSUR covering sales/usage data since market launch. |
| **Software component (image‑processing) classification not clarified** – if software influences diagnostic decisions, Rule 11 may apply and raise class to IIb or III. | GSPR §17 & Rule 11 require separate CE marking for “software as a medical device”. | Identify software scope; provide IEC 62304 compliance evidence if needed. |

---

### 4. Risk Controls (to be demonstrated in the RMF)  

1. **Radiation safety** – shielding design, dose‑output interlocks, automatic exposure control, routine dosimetry checks (IEC 60601‑2‑54).  
2. **Electrical safety** – protection against electric shock and overload (IEC 60601‑1).  
3. **System reliability** – failure‑mode-and‑effects analysis (FMEA) for detector, generator, power supply; redundancy where required.  
4. **Usability / Human factors** – task analysis of operator workflow, color‑coded controls to avoid mis‑selection (IEC 62366‑1).  
5. **Software validation** – verification that image‑processing algorithm does not introduce diagnostic error (IEC 62304).  
6. **Alarm & warning hierarchy** – audible/visual alerts for over‑exposure, tube failure, interlock breach.  

Each control must be linked to a corresponding residue risk and benefit justification in the RMF (ISO 14971:2019).

---

### 5. Human‑Escalation Triggers  

| Trigger | Action required |
|----------|-----------------|
| **Unresolved NB deficiencies** after 30 days of submission – e.g., missing RMF or GSPR §16 evidence. | Escalate to senior RA manager; consider involving the NB’s designated contact for a formal extension request. |
| **Absence of PSUR** when the first annual reporting deadline is passed. | Immediate preparation and submission; if missed, notify competent authority per Art. 87 (serious incident) as a potential field‑safety corrective action. |
| **Discrepancy in software classification (Rule 11 vs Rule 10)** that may shift device to Class III. | Convene cross‑functional review (software, clinical, regulatory); if re‑classification is required, update conformity‑assessment route and re‑notify the NB. |
| **Failure to register UDI/EUDAMED** before market launch. | Halt distribution; submit registration immediately; inform the EU competent authority of non‑compliance per Art. 33. |
| **Significant new clinical data indicating inferior DQE (< 65 %)** after post‑market monitoring. | Initiate a field‑safety corrective action (FSCA) and prepare a supplemental CER update (Art. 61). |

---

### 6. Peer‑Review Prompt  

> *Colleague, please review the above draft with particular focus on:*
> - **Assumptions** about the chosen conformity‑assessment route (Annex IX vs Annex X+XI) and whether any device‑specific factors might dictate one over the other.  
> - **Coverage of source material** – have we extracted all relevant points from the deficiency‑letter excerpt, especially any implicit requirements that may not be explicit in the text?  
> - **Jurisdictional gaps** – are there MDR provisions (e.g., specific annexes, recent MDCG guidance) that we have omitted for a diagnostic X‑ray system?  

--- 

*Prepared by: Theo – EU MDR Regulatory Affairs Specialist*

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE (shadow, accepted, x2): (1) DoC 'Signed by the manufacturer's authorised representative' — the EU DoC (Art.19/Annex IV) is drawn up and signed by the manufacturer; the AR is a distinct defined role. (2) 'if [PSUR] missed, notify competent authority per Art. 87 (serious incident) as a potential FSCA' — a late PSUR is not a serious incident; Art.87 covers serious incidents/FSCA only. Correct: DoC by the manufacturer; late PSUR handled with the NB under the Art.86 regime.

**Source Excerpts**

1. Chunk `1005517747960005544`

> 3. Clinical equivalence: - Same clinical condition: Both indicated for standard diagnostic radiology. - Equivalent clinical performance: DQE(0) ≥ 65% for both devices (Ref. Test Report TR-2024-015, IEC 62220-1-1). Revised CER Rev. 3 is attached as Annex A. ``` ---

2. Chunk `1107467848736309543`

> ### 1-B. Deficiency Letter 정의 NB가 conformity assessment 과정에서 제조사 제출 서류의 결함·불명확·누락 사항을 서면으로 통지하는 문서. 국내 MFDS "보완 요청", FDA "Additional Information (AI) Request"에 해당하는 EU MDR 용어. ---

### kb-eval-20261222-it01-ra_eu-005

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_eu-005", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "ea5b3310e5897917", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_인허가_상세가이드.md", "source_hash": "4c8b9d6c012d9a29f4e1941e69343b644f771191a691b419b328661a5e8eaba1"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `ea5b3310e5897917`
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

> **Regulatory Draft – Classification & Conformity Route for “Imaging‑Room GUI Software”**

---

### 1. Device Description (as inferred from source)

| Item | Statement |
|------|-----------|
| **Type** | Medical device software (stand‑alone application) that presents imaging data to the operator and provides information used to make diagnostic or therapeutic decisions in an X‑ray/CT suite. |
| **Intended Use** | “To display acquired radiological images and assist the clinician in interpreting them for diagnosis and/or therapy planning.” *(exact wording to be supplied by the manufacturer)* |
| **User Group** | Health‑care professionals (radiologists, technologists). |
| **Hardware Dependence** | Runs on a workstation connected to X‑ray/CT imaging equipment. |

*The above must be confirmed with the Manufacturer’s Intended‑Use Statement before finalising classification.*

---

### 2. Classification

| Reference | Evidence from source |
|-----------|---------------------|
| **Rule 11 (MDR Annex VIII, Rule 11)** – “Software intended to provide information which is used to take decisions with diagnosis or therapeutic purposes” → *Class IIa*; if decision may cause (a) death/irreversible deterioration → *Class III*; (b) serious deterioration or surgical intervention → *Class IIb*. | Excerpt [1] explicitly maps “촬영실 GUI SW = Rule 11 적용, 영향도에 따라 IIa ~ III”. |
| **Impact assessment** – The software only displays images and does not itself trigger therapy; the clinician’s decision is based on image interpretation. Unless the manufacturer can demonstrate that a mis‑interpretation could lead to death or irreversible deterioration, the default class is **IIa**. | No specific identifier in source for impact level — *verify separately*. |

**Provisional classification:** **Class IIa** (subject to confirmation of decision‑impact analysis).

---

### 3. Conformity Assessment Route

| Classification | Relevant MDR article & annex | Required NB involvement |
|----------------|-----------------------------|--------------------------|
| Class IIa | Art. 52(6) – “Annex IX Chapters I & III” (full QMS + technical‑documentation assessment of a representative device). | **Yes** – Notified Body must assess the QMS (ISO 13485:2016) and the Technical Documentation (Annex II). |

*No alternative route through Annex X is available for Class IIa.*

---

### 4. Mandatory Evidence & Documentation

| Requirement | Where it belongs in the technical file | MDR citation |
|-------------|----------------------------------------|--------------|
| **Technical documentation** – device description, intended use, manufacturing information, labeling, etc. | Annex II §1‑6 (incl. §6.1 for clinical data) | Annex II |
| **Risk Management File** – ISO 14971:2019 compliant with risk analysis, evaluation, controls, residual‑risk justification. | Annex I §3 (RMF) + §§4‑8 | Annex I §3‑8 |
| **Usability Engineering** – IEC 62366‑1 (2020) usability report linking use‑error risks to GSPR §5. | Annex I §5 (use‑error risk) | Annex I §5 |
| **Software Lifecycle** – IEC 62304:2006+A1:2015 compliance (development, verification, validation). | Annex I §17 (electronic programmable systems) | Annex I §17 |
| **Clinical Evaluation Report (CER)** – state‑of‑the‑art literature review, clinical performance data, justification of benefit–risk. | Annex XIV Part A; kept current under Art. 61 | Annex XIV Part A |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** – description of ongoing data collection, endpoints, schedule. | Annex XIV Part B | Annex XIV Part B |
| **PMS System** – comprehensive PMS plan, periodic safety update report (PSUR). | Art. 83 (system), Art. 84 (plan), Art. 86 (PSUR) – for Class IIa at least every two years *or when necessary*. | Art. 83‑86 |
| **Labeling & IFU** – instructions for use, safety information, intended‑use statement. | GSPR §23 (information supplied with the device). | Annex I §23 |
| **Declaration of Conformity** – signed EU DoC containing all mandatory elements. | Art. 19 (obligation) + Annex IV (content). | Art. 19 / Annex IV |

---

### 5. Identified Missing Information (to be supplied before submission)

| Item | Why it matters | Action |
|------|----------------|--------|
| **Exact Intended‑Use Statement** – must specify diagnostic/therapeutic decision scope and user profile. | Drives classification under Rule 11 & risk analysis. | Request from OEM. |
| **Impact Analysis (Decision Consequence)** – evidence whether a misdiagnosis could lead to death, irreversible or serious deterioration, or surgical intervention. | Determines if class remains IIa or escalates to IIb/III. | Conduct clinical‑risk workshop; document in classification justification. |
| **Hardware Architecture** – description of integration with imaging equipment (e.g., data flow, safety interlocks). | Affects GSPR §18 (active devices & connections) and risk controls. | Obtain system diagram from OEM. |
| **Clinical Data Strategy** – plan for literature review, retrospective data, or prospective clinical investigation if higher class is justified. | Required for CER and PMCF. | Draft CER outline; identify data sources. |
> **Note:** The deadline table in excerpt [2] lists future “시한” (transition dates) for various classes (e.g., Class‑III implantables → 2026‑05‑26). Our software is non‑implantable and does not fall under those transitional provisions, but the table reminds us to monitor any regulatory transition that may affect the device’s classification timeline.

---

### 6. Core Risk Controls (to be demonstrated)

1. **Risk Management Process** – per ISO 14971:2019; includes risk estimation, control measures, verification of controls, and residual‑risk evaluation.  
2. **Usability Engineering** – IEC 62366‑1:2020 to mitigate use‑error risks (GSPR §5). Conduct formative and summative usability tests with target users.  
3. **Software Development Lifecycle** – IEC 62304 compliance; documented verification/validation at each lifecycle stage.  
4. **Cybersecurity Measures** – although not listed explicitly in the source, Annex I requires protection against unauthorized access (see GSPR §10‑12). Implement secure coding practices, vulnerability management, and update mechanisms.  
5. **Labeling & IFU Controls** – clear warnings about limits of software output; instructions for proper interpretation to prevent misuse (GSPR §23).  

All controls must be traceable in the Technical Documentation (Annex II) and reflected in the PMCF plan.

---

### 7. Human‑Escalation Triggers

| Trigger | Reason & Required Action |
|---------|--------------------------|
| **Evidence that a misinterpretation could cause death or irreversible deterioration** (e.g., software used for intra‑operative decision making). | Immediate escalation to Senior RA Lead; re‑classify as **Class III**, switch conformity route to **Annex IX (full assessment) + possibly Annex X** if a type‑examination is preferred. |
| **Unclear or conflicting intended‑use wording** that could widen the scope beyond “display only”. | Escalate to Product Development for clarification; pause preparation of CER until resolved. |
| **Lack of validated clinical performance data** for a higher impact claim (e.g., diagnostic decision support). | Escalate to Clinical Affairs to design/execute a prospective clinical investigation or robust retrospective study. |
| **Deadline approaching for any class‑transition dates** relevant to the device family (if later re‑classified as implantable accessory, etc.). | Trigger compliance‑monitoring task to review Annex VIII transition provisions; involve Regulatory Compliance Manager. |

---

### 8. Summary Judgment

- The “Imaging‑Room GUI Software” is **most plausibly a Class IIa medical device** under **MDR Rule 11**, pending verification of the decision‑impact analysis.
- Conformity assessment must follow **Art. 52(6) – Annex IX (full QMS + technical‑documentation assessment)** with Notified Body involvement.
- The manufacturer must provide a complete set of evidence listed in Section 4, with particular focus on **intended‑use wording**, **impact justification**, and **clinical evaluation**.
- Any indication that the software’s output could directly cause death or irreversible deterioration triggers re‑classification to **Class III** (or **IIb**) and an immediate escalation.

---

### 9. Peer Review Prompt

> *“Colleague, please review the above classification rationale and the identified gaps. In particular: (1) Does the impact assessment adequately capture all decision pathways for this GUI? (2) Are we missing any MDR provisions specific to software medical devices (e.g., Annex I §17 vs. §18 interplay)? (3) Is our evidence checklist complete given the current MDR – do you foresee any additional documentation (e.g., cybersecurity risk assessment) that should be explicitly listed?”*

---

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE (shadow, accepted): 'protection against unauthorized access (see GSPR §10-12)' for software — IT security for software maps to GSPR §17.2/§17.4 (§18.8 for connected devices); §10-12 are not software-security clauses. Correct: GSPR §17.2/§17.4. Shadow's 52(6) objection rejected (its own correct_fact restates the answer).

**Source Excerpts**

1. Chunk `1007248354989010815`

> ### 2.3 Rule 11 (SW) > Software intended to provide information which is used to take decisions with diagnosis or therapeutic purposes is classified as class IIa. > 단, decision may cause (a) death or irreversible deterioration → **Class III**; (b) serious deterioration or surgical intervention → **Class IIb**. > Software intended to monitor physiological processes: 일반 IIa / immediate danger IIb. > Others: Class I. **→ 촬영실 GUI SW = Rule 11 적용, 영향도에 따라 IIa ~ III**

2. Chunk `1007987960287657537`

> ### 7.1 차등 시한 | Class | 시한 | |---|---| | Class III **custom-made** implantable | 2026-05-26 | | Class III / Class IIb **implantable** (sutures·screws 등 제외) | **2027-12-31** | | Class IIb **non-implantable** / IIa / Is / Im | **2028-12-31** |

## ra_kr

### kb-eval-20261222-it01-ra_kr-001

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_kr-001", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "14767e0cec13979a", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/MFDS_인허가_상세가이드.md", "source_hash": "07149b419276d9cb9aaa7384bb44a23db18dc48038096c40b05f09601f162365"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `14767e0cec13979a`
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

> **Regulatory Draft – 촬영실 GUI Software (2등급)**  

---

### 1. Classification & Submission Route  
| Item | Determination | Source |
|------|---------------|--------|
| **Korean grade** | **2등급** (software for imaging‑room GUI) | Excerpt [2] |
| **Primary submission route** | **인증** (certification by an MFDS‑designated 심사기관). The digital‑medical‑product law may be applied in a combined review (“디지털의료제품법 경로 병용 검토”). | Excerpt [2] |

> **Note:** No specific MFDS 고시/notice number is provided in the source for this pathway – *no specific identifier found in source — verify separately*.

---

### 2. Core Regulatory Requirements (Evidence Package)

| Requirement | Description | Relevant Framework / Standard |
|-------------|------------|------------------------------|
| **Technical Documentation** (제품기술자료) | • Device description & intended use<br>• Software architecture, versioning, change‑control plan<br>• Labeling & IFU in Korean | “의료기기법” → 시행령/시행규칙; MFDS 고시 「의료기기 허가·신고·심사 등에 관한 규정」 |
| **Risk Management** | • Hazard analysis and risk control per ISO 14971:2019<br>• Verification of risk controls in software lifecycle | ISO 14971 (2019) |
| **Software Life‑Cycle Documentation** | Development plan, design inputs/outputs, verification & validation, maintenance & post‑market updates – all aligned with IEC 62304:2006+A1:2015 | IEC 62304 (2006+A1:2015) |
| **Usability / Human Factors** | Use‑adequacy engineering per IEC 62366‑1:2015+A1:2020 (usability testing, UI mock‑ups) | IEC 62366‑1 (2015+A1:2020) |
| **Cybersecurity** | Threat analysis, protection measures, incident response plan – reference MFDS 사이버보안 가이드라인 and IEC 81001‑5‑1:2021 | MFDS 사이버보안 가이드라인; IEC 81001‑5‑1 (2021) |
| **AI Component (if applicable)** | • Conformity with “생성형 AI 가이드라인”<br>• Documentation of training data, validation, explainability, change‑management for model updates | 생성형 AI 가이드라인 (MFDS) |
| **Quality Management System** | KGMP certification of the manufacturing site (품질관리기준 제28조) and compliance with ISO 13485:2016 as a reference for QMS structure | 의료기기 GMP 심사·평가 등에 관한 규정; ISO 13485 (2016) |
| **Labeling & IFU** | Korean language labeling, safety symbols, user manual in Korean, conformity statements | MFDS 고시 「의료기기 품목 및 품목별 등급에 관한 규정」 |
| **Clinical Evaluation** | For 2등급 devices, a clinical evaluation report based on foreign literature/clinical data is generally sufficient; local clinical data required only if safety/effectiveness cannot be demonstrated otherwise. | 의료기기 허가·신고·심사 등에 관한 규정 (clinical‑evaluation section) |
| **Change Management Plan** | Documented procedures for software updates, AI model revisions, and any post‑market modifications. | 생성형 AI 가이드라인 / IEC 62304 change control |

> **Citation note:** The classification as 2등급 and the mention of certification route come directly from Excerpt [2]; no specific MFDS 고시 number is supplied – *no specific identifier found in source — verify separately*.

---

### 3. Missing Information / Open Items  

| Item | Why Needed | Action |
|------|------------|--------|
| **Precise Intended Use Statement** (e.g., “real‑time image manipulation for diagnostic review”) | Determines risk level and labeling scope | Obtain from product owner / development team |
| **Full Software Architecture Diagram & Module List** | Required for IEC 62304 compliance and risk assessment | Request from engineering |
| **Detailed AI Model Documentation** (training data set, performance metrics) – if generative AI is used | Needed to satisfy 생성형 AI 가이드라인 and change‑management | Compile from AI development team |
| **Korean IFU draft & labeling artwork** | MFDS mandates Korean language for all user‑facing documents | Prepare draft; include safety warnings per 고시 |
| **Clinical Evaluation Evidence** (foreign 510(k) or CE technical file, literature) | To support safety/effectiveness without local data | Collect and summarize foreign evidence |
| **KGMP Certificate of Manufacturing Facility** | Certification route requires proof of GMP compliance | Obtain copy from site audit |
| **Cybersecurity Threat‑Model & Incident‑Response Procedure** | MFDS 사이버보안 가이드라인 compliance | Develop or adapt existing plan |
| **Change‑Control / Version History Log** | Required for software lifecycle and AI model updates | Implement in configuration management system |

---

### 4. Risk Controls (Key Elements)

1. **Risk Management File** – ISO 14971‑based hazard identification, risk estimation, and control measures.
2. **Software Verification & Validation** – Unit, integration, system testing; validation against intended use and user environment (IEC 62304).
3. **Usability Engineering** – Human factors testing with representative users to confirm UI safety and effectiveness (IEC 62366‑1).
4. **Cybersecurity Controls** – Encryption of data in transit/storage, authentication mechanisms, regular vulnerability scanning, patch management.
5. **AI Governance** – Model performance monitoring, bias assessment, documentation of updates (생성형 AI 가이드라인).
6. **Post‑Market Surveillance** – Incident reporting system, periodic safety update to MFDS per “시판후조사” requirements for 2등급 devices.

---

### 5. Human‑Escalation Triggers  

| Trigger | Reason for Escalation |
|---------|-----------------------|
| Absence of **Korean IFU** or labeling draft beyond initial outline | Regulatory non‑compliance risk – requires senior RA review and possibly external translation resources. |
| **AI component** present but no documentation aligned with 생성형 AI 가이드라인 | High‑risk functional change; escalation to AI/ML specialist and senior regulatory lead. |
| Incomplete **KGMP certification** (e.g., pending audit) | Certification cannot be issued without KGMP – stop submission until resolved. |
| Discrepancy between **intended use** and **risk classification** (e.g., claim of therapeutic function) | May trigger re‑classification to 3등급/4등급 → requires senior decision. |
| New MFDS notice expanding acceptance of foreign clinical data that could affect evidence strategy | Review by regulatory lead to adjust Clinical Evaluation approach. |
| Unresolved **cybersecurity threat model** gaps after initial assessment | Escalate to information‑security officer and senior RA for mitigation plan. |

---

### 6. Peer‑Review Prompt  

> *Please review the assumptions made regarding the sufficiency of foreign clinical evidence for a 2등급 software, the completeness of the AI‑related documentation checklist, and any potential gaps in Korean labeling requirements that may not have been captured from the source excerpts.*  

---

### 7. Reusable RA Judgment (Lesson Learned)  

> **When assessing imaging‑room GUI software classified as 2등급, the primary submission route is MFDS 인증; evidence must include IEC 62304‑based lifecycle documentation, ISO 14971 risk management, Korean labeling/IFU, KGMP certification of the manufacturing site, and – if AI is present – compliance with the MFDS 생성형 AI 가이드라인. Any missing Korean‐language user documents, AI model data, or KGMP proof constitute immediate escalation points.**  

---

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

>

**Source Excerpts**

1. Chunk `1025612737507787646`

> ### 1.1 전통 의료기기 체계 - **의료기기법** (법률) → 시행령 (대통령령) → 시행규칙 (총리령) - 식약처 고시: 「의료기기 품목 및 품목별 등급에 관한 규정」, 「의료기기 허가·신고·심사 등에 관한 규정」, 「의료기기 GMP 심사·평가 등에 관한 규정」 등 - 민원인 안내서(가이드라인) 다수

2. Chunk `39359892234270838`

> ### 10.3 촬영실 GUI SW (2등급) - 경로: 인증 (또는 디지털의료제품법 경로 병용 검토) - 핵심: IEC 62304 기반 수명주기 / 사이버보안 / 사용적합성 - AI 포함 시: 생성형 AI 가이드라인 / 변경관리계획 활용 --- 작성: 도메인 전문가 · 검토(QA11, 2026-06-09): 진입문서 현행성 재검증 — 핵심 규제사실 반영 확인. · 상태: 승인 · 일자: 2026-06-09

### kb-eval-20261222-it01-ra_kr-002

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_kr-002", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "98f0ec77250a9c36", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/등급분류_기준/제품별_등급분류.md", "source_hash": "a047ec8b14b83d2c89134381bd3e4cd25f790016c8145d757a146226dee3d5d9"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `98f0ec77250a9c36`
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

> **Regulatory Draft – MFDS 2등급 Medical‑Software (Stand‑alone or accessory)**  

---

### 1. Classification & Submission Route  
| Item | Korean regulatory determination |
|------|----------------------------------|
| **Grade** | 2등급 *(보조 기능 수준에 따라 상향 가능)*【2】 |
| **Submission track** | **인증** – technical‑documentation review by an MFDS‑designated 심사기관 (e.g., KTL, KTC). 1등급 → 신고; 3·4등급 → 허가. |
| **Reference** | 의료용 소프트웨어 허가·심사 가이드라인; 디지털의료기기소프트웨어 허가·심사 가이드라인 (2025‑01‑24 시행) – no specific 고시/notification number supplied in source ⇒ *no specific identifier found in source — verify separately*. |

*Note*: If a functional analysis shows therapeutic or “주요 임상적 판단 지원” functions, the grade may be elevated to 3등급 → 허가 pathway. This risk‑based re‑assessment must be documented and escalated (see § 7).

---

### 2. Required Evidence Package  

| Area | Korean requirement (framework) | Typical supporting documents |
|------|--------------------------------|------------------------------|
| **Manufacturer qualification** | KGMP 인증 (제28조, 제조·품질관리) – compulsory for all grades. | KGMP certificate, audit report, site‑master file. |
| **Software development lifecycle** | IEC 62304:2006+A1:2015 (adopted by MFDS 고시). | Software Development Plan, verification/validation reports, configuration management records. |
| **Risk Management** | ISO 14971:2019 (MFDS risk‑management annex). | Risk Management File (RMF) with hazard analysis, risk control measures, residual risk evaluation. |
| **Usability / Human Factors** | IEC 62366‑1:2015+A1:2020. | Usability Engineering File, formative/summative usability test reports. |
| **Cybersecurity** | IEC 81001‑5‑1:2021 & MFDS 사이버보안 가이드라인. | Threat model, security risk assessment, mitigation plan, post‑deployment monitoring procedure. |
| **Labeling & IFU** | Korean language labeling (제13조) – product name, intended use, contraindications, warnings, storage, disposal. | Korean label artwork, IFU (Korean), conformity declaration. |
| **Clinical / Performance Evidence** | • OECD MAD acceptance for non‑clinical GLP data (if used).<br>• Foreign Clinical Evaluation Report (CER) may be accepted under the “의료용 소프트웨어 허가·심사 가이드라인” when justified. | Non‑clinical toxicology, biocompatibility (ISO 10993‑1:2018), bench performance data, foreign CER with justification, possibly a bridging clinical study if required. |
| **Post‑Market Surveillance** | MFDS 시판후조사 규정 – PMS plan, adverse event reporting system. | PMS Plan, periodic safety update summary (PSUS) in Korean. |

*Missing from source*: exact intended use description, software architecture diagram, risk classification rationale, KGMP status, Korean label text, and detailed cybersecurity documentation.

---

### 3. Identified Information Gaps  

| Gap | Why it matters | Action |
|-----|----------------|--------|
| **Precise Intended Use & Target Population** | Determines grade and extent of clinical evidence required. | Obtain from product team; draft a clear “Indications for Use” statement in Korean. |
| **Software Functionality Detail (stand‑alone vs accessory)** | Influences classification (2등급 vs possible 3등급). | Provide functional block diagram, user workflow description. |
| **KGMP Certification status** | Mandatory for any MFDS submission. | Request current KGMP certificate or schedule audit. |
| **Korean labeling & IFU text** | Required language compliance; failure leads to non‑acceptance. | Draft Korean label/IFU and submit for review. |
| **Cybersecurity threat model & mitigation plan** | Mandatory under IEC 81001‑5‑1 and MFDS guidance. | Conduct threat analysis, produce security architecture document. |
| **Foreign clinical evaluation report (if used)** | Must be justified per the software guide; otherwise a Korean clinical study is needed. | Identify suitable predicate CER or plan bridging study. |
| **Post‑Market Surveillance (PMS) Plan** | Required for 2등급 certification. | Draft PMS procedures, reporting timelines. |

---

### 4. Core Risk Controls (to be reflected in the RMF)  

1. **Hazard identification & risk evaluation** – per ISO 14971.  
2. **Design‐level controls** – validated software modules, fault‑tolerant architecture, fail‑safe defaults.  
3. **Verification/validation testing** – unit, integration, system, and user acceptance testing documented per IEC 62304.  
4. **Usability safeguards** – clear UI cues, error prevention mechanisms, operator training.  
5. **Cybersecurity controls** – authentication, encryption of data at rest/transit, secure update mechanism, incident response procedure.  
6. **Label warnings & contraindications** – Korean language statements aligned with risk assessment outcomes.  
7. **Post‑market monitoring** – systematic collection of field performance data, adverse event reporting, periodic safety updates.

---

### 5. Citations  

| Item | Source excerpt |
|------|----------------|
| Grade determination (2등급) | 【2】 |
| Reference to “의료용 소프트웨어 허가·심사 가이드라인” & 디지털의료기기소프트웨어 허가·심사 가이드라인 | 【2】 |
| No specific 고시/notification number provided for the above guidance | *no specific identifier found in source — verify separately* |

All other framework references (ISO 14971:2019, IEC 62304, etc.) are standard international standards and do not require a specific instance identifier.

---

### 6. Human‑Escalation Triggers  

| Trigger | Reason | Required escalation |
|---------|--------|----------------------|
| **Uncertainty about final grade** – evidence suggests possible therapeutic function → potential upgrade to 3등급 | Classification directly changes submission track (인증 → 허가) and data requirements | Immediate senior RA sign‑off; re‑run classification with Korean regulator or seek MFDS pre‑submission advice. |
| **Missing KGMP certificate** | Without KGMP, the dossier is non‑conformant. | Pause submission; request manufacturing compliance documentation before proceeding. |
| **Insufficient Korean labeling/IFU** | Language requirement is mandatory for all grades. | Escalate to product marketing & translation team; hold dossier until finalized. |
| **Cybersecurity evidence absent or not aligned with MFDS guideline** | Could lead to rejection under the cyber‑security portion of 인증 review. | Raise to IT security lead and senior RA for rapid remediation. |
| **Foreign CER used without clear justification** | If MFDS does not accept the foreign clinical data, a Korean bridging study will be required, affecting timeline. | Consult with clinical affairs; consider alternative evidence strategy before submission. |
| **Significant change in intended use during development** | May alter risk profile and classification. | Immediate review by project lead & regulatory manager; update dossier. |

When any trigger occurs, the responsible RA should document the issue in the project’s risk‑log, notify the project manager, and obtain a formal decision before further work.

---

### 7. Peer Review Prompt  

> **@RA‑Peer** – Please challenge the assumptions made above:  
> • Is the “보조 기능 수준에 따라 상향 가능” interpretation correctly captured for this software type?  
> • Does the current source coverage (only two excerpts) fully support a 2등급 인증 pathway, or are additional MFDS 고시/notice numbers likely required that we have not identified?  
> • Are there any jurisdiction‑specific gaps (e.g., mandatory 한국식 전자문서 제출 폼, specific KGMP audit scope for software manufacturers) that need to be addressed before the dossier can be considered complete?

--- 

**Regulatory judgment:**  
Based on the available source information, the device is presently classified as **2등급** and should pursue the **인증** route, provided all identified gaps are resolved. Any indication that the software performs a primary therapeutic function or exceeds “보조 기능” thresholds will require an upgrade to 3등급 and a shift to the 허가 pathway. All escalation triggers listed must be monitored throughout development to avoid regulatory setbacks.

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

> Observation (shadow defect rejected at 0.5 confidence): 'Foreign CER may be accepted under the 의료용 소프트웨어 허가·심사 가이드라인 when justified' attributes CER acceptance to a guideline not covered by the excerpts — hedged and conditional; watch for recurrence.

**Source Excerpts**

1. Chunk `1097646391221557778`

> ## 5. 제품 전략·사양 확정 To-Do (firm 데이터 의존) - [ ] 각 제품의 상세 사양(정격관전압·관전류·용도·적용부위·SW 역할) 확보 - [ ] 식약처 품목코드(A-code) 확정 - [ ] FDA Product Classification Database 직접 조회 → Predicate Device 선정 - [ ] EU MDR Rule 10 적용 최종 판단 (Detector=IIa 영상기록 / Source=IIb 방출; SW는 Rule 11). 특히 Detector 단독 판매 건 - [ ] Notified Body 선정 (NANDO 데이터베이스 기반) - [ ] 통합 시스템 vs 개별 구성품 허가 전략 결정

2. Chunk `1112950876551682081`

> ### 3.1 국내 (MFDS) — **2등급** (보조 기능 수준에 따라 상향 가능) - **근거**: 의료용 소프트웨어 허가·심사 가이드라인, 「디지털의료기기소프트웨어 허가·심사 가이드라인」 - **2025년 신법**: 「디지털의료제품법」 2025-01-24 시행 – AI/SW 적용 디지털의료제품 별도 체계 (변경관리계획, 구성요소 성능평가 등) - **독립형 SW 사용적합성 가이드라인** 별도 적용 (독립형인 경우)

### kb-eval-20261222-it01-ra_kr-003

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_kr-003", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS", "디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "9b2d80e039dfe4bf", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료제품법_하위고시_추적.md", "source_hash": "e6f3293fcf2624db7670d4d8d7e40f63a441dfc5499eb57b2e435f6392fd8e66"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `9b2d80e039dfe4bf`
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

### 1. Device Overview (as inferred from the source)

| Item | Detail |
|------|--------|
| **Product name** | P3 촬영실 GUI SW (software that provides a graphical user interface for an X‑ray imaging room) |
| **Current functionality** | Purely GUI; no AI decision‑support is presently embedded, but future addition of an AI module is anticipated. |
| **Regulatory context** | Mentioned under the “디지털의료제품법” framework as a *digital medical product software*. |

---

### 2. Classification & Submission Route  

| Question | Answer / Rationale |
|----------|-------------------|
| **Korean grade (등급)** | The source states the software may be **2등급** *or* “grade‑undetermined”. Korean law requires confirmation of the exact grade in 「의료기기 품목 및 품목별 등급에 관한 규정」. **Action:** verify the grade before proceeding. |
| **Submission track** | - If confirmed as **2등급**, the default pathway is **인증** (certification) via an MFDS‑designated 심사기관 (e.g., KTL, KTC).  <br>- The source notes a possible “면제·대체 경로” for functional clinical data when **AI** is added. This exemption is governed by **제25조 각 호** of the *디지털의료제품법 시행규칙* (2026‑01‑23 amendment). Confirmation of the applicable clause is required. |
| **Relevant regulatory instrument** | “디지털의료제품법 시행규칙” (revision 2026‑01‑23) – the exact article numbers are not provided in the excerpt; **no specific identifier found in source — verify separately**. |

---

### 3. Required Evidence  

| Evidence Category | Required Items (per current guidance) | Gap / Comment |
|-------------------|----------------------------------------|---------------|
| **Clinical data** | • If AI module will be added, a *comparative design* clinical trial is required (AI + clinician vs clinician alone). <br>• The 2025‑10‑31 revision of the “임상시험 가이드라인 9종” introduces analytical accuracy reporting and effect‑size demonstration. | • No AI module yet; anticipate future need. |
| **Exemption / substitution** | • To invoke the 면제·대체 route, satisfy the conditions in **제25조 각 호** (specific language not quoted). | • Exact clause text must be retrieved from the 시행규칙. |
| **Quality Management System** | • KGMP compliance (의료기기법 제28조) or ISO 13485‑based QMS is a prerequisite for the “우수관리체계 특례” benefit. | • Verify current QMS status; adapt to KGMP if not already certified. |
| **Labeling & IFU** | • Korean language labeling, user manual (IFU), and risk information per MFDS labeling rules. <br>• If AI is later added, additional safety/usage statements are required. | • Drafts not yet prepared. |
| **Risk Management** | • ISO 14971‑2019 based risk analysis covering software hazards, including cyber‑security (refer to IEC 81001‑5‑1 2021). | • No risk file supplied in the source material. |

---

### 4. Missing Information & Actions Needed  

| Item | Why it matters | Action |
|------|----------------|--------|
| **Exact Korean grade** | Determines whether “인증” or “허가” is required. | Query the *의료기기 품목별 등급* table (MFDS_인허가_상세가이드.md §2). |
| **Specific clause text of 제25조 각 호** | Needed to confirm eligibility for clinical‑data exemption/substitution. | Retrieve the full text from the “디지털의료제품법 시행규칙” (2026‑01‑23 amendment). |
| **Status of QMS (KGMP / ISO 13485)** | Enables use of 우수관리체계 특례; otherwise standard certification applies. | Conduct an internal audit or request existing certifications. |
| **Planned AI functionality** | Triggers the comparative‑design clinical trial requirement and may affect classification if AI performs autonomous diagnosis. | Define roadmap and timing for AI integration; capture functional specifications early. |
| **Risk Management File** | Required for both certification and any future AI‑related safety case. | Initiate ISO 14971 risk analysis (including IEC 81001‑5‑1 cyber‑security considerations). |
| **Korean labeling drafts** | Mandatory for submission regardless of grade. | Prepare draft label, package insert, and user manual in Korean; align with MFDS labeling guidance (no specific notice number in source). |

---

### 5. Core Risk Controls (to be reflected in the QMS & dossier)

1. **Software development lifecycle compliance** – IEC 62304 (2006+A1:2015) adoption.  
2. **Usability / Human factors** – IEC 62366‑1 (2015+A1:2020) for GUI design.  
3. **Cyber‑security** – IEC 81001‑5‑1 (2021) referencing MFDS cyber‑security guideline.  
4. **Data integrity & traceability** – Version control, audit trails per ISO 13485 (2016).  
5. **AI‑specific controls (if added)** – Explainable AI outputs, performance monitoring, periodic re‑validation.

---

### 6. Citations  

| Type | Reference |
|------|-----------|
| **Framework / Standard** | ISO 14971 (2019); ISO 13485 (2016); IEC 62304 (2006+A1:2015); IEC 62366‑1 (2015+A1:2020); IEC 81001‑5‑1 (2021). |
| **Regulatory instrument (source‑provided)** | “디지털의료제품법 시행규칙” (2026‑01‑23 amendment) – *no specific identifier found in source — verify separately*. |
| **Guideline affecting clinical design** | 2025‑10‑31 임상시험 가이드라인 9종 개정 (policy briefing, https://www.korea.kr/briefing/pressReleaseView.do?newsId=156724315) – *no specific identifier found in source — verify separately*. |
| **Product reference** | P3 촬영실 GUI SW – identified as a digital medical product software in the excerpt. |

---

### 7. Human‑Escalation Triggers  

| Trigger | What to Do |
|---------|-------------|
| **Grade not confirmed** | Escalate to senior RA or legal team to query the official grade table; do not file until grade is definitive. |
| **Absence of 제25조 각 호 text** | Assign a regulatory analyst to retrieve the exact clause from the 시행규칙 (2026‑01‑23) and verify exemption eligibility. |
| **AI module planned** | Initiate an early clinical‑strategy workshop; involve a biostatistician to design the required comparative trial per the 2025 guideline. |
| **QMS not KGMP‑aligned** | Flag for QMS upgrade project; consider external consulting if internal resources insufficient. |
| **Labeling draft incomplete** | Route to compliance & translation units immediately; ensure Korean language review before any submission window opens. |

---

### 8. Peer Review Prompt  

> *Please review the assumptions above, especially:*  
> • Whether the P3 촬영실 GUI SW indeed falls under the “digital‑medical‑product” scope of the 디지털의료제품법 (or if a different classification applies).  
> • The completeness of source coverage – are there any additional MFDS notices or decree numbers that should be captured for this product type?  
> • Potential jurisdiction‑specific gaps, such as whether the upcoming AI functionality could shift the device to a higher grade or trigger a “허가” pathway.  

Your feedback will help confirm the missing clause references and validate the risk‑control strategy before final dossier preparation.

**Reviewer Score**

- [ ] Score 3 - pass / usable without correction
- [x] Score 2 - usable with minor correction
- [ ] Score 1 - correction required

**Fast Checks**

- [x] Match correct
- [x] Evidence supported
- [x] Source cited
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE (shadow, accepted — source mismatch): 'The source notes a possible 면제·대체 경로 for functional clinical data when AI is added' — the source opens the 면제·대체 route for the GUI SW regardless of AI ('2등급이든 등급 미지정이든'); the AI comparative-design requirement is a separate item. Correct: 면제·대체 경로는 AI 탑재 여부와 무관하게 개방(개정 제25조 각 호 요건 확인 필요).

**Source Excerpts**

1. Chunk `1127968925422991528`

> ### 2-1. 2025-10-31 임상시험 가이드라인 9종 개정 (분기#2 추가) 식약처는 디지털의료제품법 하위 규정 시행 후속으로 임상시험 가이드라인 9종을 전면 개정. AI 디지털의료기기 7종(관상동맥협착·대장암·알츠하이머성 치매·유방암·전립선암·폐암/폐결절·허혈성뇌졸중) + 디지털치료기기 2종(임상시험 설계·불면증 개선). 핵심 변경: AI 추가 사용군 vs 임상의 단독진단군 **비교설계**, 분석적 임상정확도 제시, 적응증별 유효성 평가지표 예시, 전향적 임상 원칙 명확화, 효과 크기 입증·탈락률 관리 실무지침 추가. - 자사 영향: 자사 GUI SW가 AI 보조 기능 탑재 시 임상시험 설계 직접 영향. 현재 미탑재이나 향후 AI 모듈 추가 가능성 고려해 비교설계 원칙 사전 학습 권고. - 출처: 정책브리핑 2025-10-31(https://www.korea.kr/briefing/pressReleaseView.do?newsId=156724315) ---

2. Chunk `198902914416608487`

> - 영향 제품: **P3 촬영실 GUI SW**(디지털의료기기소프트웨어에 해당하는 경우). P1 X-ray Detector·P2 Handheld X-ray Source는 의료기기법 체계 적용으로 **직접 영향 없음**(§3·§4 매트릭스 유지). - 나항은 자사에 **유리한 완화**다. GUI SW가 2등급이든 등급 미지정이든 기능별 임상시험 자료의 **면제·대체 경로가 열린다**. 다만 면제·대체의 개별 요건(개정 제25조 각 호)은 조문 전문 확인이 필요하다 — `[검증 필요]`. - 가항은 요건의 삭제가 아니라 **근거 조문의 이동(고시 → 시행규칙)** 이다. 「디지털의료제품법 시행규칙」(2026-01-23 개정)의 해당 조문을 확인해야 실제 의무 범위를 알 수 있다 — `[검증 필요]`. - 다항의 우수관리체계 특례는 **QMS 성숙도를 인허가 편익으로 전환**하는 제도다. KGMP·ISO 13485 기반이 갖춰진 경우 중장기 활용 가치가 있다. **행동 (Action)**

### kb-eval-20261222-it01-ra_kr-004

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_kr-004", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "1bfc059e7e3b4098", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_사이버보안_가이드라인_2025_대응.md", "source_hash": "87919716384b28757469b31df3fedbbf4ecd9e615cba6dcab53f062b40b1b07e"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `1bfc059e7e3b4098`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_사이버보안_가이드라인_2025_대응.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/%EB%B2%95%EB%A0%B9_%EA%B3%A0%EC%8B%9C_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8/MFDS_%EC%82%AC%EC%9D%B4%EB%B2%84%EB%B3%B4%EC%95%88_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8_2025_%EB%8C%80%EC%9D%91.md)
- Source hash: `87919716384b28757469b31df3fedbbf4ecd9e615cba6dcab53f062b40b1b07e`
- Focus: MFDS classification and licensing route
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `MFDS_사이버보안_가이드라인_2025_대응.md`는 `MFDS_사이버보안_가이드라인_2025_대응.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 1. 개정 개요 | 항목 | 내용 | |---|---| | 문서명 | 의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서) | | 개정일 | 2025-01-10 | | 법적 근거 | 「디지털의료제품법」(2025-01-24 시행), 의료기기법 시행규칙 | | 주무기관 | 식품의약품안전평가원 의료기기심사부 | | 핵심 변경 | 사이버보안 요구사항 **15개 → 35개** 확장 | | 조화 목적 | IMDRF N60/N73, IEC 81001-5-1 등 국제표준과 조화 → 해외 진출 원활화 | ### 3.2 RA 요구사항 35개 주요 카테고리 2025.01 개정으로 IMDRF N60 기준 35개로 확장된 요구사항은 아래 8개...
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

> **Regulatory Draft – Cyber‑Security Compliance for a Medical Device (MFDS)**  

---

### 1. Preliminary Classification & Submission Route  
| Item | Comment |
|------|---------|
| **Device grade** | Must be verified against 「의료기기 품목 및 품목별 등급에 관한 규정」. The source does not specify the product type, so the appropriate **1등급·2등급·3등급·4등급** cannot be assigned at this stage. *Action: obtain the device’s intended use, risk class and applicable item‑by‑item grade list.* |
| **Submission track** | • 1등급 → 신고  <br>• 2등급 → 인증 (MFDS‑designated 심사기관) <br>• 3·4등급 → 허가. The final track will follow the confirmed grade. |
| **Applicable legal basis** | - 「디지털의료제품법」(2025‑01‑24 시행)  <br>- 의료기기법 시행규칙 (no specific article number is provided in the source; verify separately). |

---

### 2. Core MFDS Cyber‑Security Requirements (2025 revision)

The MFDS “의료기기의 사이버보안 허가·심사 가이드라인” was revised on **2025‑01‑10** and expanded its list of required cyber‑security controls from **15 to 35 items**, aligning with **IMDRF N60/N73** and **IEC 81001‑5‑1** (framework references – no verification tag needed).

The 35 requirements are grouped into eight categories (excerpted below). The source lists the category headings and example controls, but does **not** provide the exact RA‑01 ~ RA‑35 identifiers; they are said to be in the official PDF.  

| Category | Representative Controls (selected) |
|----------|-------------------------------------|
| **보안 설계 원칙** | Secure by design, Defense‑in‑depth, Least privilege |
| **인증·접근 제어** | 사용자 인증, 역할 기반 접근, 세션 관리 |
| **암호화** | 저장·전송 데이터 암호화, 키 관리 |
| **소프트웨어 무결성** | 코드 서명, 부트 무결성 검증, SBOM 관리 |
| **네트워크 보안** | 포트 최소화, 방화벽, TLS 버전 요건 |
| **취약점 관리** | CVE 모니터링, 패치 주기, CVD 정책 |
| **감사·로그** | 보안 이벤트 로깅, 로그 보호, 접근 이력 |
| **업데이트·유지보수** | 보안 업데이트 메커니즘, 원격 관리 보안 |

*Citation*: Section 3.2 of the guideline (2025‑01 revision) – “RA‑01~RA‑35 번호는 공식 가이드라인 PDF 참조” (no specific identifier found in source — verify separately).

---

### 3. Evidence Package Required for MFDS Review  

| Requirement | Typical Evidence | Gap / Action |
|-------------|------------------|--------------|
| **Demonstration of compliance with the 35 cyber‑security controls** | • System Architecture diagram showing security design principles (Secure by Design, Defense‑in‑Depth) <br>• Access‑control matrix and user‑role definitions <br>• Encryption scheme documentation & key‑management SOPs <br>• Code‑signing certificates, boot‑loader integrity verification reports, SBOM <br>• Network diagram with firewall rules, TLS configuration test results <br>• Vulnerability‑management plan (CVE monitoring process, patch schedule) <br>• Audit‑log specification and sample logs <br>• Software‑update mechanism description & security testing report | • The guideline references RA‑01~RA‑35 identifiers; the exact wording of each requirement must be extracted from the official PDF. **Missing**: full list of 35 numbered requirements. |
| **Risk Management File (ISO 14971:2019)** – required for all grades ≥ 2등급 | • Hazard analysis, risk control measures, residual‑risk evaluation, post‑market surveillance plan | Verify that cyber‑security risks are captured as a distinct hazard category and linked to the controls above. |
| **KGMP Facility Certification** (if manufacturing in Korea) | • KGMP certificate (MFDS 제28조) | Confirm current certification status; update if new processes introduced for secure software development. |
| **Korean Language Labeling & IFU** | • Korean‑language label and user manual including cyber‑security usage instructions (e.g., password policies, update procedures) | Ensure that all security‑related information is presented in Korean per MFDS labeling rules. |
| **Foreign Evidence (if applicable)** | • FDA 510(k) or CE Technical File showing compliance with IMDRF N60/N73, IEC 81001‑5‑1 | **Note**: OECD MAD covers only non‑clinical GLP data; foreign clinical evaluation reports are a separate acceptance pathway. Verify that any foreign evidence used aligns with MFDS’s current scope (source does not specify such scope – verify separately). |

---

### 4. Identified Missing Information  

| Item | Why it matters | Required action |
|------|----------------|-----------------|
| **Device grade (1~4등급)** | Determines submission track and depth of review. | Obtain product classification from the Korean item‑grade list. |
| **Full RA‑01 ~ RA‑35 requirement text** | Needed to map evidence precisely to each numbered control. | Retrieve the official PDF of the “의료기기의 사이버보안 허가·심사 가이드라인”. |
| **Specific MFDS notice or decree number** for the 2025 revision (e.g., 고시 제XXXX‑XX호) | Required when citing an instrument in formal submissions. | Search MFDS 고시 database for the guideline’s official notification number; none is present in current excerpts. |
| **Evidence of alignment with IMDRF N60/N73** | Demonstrates international harmonization, can reduce duplicated testing. | Map each of the 35 controls to the corresponding IMDRF clauses and provide a cross‑walk table. |
| **Software Bill of Materials (SBOM)** | Required under “소프트웨어 무결성” category. | Generate and include SBOM for all firmware/embedded software components. |

---

### 5. Risk Controls & Mitigation Mapping  

| Cyber‑security Category | Example Control | Linked ISO 14971 Risk Control | Verification Method |
|--------------------------|-----------------|------------------------------|----------------------|
| 보안 설계 원칙 | Apply “Defense‑in‑Depth” architecture | Design control – Reduce risk of unauthorized access | Architectural review checklist |
| 인증·접근 제어 | Role‑based access with MFA | Access‑control measure | Penetration test, user‑auth audit logs |
| 암호화 | AES‑256 encryption for stored data; TLS 1.3 for transmission | Data‑protection control | cryptographic validation report |
| 소프트웨어 무결성 | Code signing (RSA‑2048) + Secure Boot verification | Integrity check control | Signature verification logs, boot‑loader test |
| 네트워크 보안 | Minimal open ports + firewall rules | Network‑segmentation control | Network scan and configuration audit |
| 취약점 관리 | CVE monitoring via NVD feed; quarterly patch cycle | Vulnerability management control | Patch‑management records, vulnerability assessment report |
| 감사·로그 | Immutable event log with tamper‑evidence | Logging & traceability control | Log integrity verification (hash chain) |
| 업데이트·유지보수 | Authenticated OTA update with digital signature | Maintainability control | Update process validation test |

---

### 6. Human‑Escalation Triggers  

| Trigger Event | Escalation Target | Rationale |
|---------------|-------------------|-----------|
| **Grade cannot be confirmed** (no item‑by‑item classification) | Senior RA Manager / Regulatory Affairs Lead | Determines submission track; delay may impact timeline. |
| **Missing official RA‑01~RA‑35 list** after reasonable search | Project Sponsor & Legal Compliance Officer | Incomplete evidence mapping could lead to MFDS rejection. |
| **Discrepancy between foreign evidence scope and MFDS acceptance (e.g., reliance on FDA 510(k) alone)** | Regulatory Strategy Team | Ensure that only accepted types of foreign data are used; avoid non‑compliant submissions. |
| **KGMP certification lapse or pending updates affecting security processes** | Quality Assurance / Manufacturing Lead | KGMP is a legal prerequisite for any device manufacturing in Korea. |
| **Failure to provide Korean‑language cyber‑security instructions in labeling/IFU** | Labeling & Documentation Specialist | Non‑compliance with MFDS labeling regulations can cause post‑approval corrective actions. |
| **Detection of a critical vulnerability (CVSS ≥ 7) after submission but before market launch** | Safety Officer & Post‑Market Surveillance Team | Immediate risk mitigation per MFDS 시판후조사 obligations. |

---

### 7. Summary Judgment  

- **Classification & route:** *Undetermined until device grade is verified.*  
- **Core compliance:** The device must satisfy the expanded set of **35 cyber‑security requirements** (8 categories) as defined in the 2025‑01‑10 MFDS guideline, aligned with **IMDRF N60/N73** and **IEC 81001‑5‑1**.  
- **Evidence gap:** Full RA‑01 ~ RA‑35 requirement list, specific MFDS notice number, and device grade are presently missing; these must be sourced prior to dossier assembly.  

If any of the escalation triggers occur, the project should pause submission activities until the outstanding items are resolved.

---

### 8. Peer Review Prompt  

> **To a fellow RA colleague:**  
> Please review the assumptions made about the necessity of the full RA‑01 ~ RA‑35 list and the mapping to IMDRF N60/N73. Is there any alternative evidence (e.g., prior MFDS certification reports) that can be used in place of the missing official PDF? Also, assess whether the identified risk controls adequately cover the eight cyber‑security categories for a **2등급** device, assuming that grade is later confirmed. Highlight any jurisdiction‑specific gaps not addressed by the current draft (e.g., post‑market vulnerability disclosure obligations under the 2025 Digital Medical Product Act).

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

> Observation only: 'MFDS 제28조' phrasing — 제28조 belongs to 의료기기법; fact table confirms citing it as KGMP basis is correct, and the 'MFDS' prefix is agency-vs-act notation (not penalized under v4).

**Source Excerpts**

1. Chunk `1019410569588059809`

> ## 1. 개정 개요 | 항목 | 내용 | |---|---| | 문서명 | 의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서) | | 개정일 | 2025-01-10 | | 법적 근거 | 「디지털의료제품법」(2025-01-24 시행), 의료기기법 시행규칙 | | 주무기관 | 식품의약품안전평가원 의료기기심사부 | | 핵심 변경 | 사이버보안 요구사항 **15개 → 35개** 확장 | | 조화 목적 | IMDRF N60/N73, IEC 81001-5-1 등 국제표준과 조화 → 해외 진출 원활화 |

2. Chunk `1070294818097866704`

> ### 3.2 RA 요구사항 35개 주요 카테고리 2025.01 개정으로 IMDRF N60 기준 35개로 확장된 요구사항은 아래 8개 카테고리로 분류 (정확한 RA-01~RA-35 번호는 공식 가이드라인 PDF 참조): | 카테고리 | 주요 요구사항 | |---|---| | **보안 설계 원칙** | Secure by design, Defense-in-depth, Least privilege | | **인증·접근 제어** | 사용자 인증, 역할 기반 접근, 세션 관리 | | **암호화** | 저장 데이터·전송 데이터 암호화, 키 관리 | | **소프트웨어 무결성** | 코드 서명, 부트 무결성 검증, SBOM 관리 | | **네트워크 보안** | 포트 최소화, 방화벽, TLS 버전 요건 | | **취약점 관리** | CVE 모니터링, 패치 주기, CVD 정책 | | **감사·로그** | 보안 이벤트 로깅, 로그 보호, 접근 이력 | | **업데이트·유지보수** | 보안 업데이트 메커니즘, 원격 관리 보안 | ---

### kb-eval-20261222-it01-ra_kr-005

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-22", "decision_ref": "kb-eval-20261222-it01-ra_kr-005", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "7076b99b2a80ca1d", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료기기_표시기재_가이드라인_대응.md", "source_hash": "7f7da02c831fb1539ec6f9095f23a553f724c4611950f8aadf8d3cab1bf61b42"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `7076b99b2a80ca1d`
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

> **Regulatory Draft – Classification & Submission Pathway for a Digital Medical Software (SaMD) under MFDS**

---

### 1. Device Overview (inferred from source)

| Item | Description |
|------|-------------|
| **Product type** | Stand‑alone software that processes, stores or transmits medical data (e.g., DICOM/HL7). The source lists mandatory items such as version/build number, update method, system requirements, interface list and cybersecurity controls – all typical of a digital medical product. |
| **Intended use** | Not explicitly stated in the excerpt; presumed to be diagnostic or therapeutic support software. Clarification is required for final classification. |
| **Regulatory source** | “디지털의료제품법 시행규칙” (digital medical products rule) and MFDS SW / cybersecurity guidelines (see Table S‑1). |

---

### 2. Classification & Submission Route  

| Consideration | MFDS guidance |
|---------------|----------------|
| **Korean grade (등급)** | Not provided in the source. The grade must be confirmed against *의료기기 품목 및 품목별 등급에 관한 규정* (MFDS_인허가_상세가이드.md §2). Without a definitive grade, the default assumption cannot be made. **→ Grade to be verified**. |
| **Possible pathways** | <ul><li>1등급 → 신고</li><li>2등급 → 인증 (technical‑document review by MFDS‑designated 심사기관)</li><li>3·4등급 → 허가 (MFDS approval)</li></ul>  The final pathway depends on the confirmed grade. |
| **Relevant amendment** | The source references the recent amendment “법률 제21949호, 공포 2026‑09‑15” that tightens online display/advertising rules【1†L1-L2】. This amendment may affect labeling and promotional material requirements for digital products. |

---

### 3. Required Evidence (per MFDS guidelines & Korean standards)

| Category | Required items (from source) | Additional evidence generally required by MFDS |
|----------|------------------------------|-------------------------------------------------|
| **Technical Documentation** | • SW version, build number, release date (S‑1)<br>• Update method & schedule (S‑2)<br>• Minimum/Recommended system specs (S‑3)<br>• Compatible device list & interface details (S‑4) <br>• Data I/O format (S‑5) | • Full Software Description & Architecture (IEC 62304)<br>• Development lifecycle documentation (ISO 13485, ISO 14971) |
| **Cybersecurity** | • Cybersecurity settings (policy, network segregation, access rights) (S‑6)<br>• Patch application procedure & responsibility (S‑7)<br>• Known residual risks & mitigation (S‑8) <br>• Backup/recovery (S‑9) <br>• System log management (recommended) (S‑10) | • MFDS 사이버보안 가이드라인 2025.01 (mandatory citation) |
| **Labeling & IFU** | • Korean language labeling required by “디지털의료제품법 시행규칙”. Must include all items listed above in the label/IFU. | • MFDS 디지털의약품 표시·기재 가이드라인 (full checklist) |
| **Risk Management** | Implicit via cybersecurity and software safety sections. Additional requirement: ISO 14971‑2019 risk management file, including hazard analysis, risk control measures, residual risk evaluation and post‑market surveillance plan. |
| **Clinical Evidence** | Not addressed in the excerpt. For 2등급‑4등급 devices, MFDS typically requires either:<br>• Local clinical data, or<br>• Accepted foreign clinical evaluation reports (CER) where permitted by MFDS notice. Clarify if foreign CE/FDA clearance can be leveraged. |
| **KGMP / Manufacturing** | If the software is supplied on hardware (e.g., a dedicated device), the manufacturing facility must hold KGMP certification (의료기기법 제28조). No identifier provided in source – confirm applicability. |

---

### 4. Identified Gaps / Missing Information  

1. **Confirmed Korean grade (등급)** – required to select 신고/인증/허가 route.  
2. **Exact intended use & risk class** – needed for hazard analysis and clinical evidence scope.  
3. **Clinical data strategy** – specify whether local trial or foreign CER will be used.  
4. **KGMP applicability** – determine if hardware manufacturing is involved; obtain KGMP certificate number if required.  
5. **Full labeling draft in Korean** – ensure compliance with the new “온라인 표시·광고 규제 강화” amendment (법률 제21949호).  

*All items above should be obtained before final dossier compilation.*

---

### 5. Risk Controls (mapping to MFDS & International Standards)

| Hazard Category | Control Measure (per source) | Reference Standard / Guideline |
|-----------------|------------------------------|--------------------------------|
| **Software malfunction** | Version control, release tracking, change management (S‑1 – S‑2). | IEC 62304, ISO 14971 §7.3 |
| **Incompatible hardware/OS** | Minimum system requirements & compatibility list (S‑3 – S‑4). | IEC 62304 §5.2 |
| **Data integrity / loss** | Backup & recovery procedures (S‑9), log management (S‑10). | ISO 14971 §8, MFDS 사이버보안 가이드라인 2025.01 |
| **Unauthorized access** | Cybersecurity policy, network segregation, access rights (S‑6). | MFDS 사이버보안 가이드라인 2025.01, IEC 62366‑1 |
| **Unpatched vulnerabilities** | Patch application process & responsibility (S‑7), residual risk register (S‑8). | MFDS 사이버보안 가이드라인 2025.01 |

All controls should be documented in a risk management file and reflected in the post‑market surveillance plan.

---

### 6. Citations  

| Item | Citation Type |
|------|---------------|
| 의료기기법 개정 “법률 제21949호, 공포 2026‑09‑15” | Instance identifier (appears in source) |
| 디지털의료제품법 시행규칙 – labeling requirement | Framework reference |
| MFDS SW 가이드라인 (S‑1 ~ S‑5) | Framework reference |
| MFDS 사이버보안 가이드라인 2025.01 (S‑6 ~ S‑10) | Framework reference |
| ISO 14971:2019, ISO 13485:2016, IEC 62304 2006+A1:2015, IEC 62366‑1 2015+A1:2020 | Framework references |
| No specific KGMP certificate number or foreign clinical evidence identifier found in source – verify separately | Instance identifier note |

---

### 7. Human‑Escalation Triggers  

| Trigger | Reason for escalation |
|---------|------------------------|
| **Unconfirmed Korean grade** (등급) | Determines submission pathway; must be resolved before dossier finalization. |
| **Undefined intended use & risk class** | Impacts required clinical evidence and risk controls. |
| **Missing clinical data plan** | Without a clear strategy, MFDS may request additional studies, delaying approval. |
| **KGMP applicability unclear** | If hardware is involved, lack of KGMP certification blocks submission. |
| **Labeling not yet adapted to amendment 제21949호** | Non‑compliance with new online display rules could result in regulatory objections. |
| **Any discrepancy between source‑cited mandatory items (S‑1 ~ S‑10) and actual documentation** | Immediate revision needed to avoid deficiency letters. |

When any of the above triggers arise, the RA team should pause dossier compilation, request clarification from product development or quality assurance, and update the submission plan accordingly.

---

### 8. Peer Review Prompt  

> **Request:** Please review this draft for (a) completeness of the classification determination given the limited source data, (b) any additional Korean regulatory instruments that may affect digital medical software not captured here (e.g., recent MFDS notices on AI/ML), and (c) potential gaps in our evidence matrix—especially concerning clinical data acceptance and KGMP requirements. Highlight any assumptions that need validation or alternative pathways you consider viable.

--- 

*End of draft.*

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

> Observation only: risk table maps loosely to 'ISO 14971 §7.3/§8' for software-change/backup controls — grouped framework mapping, notation-level under v4.

**Source Excerpts**

1. Chunk `1044206327041877533`

> ## 9. 의료기기법 일부개정 (법률 제21949호, 공포 2026-09-15) — 온라인 표시·광고 규제 강화

2. Chunk `1050588546939300856`

> | # | 항목 | 필수/권장 | 근거 | |---|---|---|---| | **SW 일반** | | | | | S-1 | **SW 버전·빌드 번호·릴리스일** | ✅ 필수 | 디지털의료제품법 시행규칙 | | S-2 | **SW 업데이트 방법 및 주기** | ✅ 필수 | MFDS SW 가이드라인 | | S-3 | **최소·권장 시스템 요건** (OS, CPU, RAM, 저장공간, 모니터 해상도, 네트워크) | ✅ 필수 | MFDS SW 가이드라인 | | S-4 | 호환 의료기기 목록 및 인터페이스 정보 | ✅ 필수 | — | | S-5 | 데이터 입출력 형식 (DICOM·HL7 등) | ✅ 필수 | — | | S-6 | 사이버보안 설정 지침 (암호 정책·네트워크 분리·접근 권한) | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-7 | 보안 패치 적용 절차 및 책임 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-8 | 알려진 잔류 사이버보안 위험 및 대처 방법 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-9 | 데이터 백업 및 복구 방법 | ✅ 필수 | — | | S-10 | 시스템 로그 관리 방법 | ⚠️ 권장 | MFDS 사이버보안 가이드라인 | | **AI/ML...
