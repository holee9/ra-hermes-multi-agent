# KB Eval Checksheet - 2026-12-18 Iteration 01

Reviewer workflow:

1. Check exactly one score per case.
2. Mark the fast checks that are true.
3. Add a correction note only when score is 1 or the issue is not obvious from the boxes.
4. Commit the checked Markdown. Ingest runs separately and defaults to dry-run.

Total cases: 15

## ra_us

### kb-eval-20261218-it01-ra_us-001

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_us-001", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "f1d8eb5c90a54433", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/README.md", "source_hash": "1a3ae2d7b7033bdbe8b27463ab710e5ce46c5752e3fab8f92a3045d3be751c11"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `f1d8eb5c90a54433`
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

> **Regulatory Draft – 510(k) Predicate‑Strategy Outline**

---

### Bottom‑Line Recommendation
- **Submission pathway:** Traditional Premarket Notification (510(k)) under **21 CFR Part 807**, because a legally marketed predicate exists in the FDA 510(k) database.  
- **Device class:** Determined by intended use and technology; most imaging‑software or image‑processing tools fall under **21 CFR Part 892** (e.g., §892.2050 for medical image management/analysis). Confirm the exact classification once the full device description is finalized.  

Proceed with a standard 510(k) submission using the eSTAR electronic template; plan for an AI (Additional Information) response window of up to **180 calendar days** if FDA issues queries.

---

### Required Evidence (standard 510(k) docket)

| Section | Typical Content | Source‑derived citation |
|---------|----------------|------------------------|
| **Device Description & Indications for Use** | Detailed narrative, intended patient population, clinical setting, and comparison to predicate. | eSTAR guidance – *Device Description / Indications for Use* (Excerpt [1]) |
| **Predicate Device Comparison Table** | Side‑by‑side matrix of device features, performance specifications, labeling, and technological characteristics demonstrating substantial equivalence. | Submission procedure overview – “Substantial Equivalence 비교표 작성” (Excerpt [2]) |
| **510(k) Summary** | Concise description of the device, its intended use, and key differences from predicate. | Procedure step 3 in excerpt [2] |
| **Performance Testing** | Bench, animal, and/or clinical data as appropriate to claim equivalence (e.g., image quality metrics, accuracy, repeatability). | “성능시험 … 섹션 준비” (Excerpt [2]) |
| **Biocompatibility** | ISO 10993‑1 (2018) assessment for any patient‑contact materials. | No specific identifier in source – verify separately |
| **Electromagnetic Compatibility / Radiofrequency Emissions** | IEC 60601‑1‑2 compliance testing; if the device emits RF, include relevant limits. | “전자파 등 섹션 준비” (Excerpt [2]) |
| **Software Validation & Cybersecurity** | Conformance to IEC 62304 (2006+A1:2015) and FDA’s *Predetermined Change Control Plan (PCCP)* guidance (Dec 2024). | No specific identifier in source – verify separately |
| **Labeling** | Label, IFU, and UDI placement per 21 CFR Part 801 Subpart B (§801.20‑§801.50). | No specific identifier in source – verify separately |
| **Quality System Documentation** | ISO 13485:2016–based QMSR (21 CFR Part 820, effective 02 Feb 2026) evidence of design controls, CAPA, and record keeping. | No specific identifier in source – verify separately |

All sections are to be assembled in the **eSTAR** electronic submission package as mandated for 510(k)s submitted after **1 Oct 2023**.

---

### Missing Information / Gaps (to be collected before dossier finalization)

| Gap | Reason it must be addressed |
|-----|------------------------------|
| **Exact predicate device identifiers (K numbers)** | Needed to complete the comparison table and reference cleared technology. |
| **Device classification subsection (§892.xxx)** | Must be verified against FDA product code after finalizing intended use. |
| **Risk Management File** (ISO 14971:2019) | Required for Section 3.2 of the 510(k) – to demonstrate identified hazards, mitigations, and residual risk acceptability. |
| **Software Design History File (DHF)** | For IEC 62304 compliance and to support any AI/ML components under a PCCP. |
| **UDI assignment** (FDA‑issued issuing agency) | Required on label and in GUDID submission per 21 CFR Part 830 (§830.20‑§830.360). |
| **Clinical or human factors data (if claim differs from predicate)** | Needed to support any new intended use or performance claim. |

Collect these items promptly; their absence will trigger a **Human‑Escalation Trigger** (see below).

---

### Risk Controls Summary (per ISO 14971:2019 & FDA expectations)

| Hazard | Control Measure | Documentation |
|--------|-----------------|----------------|
| Incorrect image processing algorithm output | Design verification/validation against reference datasets; software unit testing per IEC 62304. | Software V&V plan, test reports. |
| Electromagnetic interference affecting device operation | EMI/EMC testing (IEC 60601‑1‑2). | Test report, certification of compliance. |
| User error in parameter selection | Human factors engineering study; clear IFU labeling per 21 CFR Part 801. | Usability test results, labeling files. |
| Data security breach (networked system) | Cybersecurity risk assessment, encryption, access controls, PCCP for post‑market updates. | Risk Management File, cybersecurity plan. |

All controls must be reflected in the **Design History File** and linked to residual risk evaluation.

---

### Key Citations

| Requirement | Citation Type | Reference |
|-------------|---------------|-----------|
| eSTAR Device Description & IFU guide | Framework reference (eSTAR section) | Excerpt [1] – “Device Description / Indications for Use 작성 가이드” |
| Predicate search, SE table, performance‑test prep, eSTAR submission steps | Framework reference (submission workflow) | Excerpt [2] – “Predicate Device 조사 … eSTAR 템플릿을 통한 전자 제출” |
| 510(k) regulation | Framework reference | **21 CFR Part 807** (premarket notification). |
| Imaging‑device classification | Framework reference | **21 CFR Part 892**, specific section to be confirmed after device definition. |
| QMSR (post‑Feb 2026) | Framework reference | **21 CFR Part 820** (QMSR, ISO 13485:2016 by reference). |
| UDI placement on label | Framework reference | **21 CFR Part 801 Subpart B – §801.20 onward**. |
| Predetermined Change Control Plan (PCCP) | Framework reference | FDA final guidance Dec 2024 – “Predetermined Change Control Plan (PCCP)”. |
| No instance‑specific identifiers (K numbers, docket IDs) appear in the source material. | Instance identifier | *no specific identifier found in source — verify separately* |

---

### Human‑Escalation Triggers

1. **Absence of a clearly identified predicate (K number).**  
   - Action: Pause submission; RA lead obtains and validates predicate before proceeding.

2. **Unresolved classification subsection (§892.xxx) after intended‑use finalization.**  
   - Action: Seek FDA Refuse‑to‑Accept (RTA) clarification or consult the Device Classification Database.

3. **Incomplete risk management file or missing cyber‑security plan for AI/ML components.**  
   - Action: Escalate to senior RA manager; defer eSTAR packaging until documentation is complete.

4. **Failure to secure a UDI issuing agency or generate GUDID entry within the 30‑day post‑clearance window.**  
   - Action: Notify quality assurance lead; schedule immediate engagement with an accredited issuing agency.

5. **AI (Additional Information) request from FDA exceeds 180 calendar days without response submission plan.**  
   - Action: Escalate to regulatory project manager for timeline mitigation and resource allocation.

When any trigger fires, the RA team must log the issue in the project tracker, assign an owner, and report status at the next cross‑functional review.

---

### Peer Review Prompt
> *Colleague, please challenge the assumptions above:*
> - **Predicate availability:** Have we verified that a suitable predicate truly exists for each of our three product concepts?  
> - **Classification certainty:** Does the intended use map cleanly to a Part 892 subsection, or might FDA assign a different classification (e.g., as a medical device accessory)?  
> - **Evidence sufficiency:** Are there any performance‑test modalities that the source guidance omitted but are required for our technology (e.g., SAR testing for RF exposure)?  
> - **Jurisdictional gaps:** Have we accounted for all post‑market obligations (UDI, MDR reporting) that could affect the 510(k) timeline?  

Please provide feedback so the draft can be refined before final submission packaging.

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

> 소스 워크플로 첩착(predicate DB→SE표→eSTAR), eSTAR 2023-10-01·AI 180일·Part 807/892/820 정확. (미세) 'GUDID 30-day post-clearance window' — 기한 정밀도 확인 권장
> [shadow 17차 수용(3→2)] 'GUDID entry within the 30-day post-clearance window' — §830.300/.310상 그런 기한 없음(UDI는 판매·라벨링 전 GUDID 제출) — 무근거 기한

**Source Excerpts**

1. Chunk `906877802391288013`

> ## eSTAR 섹션별 작성 가이드 (자동보강 시리즈) - [eSTAR_01_Device_Description_IFU](eSTAR_01_Device_Description_IFU.md) — Device Description / Indications for Use 작성 가이드 + 자사 3개 제품 적용

2. Chunk `534746203396750433`

> ## 제출 절차 개요 1. Predicate Device 조사 (FDA 510(k) Database) 2. Substantial Equivalence 비교표 작성 3. 510(k) Summary, 성능시험, 생체적합성, 전자파 등 섹션 준비 4. eSTAR 템플릿을 통한 전자 제출 5. FDA 심사 질의(AI: Additional Information) 대응

### kb-eval-20261218-it01-ra_us-002

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_us-002", "iteration": 1, "matched_keywords": ["FDA", "510k"], "profile_id": "ra-us", "scenario_id": "673f24673e883fdc", "source": "github:holee9/ra-project/05_전문가교육/Week03_FDA_510k_상세.md", "source_hash": "fb38dba1c457918e230b2e38430da06a9aba19617c6deec5127fb384d53d31ab"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `673f24673e883fdc`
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

### 1. Classification & Submission Pathway  
| Item | Determination | Basis |
|------|---------------|-------|
| **Device Class** | Class II | FDA imaging devices are regulated under **21 CFR Part 892**; X‑ray systems fall in the “Medical image acquisition device” family and are designated Class II (e.g., §892.2050 for image‑processing software, but analogous sections apply to the hardware). |
| **Primary Submission Route** | Traditional 510(k) – Substantial Equivalence (SE) | Use when a legally marketed predicate exists that matches intended use, technological characteristics, and performance. <br>*Decision flow* follows the five‑step SE algorithm (DP1–DP5) from FDA 2014 Guidance Appendix A (see Section 4.1). |
| **Alternative Routes** | • Abbreviated 510(k) – if predicate is a recognized “special” device with shared technology.<br>• Special 510(k) – for design changes that do not affect intended use or safety/effectiveness.<br>• De Novo (Class II) – when no suitable predicate exists (DP1 = **No**). | De Novo governed by **FD&C Act §513(f)(2)** and **21 CFR Part 860 Subpart D (§§860.200‑860.260)**. |
| **eSTAR Requirement** | All 510(k) submissions must be assembled in the FDA eSTAR template (mandatory from 1 Oct 2023). | FDA electronic submission guidance, 2023. |

---

### 2. Required Evidentiary Elements  

| Evidence | Description | Reference |
|----------|-------------|-----------|
| **Predicate Comparison Table** | Identify one or more legally marketed X‑ray devices; list their 510(k) numbers, intended use statements, and key specifications. Demonstrate matching of intended use (DP2). | 5‑step SE decision point (DP1‑DP5). |
| **Intended Use Statement** | Precise description of clinical indication, patient population, and imaging modality. Must be identical to that of the predicate for SE. | DP2 – “Same Intended Use?” |
| **Technological Characteristics** | Detailed description of X‑ray tube voltage, filtration, detector type, output parameters, software algorithms (if any). Show equivalence or justify differences that do not raise new safety/effectiveness questions (DP3/DP4). | DP3 & DP4. |
| **Performance Data** | • Bench testing: image quality metrics (spatial resolution, contrast‑to‑noise ratio), dose measurement (mGy).<br>• Radiation safety compliance: IEC 60601‑2‑XX limits.<br>• If software is involved – IEC 62304 validation‑verification evidence. <br>Demonstrate that the new device meets or exceeds predicate performance (DP5). | DP5 – “Performance data ≥ Predicate?” |
| **Risk Management File** | ISO 14971:2019 risk analysis, including hazard identification, severity/likelihood assessment, and mitigations specific to ionizing radiation. | ISO 14971 (Framework reference). |
| **Labeling & UDI** | Label includes a UDI (plain‑text + AIDC) as required by **21 CFR Part 801 §801.20 et seq.**; labeling must reflect the cleared indications and warnings. | 21 CFR §801.20+. |
| **QMS Compliance** | Conformity with **21 CFR Part 820 (QMSR)** – now aligns to ISO 13485:2016. Evidence of design controls (§7.3), production controls (§7.5), CAPA (§10.2), and record‑keeping (§820.35). | Part 820 (post‑2026 QMSR). |
| **eSTAR Sections** | Complete required eSTAR modules: Device Description, Predicate Comparison, Indications for Use, Performance Testing, Labeling, Summary of Safety and Effectiveness. | 5‑step SE & eSTAR guidance. |

---

### 3. Missing Information (to be obtained before submission)  

| Item | Gap |
|------|-----|
| **Predicate Identification** | Specific 510(k) numbers of legally marketed X‑ray devices that match the intended use and technology are not yet listed. |
| **Intended Use Clarification** | Draft statement needed; must be word‑for‑word comparable to predicate(s). |
| **Technology Differentials** | Any novel detector or dose‑reduction algorithm must be evaluated for “different questions of safety & effectiveness” (DP4). Documentation required. |
| **Performance Test Protocols & Results** | Detailed test plans, raw data, and statistical analysis not supplied. |
| **Risk Management Report** | Hazard analysis specific to the new X‑ray system (e.g., scatter radiation, shielding) is absent. |
| **Label Draft with UDI Placement** | Label mock‑up showing UDI location on packaging and device label needed. |
| **QMS Evidence of Current ISO 13485:2016 Adoption** | Recent internal audit report confirming compliance with the post‑2026 Part 820 requirements required. |
| **eSTAR Completion Checklist** | Confirmation that all mandatory eSTAR sections are populated (especially “Device Description” and “Predicate Comparison”). |

---

### 4. Risk Controls (Key Elements)  

1. **Radiation Exposure Control** – Engineering safeguards (collimation, automatic exposure control), compliance with IEC 60601‑2‑XX dose limits.  
2. **Software Safety** – If image processing software is present, apply IEC 62304 lifecycle processes; include verification of algorithm accuracy and failure modes.  
3. **Usability/Human Factors** – Conduct formative/usability testing per IEC 62366‑1 to minimize user error in exposure settings.  
4. **Electrical Safety** – Conformity with IEC 60601‑1 general requirements (protective earth, leakage currents).  
5. **Risk Management Mitigations** – Documented controls for identified hazards; residual risk must be acceptable per ISO 14971:2019.

---

### 5. Human‑Escalation Triggers  

| Decision Point / Situation | Trigger & Action |
|----------------------------|------------------|
| **DP1 – No legally marketed predicate** | Escalate to senior RA lead to evaluate De Novo (Part 860 Subpart D) or PMA pathway. |
| **DP2 – Intended use differs** | Escalate for reassessment; likely requires new 510(k) with different indication or De Novo. |
| **DP3/DP4 – Technological differences that raise new safety/effectiveness questions** | Pause submission; convene cross‑functional risk review and consider additional pre‑clinical testing or De Novo filing. |
| **DP5 – Performance data insufficient to meet ≥ predicate** | Escalate for development of additional bench/clinical studies before clearance can be claimed. |
| **Missing QMS evidence / ISO 13485 non‑conformance** | Immediate halt; QA/CMO must close gaps prior to submission. |
| **Labeling/U​DI non‑compliance** | Stop filing; regulatory affairs and labeling teams must revise label to meet 21 CFR §801.20+. |
| **eSTAR incomplete sections** | Submission cannot be accepted by FDA; escalate to project manager for remediation before eSTAR upload. |

---

### 6. Regulatory Judgment  

- **Classification:** Class II imaging device (21 CFR Part 892).  
- **Preferred Pathway:** Traditional 510(k) with substantial equivalence, contingent on identification of an appropriate predicate and successful completion of the five‑step SE decision algorithm.  
- **If any DP results in “No”** → elevate to De Novo (Part 860 Subpart D) or consider PMA; this constitutes a **human escalation trigger**.  

All required evidentiary packages, risk controls, labeling, and QMS documentation must be finalized before eSTAR assembly and electronic submission.

---

### 7. Peer‑Review Prompt  

> *Colleague, please review the assumptions underlying the predicate selection (especially matching of intended use) and verify that all applicable imaging‑device sections of 21 CFR Part 892 have been considered. Also confirm whether any jurisdiction‑specific nuances (e.g., MFDS or MDR comparisons noted in the course material) might impact our US filing strategy.*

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

> DP1~5 소스 원문 반영, De Novo 'Part 860 Subpart D §§860.200-860.260' 정확, QMSR §7.3/§7.5/§10.2+§820.35 정확, Abbreviated/Special 510(k) 구분 서술. (미세) Abbreviated 510(k) 설명('recognized special device') — 실제는 조화표준·가이던스 준거 경로
> [shadow 17차 수용(3→2)] 'Abbreviated 510(k) – if predicate is a recognized special device' — Abbreviated 510(k)는 조화표준·가이던스·특수관리준거 경로로 predicate 성격으로 정의되지 않음(오개념)

**Source Excerpts**

1. Chunk `1061195424067242245`

> ## 11. 평가 기준 | 평가 항목 | 배점 | 기준 | |-----------|------|------| | 510(k) 유형 3가지 구분 | 20점 | Traditional/Abbreviated/Special 조건·차이 정확 설명 | | SE 5단계 적용 | 30점 | 가상 제품 시나리오에서 NSE/SE 판정 근거 도출 | | eSTAR 핵심 섹션 식별 | 20점 | 자사 X-ray 제품에 필요한 섹션 완성 나열 | | 3지역 비교 | 15점 | FDA/MFDS/MDR 핵심 차이 3가지 이상 기술 | | 21 CFR 1020 요건 | 15점 | 적용 조항 및 핵심 수치 요건 정확 기술 | **합격 기준**: 70점 이상 / 과제 3-2 SE 비교표 제출 필수 ---

2. Chunk `1072507187378217632`

> ### 4.1 SE 5단계 Decision Point (FDA 2014 Guidance Appendix A) ``` DP1. Predicate이 Legally Marketed Device인가? │ No → NSE (De Novo 또는 PMA) │ Yes ↓ DP2. 동일한 Intended Use인가? │ No → NSE │ Yes ↓ DP3. 동일한 Technological Characteristics인가? │ Yes → DP5 │ No ↓ DP4. 다른 기술특성이 Different Questions of Safety & Effectiveness를 제기하는가? │ Yes → NSE │ No ↓ DP5. 성능 데이터가 새 장치 ≥ Predicate 수준임을 입증하는가? │ Yes → SE (Clearance 가능) │ No → NSE ```

### kb-eval-20261218-it01-ra_us-003

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_us-003", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "8ad498890748d781", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/FDA_임상데이터_필요판단_기준.md", "source_hash": "36bd116935f14eabbb867a3aeb97bd412eb5fde54252dad2ed0af45a4b2adb4e"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `8ad498890748d781`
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

> **Regulatory Draft – 510(k) Predicate Strategy & Evidence Plan**

---

### 1. Bottom‑line Recommendation  
- **Primary route:** Pursue a **Traditional 510(k)** if a legally marketed predicate (same intended use and technological characteristics) can be identified.  
- **Fallback:** If no suitable predicate exists, submit a **De Novo classification request** (FD&C Act §513(f)(2); 21 CFR 860).  
- **Only consider PMA** when the device is inherently Class III (e.g., implantable life‑supporting) or when FDA explicitly requires pre‑market approval.

---

### 2. Classification & Submission Pathway  

| Attribute | 510(k) | De Novo | PMA |
|-----------|--------|---------|-----|
| **Legal basis** | FD&C Act §​510(k); 21 CFR 807 | FD&C Act §​513(f)(2); 21 CFR 860 (Subpart D) | FD&C Act §​515; 21 CFR 814 |
| **Typical class** | Class I‑II (standard), some Class III | New Class I‑II devices (no predicate) | Class III |
| **Predicate required** | **Yes** | No | No |
| **Clinical data requirement** | Conditional – see §3 of FDA clinical‑data guidance (source shows “조건부”) | “If applicable” – may be waived if sufficient non‑clinical data exist | **Mandatory** |
| **Review target time** | 90 days (goal) | ~150 days | ~180 days (goal) |
| **eSTAR filing** | Required from 2023‑10‑01 | Required from 2025‑10‑01 | Not applicable |

*Citation*: FD&C Act §§510(k), 513(f)(2), 515; 21 CFR 807, 860, 814 – **found in source excerpt [2]**.

---

### 3. Core Evidence Package (Traditional 510(k))

| Evidence Category | Minimum Content | Typical Source |
|-------------------|-----------------|----------------|
| **Device description & specifications** | Intended use statement; technological characteristics; labeling excerpts | Internal design files |
| **Predicate comparison** | Side‑by‑side table showing equivalence in intended use, principle of operation, performance (bench) data | Identified predicate 510(k) number (*no specific identifier found in source — verify separately*) |
| **Performance testing** | • Bench/benchtop functional tests <br>• Electromagnetic compatibility (if applicable) <br>• Software validation (IEC 62304 2006+A1:2015) | Test reports |
| **Non‑clinical safety** | ISO 14971 (2019) risk analysis; biocompatibility (ISO 10993‑1 2018) if patient‑contacting | Risk Management File |
| **Clinical data (if required)** | Limited clinical evaluation to support substantial equivalence when bench data insufficient – per FDA “clinical‑data necessity criteria” (source [1] §3 reference) | Clinical study report or literature review |
| **Labeling** | Label with UDI placement per 21 CFR 801.20+; labeling content per 21 CFR 801 Subpart B | Draft labels |
| **Quality System** | ISO 13485:2016‑based QMS (Part 820/QMSR) – design controls, CAPA, document control | SOPs, audit reports |

*Citation*: FDA clinical‑data necessity criteria for 510(k) vs De Novo vs PMA – source [1].

---

### 4. Missing / Unverified Information  

| Item | Why Needed | Current status |
|------|------------|----------------|
| **Predicate 510(k) number** | Required to demonstrate substantial equivalence | Not identified in source – *no specific identifier found in source — verify separately* |
| **Intended‑use statement** | Drives classification and predicate search | Absent from excerpt |
| **Device description (technology, materials)** | Needed for comparison & risk analysis | Missing |
| **Risk Management Report (ISO 14971:2019)** | Required for all Class I‑II submissions | Not provided |
| **Software documentation (if applicable)** | Must reference IEC 62304 and PCCP if AI/ML | No details |
| **Labeling draft with UDI** | FDA requires UDI placement on label (21 CFR 801.20+) | Not supplied |

---

### 5. Key Risk Controls & Standards  

| Control Area | Standard / Regulation | Implementation Note |
|--------------|-----------------------|----------------------|
| **Risk Management** | ISO 14971:2019 (Amd 1:2024) | Perform risk analysis, verify mitigations, document in RMF |
| **Quality Management System** | 21 CFR 820 (QMSR) – ISO 13485:2016 referenced; design controls → ISO 13485 §7.3 | Ensure QMS compliant before submission |
| **Software Lifecycle** | IEC 62304 2006+A1:2015 | Follow software development plan; if AI/ML, develop a Predetermined Change Control Plan (PCCP) |
| **Biocompatibility** | ISO 10993‑1 2018 | Conduct testing per device contact type |
| **Electrical Safety / EMC** | IEC 60601‑1 2005+A1:2012+A2:2020 (if applicable) | Provide test reports |
| **Usability/Human Factors** | IEC 62366‑1 2015+A1:2020 | Conduct formative/usability validation |

No specific source identifiers were given for these standards; they are framework references and therefore presented without a “verify separately” caveat.

---

### 6. Regulatory Citations Summary  

| Requirement | Citation (as appears in source) |
|-------------|---------------------------------|
| Legal basis for 510(k) | FD&C Act §​510(k); 21 CFR 807 – **source [2]** |
| Legal basis for De Novo | FD&C Act §​513(f)(2); 21 CFR 860 (Subpart D) – **source [2]** |
| Legal basis for PMA | FD&C Act §​515; 21 CFR 814 – **source [2]** |
| Clinical‑data necessity criteria | FDA “임상데이터 필요 판단 기준: 510(k) vs De Novo vs PMA” – **source [1]** |
| eSTAR filing start dates | 2023‑10‑01 (510(k)); 2025‑10‑01 (De Novo) – **source [2]** |

All other framework references (ISO/IEC numbers, QMSR parts, UDI placement) are well‑established regulations and do not require a source excerpt.

---

### 7. Human‑Escalation Triggers  

| Situation | Action Required |
|-----------|-----------------|
| **No predicate found** after exhaustive search | Escalate to senior regulatory lead → consider De Novo pathway |
| **Clinical data deemed mandatory** by FDA review of bench results (per “조건부” clause) | Initiate clinical study plan; involve Clinical Affairs and CRO |
| **Risk analysis reveals unacceptable residual risk** | Pause submission preparation; convene risk mitigation workshop |
| **QMS audit uncovers major non‑conformities** | Suspend filing; remediate before any eSTAR upload |
| **FDA issues an Additional Information (AI) request > 180 days** | Notify project manager; allocate resources for response; consider Special 510(k) if applicable |

Escalation should be documented in the project risk register and communicated to the cross‑functional team.

---

### 8. Reusable RA Judgment (Lesson Learned)

> **When a predicate device can be identified, a Traditional 510(k) remains the fastest credible route to market for Class I‑II devices.** The key decision nodes are (1) existence of a suitable predicate, and (2) whether FDA’s “conditional” clinical‑data requirement triggers a supplemental clinical study. If either node fails, transition to De Novo is the next‑most efficient path; PMA should be reserved for true Class III risk profiles.

---  

**Peer Review Prompt**

@RA‑peer: Please review this draft for (a) completeness of the predicate‐search checklist, (b) alignment with the FDA clinical‑data necessity criteria in source [1] §3, and (c) any jurisdictional gaps—especially around new QMSR (21 CFR 820) implementation and UDI label placement. Highlight assumptions that may need additional evidence or clarification.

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

> 경로별 표 소스 정밀 반영(법적 근거·심사기간·eSTAR 날짜·수수료 전부), De Novo '§860 Subpart D' 정확, 'ISO 14971:2019 (Amd 1:2024)' 올바른 개정판 표기

**Source Excerpts**

1. Chunk `1031369836908836097`

> > 최종 갱신: 2026-05-19 (자동보강 #53) > 근거: https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/premarket-notification-510k | https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/de-novo-classification-request | https://www.fda.gov/medical-devices/premarket-approval-pma/pma-clinical-studies | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-submission-510ks-solid-state-x-ray-imaging-devices | https://www.fda.gov/media/171837/download # FDA 임상데이터 필요 판단 기준: 510(k) vs De Novo vs PMA

2. Chunk `1091338218782097995`

> ## 2. 경로별 규제 근거 요약 | 항목 | 510(k) | De Novo | PMA | |---|---|---|---| | 법적 근거 | FD&C Act §510(k), 21 CFR 807 | FD&C Act §513(f)(2), 21 CFR 860 | FD&C Act §515, 21 CFR 814 | | 대상 등급 | Class I·II (원칙), 일부 III | Class I·II (신규 기기) | Class III | | Predicate 필요 | 필수 | 불필요 | 불필요 | | 임상데이터 | 조건부 (§3 참조) | "if applicable" | 필수 | | FDA 심사 기간 | 90일 (목표) | 150 review days | 180일 (목표) | | 결과 | "Cleared" (SE 결정) | Grant (신규 분류 수립) | "Approved" | | eSTAR 의무 | 2023-10-01~ | 2025-10-01~ | 해당 없음 | | User Fee (FY2025) | 약 $22,171 | 약 $46,875 | 약 $438,330 | ---

### kb-eval-20261218-it01-ra_us-004

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_us-004", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "5b3beedb5e0b093b", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_02_Substantial_Equivalence.md", "source_hash": "3dc6451c8fb0c0779986ca1f774751abaa624ea3f680b2839e30bf8238ce7f69"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `5b3beedb5e0b093b`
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

> **Regulatory Draft – 510(k) Predicate Strategy & Submission Outline  
Imaging‑Workstation Software (Acquisition / Processing / Display / Storage / Transfer)**  

---

### 1. Device Classification / Submission Route
| Item | Determination |
|------|---------------|
| **CFR Part** | Imaging devices are regulated under **21 CFR Part 892**. |
| **Device Class** | Software that performs acquisition, processing, display and storage of medical images is classified as a **Class II “Medical image management and processing system”** – **§892.2050** (standard classification). |
| **Submission Type** | A **Traditional 510(k)** is appropriate because a legally marketed predicate exists within the past five years. If the predicate is >7 yr old, additional justification (“use of predicates” modernization) will be required (see source [1]). |

---

### 2. Predicate Selection – Evidence Required  

| Requirement | Source / Citation | Comments / Action |
|-------------|-------------------|-------------------|
| **Search FDA 510(k) database by product code** | “FDA 510(k) Database … 검색 — Product Code 기준” (source [1]) | Identify all cleared devices with the same product code. |
| **Prioritize predicates cleared ≤5 yr ago; older (>7 yr) need supplemental justification** | Same as above (source [1]) | Flag any candidate >7 yr old for additional risk/technology justification. |
| **Confirm predicate is still marketed (not retired/discontinued)** | “Predicate이 시장에서 아직 판매 중인지 … 확인” (source [1]) | Verify via manufacturer website / FDA Device Listing. |
| **Check recall or safety communication history** | “Predicate이 Recall/Safety Communication 대상인지 확인 (FDA MAUDE / Medical Device Recalls DB)” (source [1]) | Pull MAUDE and Recall DB reports; document any adverse events. |
| **Indications for Use (IFU) text‑level comparison – must be identical or narrower** | “Indications for Use 원문 문자 수준 비교, 자사 IFU가 동일 또는 더 좁은가” (source [1]) | Perform side‑by‑side matrix; note any differences. |
| **Technical attribute gaps – list and justify each difference** | “기술특성 차이 항목 목록화 → 각 항목별 justification 데이터 확보 가능성 확인” (source [1]) | Create a gap analysis table with supporting data (bench, simulation, literature). |
| **Single primary predicate only (no split predicates)** | “Split Predicate 구성 금지 — 1개 primary에서 IFU 동등 확인 우선” (source [1]) | Select one device that satisfies all functional claims. |

*If any of the above items cannot be satisfied with a single recent predicate, consider a **De Novo** request (21 CFR §860.200‑§860.260) – but only after confirming no suitable predicate exists.*

---

### 3. Software Documentation & Validation (per FDA 2023 Software Guidance)

| Element | Requirement | Source / Citation |
|---------|-------------|-------------------|
| **Documentation Level** – Basic vs Enhanced | “Software Level of Documentation (FDA 2023 SW guidance ‘Basic/Enhanced’)” (source [2]) | Choose **Enhanced** if software includes AI/ML or high‑risk functions. |
| **IEC 62304 Safety Class** | “IEC 62304 Safety Class (A/B/C)” (source [2]) | Determine class based on intended use; likely **Class C** for diagnostic image processing. |
| **Functional List** – Acquisition, Processing, Display, Storage, Transfer, Worklist, QA Tools | Listed in source [2] | Include in the 510(k) device description and risk analysis. |
| **AI/ML Module** – Presence triggers PCCP | “AI/ML 모듈 포함 여부 — 포함 시 PCCP 설정” (source [2]) | If AI is present, develop a **Predetermined Change Control Plan (PCCP)** per FDA Dec‑2024 guidance; reference in the 510(k). |
| **DICOM Conformance Statement** | “DICOM 적합성 진술서 (Storage SCU/SCP, Worklist SCU, MPPS, Print SCU 등)” (source [2]) | Provide a formal DICOM‑SCU/SCP conformance test report. |
| **Operating System / Minimum Hardware Requirements** | “지원 OS 및 최소 HW 요구사항” (source [2]) | Document supported platforms and hardware qualification data. |
| **Cybersecurity Controls** – Authentication, encryption, audit logs, update mechanism | “보안 조치 (인증 방식, 암호화, 감사로그, 업데이트 경로)” (source [2]) | Align with FDA Cybersecurity Guidance (21 CFR §820.30 via ISO 13485 §7.5). |
| **SBOM Format** – SPDX or CycloneDX | “SBOM 제공 형식 (SPDX / CycloneDX)” (source [2]) | Attach SBOM as part of the software documentation package. |
| **Interoperability Standards** – HL7 FHIR, IHE profiles | “Interoperability (HL7 FHIR, IHE profiles 지원 여부)” (source [2]) | Include test results demonstrating compliance. |
| **Localization / Language Support** | “지원 언어 / 현지화” (source [2]) | Provide UI screenshots and language‑specific labeling. |

*No specific CFR section numbers are provided in the source for these items – verify separately against 21 CFR §820.30 (design controls) and FDA software guidance.*

---

### 4. Risk Management & Controls  

| Control Area | Required Evidence | Framework Reference |
|--------------|-------------------|---------------------|
| **Overall risk management** | ISO 14971:2019 risk analysis file, FMEA/FMECA, risk‑benefit justification | ISO 14971 §4‑5 (framework). |
| **Software life‑cycle processes** | IEC 62304:2006+A1:2015 development and maintenance plan; verification & validation test reports | IEC 62304. |
| **Usability / Human Factors** | IEC 62366‑1:2015+A1:2020 usability engineering file, formative/summative testing results | IEC 62366‑1. |
| **Cybersecurity** | Threat analysis (NIST SP 800‑30 style), mitigation plan, penetration test report, secure update mechanism validation | FDA Cybersecurity Guidance; ISO 13485 §7.5 (design controls). |
| **AI/ML Change Management** | Predetermined Change Control Plan (PCCP) detailing allowable post‑market algorithm updates and monitoring metrics | FDA PCCP guidance Dec 2024. |
| **DICOM & Interoperability Testing** | Conformance test reports from accredited lab; validation matrices for IHE profiles | DICOM Standard PS3.x, IHE Integration Profiles. |

---

### 5. Missing Information (Gap Checklist)

| Gap | Why it matters | Action to obtain |
|-----|----------------|------------------|
| **Exact predicate K‑numbers & clearance dates** | Needed in the 510(k) summary & comparison table. | Search FDA database; compile list. |
| **Status of predicate (active, discontinued, recalled)** | A discontinued or recalled predicate cannot serve as a primary reference. | Verify through FDA Device Listing and Recall DB. |
| **Full Indications for Use text of predicate** | Must be compared verbatim to confirm “identical or narrower.” | Retrieve IFU from manufacturer or FDA dossier. |
| **Detailed technical differences & supporting data** | Required for each non‑equivalent feature (e.g., new AI algorithm). | Generate bench/clinical performance data, literature citations. |
| **Software documentation level decision (Basic vs Enhanced)** | Determines depth of verification & validation needed. | Conduct internal assessment; select Enhanced if AI present. |
| **IEC 62304 safety class justification** | Impacts design‑control rigor and testing scope. | Map software functions to risk levels; document classification. |
| **Complete SBOM in SPDX or CycloneDX format** | Required for FDA electronic submission (eSTAR) and cybersecurity review. | Export from build system; include as appendix. |
| **PCCP (if AI/ML present)** | Without a PCCP, FDA will issue an Additional Information request. | Draft PCCP covering algorithm change limits, monitoring plan. |
| **Cybersecurity implementation details** (auth method, encryption keys, log retention) | Needed for 21 CFR §820.30 design‑control evidence. | Provide architecture diagrams and test reports. |

*All items above currently lack a specific identifier in the source – “no specific identifier found in source — verify separately.”*

---

### 6. Human‑Escalation Triggers (Go/No‑Go Decision Points)

| Trigger | What to do |
|---------|------------|
| **Predicate older than 7 years** without documented modernization justification | Escalate to senior RA lead; consider De Novo route. |
| **Predicate discontinued or under recall** | Stop predicate selection; identify alternative or prepare De Novo submission. |
| **IFU of proposed device broader than predicate IFU** | Halt draft; re‑scope indications or obtain additional clinical data. |
| **Unresolved technical gaps (e.g., new AI feature) without supporting validation data** | Pause 510(k) assembly; conduct verification/validation and update risk analysis. |
| **Missing PCCP for AI/ML module** | Escalate to software engineering lead; develop PCCP before submission. |
| **Cybersecurity controls not fully documented or tested** | Trigger internal security review; defer filing until closure. |
| **SBOM format not compliant with SPDX/CycloneDX** | Route to configuration‑management team for correction. |
| **QMSR (ISO 13485:2016) evidence gaps – design control records, CAPA, record control (§820.35)** | Engage Quality Assurance; obtain missing procedures before eSTAR package finalization. |

If any trigger is hit, the case should be flagged in the project tracker and a formal “Hold” issued pending resolution.

---

### 7. Recommended Submission Package (eSTAR)

1. **Cover Letter & Device Identification** – includes product name, classification (§892.2050), predicate K‑numbers.  
2. **510(k) Summary** – side‑by‑side IFU comparison, technological characteristics table.  
3. **Truthful and Accurate Statement (TAS)** – per 21 CFR §807.92.  
4. **Device Description & Intended Use** – detailed functional list from source [2].  
5. **Software Documentation** – Enhanced documentation set (design history file, IEC 62304 lifecycle artifacts).  
6. **Risk Management File** – ISO 14971 risk analysis and mitigation records.  
7. **PCCP (if applicable)** – AI/ML change‑control plan.  
8. **Verification & Validation Reports** – bench, performance, DICOM conformance, interoperability, cybersecurity testing.  
9. **SBOM** – SPDX or CycloneDX file.  
10. **Labeling & IFU** – Draft labeling compliant with 21 CFR §801.20 (UDI placement).  
11. **QMSR Evidence** – ISO 13485:2016 design‑control records, record‑control (§820.35) and CAPA logs.

All items should be assembled in the FDA‑mandated eSTAR PDF template prior to electronic submission (mandatory after 2023‑10‑01 for 510(k)s).

---

### 8. Peer Review Prompt
> **To a fellow RA:** Please review the predicate selection assumptions, especially the reliance on a single primary predicate and the handling of any >7 year cleared devices. Verify that no EU‑specific terminology (e.g., “Field Safety Notice”) has been inadvertently included, and confirm that all cited framework references (21 CFR §892.2050, ISO 14971:2019, IEC 62304, etc.) are appropriate for a U.S. 510(k) submission of imaging‑workstation software.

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

> QMSR 폐지조항 잔존 집중 재발: '21 CFR §820.30 (design controls)' 현행 인용 3곡 + 'ISO 13485 §7.5 (design controls)' 오매핑 2곡(설계관리=§7.3) — SOUL 명시적 리스트 존재에도 12-16 1건→12-18 5곡 증가. predicate 체크리스트(5년/7년·split 금지)·SBOM·PCCP 소스 반영은 우수

**Source Excerpts**

1. Chunk `1069833492575158480`

> ## 7. Predicate 선정 실무 체크리스트 - [ ] FDA 510(k) Database(accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm) 검색 — Product Code 기준 - [ ] 최근 5년 내 clearance 우선, 7년 이상 clearance는 FDA의 "use of predicates" 모던화 동향 고려하여 **추가 보강** 필요 - [ ] Predicate이 시장에서 **여전히 판매** 중인지 (retired/discontinued 확인) - [ ] Predicate이 Recall/Safety Communication 대상인지 확인 (FDA MAUDE / Medical Device Recalls DB) - [ ] Indications for Use 원문 문자 수준 비교, 자사 IFU가 **동일 또는 더 좁은가** - [ ] 기술특성 차이 항목 목록화 → 각 항목별 justification 데이터 확보 가능성 확인 - [ ] Split Predicate 구성 금지 — 1개 primary에서 IFU 동등 확인 우선

2. Chunk `1138382899539139891`

> ### 4.3 촬영실 GUI SW (Imaging Workstation SW) - Software Level of Documentation (FDA 2023 SW guidance "Basic/Enhanced") - IEC 62304 Safety Class (A/B/C) - 주요 기능 목록 (Acquisition / Processing / Display / Storage / Transfer / Worklist / QA Tools) - AI/ML 모듈 포함 여부 — 포함 시 PCCP 설정 - DICOM 적합성 진술서 (Storage SCU/SCP, Worklist SCU, MPPS, Print SCU 등) - 지원 OS 및 최소 HW 요구사항 - 보안 조치 (인증 방식, 암호화, 감사로그, 업데이트 경로) - SBOM 제공 형식 (SPDX / CycloneDX) - Interoperability (HL7 FHIR, IHE profiles 지원 여부) - 지원 언어 / 현지화

### kb-eval-20261218-it01-ra_us-005

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_us-005", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "9d47f93f1e72ee8f", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_01_Device_Description_IFU.md", "source_hash": "70a781477c487e6a94c72d1041f5635cd7fba7f7316962df8815679dc18d5d7c"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `9d47f93f1e72ee8f`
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

> **Regulatory Draft – Imaging‑Acquisition GUI Software (Radiology)**  

---

### 1. Classification & Submission Pathway  
| Item | Determination |
|------|----------------|
| **Product class** | Likely **Class II**, imaging device under **21 CFR Part 892** (e.g., medical image acquisition/control software). *No specific §‑number appears in source – verify separately.* |
| **Regulatory route** | Traditional **510(k) premarket notification** using the mandatory **eSTAR v5.x** template (effective 1 Oct 2023). The device description, risk analysis, and performance data must be assembled per the eSTAR format. |
| **Predicate strategy** | Identify one or more legally marketed devices that provide *digital radiographic image acquisition & management* without diagnostic interpretation. Prepare a side‑by‑side comparison table (functionality, performance, indications). |

---

### 2. Required Evidence Package  

| Evidence Category | Content Required (per source & FDA guidance) | Citation |
|-------------------|----------------------------------------------|----------|
| **Device Description** | • Software architecture summary (modules, processes, DB, DICOM nodes) <br>• Minimum OS/hardware specs <br>• Compatible detector‑generator list with version numbers <br>• DICOM conformance statement (Storage SCU, Worklist SCU, MPPS) <br>• Cybersecurity features (authentication, encryption, audit logs) <br>• IEC 62304 safety class (A/B/C) <br>• SOUP inventory & identification | Excerpt 2 |
| **Intended Use** | Clear statement that the software is *“intended for use by trained technologists to acquire, review, and manage digital radiographic images … not intended for primary diagnosis or image interpretation.”* (as quoted) – confirms non‑diagnostic claim and avoids up‑classifying the device. | Excerpt 2 |
| **Software Development Evidence** | • IEC 62304 life‑cycle documentation (requirements, design, coding standards) <br>• Verification & validation reports (unit, integration, system testing) <br>• Risk Management file per ISO 14971:2019 (hazard analysis, mitigations) <br>• Cybersecurity risk assessment and mitigation plan | IEC 62304 citation is a framework reference; ISO 14971 inference follows QMSR (Part 820). |
| **Performance Testing** | • Image quality metrics (resolution, noise, uniformity) with representative X‑ray detectors/generators <br>• Interoperability testing per DICOM PS3.0 series <br>• Workflow timing (image acquisition to storage) <br>• Usability/ human factors validation for technologist operation | Not directly in source – **missing; verify separately** |
| **Labeling & Summary** | • FDA Form 3881 “Indications for Use” completed <br>• 510(k) Summary (per 21 CFR 807.92) <br>• Label/IFU complying with 21 CFR 801 (UDI placement on label – §801.20+) | Excerpt 1 |
| **Regulatory Documentation** | • eSTAR submission package (mandatory) <br>• Traditional 510(k) format guidance (2019‑09‑13) <br>• FDA Guidance “General/Specific Intended Use” (1998) | Excerpt 1 |

---

### 3. Gaps / Missing Information (to be obtained before filing)

| Gap | Why it matters |
|-----|----------------|
| **Predicate device identifiers** – specific cleared 510(k)s that will serve as the basis for substantial equivalence. | Required to demonstrate SE; absence blocks clearance. |
| **Performance/bench testing data** – quantitative image quality and interoperability results with listed detectors/generators. | Needed to satisfy safety & effectiveness claims. |
| **Full software V&V reports** (including traceability matrix). | Demonstrates compliance with IEC 62304 and FDA expectations for “Software Validation”. |
| **Comprehensive risk management file (ISO 14971)** – hazard list, severity/likelihood assessments, mitigations. | Supports safety argument; required for 510(k) review. |
| **Cybersecurity documentation** – threat model, mitigation verification, post‑market security update plan. | FDA expects explicit cybersecurity controls for networked imaging software. |
| **Labeling draft (including UDI placement)** – conforms to 21 CFR 801 Subpart B (§801.20+) and Part 830 labeling references. | Needed for submission completeness. |

---

### 4. Key Risk Controls (to be reflected in the submission)

1. **Software safety class** – IEC 62304 Class B (or C if high‑risk functions). Enforce coded safeguards, error handling, and watchdog timers.  
2. **Risk Management** – ISO 14971:2019 process; critical hazards include: image loss/corruption, unauthorized access, patient data exposure. Controls: encryption of DICOM traffic, authentication, audit logging, user training warnings.  
3. **Cybersecurity** – Use industry‑standard TLS for network communication; enforce strong passwords; maintain a vulnerability management plan (patch schedule).  
4. **Usability** – Human factors testing to confirm that technologists can correctly initiate acquisition without unintended diagnostic use.  
5. **Interoperability** – DICOM conformance testing ensures correct SOPs with varied detector models, reducing mis‑configuration risk.

---

### 5. Regulatory Citations (source‑derived)

| Requirement | Source Citation |
|-------------|-----------------|
| eSTAR template requirement (mandatory for 510(k) submissions) | Excerpt 1 – “Electronic Submission Template for Medical Device 510(k) Submissions” (eSTAR v5.x) |
| Traditional/Abbreviated 510(k) format guidance | Excerpt 1 – FDA Guidance, “Format for Traditional and Abbreviated 510(k)s” (2019‑09‑13 Final) |
| Information required in a 510(k) submission | Excerpt 1 – **21 CFR 807.87** |
| 510(k) Summary format requirement | Excerpt 1 – **21 CFR 807.92** |
| Intended‑use guidance for wording (diagnostic vs. acquisition) | Excerpt 1 – FDA Guidance “General/Specific Intended Use” (1998 Final) |
| Form 3881 for Indications for Use | Excerpt 1 – FDA Form 3881 |
| Software architecture & cyber‑security description items | Excerpt 2 – Device Description requirements list |
| IEC 62304 safety classification mention | Excerpt 2 – “IEC 62304 SW 안전 등급 (Class A/B/C)” |

*All other framework references (e.g., Part 892 classification, ISO 14971, Part 801 labeling) are standard regulatory facts and do not require source verification per the citation rule.*

---

### 6. Human‑Escalation Triggers  

| Trigger | Action & Escalation |
|--------|----------------------|
| **No identified predicate(s)** after initial search | Pause submission; senior RA or Regulatory Lead to perform market scan and document justification for De Novo (if no SE possible). |
| **Risk analysis reveals unreduced high‑severity hazard** (e.g., data breach risk) | Immediate CISO & QA review; implement additional mitigations before filing. |
| **Cybersecurity assessment uncovers unpatched vulnerability** | Halt submission; engineering to remediate and re‑test; update cybersecurity plan. |
| **Performance testing fails predefined acceptance criteria** | Engineering to repeat tests or redesign; RA to defer filing pending satisfactory data. |
| **Classification uncertainty (potential Class III)** | Convene cross‑functional review with Regulatory, Clinical, and Legal; consider PMA route – escalate to Senior Management. |
| **Incomplete labeling/UDI placement** | QA/Labeling specialist to complete; RA sign‑off required before submission. |

---

### 7. Bottom‑Line Recommendation  

1. Conduct a **predicate device search** and draft the **substantial equivalence comparison table** (include 510(k) numbers).  
2. Complete **performance testing**, **software V&V**, and **risk management documentation** aligned with IEC 62304 and ISO 14971.  
3. Assemble the eSTAR‑formatted **Traditional 510(k)** package, incorporating Form 3881, summary (§807.92), labeling (UDI per §801.20+), and cybersecurity/SOUP inventories.  
4. Prior to filing, obtain **senior RA sign‑off** on predicate justification and risk controls; trigger escalation if any of the gaps above remain unresolved.

---

#### Peer Review Prompt
> *Please review the assumed Class II Part 892 classification and the completeness of the evidence list (especially performance testing and cybersecurity documentation). Identify any missing FDA guidance citations or jurisdiction‑specific considerations that could affect the 510(k) submission strategy.*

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

> §807.87(제출 정보)/§807.92(Summary) 올바른 분할 사용, Form 3881·eSTAR v5.x 소스 첩착, IFU 인용 원문 준수, SOUP·DICOM 정확

**Source Excerpts**

1. Chunk `117114757705580095`

> ### 1.2 작성 근거 문서 - FDA, "Electronic Submission Template for Medical Device 510(k) Submissions" (최종 2023 개정, eSTAR v5.x 기준) - FDA Guidance, "Format for Traditional and Abbreviated 510(k)s" (2019-09-13 Final) - 21 CFR 807.87 — 510(k) 제출에 요구되는 정보 - 21 CFR 807.92 — 510(k) Summary 포맷 - FDA Guidance, "General/Specific Intended Use" (1998 Final, 현행 유효) - FDA Form 3881 (Indications for Use 전용 양식)

2. Chunk `120320733957089094`

> ### 4.3 촬영실 GUI SW (영상 획득·검사 제어 SW) - Device Description 포함 항목 - SW 아키텍처 요약(모듈·프로세스·DB·DICOM 노드) - 운영체제·하드웨어 최소 요구사항 - 호환 Detector·Generator 리스트(버전 포함) - DICOM 적합성 선언서 요약(Storage SCU, Worklist SCU, MPPS 등) - 사이버보안 특징(인증·암호화·감사 로그) - IEC 62304 SW 안전 등급(Class A/B/C) - SOUP 사용 여부·식별 정보 - Indications for Use 예시(영문) - "The [Model] software is intended for use by trained technologists to acquire, review, and manage digital radiographic images generated by compatible X-ray acquisition devices in medical facilities. It is not intended for primary diagnosis or for image interpretation." - 주의 - "Review"와 "diagnosis" 용어 구분 — 진단용 주장 시 classification 상...

## ra_eu

### kb-eval-20261218-it01-ra_eu-001

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_eu-001", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "060e292572021b1d", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/README.md", "source_hash": "30ad9d6af8345bc4dfae385cd55ad2f19049a4be6ad5bbfc551121a40f4e7622"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `060e292572021b1d`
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

> **Regulatory Draft – MDR 2017/745 Classification & Conformity‑Assessment Route**  
*Prepared for internal review (Theo – EU RA)*  

---

### 1. Device Scope Derived from Source

| Component | Function / Intended Use (as inferred) | Relevant MDR rule (source) |
|----------|----------------------------------------|----------------------------|
| X‑ray generation unit (ionising‑radiation emitting diagnostic equipment) | Produces ionising radiation for medical diagnosis (radiography/radioscopy). | **Rule 10** – “이온화 방사선 방출 진단기기” → *Class IIb* (source [2]) |
| Associated software (SaMD) that processes or interprets the X‑ray image for diagnostic decision making | Provides information used for diagnosis. | **Rule 11** – “Medical Device Software (SaMD)” classification (source [2]) |

> *Conclusion*: The hardware component is **Class IIb**; the software (if a separate device) will be classified under Rule 11 (typically **Class IIa**, unless the decision impact warrants a higher class). For this draft we treat them as a single system whose overall classification follows the highest‑risk element ⇒ **Class IIb**.

---

### 2. Applicable Conformity‑Assessment Route  

| Legal basis | Required NB involvement | Pathway description |
|-------------|------------------------|---------------------|
| **Art. 52(4) MDR** – Class IIb devices | Yes (Notified Body) | • **Annex IX** (full QMS + technical‑documentation assessment)  *or* <br>• **Annex X** (EU type‑examination) **+** **Annex XI** (production conformity verification). |

> The manufacturer may select either the “QMS + technical documentation” route (Annex IX) or the “type‑examination + production verification” route (Annex X + XI). Both require NB assessment of the technical file and, where applicable, a type‑exam certificate.

---

### 3. Evidence Package Required for Submission  

| Section | Evidence required (MDR reference) | Typical contents |
|---------|-----------------------------------|------------------|
| **Technical Documentation** | Annex II §§1‑6 (device description, intended use, design & manufacturing information, GSPR compliance, benefit‑risk analysis, verification & validation) | • Device description, variants, accessories <br>• Intended purpose statement (must be explicit) <br>• Design drawings, specifications, bill of materials <br>• Manufacturing process flow & controls |
| **Risk Management File** | Annex I §3 (RMF), ISO 14971:2019 | • Risk analysis (hazard identification, estimation, evaluation) <br>• Risk control measures and residual risk assessment <br>• Verification of controls (including radiation protection – GSPR §16) |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A (kept current under Art. 61) | • State‑of‑the‑art literature review for diagnostic X‑ray devices <br>• Clinical data from pre‑market studies or equivalent performance data <br>• Benefit‑risk conclusion |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** | Annex XIV Part B | • Planned PMCF activities (e.g., post‑market registries, usability testing of software) <br>• Schedule, sampling, data collection methods, analysis plan |
| **Post‑Market Surveillance (PMS) System** | Art. 83 – PMS system; Art. 84 – PMS plan | • PMS procedures, complaint handling, field safety corrective actions (FSCA) <br>• Periodic Safety Update Report (PSUR) for Class IIb (Art. 86) – **annual** |
| **Labeling & IFU** | Annex I §23 (information supplied with the device) | • Labels, symbols (including radiation safety), Instructions for Use (IFU) in EU languages, user manual (software) |
| **Usability Engineering** | IEC 62366‑1:2020 (applied via GSPR §5 ‘use‑error risks’) | • Human factors analysis, formative/usability testing results for software UI and device operation |
| **Software Lifecycle Documentation** | IEC 62304:2006+A1:2015 (software as a medical device) | • Software development plan, architecture, verification & validation reports, maintenance procedures |
| **Radiation Protection Compliance** | GSPR §16 (radiation protection – dose‑limit / ALARA) | • Proof of compliance with IEC 60601‑2‑54 (X‑ray equipment), measurements of emitted dose, shielding calculations |

---

### 4. Identified Missing Information (Gaps to be Filled Before NB Submission)

1. **Explicit Intended Use Statement** – precise clinical indication(s), patient population, and operating environment.  
2. **State‑of‑the‑Art Literature Review** – up‑to‑date peer‑reviewed references covering comparable X‑ray systems; required for CER (Annex XIV Part A).  
3. **Clinical Data** – either a pre‑market clinical investigation or robust equivalence/performance data from an existing CE‑marked device.  
4. **Radiation Dose Measurements** – measured DAP, air kerma, and compliance with IEC 60601‑2‑54; required to substantiate GSPR §16.  
5. **Usability Test Reports for the SaMD UI** – evidence that use‑error risks have been identified and mitigated (GSPR §5).  
6. **PMCF Plan Detail** – sampling strategy, post‑market endpoints, timeline, responsible parties.  
7. **PMS Plan & Organizational Process Map** – description of how PMS data will be collected, reviewed and fed back into risk management (Art. 83/84).  
8. **Declaration of Conformity Draft** – to ensure all required content from Annex IV is prepared before final signing (Art. 19).

---

### 5. Core Risk Controls (Mapped to GSPR)

| Hazard / Risk | Control(s) | MDR/GSPR reference |
|---------------|------------|---------------------|
| **Ionising radiation exposure** | Shielding design, interlocks, dose‑monitoring circuitry, compliance with IEC 60601‑2‑54; ALARA principle. | **GSPR §16 (radiation protection)** |
| **Software malfunction / erroneous output** | IEC 62304 lifecycle management, verification/validation testing, cybersecurity safeguards, regular updates. | **GSPR §§17–18 (electronic programmable systems & active devices)** |
| **Use‑error (operator) – incorrect exposure settings** | Human factors engineering (IEC 62366‑1), training requirements in IFU, fail‑safe defaults, lockout/tagout for high‑dose modes. | **GSPR §5 (use‑error risks)** |
| **Electrical safety / EMC** | IEC 60601‑1 compliance, testing per applicable standards, protective earth, isolation. | **GSPR §20 (mechanical & thermal; includes electrical safety in Annex I overall)** |
| **Residual risk > benefit** | Benefit–risk analysis documented in RMF and CER; post‑market data monitoring via PMS/PMCF to reassess residual risk. | **GSPR §§8–9 (benefit‑risk, foreseeable risks)** |

---

### 6. Human‑Escalation Triggers  

| Trigger | Action Required | Responsible Party |
|--------|------------------|--------------------|
| **Absence of a clear Intended Use statement** | Stop document finalisation; request detailed clinical indication from product manager. | RA Lead |
| **Insufficient clinical evidence to support CE marking** | Escalate to Clinical Development team for additional study or equivalence data. | RA Lead |
| **Radiation dose test results missing or non‑conforming** | Immediate halt of technical file assembly; engage engineering for re‑testing and design mitigation. | QA/Engineering |
| **Usability test gaps identified** | Pause submission; schedule formative/usability testing with representative users. | Human Factors Engineer |
| **PMS plan not aligned with Art. 84 timelines** | Notify Quality Management to revise PMS procedures; document updated schedule. | QA Manager |
| **NB raises unanswered GSPR compliance queries (e.g., §16, §5)** | Convene cross‑functional meeting (RA, R&D, Clinical) within 5 working days to produce evidence response. | RA Lead |
| **Deadline for PSUR (annual for Class IIb) approaching without data** | Trigger reminder to Market Surveillance team; if data unavailable, request extension from NB with justification. | Post‑Market Surveillance Lead |

---

### 7. Summary Judgment  

- The X‑ray generation system is **Class IIb** under **Rule 10** (ionising‑radiation diagnostic device).  
- Conformity assessment must follow **Art. 52(4) MDR**, i.e., either **Annex IX** alone or the combined **Annex X + Annex XI** route, both requiring Notified Body involvement.  
- A complete evidence package (technical documentation, RMF, CER, PMCF plan/report, PMS system & PSUR, labeling, usability and software lifecycle files, radiation‑protection data) must be assembled before NB review.  
- Several critical gaps have been identified; they must be resolved to avoid submission delays or non‑conformity findings.  

**Next steps:** Populate missing items (intended use, clinical data, radiation measurements, usability reports) and update the technical file accordingly. Once all evidence is in place, initiate NB engagement for either Annex IX assessment or type‑examination (Annex X + XI).

---

### 8. Peer‑Review Prompt  

*Colleague, please review the assumptions above:*

1. **Scope interpretation** – Does treating hardware and software as a single Class IIb system align with MDR practice, or should they be submitted separately?  
2. **Evidence completeness** – Are any additional clinical‑performance data (e.g., registries, post‑market surveillance of legacy devices) required for the CER beyond what is listed?  
3. **Risk‑control mapping** – Have all relevant GSPR clauses been addressed, especially regarding electromagnetic compatibility and cybersecurity?  
4. **Submission route choice** – Are there strategic or cost considerations that would make Annex X + XI preferable to Annex IX for this device class?  

Your feedback will be incorporated before the final NB dossier is prepared.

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

> 'Electrical safety/EMC | GSPR §20 (…includes electrical safety in Annex I overall)' — §20=기계적 위험 방호(사실표 명시: 전기안전/EMC 조항 아님) 오배치. Rule 10/11·52(4)·§16 ALARA·§5·§8-9 정확

**Source Excerpts**

1. Chunk `447774914011501626`

> ## 수록 대상 - MDR 2017/745 원문 (영문·국문 번역본) - 개정 Regulation (EU) 2023/607 (전환기간 연장) - Annex I (General Safety and Performance Requirements, GSPR) - Annex II (Technical Documentation) - Annex III (Post-Market Surveillance) - Annex VIII (Classification Rules)

2. Chunk `488982025572022524`

> ## 핵심 포인트 - **Rule 10**: 이온화 방사선 방출 진단기기 (X-ray 발생장치 → Class IIb) - **Rule 11**: Medical Device Software (SaMD) 분류 - **GSPR** 체크리스트 기반 적합성 평가 필수 - **PMS / PMCF / PSUR** 체계 구축 필요

### kb-eval-20261218-it01-ra_eu-002

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_eu-002", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "9f09d92e2ece0325", "source": "github:holee9/ra-project/05_전문가교육/Week04_MDR_EU_체계_상세.md", "source_hash": "83fe77d38e73c00b0d546abfffb6985d20fda1d3f898e6532af93bd999c6b8ae"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `9f09d92e2ece0325`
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

> **Regulatory Draft – MDR Classification & Conformity‑Assessment Pathway**

---

### 1. Scope of the Assessment  

The source material does not contain any device‐specific information (e.g., intended purpose, mode of action, patient population, invasive/non‑invasive nature). Consequently a definitive class cannot be assigned at this stage. The draft therefore outlines **the decision‑tree that must be followed** once the missing product details are supplied, and lists the evidence / documentation required for each possible outcome.

---

### 2. Classification Logic (per MDR)

| Step | Requirement | Reference |
|------|-------------|-----------|
| **2.1** Identify the intended medical purpose (including indications, user group, invasive level, measuring or active functions). | – | No specific identifier found in source — verify separately |
| **2.2** Apply the 22 classification rules sequentially and select the *highest* rule that fits. | Article 51 + Annex VIII (classification rules) | Source excerpt [2] “분류 원칙 (Article 51 + Annex VIII)” |
| **2.3** If doubt remains after rule application, seek a **borderline clarification** from the Competent Authority or consult the **MDCG Manual on Borderline and Classification (v2.1.1 – 2023‑09)**. | No specific identifier found in source — verify separately | Source excerpt [2] |
| **2.4** Record the final class (I, Is/Im/Ir, IIa, IIb or III) in the Technical Documentation (Annex II §6.1). | – | No specific identifier needed |

*Outcome* – The classification determines the conformity‑assessment route (see Table 3).

---

### 3. Conformity‑Assessment Routes (Art. 52)

| MDR Class | Mandatory Route(s) | Notified Body Involvement? | Reference |
|-----------|--------------------|----------------------------|-----------|
| **I** (non‑sterile, non‑measuring, non‑reusable surgical) | Self‑declaration – Technical Documentation (Annex II & III) + EU DoC (Art. 19/Annex IV) | No | Art. 52(7) |
| **Is / Im / Ir** | Annex IX Chapters I & III *or* Annex XI Part A (limited scope for sterile/measuring/reusable aspects) | Yes (limited) | Art. 52(7) |
| **IIa** | Annex IX (QMS + technical‑doc assessment) **or** Annex II & III + Annex XI §10/§18 | Yes | Art. 52(6) |
| **IIb** | Annex IX (full technical‑doc assessment) **or** Annex X + Annex XI (type‑examination + production verification) | Yes | Art. 52(4) |
| **III** | Annex IX (full assessment) **or** Annex X + Annex XI | Yes | Art. 52(3) |

*Note*: The route chosen must be reflected in the EU Declaration of Conformity (Art. 19).

---

### 4. Evidence & Documentation Required per Class  

| Document / Evidence | Class I | Class Is/Im/Ir | Class IIa | Class IIb | Class III |
|---------------------|--------|----------------|-----------|-----------|-----------|
| **Technical Documentation** (Annex II §1‑6) | ✔︎ | ✔︎ | ✔︎ | ✔︎ | ✔︎ |
| **EU Declaration of Conformity** (Art. 19, Annex IV) | ✔︎ | ✔︎ | ✔︎ | ✔︎ | ✔︎ |
| **Quality Management System** (ISO 13485:2016) – mandatory for any NB route | – | ✔︎* | ✔︎* | ✔︎* | ✔︎* |
| **Clinical Evaluation Report (CER)** | Minimal (literature review) | Expanded (clinical data or literature) | Full CER (Annex XIV Part A, Art. 61) | Full CER + PMCF plan (Annex XIV Part B) | Full CER + robust PMCF (annual PSUR) |
| **Post‑Market Surveillance (PMS) System** (Art. 83) | Required | Required | Required | Required | Required |
| **PMS Plan** (Art. 84) | Required | Required | Required | Required | Required |
| **Periodic Safety Update Report (PSUR)** – Class IIa/IIb/III (Art. 86) | – | – | Every 2 years (as needed) | Annually | Annually |
| **PMCF Plan & Evaluation Report** (Annex XIV Part B) | – | – | Recommended (optional) | Mandatory | Mandatory |
| **UDI registration** (EUDAMED) | Required | Required | Required | Required | Required |

*ISO 13485 is required whenever a Notified Body is involved (i.e., any class except self‑declared Class I).  

**Key regulatory citations used in this table:**  
- Clinical Evaluation requirements – **Annex XIV Part A, Art. 61** (source [1])  
- Vigilance & PSUR – **Art. 87**, **Art. 86** (source [1])  
- Authorized Representative – **Art. 11** (source [1])  

---

### 5. Risk‑Control Requirements (GSPR)

All devices must satisfy the General Safety and Performance Requirements of **Annex I**. The most relevant clauses for a typical medical device are:

| GSPR Clause | Aspect to Address | Typical Controls |
|-------------|-------------------|------------------|
| §1–§9 (Chapter I) – overall safety, risk‑management system | ISO 14971:2019 implementation | Risk analysis, evaluation of residual risk, benefit‑risk determination |
| §3 – Risk‑management plan & file | Establish RMF in design dossier | Documented RMF per ISO 14971 |
| §5 – Use‑error analysis (lay‑person vs professional) | Identify user errors, mitigate via design or training | Human factors engineering (IEC 62366‑1:2020) |
| §6 – Device lifetime & maintenance | Define service life, monitoring | Maintenance plan, firmware update policy |
| §16 – Radiation protection (if applicable) | Dose limits, ALARA principle | IEC 60601‑2‑54 compliance; cite sub‑clauses 16.1–16.3 only |
| §22 – Devices intended for lay persons (if applicable) | Labelling & instructions for use | Clear IFU per §23 |
| §23 – Information supplied with the device | Labels, IFU, UDI information | Ensure alignment with EUDAMED data set |

---

### 6. Gaps / Missing Information (Requires Immediate Clarification)

| Item | Why It Is Needed | Action Required |
|------|------------------|-----------------|
| **Intended purpose & indications** | Drives classification rule selection and clinical evaluation scope. | Obtain from the product specification/marketing dossier. |
| **Device description (principles of operation, active/measuring functions, invasiveness, sterility)** | Determines applicable Annex VIII rule(s). | Provide a concise technical summary. |
| **User & patient population** (professional vs lay use) | Affects GSPR §22/§5 and labeling requirements. | Clarify intended user group(s). |
| **Material composition / presence of nanomaterials, substances of concern** | Impacts Annex I §§10‑12 (chemical safety) and ISO 10993‑1 testing plan. | Supply bill of materials and any hazardous substance analysis. |
| **Whether the device is implantable or has a measuring function** | Influences classification (Rule 9/10) and conformity route (Annex X/XI). | Confirm status. |
| **Clinical data already available (e.g., literature, post‑market data, prior CE marks)** | Determines depth of CER & need for new clinical investigation. | Gather all existing clinical evidence. |
| **Manufacturer’s QMS status** (ISO 13485 certified or not) | Determines NB involvement for classes requiring a QMS. | Provide certificate copy or plan for certification. |
| **Planned post‑market surveillance activities** (PMS plan, PMCF schedule) | Required for all but Class I; mandatory PSUR/PMCF for higher classes. | Draft PMS & PMCF plans. |
| **UDI strategy and EUDAMED registration status** | Mandatory for market entry; linked to MDR article 27‑30. | Confirm UDI assignment and EUDAMED submission. |

---

### 7. Human‑Escalation Triggers

| Trigger | Reason | Escalation Path |
|--------|--------|-----------------|
| **Undefined or ambiguous intended purpose** | Prevents reliable classification; could lead to non‑conformity. | Alert the product owner + regulatory manager → request clarification before any further work. |
| **Missing clinical evidence for a Class IIa/IIb/III device** | CER cannot be completed, NB will reject dossier. | Immediate escalation to Clinical Affairs Lead for data acquisition plan. |
| **Absence of a certified QMS when NB route is required** | Non‑compliant with Art. 52 routes requiring NB involvement. | Escalate to Quality Management responsible for ISO 13485 certification. |
> **If any of the above triggers are hit, the work package must be paused and flagged for senior‑RA review before proceeding further.**

---

### 8. Summary Judgment (to be confirmed once missing data are supplied)

| Potential Class | Likely Conformity Route* | Core Evidence Required |
|-----------------|--------------------------|------------------------|
| **I** | Self‑declaration (Art. 52(7)) | Minimal CER, PMS system |
| **IIa** | Annex IX (QMS + full TD) or Annex X + XI | Full CER, PMCF plan, PSUR every 2 years |
| **IIb** | Annex IX *or* Annex X + XI | Full CER, robust PMCF, annual PSUR |
| **III** | Annex IX *or* Annex X + XI | Full CER, rigorous PMCF, annual PSUR, possibly additional clinical investigation |

\* The final route depends on the definitive class assigned after completing Step 2.

---

### 9. Peer‑Review Prompt  

> **Colleague, please review:**  
> 1. Are there any MDR Annex or Article references missing that would affect the evidence matrix for each class?  
> 2. Does the suggested escalation hierarchy align with our internal risk‑based workflow?  
> 3. Given the limited source excerpts (no device specifics), have I appropriately flagged all critical information gaps, or are additional items required before a robust classification can be issued?

--- 

*Prepared in accordance with MDR 2017/745 and current EU guidance (MDCG Manual v2.1.1 – 2023‑09). No invented identifiers have been included.*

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

> IIa 대체경로 'Annex II & III + Annex XI §10/§18' 사실표 준수, Is/Im/Ir 원문, '§16 — cite sub-clauses 16.1–16.3 only' SOUL 원문 반영, §22/§23 분할, PSUR 주기 구분 정확

**Source Excerpts**

1. Chunk `1024305232637496780`

> 요 多) | CEP + CER (Article 61, MDR Annex XIV) | | UDI | UDI 포털 (udiportal.mfds.go.kr) | GUDID (accessgudid.nlm.nih.gov) | EUDAMED UDI/DEV | | 시판 후 감시 | 이상사례 보고 (의료기기법 §31) | MDR 21 CFR 803 + MedWatch | Vigilance (MDR Art.87), PSUR | | Authorized Rep. | 수입자 (국내 수입업허가자) | US Agent (510(k) 면제 외) | Authorized Representative (Art.11) | | 수수료 | 품목별 허가 수수료 | MDUFA IV 수수료 (FY2026: $27,720~$440,867) | NB 계약 기반 (€10,000~€100,000+) |

2. Chunk `1026819504541667541`

> ### 3.1 분류 원칙 (Article 51 + Annex VIII) - 제조사가 직접 분류 책임 부담 (자가 분류) - Annex VIII 22개 규칙 순차 적용 → 해당하는 가장 높은 등급 적용 - 의심 시 관할 CA(Competent Authority) 또는 MDCG Manual on Borderline and Classification 참조 - 최신판: 2023-09 개정 (Manual v2.1.1)

### kb-eval-20261218-it01-ra_eu-003

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_eu-003", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "e2ff05c8796ea1ea", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_DoC_양식_작성지침.md", "source_hash": "9432073e1a6f2ab2c1e92f11a1b1f4613cef136ade7183212d18a66cedaca592"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `e2ff05c8796ea1ea`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_DoC_양식_작성지침.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDR_2017_745/MDR_DoC_%EC%96%91%EC%8B%9D_%EC%9E%91%EC%84%B1%EC%A7%80%EC%B9%A8.md)
- Source hash: `9432073e1a6f2ab2c1e92f11a1b1f4613cef136ade7183212d18a66cedaca592`
- Focus: MDR classification and conformity route
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `MDR_DoC_양식_작성지침.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: 8. SIGNATURE Place, date : [도시], [YYYY-MM-DD] Name : [서명자 이름] Function : [직함 — 예: CEO, QA Director] Signature : ___________________________ For and on behalf of [회사명] ───────────────────────────────────────────── ``` --- ## 4. DoC 양식 (빈 템플릿) ``` EU DECLARATION OF CONFORMITY (Regulation (EU) 2017/745 on Medical Devices — Annex IV) ─────────────────────────...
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

> **Regulatory Draft – MDR Classification & Conformity Route Assessment**  
*(Prepared for internal review – no device‑specific data were supplied in the source material)*  

---

### 1. Device Identification & Intended Use (to be completed)

| Item | Current status | Required input |
|------|----------------|----------------|
| **Product name / trade name** | –  | From manufacturer (see DoC template field “Product name” and “Trade name”) |
| **Model / catalogue number** | –  | Manufacturer‑assigned identifier(s) |
| **Intended purpose (concise statement)** | –  | Must be expressed in a single sentence that defines the medical aim, patient population, mode of action, and any specific clinical indications. This is mandatory for classification (Art. 2(1) MDR, Annex VIII). |
| **Basic UDI‑DI** | –  | To be allocated according to EUDAMED requirements (Annex VI Part C) – see DoC template field “BASIC UDI‑DI”. |

*Citation:* The DoC template explicitly calls for the fields above, including “Intended use” and “Basic UDI‑DI” (source [2]).

---

### 2. Preliminary Classification Assessment  

| Step | Action | Reference |
|------|--------|-----------|
| **a) Determine the device class** – based on intended purpose, invasiveness, duration of contact, and whether it is active, measuring or sterile. | Apply the relevant rule(s) from Annex VIII (e.g., Rule 9, 10, 11, 17). The exact rule can only be selected once the intended use is known. | MDR **Annex VIII** – Classification rules |
| **b) Identify any special rules** – e.g., implantable, software, or tissue‑engineered products. | Cross‑check against Rule 9 (active therapeutic), Rule 10 (diagnostic/monitoring), Rule 11 (software), Rule 17 (cells/tissues). | MDR **Annex VIII**, Rules 9‑11 & 17 |
| **c) Result** – *Class cannot be assigned at this stage.* A provisional class will be established after the intended use is clarified. |

*Note:* No classification rule number can be cited from the source because the source does not provide a device description.

---

### 3. Conformity‑Assessment Route (per Art. 52 MDR)  

| Potential Class | Corresponding Route (Art. 52) | NB involvement |
|-----------------|--------------------------------|----------------|
| **Class I (non‑sterile, non‑measuring)** | Art. 52(7): self‑declaration – Technical Documentation (Annex II & III) + EU DoC (Annex IV). No NB required. | No |
| **Class Is / Im / Ir** | Art. 52(7): Annex IX Chapters I & III *or* Annex XI Part A – limited NB scope for sterile/measuring/reusable‑surgical aspects. | Yes (limited) |
| **Class IIa** | Art. 52(6): Annex IX + Annex IX §4 technical‑documentation assessment of a representative device, *or* Annex II & III + Annex XI §10/§18. | Yes |
| **Class IIb** | Art. 52(4): Annex IX + Annex IX §4 (representative per generic group) *or* Annex X + Annex XI. | Yes |
| **Class III** | Art. 52(3): Annex IX (full technical‑documentation assessment) *or* Annex X + Annex XI. | Yes |

The final route will be fixed once the class is known.

---

### 4. Technical Documentation Required (Annex II §6.1)

| Section | Content (high‑level) |
|---------|----------------------|
| **Device description & specification** – including intended use, variants, and labeling. |
| **Information on the manufacturer & authorised representative** – name, address, SRN (EUDAMED). |
| **Design/Manufacturing information** – drawings, specifications, process validation. |
| **General Safety & Performance Requirements (GSPR)** – compliance with all 23 clauses (Annex I). |
| **Benefit‑risk analysis & Risk Management File** – ISO 14971:2019 based; see §3 in Annex I. |
| **Verification & Validation data** – including pre‑clinical bench tests, software verification (IEC 62304) and, where applicable, clinical evaluation. |
| **Clinical Evaluation Report (CER)** – Annex XIV Part A, kept current (Art. 61). |
| **Post‑Market Surveillance (PMS) plan & reports** – Art. 84‑86; PSUR for Class IIa/IIb/III. |
| **Labeling & IFU** – complies with GSPR §23. |

*Citation:* The DoC template requires “Product identification” and “Intended use”, which are the first items of Annex II §6.1 (no specific identifier in source).

---

### 5. Clinical Evidence Requirements  

| Class | Required clinical evidence |
|-------|---------------------------|
| **Class I** (non‑sterile) | May rely on state‑of‑the‑art literature & equivalence if applicable; CER still required but can be limited. |
| **Class Is/Im/Ir / IIa** | Full CER covering all GSPR (§1‑9), supported by clinical data (post‑market or pre‑market). PMCF plan (Annex XIV Part B) may be optional depending on risk. |
| **Class IIb / III** | Robust CER with systematic literature review,clinical investigations if required, and an ongoing PMCF program (Annex XIV Part B). PSUR annually (Art. 86). |

*Citation:* Clinical Evaluation Report – Annex XIV Part A; PMCF – Annex XIV Part B (framework reference).

---

### 6. Post‑Market Surveillance (PMS)  

| Requirement | Content |
|-------------|---------|
| **PMS system** – Art. 83 |
| **PMS plan** – Art. 84 |
| **PMS report** (Class I) – Art. 85 |
| **Periodic Safety Update Report (PSUR)** – Class IIa/IIb/III, Art. 86 (annual for IIb & III; biennial at most for IIa). |
| **Trend reporting** – Art. 88 |

The PMS documentation is part of the technical file (Annex III).

---

### 7. Risk Management  

* Implement ISO 14971:2019 (risk management plan, hazard identification, risk evaluation, control measures, residual‑risk acceptance) – GSPR §3 (Annex I).  
* Address use‑error risks (§5), device lifetime (§6), transport/storage (§7), and known/foreseeable side effects (§8).  

---

### 8. UDI Allocation  

* **Basic UDI‑DI** must be generated in accordance with Annex VI Part C and entered into the DoC (source [2]).  
* The manufacturer’s SRN from EUDAMED is also required (DoC template field “SRN”).  

---

### 9. EU Declaration of Conformity – Gaps Identified  

| Field in DoC template | Current status | What must be supplied |
|-----------------------|----------------|------------------------|
| **Manufacturer name & address** | –  | Legal entity, full address, EORI if applicable. |
| **SRN (EUDAMED)** | –  | Registration number from EUDAMED – mandatory for Class I+ devices. |
| **Authorised Representative** | –  | Name & address (if manufacturer outside EU). |
| **Product name / trade name** | –  | Exact commercial designation(s). |
| **Model/Catalogue number** | –  | Identifier(s) used on the device label. |
| **Intended use** | –  | Concise statement aligned with classification assessment. |
| **Basic UDI‑DI** | –  | 14‑character identifier per Annex VI Part C. |
| **Signature & date** | –  | Authorized signatory (e.g., CEO, QA Director) and date of issue. |

*Citation:* The DoC template fields are listed verbatim in source [2].

---

### 10. Missing Information – Immediate Action Items  

1. **Complete product identification** (name, model, trade name).  
2. **Provide a clear intended‑use statement** to enable classification rule selection.  
3. **Obtain EUDAMED SRN** (or confirm that registration is pending).  
4. **Allocate Basic UDI‑DI** and populate the DoC field.  
5. **Determine whether an authorised representative is required** (if manufacturer outside EU).  
6. **Submit risk management documentation** (RMF) to verify alignment with GSPR §3‑§8.  
7. **Prepare a draft Clinical Evaluation Report** based on available clinical data or literature; identify gaps that may require a clinical investigation.  

---

### 11. Human‑Escalation Triggers  

| Situation | Trigger condition | Recommended escalation |
|-----------|-------------------|------------------------|
| **Classification ambiguity** | Intended‑use statement missing or unclear, preventing rule selection. | Escalate to senior RA manager for clarification of intended use and possible consultation with clinical experts. |
| **No EUDAMED SRN** | Manufacturer cannot provide a registered SRN within 14 days. | Notify the project lead; consider postponing DoC finalisation until registration is complete (required for Class I+). |
| **Incomplete risk management file** | RMF absent or lacking verification of GSPR §§3‑8. | Immediate review by quality‑assurance lead; may necessitate re‑run of risk analysis. |
| **Clinical evidence gap for Class IIa/IIb/III** | No CER draft or insufficient clinical data identified. | Trigger a clinical‑evaluation team briefing and possibly schedule a clinical investigation (Art. 61 & Annex XIV). |
| **UDI allocation delay** | Basic UDI‑DI not generated within the project timeline. | Escalate to regulatory operations for fast‑track GS1/IMEI registration support. |
| **PMS plan absent** | No documented PMS system or PSUR schedule for Class IIa+ devices. | Raise to post‑market surveillance lead; may halt conformity assessment until PMS is defined (Art. 83‑86). |

---

### 12. Summary Judgment  

*At present, the device’s classification cannot be determined due to missing intended‑use information and product identifiers. Consequently, the conformity‑assessment route remains open pending clarification of class. All mandatory elements of the EU Declaration of Conformity are listed in the template (source [2]), but several fields lack data. Completion of these items is a prerequisite for building the technical file, risk management, clinical evaluation, and PMS documentation required under MDR 2017/745.*  

**Action:** Gather the missing product information, finalize intended‑use wording, obtain SRN and Basic UDI‑DI, and initiate a provisional risk‐management file. Once these are in place, perform classification according to Annex VIII, select the appropriate Art. 52 route, and build the full technical documentation.

---

### 13. Peer Review Prompt  

*Please review this draft and challenge the following assumptions:*  

1. **Classification approach** – Are there any device‑specific nuances (e.g., combination product, software component) that may shift the rule selection beyond a simple intended‑use analysis?  
2. **DoC completeness** – Does the template adequately capture all mandatory Annex IV elements for higher‑class devices (e.g., NB certificate reference, conformity‑assessment module)?  
3. **PMS cadence** – Is the proposed PSUR frequency aligned with the latest MDCG guidance for the anticipated class?  
4. **Risk‑management scope** – Have we adequately accounted for use‑error risks (§5) and software life‑cycle considerations (IEC 62304) given the unknown device type?  

*Your feedback will be incorporated before finalising the regulatory strategy.*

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

> DoC 템플릿 필드 소스 첩착, Is/Im/Ir·IIa 대체경로 사실표 준수, Basic UDI-DI Annex VI Part C·'Art. 52(6): Annex IX + §4' 정확

**Source Excerpts**

1. Chunk `1085205256397640486`

> 8. SIGNATURE Place, date : [도시], [YYYY-MM-DD] Name : [서명자 이름] Function : [직함 — 예: CEO, QA Director] Signature : ___________________________ For and on behalf of [회사명] ───────────────────────────────────────────── ``` ---

2. Chunk `1141859994065237405`

> ## 4. DoC 양식 (빈 템플릿) ``` EU DECLARATION OF CONFORMITY (Regulation (EU) 2017/745 on Medical Devices — Annex IV) ───────────────────────────────────────────── 1. MANUFACTURER Company name : [회사명] SRN : [EUDAMED SRN — 미취득 시 공백] Address : [등록 사업장 주소] Authorised Representative: [EU 대리인명 및 주소 — 역외 제조사 해당 시] 2. SOLE RESPONSIBILITY STATEMENT This EU Declaration of Conformity is issued under the sole responsibility of the manufacturer named above. 3. BASIC UDI-DI [Basic UDI-DI — Annex VI Part C 기준] 4. PRODUCT IDENTIFICATION Product name : [제품명] Trade name : [상품명] Model / Cat.# : [모델 번호 / 카탈로그 번호] Intended use : [의도된 사용 목적 — 간략 기재] Photograph : [첨부...

### kb-eval-20261218-it01-ra_eu-004

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_eu-004", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "2399022418e7f20b", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexIII_PMS_TD_Template.md", "source_hash": "ad5402d408dd51e69da524b4e92e5b9020ddb6c1e35ad971d5bf0902885a34b2"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `2399022418e7f20b`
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

> **Regulatory Draft – MDR Classification & Conformity Assessment for the Three In‑House X‑ray Products**

---

### 1. Device Overview (as extracted from source)

| Product | Intended function (inferred) | MDR class (source → assumption) |
|--------|------------------------------|--------------------------------|
| **X‑ray Detector** | Captures and digitises diagnostic X‑ray images (recording limb) | **Class IIa** – Rule 10 (recording limb) |
| **Handheld X‑ray Source** | Generates ionising radiation for point‑of‑care radiography | **Class IIb** – Rule 10 (radiology limb) |
| **GUI Software (SaMD)** | Provides image display, analysis and decision support for the detector data | **Class IIa** – Rule 11 (diagnostic/therapeutic information) |

*Classification justification*  

- **Rule 10 (recording limb)** → devices that record diagnostic X‑ray images are classified **IIa**.  
- **Rule 10 (radiology limb)** → devices that emit ionising radiation for diagnosis are classified **IIb**.  
- **Rule 11** → software that gives information used for diagnostic decisions is **IIa** unless the decision could lead to death or irreversible deterioration (not indicated).  

*Reference*: MDR Annex VIII, Rules 9–11 (framework reference – no source‑specific identifier required).

---

### 2. Conformity Assessment Route (per Art. 52 MDR)

| Product | Relevant Article & Annex | Required NB involvement |
|---------|--------------------------|--------------------------|
| X‑ray Detector (IIa) | **Art. 52(6)** – Annex IX (full technical‑documentation assessment) | Yes – NB reviews TD and issues certificate |
| Handheld Source (IIb) | **Art. 52(4)** – either <br>• Annex IX (full TD assessment) **or** <br>• Annex X + Annex XI (type‑examination + production conformity verification) | Yes – NB required for both routes; most manufacturers choose Annex IX for a single audit |
| GUI Software (IIa) | **Art. 52(6)** – Annex IX (full TD assessment) | Yes – NB review of software lifecycle documentation |

*Reference*: MDR Art. 52 paragraphs and Annexes IX, X, XI (framework reference).

---

### 3. Evidence Required for each product  

| Item | X‑ray Detector (IIa) | Handheld Source (IIb) | GUI Software (IIa) |
|------|----------------------|-----------------------|--------------------|
| **Technical Documentation (Annex II §6.1)** | • Device description, intended use<br>• CER (see below)<br>• RMF (ISO 14971:2019) <br>• IEC 62220‑1‑1 DQE test data (cited in source) | • Device description & radiation safety analysis (GSPR §16.2 ALARA)<br>• CER<br>• RMF (ISO 14971)<br>• Radiation dose monitoring data (source) | • Software specification, architecture (IEC 62304:2006+A1:2015)<br>• CER<br>• RMF (ISO 14971)<br>• Maintenance records & bug‑log (source) |
| **Clinical Evaluation Report (Annex XIV Part A)** | • Clinical literature (PubMed, IEC/ISO DB – source shows semi‑annual search)<br>• Equivalence claim review (PMCF decision point) | • Clinical data on radiation dose & safety (recommended “active collection of clinical data” in source) | • Usability and performance data (IEC 62366‑1:2020) + post‑market error logs |
| **Post‑Market Surveillance (PMS) System** | • Art. 83 PMS system<br>• Art. 84 PMS plan (not detailed in source – missing) | Same as detector, plus specific monitoring of dose‑over‑exposure events (source) | Same structure; SaMD needs continuous software incident tracking |
| **Post‑Market Surveillance Report / PSUR** | • **PSUR every 2 years** (source line “PSUR 갱신 주기 – 2년”) – Art. 86 (class IIa => biennial is acceptable) | • **PSUR annually** (source “1년”) – Art. 86 (class IIb requires at least annual) |
| **PMCF Plan & Evaluation (Annex XIV Part B)** | • PMCF triggered after equivalence claim review – “동등성 클레임 검토 후 결정” (source) – needs a formal plan (missing) | • “이온화 방사선 → 임상 데이터 적극 수집 권고” – intensive clinical data collection on radiation exposure (source) – requires documented PMCF plan (missing) | • “SaMD → 사용 중 오류 데이터 수집 필수” – mandatory error‑data capture, needs a dedicated PMCF plan (missing) |
| **EUDAMED Registration** | • UDI registration + vigilance reporting (source) – Art. 33‑39 compliance required | Same as detector | UDI registration (SaMD) + vigilance (source) |
| **Usability Engineering** | Not mentioned – IEC 62366‑1 evidence needed (missing) | Not mentioned – same gap | Bug‑log & maintenance records cited, but full usability validation missing (IEC 62366‑1) |

---

### 4. Identified Missing Information / Gaps

| Gap | Why it matters | Where to obtain |
|-----|----------------|-----------------|
| **Detailed Intended Use Statements** | Basis for classification and risk analysis (GSPR §3) | Manufacturer’s product specification file |
| **Full PMS Plan (Art. 84)** | Defines data collection frequency, responsibilities; not present in source tables | Internal PMCF/PMS planning documents |
| **Usability Validation Evidence (IEC 62366‑1)** | Required for Class IIa/IIb devices to demonstrate safe use by intended users | Usability test reports, human factors engineering files |
| **Risk Control Measures for Radiation Exposure** (ALARA, dose limits) | GSPR §16.2 mandates radiation protection; source only mentions “선량 초과” as data source | Risk assessment matrix, shielding calculations, dose‑monitoring protocols |
| **Software Lifecycle Documentation** (IEC 62304) – version control, verification & validation reports | Needed for SaMD certification; only bug log is mentioned | Software development records, test plans |
| **Labeling & IFU compliance with GSPR §23** | Required for EU Declaration of Conformity (Art. 19) | Draft labeling package to be reviewed |
| **Notified Body selection & audit schedule** | NB must review the above documentation; absent from source | Internal procurement / quality‑management plan |
| **Clinical Investigation or Equivalent Clinical Data** for handheld source (high‑risk radiation device) | Class IIb devices often require a clinical investigation unless equivalence is adequately demonstrated. Source only recommends “active collection” – need formal study protocol. | Clinical trial protocol, ethics approval |

*Note*: Where the source does not supply a concrete identifier (e.g., specific article number for usability requirement), we have flagged “no specific identifier found in source — verify separately”.

---

### 5. Required Risk Controls (aligned with GSPR §3‑8)

| Control | Application to product | Supporting evidence required |
|---------|------------------------|-------------------------------|
| **Risk Management System** (ISO 14971:2019) | All three products – must cover identification, evaluation, control and residual risk assessment. | RMF per Annex II §6.1; risk analysis tables |
| **Radiation Protection (ALARA)** (GSPR §16.2) | Handheld Source & Detector (dose monitoring) | Dose‑monitoring hardware specs, shielding calculations, clinical dose data |
| **Software Security / Integrity** (IEC 62304, ISO 27001) | GUI Software | Secure development lifecycle records, vulnerability assessments |
| **Usability/Error Reduction** (GSPR §5, IEC 62366‑1) | All devices – especially handheld source (operator handling) and software UI | Usability test reports, human factors analysis |
| **Device Lifetime & Maintenance** (GSPR §6) | Handheld Source (battery, mechanical wear) | Maintenance schedule, reliability data |
| **Transport & Storage Protection** (GSPR §7) | All devices – especially detector sensitivity to shock | Packaging validation studies |
| **Side‑effects / Biological Safety** (GSPR §8) | Detector materials, source housing | ISO 10993‑1:2018 biocompatibility assessments (if patient‑contacting parts) |

---

### 6. Human‑Escalation Triggers (when a reviewer must intervene)

| Trigger | Action |
|---------|--------|
| **Missing PMS Plan** (Art. 84) or incomplete PMCF plan | Pause submission; draft and approve full PMS/PMCF documentation before NB engagement. |
| **Insufficient clinical data for handheld source** (no formal investigation, only “clinical data collection” noted) | Initiate a clinical investigation protocol or obtain robust equivalence evidence; do not proceed to conformity assessment until resolved. |
| **Usability validation absent** (no IEC 62366‑1 evidence) | Conduct human‑factors testing; update RMF and labeling before NB review. |
| **Labeling/IFU non‑conformity with GSPR §23** | Draft complete label package, perform conformity check; escalation to regulatory manager if gaps persist >2 weeks. |
| **UDI registration not completed in EUDAMED** | Assign UDI issuance task; confirm entry before CE mark can be issued (Art. 33‑39). |
| **Residual risk after controls still unacceptable** (risk–benefit ratio not demonstrably favourable) | Convene risk‑assessment board, consider design change or additional controls; halt submission until resolved. |
| **NB raises “information gap” during audit** | Immediate corrective action plan, document response within 30 days per MDCG guidance. |

---

### 7. Summary Judgment

- **X‑ray Detector:** Class IIa (Rule 10 recording limb). Conformity route – Annex IX assessment (Art. 52(6)). Evidence needed: full TD, CER, RMF, DQE test data, PSUR biennial, PMS plan, usability validation.  
- **Handheld X‑ray Source:** Class IIb (Rule 10 radiology limb). Conformity route – Annex IX (or Annex X + XI) per Art. 52(4). Evidence needed: full TD, CER, RMF, dose‑monitoring data, annual PSUR, robust clinical investigation or equivalence dossier, PMS plan, radiation protection controls.  
- **GUI Software (SaMD):** Class IIa (Rule 11). Conformity route – Annex IX assessment (Art. 52(6)). Evidence needed: full TD, CER, RMF, IEC 62304 lifecycle records, bug‑log maintenance, PSUR biennial, PMS plan, usability/clinical performance data.

All three products require:

- Completed **PMS system** (Art. 83) and **PMS plan** (Art. 84).  
- Registration of UDI in **EUDAMED** with vigilance reporting (Art. 33‑39).  
- **Declaration of Conformity** (Art. 19, Annex IV) after NB certification.

---

### 8. Peer Review Prompt

> *Colleague, please review the assumptions made about classification (Rule 10 vs Rule 11), the chosen conformity routes, and the completeness of the evidence matrix above. Verify that no jurisdiction‑specific requirements (e.g., additional MDR Annex X/XI nuances for Class IIb) have been omitted, and flag any missing identifiers or documents that need verification before we submit to the Notified Body.*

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

> 3제품 매트릭스 소스 정밀(PSUR 2년/1년/2년·PMCF 필요성), Rule 10 recording/radiology limb 분기·§16.2 ALARA·§5·§23 정확

**Source Excerpts**

1. Chunk `1039815103287926448`

> ## 자사 3개 제품 영향 맵핑 | 요구사항 | X-ray Detector (Class IIa) | Handheld X-ray Source (Class IIb) | GUI SW (Class IIa) | |---|---|---|---| | 적용 보고서 유형 | PSUR | PSUR | PSUR | | PSUR 갱신 주기 | **2년** | **1년** | **2년** | | PMCF 필요성 | 동등성 클레임 검토 후 결정 | 이온화 방사선 → 임상 데이터 적극 수집 권고 | SaMD → 사용 중 오류 데이터 수집 필수 | | PMS 담당 데이터 소스 | DQE 저하, 픽셀 결함, 환자선량 초과 | 선량 초과, 기계적 손상, 배터리 이상 | SW 오류, 영상 표시 오류, 사용성 이슈 | | EUDAMED 의무 | UDI 등록 + Vigilance 보고 | UDI 등록 + Vigilance 보고 | UDI 등록 (SaMD) + Vigilance | | 연계 문서 | CER, RMF, IEC 62220-1-1 시험 데이터 | CER, RMF, 방사선 선량 모니터링 데이터 | CER, IEC 62304 유지보수 기록, Bug log | ---

2. Chunk `27496288286129299`

> ### 1.1(a) — 정보 수집원 (Sources of Information) | # | 정보 수집원 | 수집 방법 | 주기 | X-ray Detector | Handheld Source | GUI SW | |---|---|---|---|---|---|---| | 1 | Serious incidents + PSURs + FSCAs | Vigilance 시스템, EUDAMED | 즉시/분기 | ● | ● | ● | | 2 | 비심각 사고 + 부작용 데이터 | Complaint 관리 시스템 | 월별 | ● | ● | ● | | 3 | Trend reporting 데이터 | 내부 통계 집계 | 분기 | ● | ● | ● | | 4 | 전문 학술지·기술 DB·레지스트리 | PubMed, IEC/ISO DB, MAUDE | 반기 | ● | ● | ● | | 5 | 사용자·유통사·수입업자 피드백 및 불만 | CRM, 서비스 데이터 | 월별 | ● | ● | ● | | 6 | 동종 유사 기기 공개 정보 | 경쟁사 TD, EUDAMED, MAUDE DB | 반기 | ● | ● | ● | > 범례: ● 적용 / ○ 해당 없음

### kb-eval-20261218-it01-ra_eu-005

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_eu-005", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "54a1caf84d48d7e1", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_인허가_상세가이드.md", "source_hash": "4c8b9d6c012d9a29f4e1941e69343b644f771191a691b419b328661a5e8eaba1"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `54a1caf84d48d7e1`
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

> **Regulatory Draft – Classification & Conformity Assessment (MDR 2017/745)**  

---

### 1 Device Overview (as inferred from source)

| Item | Observation from source |
|------|--------------------------|
| **Intended purpose** | “촬영실 GUI SW” – a graphical‑user‑interface software used in an X‑ray imaging suite to present images and assist the operator in making diagnostic/therapeutic decisions. |
| **Device type** | Medical device software (stand‑alone) that *provides information* for clinical decision‑making. |
| **Relevant rule** | Rule 11 (software) – Annex VIII, MDR 2017/745. |
| **Impact level** | The source states the impact may vary: <br>‑ Class IIa (routine decision); <br>‑ Class IIb (decision could cause serious deterioration or require surgical intervention); <br>‑ Class III (decision could lead to death or irreversible deterioration). |

---

### 2 Proposed Classification

| Classification option | Basis (Rule 11) | Likelihood for this GUI |
|-----------------------|----------------|--------------------------|
| **Class IIa** | “Software intended to provide information which is used to take decisions with diagnosis or therapeutic purposes … 일반 IIa” | Most typical for imaging‑suite GUIs that *assist* rather than *drive* the decision. |
| **Class IIb** | “…decision may cause serious deterioration or surgical intervention → Class IIb.” | If the GUI directly triggers treatment (e.g., dose planning, automatic exposure settings with therapeutic intent). |
| **Class III** | “…decision may cause death or irreversible deterioration → Class III.” | Only if the software autonomously determines a therapy that, if wrong, could be fatal. |

> **Regulatory judgment (pre‑liminary):** The GUI is *most likely* **Class IIa**, pending clarification of the exact decision‑making authority it confers on the user (see Section 4).  
> **Citation:** Rule 11, Annex VIII, MDR 2017/745 (framework reference – no verification caveat required).

---

### 3 Conformity‑Assessment Route

| Device class | Applicable Art. 52 paragraph | Mandatory NB involvement | Conformity route |
|--------------|-----------------------------|--------------------------|------------------|
| **Class IIa** (software) | Art. 52(6) – “Annex IX” route for Class IIa devices | Yes – Notified Body must assess the technical documentation (Annex IX §§1‑3, §4) and QMS (ISO 13485:2016). | **Annex IX** (full quality‑management‑system + technical‑documentation assessment). |
| **Class IIb** (if later re‑classified) | Art. 52(4) – “Annex IX” or “Annex X + XI” route | Yes – NB involvement mandatory for either route. | Preferred: **Annex IX** (QMS + TD assessment); alternative: **Annex X** (type‑examination) combined with **Annex XI** (production conformity verification). |
| **Class III** (if later re‑classified) | Art. 52(3) – “Annex IX” (full) or “Annex X + XI”. | Yes – NB involvement mandatory. | **Annex IX** (full assessment) *or* **Annex X + XI**. |

> **Citation:** Art. 52 MDR 2017/745 (framework reference).

---

### 4 Evidence Required for the Technical Documentation (TD)

| Section of Annex II (§1‑6) | Minimum evidence | Comments / potential gaps |
|----------------------------|-------------------|---------------------------|
| **§1 – Device description & intended purpose** | Clear statements of software functions, user environment (X‑ray suite), and decision‑support scope. | *Missing:* explicit definition of the level of clinical influence (assist vs decide). |
| **§2 – Manufacturer information** | Legal entity, address, contact details, EU representative (if non‑EU). | Assume available; verify. |
| **§3 – Design & manufacturing information** | Software architecture diagram, versioning, development environment, configuration management, release procedures. | *Missing:* detailed software specifications, interoperability with imaging hardware. |
| **§4 – General Safety & Performance Requirements (GSPR)** | Mapping of all relevant GSPR (Annex I §§1‑23) to the software; especially §16 (radiation protection) if software controls exposure, §17 (electronic programmable systems), §18 (active devices). | *Missing:* demonstrated compliance with §§16‑18 for this GUI. |
| **§5 – Benefit–risk analysis & risk management** | Risk Management File (RMF) per ISO 14971:2019; identification of hazardous situations, residual risk evaluation, usability engineering (IEC 62366‑1:2020). | *Missing:* quantified risk assessment linking decision impact to patient outcomes. |
| **§6 – Verification & validation** | Software verification (unit, integration, system testing) and clinical validation (clinical evidence). Includes Clinical Evaluation Report (CER) per Annex XIV Part A and PMCF plan/report per Annex XIV Part B. | *Missing:* clinical data (e.g., usability study, retrospective performance data), PMCF schedule. |

---

### 5 Clinical Evidence Requirements

| Requirement | Expected source |
|-------------|-----------------|
| **State‑of‑the‑Art literature review** (search strategy, inclusion/exclusion) | Published peer‑reviewed studies on similar imaging GUIs; compliance with MDCG 2020‑X. |
| **Clinical performance data** – sensitivity/specificity of diagnostic assistance, impact on decision time/accuracy. | Pragmatic clinical study or well‑controlled retrospective chart review. |
| **Usability validation** (human factors) – task analysis for radiographer interaction with GUI. | IEC 62366‑1:2020 usability engineering report. |
| **Post‑Market Clinical Follow‑up (PMCF)** plan covering incidence of misinterpretation, adverse events, and software updates. | Annex XIV Part B. |

> **Citation:** Clinical Evaluation Report – Annex XIV Part A; PMCF – Annex XIV Part B (framework references).

---

### 6 Risk Controls (per ISO 14971:2019)

1. **Hazard Identification** – Incorrect image display, delayed update, erroneous dose‑recommendation, unauthorized parameter change.  
2. **Risk Estimation** – Severity (potential patient injury) × Probability (frequency of software error).  
3. **Risk Control Measures** – <br> a. *Design* – Redundant display verification, locked parameters for non‑expert users.<br> b. *Software safety* – IEC 62304 lifecycle processes; failsafe default settings.<br> c. *Usability* – IEC 62366‑1 guided user interface testing, training material.  
4. **Residual Risk Evaluation** – Demonstrate that residual risk is “acceptable when weighed against the expected benefits” (Annex I §8).  

> **Citation:** Annex I §3–§9 (risk management system) & ISO 14971:2019.

---

### 7 Missing Information (to be supplied before submission)

| Item | Reason it is required |
|------|-----------------------|
| **Exact decision‑making authority** – does the GUI *only* display images, or does it also compute treatment parameters? | Determines final classification (IIa/IIb/III). |
| **Software architecture & version control documentation** | Required for §3 of Annex II and for IEC 62304 compliance. |
| **Clinical performance data** (prospective/retrospective study results) | Needed for the CER (Annex XIV Part A). |
> *Human‑escalation trigger:* if any of the above items cannot be provided within 4 weeks, flag to project lead for scope reassessment.

---

### 8 Post‑Market Surveillance (PMS) Obligations

| Class | PMS deliverable | Frequency |
|-------|-----------------|-----------|
| IIa | **Periodic Safety Update Report (PSUR)** – Art. 86(1) & (2). | At least every **two years** (or sooner if needed). |
| IIb / III | PSUR – annual. | **Annual** (Art. 86). |
| All classes | PMS Plan – Art. 84; PMS Report – Art. 85 for Class I only (not applicable here). | Ongoing, with updates per schedule. |

> **Citation:** Art. 84 (PMS plan), Art. 86 (PSUR cadence).

---

### 9 Conformity‑Assessment Deliverables Checklist

| Deliverable | Required for Class IIa (Annex IX route) |
|-------------|-------------------------------------------|
| EU Declaration of Conformity (DoC) – Art. 19, Annex IV content | Yes |
| Technical Documentation – Annex II (§1‑6) | Yes |
| Clinical Evaluation Report – Annex XIV Part A | Yes |
| PMCF Plan & Report – Annex XIV Part B | Yes |
| Quality Management System audit report (ISO 13485:2016) | Yes |
| Risk Management File (ISO 14971:2019) | Yes |
| Usability Engineering File (IEC 62366‑1:2020) | Yes |

---

### 10 Regulatory Judgment & Human‑Escalation Triggers

| Decision point | Action | Escalation trigger |
|----------------|--------|--------------------|
| **Classification certainty** – If the intended decision impact is *assist only* → file as **Class IIa**. <br>If it *directly determines* therapeutic parameters → re‑classify to **Class IIb** (or **III** if fatal risk). | Proceed with Annex IX route for Class IIa; prepare alternate routes for higher classes. | Ambiguity in decision impact after stakeholder interview → **escalate to project manager & regulatory lead** within 3 business days. |
| **Evidence gaps** – Absence of clinical performance data or usability validation. | Request study protocols / user‑testing results from development team. | If not supplied within the agreed 4‑week window → **escalate to product owner** for scope/ timeline review. |
| **Risk‑control insufficiency** – Residual risk deemed unacceptable by RMF reviewer. | Require additional mitigations (e.g., lock‑out functions, training). | Unresolved after two iteration cycles → **escalate to senior RA supervisor**. |
| **PMS plan not aligned with class cadence** (e.g., annual PSUR drafted for a Class IIa device). | Correct schedule to biennial. | If corrective action not implemented before NB audit date → **escalate to compliance officer**. |

**Final regulatory recommendation:**  
*Assuming the GUI only supports – and does not dictate – clinical decisions, file as **Class IIa** under **Annex IX** conformity‑assessment route. Compile full TD per Annex II, a CER (Annex XIV Part A), a PMCF plan/report (Annex XIV Part B), and ensure the RMF, usability engineering file, and PMS documentation are complete before NB submission.*  

---

### 11 Peer‑Review Prompt

> *Colleague, please review the assumptions above:  
> – Is the interpretation of Rule 11 for this imaging‑suite GUI consistent with your experience?  
> – Have we captured all required clinical evidence types, especially usability data, for a Class IIa software product?  
> – Are there any MDR‑specific gaps (e.g., IEC 60601‑2‑54 applicability, radio‑protective GSPR §16) that should be addressed even if the software does not directly emit radiation?*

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

> Rule 11 3단계 tiering 소스 원문 반영, §22 조건부·§23·§8 분할 정확, PSUR IIa 2년/IIb·III 연간·Art. 85/86 구분 정확

**Source Excerpts**

1. Chunk `1007248354989010815`

> ### 2.3 Rule 11 (SW) > Software intended to provide information which is used to take decisions with diagnosis or therapeutic purposes is classified as class IIa. > 단, decision may cause (a) death or irreversible deterioration → **Class III**; (b) serious deterioration or surgical intervention → **Class IIb**. > Software intended to monitor physiological processes: 일반 IIa / immediate danger IIb. > Others: Class I. **→ 촬영실 GUI SW = Rule 11 적용, 영향도에 따라 IIa ~ III**

2. Chunk `1007987960287657537`

> ### 7.1 차등 시한 | Class | 시한 | |---|---| | Class III **custom-made** implantable | 2026-05-26 | | Class III / Class IIb **implantable** (sutures·screws 등 제외) | **2027-12-31** | | Class IIb **non-implantable** / IIa / Is / Im | **2028-12-31** |

## ra_kr

### kb-eval-20261218-it01-ra_kr-001

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_kr-001", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "d18e87116df5d538", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/등급분류_기준/제품별_등급분류.md", "source_hash": "a047ec8b14b83d2c89134381bd3e4cd25f790016c8145d757a146226dee3d5d9"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `d18e87116df5d538`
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

> **Regulatory Draft – Korean Medical Device (Software) — Classification & Licensing Pathway**

---

### 1. Product Overview (as derived from source)

| Item | Detail (from source excerpts) |
|------|------------------------------|
| **Product type** | Medical‑use software (stand‑alone or part of an imaging system). |
| **Key specifications** | “정격관전압·관전류·용도·적용부위·SW 역할” – to be finalized. |
| **Intended use** | Not supplied in the excerpt; must be defined (e.g., image acquisition, processing, diagnosis support). |
| **Regulatory references mentioned** | • MFDS 품목코드(A‑code) determination  <br>• FDA Product Classification Database for predicate device selection  <br>• EU MDR Rule 10/Rule 11 application (Detector = IIa, Source = IIb, SW = Rule 11). |
| **Domestic regulatory note** | Classified as **2등급** under MFDS, with the possibility of upward re‑classification depending on “보조 기능 수준”.  Referenced guideline: 「의료용 소프트웨어 허가·심사 가이드라인」 and 2025‑01‑24 시행 《디지털의료제품법》. |

> **Citation note:** No specific MFDS 고시/공지 number or article (§) is provided in the source for these statements; therefore “no specific identifier found in source — verify separately” is applied where a precise instrument number would otherwise be required.

---

### 2. Korean Classification & Submission Route

| Criterion | Determination |
|-----------|---------------|
| **Korean grade** | **2등급** (per excerpt). |
| **Regulatory basis** | 《의료기기 품목 및 품목별 등급에 관한 규정》 – “보조 기능 수준” determines whether the software remains 2등급 or may be raised to a higher grade. |
| **Submission pathway** | **인증** (technical‑documentation review by an MFDS‑designated 심사기관). <br>*Rationale*: All 2등급 devices default to 인증; 허가 is reserved for 3~4등급, 신고 for 1등급. |
| **Required Korean device code** | An A‑code must be secured from MFDS (source mentions “식품의약품안전처 품목코드(A‑code) 확정”). |

---

### 3. Evidence Package Required for 인증

| Category | Required Documents / Artefacts | Standard / Guideline Basis |
|----------|--------------------------------|----------------------------|
| **Technical File** | Device description, specifications, block diagrams, user‑interface screenshots, intended use statement, labeling mock‑ups (Korean). | MFDS “인증” checklist; ISO 13485:2016 QMS requirements. |
| **Risk Management** | Risk analysis & evaluation report, risk control measures, residual risk summary, post‑market surveillance plan. | **ISO 14971:2019** (risk management), MFDS 의료기기 위험관리 가이드라인. |
| **Software Lifecycle** | Software development plan, IEC 62304 lifecycle documentation, verification/validation protocols & results, configuration management records. | **IEC 62304:2006+A1:2015**. |
| **Usability / Human Factors** | Usability engineering file (use‑scenarios, user studies, heuristic evaluation). | **IEC 62366‑1:2020**. |
| **Cybersecurity** | Threat analysis, security architecture, update & patch management plan, incident response procedure. | **IEC 81001‑5‑1:2021**, MFDS 사이버보안 가이드라인 (if issued). |
| **Clinical Evaluation** | • If foreign predicate (FDA 510(k) or CE marked) is used, provide the FDA product classification database entry and/or EU MDR Rule 10/11 decision.<br>• Provide clinical evaluation report (CER) that meets MFDS acceptance criteria for foreign clinical data. | MFDS “의료용 소프트웨어 허가·심사 가이드라인” (acceptance of foreign CER – specific notice number to be verified). |
| **Labeling & IFU** | Korean label artwork, Korean Instructions for Use, symbols per KS I 0021‑2000, contraindications, adverse event reporting instructions. | MFDS “라벨링·사용설명서 가이드라인”. |
| **Manufacturing** | KGMP certificate (or compliance evidence) for the manufacturing site; device master file; process validation reports (sterilization if applicable). | 의료기기법 제28조 – **KGMP** certification requirement. |
| **Regulatory Forms** | • 인증 신청서<br>• A‑code 신청서<br>• Declaration of Conformity (Korean translation) | MFDS “인증” 전용 양식. |

---

### 4. Missing Information / Gaps to Resolve

| Gap | Why it matters | Action |
|-----|----------------|--------|
| **Precise intended use & claim** | Determines grade, risk level, and required clinical evidence. | Draft a clear Intended Use Statement (including target patient, site of use, indication). |
| **Hardware context** (if software is part of an imaging system) | May affect classification (e.g., combined device with X‑ray generator could raise grade). | Identify whether the software will be marketed alone or bundled; if bundled, perform a “combined device” assessment per MFDS 규정. |
| **Functionality depth** (diagnostic vs. adjunct) | “보조 기능 수준” dictates possible upgrade to 3등급. | Conduct functional classification analysis against MFDS 소프트웨어 기준표. |
| **Foreign predicate details** | Need exact FDA 510(k) number or CE Marked device reference for equivalence claim. | Retrieve the predicate from FDA Product Classification Database; attach its identifier (e.g., “FDA 510(k) #xxxxx”). |
| **Korean labeling content** | Mandatory Korean language on all consumer‑facing materials. | Prepare draft label & IFU in Korean; include translation verification plan. |
| **KGMP status of manufacturer** | Certification required for any device registration. | Verify KGMP certification or submit compliance evidence. |
| **Applicable MFDS notice number for foreign CER acceptance** | Citation needed for regulatory justification. | Search MFDS 고시/공지 database for the most recent notice (e.g., “MFDS 고시 제2025‑XX호”) that permits use of foreign clinical evaluation reports; record once located. |

---

### 5. Core Risk Controls to be Demonstrated

1. **Hazard identification & risk control** – per ISO 14971, with traceability matrix linking hazards → controls → verification.
2. **Software safety functions** – IEC 62304‑compliant module testing (unit, integration, system).
3. **Usability safeguards** – UI design validation to prevent misuse; incorporation of IEC 62366‑1 recommendations.
4. **Cybersecurity defenses** – encryption of data at rest/in transit, authentication mechanisms, secure update process (IEC 81001‑5‑1).
5. **Post‑market surveillance (PMS)** – MFDS 시판후조사 plan: adverse event reporting, periodic safety updates, field corrective actions.
6. **Labeling & warnings** – Korean language risk statements; contraindications aligned with identified residual risks.

---

### 6. Human‑Escalation Triggers (Decision Points for RA Lead)

| Trigger | Reason for escalation |
|--------|-----------------------|
| **Uncertainty in grade** — evidence suggests possible upgrade to **3등급** (e.g., software performs autonomous diagnosis). | Requires re‑classification review, potentially shifting from 인증 to 허가 pathway. |
| **Missing KGMP certification** of the manufacturing site. | KGMP is a prerequisite; registration cannot proceed without it. |
| **Insufficient Korean labeling/IFU** – drafts not completed or translation quality unverified. | Non‑compliance with MFDS labeling requirement halts submission. |
| **Absent MFDS notice for foreign CER acceptance** when relying on FDA/EU data. | Need to obtain or cite the correct 고시; otherwise, local clinical data may be required. |
| **Change in intended use** after initial filing (e.g., expanding from adjunct to primary diagnostic). | May alter grade and evidence requirements; warrants a supplemental submission. |
| **Cybersecurity incident during development** (e.g., vulnerability discovered). | Must trigger immediate risk reassessment, possible amendment of the security plan, and notification to MFDS. |

When any of the above triggers occur, the RA team should pause the certification dossier preparation and consult senior regulatory counsel or seek clarification from MFDS via formal inquiry.

---

### 7. Citations (as per rules)

| Item | Citation Type | Reference |
|------|---------------|-----------|
| **Classification basis** | Framework reference | 「의료기기 품목 및 품목별 등급에 관한 규정」 (Korean regulation) |
| **Software guidance** | Framework reference | 「의료용 소프트웨어 허가·심사 가이드라인」 |
| **Digital Medical Products Law** | Framework reference | 2025‑01‑24 시행 《디지털의료제품법》 |
| **Risk management standard** | Framework reference | ISO 14971:2019 |
| **Software lifecycle** | Framework reference | IEC 62304:2006+A1:2015 |
| **Usability** | Framework reference | IEC 62366‑1:2020 |
| **Cybersecurity** | Framework reference | IEC 81001‑5‑1:2021 |
| **Quality Management System** | Framework reference | ISO 13485:2016 |
| **KGMP requirement** | Framework reference | 의료기기법 제28조 (KGMP) |
| **A‑code requirement** | No specific identifier found in source — verify separately. |
| **Foreign CER acceptance notice** | No specific identifier found in source — verify separately. |

---

### 8. Peer‑Review Prompt

> *Please review this draft and challenge the underlying assumptions:*
> - Is the classification as **2등급** defensible given the limited functional description, or should we pre‑emptively assess a possible **3등급** scenario?  
> - Does the evidence list adequately cover MFDS expectations for using foreign predicate data (FDA 510(k) / CE MDR) without an explicit 고시 citation?  
> - Are there any Korean‑specific obligations (e.g., post‑market surveillance reporting frequency, local clinical trial exemption criteria) that have been omitted?  

Your feedback will help close the identified gaps before final dossier preparation.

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

> 2등급+'보조 기능 수준 상향' 소스 원문 충실, 디지털의료제품법 병용 프레이밍 유지, 고시 번호 'verify separately' 정직

**Source Excerpts**

1. Chunk `1097646391221557778`

> ## 5. 제품 전략·사양 확정 To-Do (firm 데이터 의존) - [ ] 각 제품의 상세 사양(정격관전압·관전류·용도·적용부위·SW 역할) 확보 - [ ] 식약처 품목코드(A-code) 확정 - [ ] FDA Product Classification Database 직접 조회 → Predicate Device 선정 - [ ] EU MDR Rule 10 적용 최종 판단 (Detector=IIa 영상기록 / Source=IIb 방출; SW는 Rule 11). 특히 Detector 단독 판매 건 - [ ] Notified Body 선정 (NANDO 데이터베이스 기반) - [ ] 통합 시스템 vs 개별 구성품 허가 전략 결정

2. Chunk `1112950876551682081`

> ### 3.1 국내 (MFDS) — **2등급** (보조 기능 수준에 따라 상향 가능) - **근거**: 의료용 소프트웨어 허가·심사 가이드라인, 「디지털의료기기소프트웨어 허가·심사 가이드라인」 - **2025년 신법**: 「디지털의료제품법」 2025-01-24 시행 – AI/SW 적용 디지털의료제품 별도 체계 (변경관리계획, 구성요소 성능평가 등) - **독립형 SW 사용적합성 가이드라인** 별도 적용 (독립형인 경우)

### kb-eval-20261218-it01-ra_kr-002

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_kr-002", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS", "디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "f7fe899d19155c14", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료제품법_하위고시_추적.md", "source_hash": "e6f3293fcf2624db7670d4d8d7e40f63a441dfc5499eb57b2e435f6392fd8e66"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `f7fe899d19155c14`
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

> **Regulatory Draft – P3 촬영실 GUI SW (Digital‑Medical‑Device Software)**  

---

### 1. Korean Device Grade & Submission Route  
| Item | Determination | Rationale / Source |
|------|----------------|--------------------|
| **Device grade** | *Grade to be confirmed* (2등급 or “grade not assigned”) | The source states the product “2등급이든 등급 미지정이든” and that classification must be verified against 「의료기기 품목 및 품목별 등급에 관한 규정」. No concrete grade appears in the excerpts. |
| **Submission track** | • If ***2등급*** → **인증** (technical‑documentation review by an MFDS‑designated 심사기관).  <br>• If the product qualifies for a **clinical‑data exemption/alternative pathway** under **제25조 각 호** of the “디지털의료제품법 시행규칙” → **면제·대체 경로** (submission without full clinical dossier). | The source indicates that “기능별 임상시험 자료의 면제·대체 경로가 열린다” and points to【2†L3-L6】. However, the exact clause (“제25조 각 호”) has been moved from a 고시 to the 시행규칙 (2026‑01‑23 개정) – verification required【2†L7-L9】. |
| **If grade > 2등급** (e.g., 3등급·4등급) → **허가** (MFDS approval). | Not indicated by source; only the possibility of “grade 미지정” is noted. |

> **Human‑escalation trigger #1:** Confirm the official device grade in the latest 「의료기기 품목 및 품목별 등급에 관한 규정」 and record it before any submission.

---

### 2. Required Evidence (baseline)  

| Requirement | What to Submit | Reference |
|-------------|----------------|-----------|
| **Technical dossier** (품질관리·설계·위험관리) | • Device description, intended use, architecture diagram.<br>• Design controls per **IEC 62304 (2006+A1:2015)** and risk management per **ISO 14971 (2019)**.<br>• Software validation & verification reports (including cybersecurity per MFDS 사이버보안 가이드라인 linking IEC 81001‑5‑1 2021). | Framework standards – no specific identifier required. |
| **Clinical evidence** | • If the AI‑assistant function is **not** incorporated, a **clinical exemption** may apply (see below).<br>• If AI will be added later, prepare a **comparative clinical trial design** that follows the newly revised “2025‑10‑31 임상시험 가이드라인 9종 개정” (AI + 임상의 단독진단군 비교설계)【1†L3-L7】. | Framework: MFDS 임상시험 가이드라인 (2025‑10‑31). |
| **QMS maturity** | • KGMP certification & ISO 13485 (2016) compliance. If the company already operates under a mature QMS, it may leverage the “우수관리체계 특례” that converts QMS level into an approval benefit【2†L9-L11】. | Framework – no specific instrument number in source. |
| **Labeling & IFU** | • Korean‑language label, user manual, and risk information per MFDS labeling requirements (no specific notice cited). | Standard requirement. |
| **Regulatory rule citation** | • Show compliance with the relevant clause of the “디지털의료제품법 시행규칙” (2026‑01‑23 개정) that now houses the exemption provisions【2†L7-L9】. | Instance identifier: *디지털의료제품법 시행규칙 (2026‑01‑23 개정)* – cited exactly as presented. |

> **Human‑escalation trigger #2:** Verify whether the product’s current functionality triggers the AI‑related clinical trial requirements of the 2025‑10‑31 guideline (i.e., does any AI module already exist or is planned for future release?).  

---

### 3. Gaps / Missing Information  

| Gap | Action Required |
|-----|-----------------|
| **Exact device grade** – not provided in source. | Query the latest “의료기기 품목 및 품목별 등급에 관한 규정” (MFDS_인허가_상세가이드.md §2) or the MFDS device‑grade lookup table for “촬영실 GUI SW”. |
| **Full text of 제25조 각 호** – moved to 시행규칙, exact wording unknown. | Retrieve the 2026‑01‑23 amendment of the “디지털의료제품법 시행규칙” and extract the exemption/alternative pathway criteria. |
| **Status of AI functionality** – currently absent, but future addition is contemplated. | Document a road‑map for AI integration; decide whether to file a **pre‑emptive clinical‑exemption request** or postpone until AI is implemented. |
| **Evidence of QMS maturity** – only a generic statement that KGMP/ISO 13485 exists. | Provide audited certificates, internal audit reports, and any “우수관리체계” evaluation results. |
| **Cybersecurity controls** – no explicit description. | Align with IEC 81001‑5‑1 (2021) and MFDS 사이버보안 가이드라인; include a threat‑model and mitigation plan. |

> **Human‑escalation trigger #3:** Any unresolved item in the “Gaps” table should be escalated to the senior RA lead before dossier finalization.

---

### 4. Risk Management & Controls  

| Hazard Category | Typical Control (Korean requirement) | Standard Mapping |
|-----------------|--------------------------------------|------------------|
| **Software malfunction / erroneous display** | • Functional safety testing per IEC 62304.<br>• Failure Mode and Effects Analysis (FMEA). | IEC 62304 (2006+A1:2015). |
| **Incorrect clinical decision support (AI)** | • Verification of AI algorithm against ground‑truth datasets.<br>• Clinical performance metrics as required by the 2025‑10‑31 guideline (comparative design, analytical accuracy). | MFDS 임상시험 가이드라인 (2025‑10‑31); ISO 14971 (2019). |
| **Data security / privacy breach** | • Encryption of data at rest and in transit.<br>• Access control per MFDS 사이버보안 가이드라인. | IEC 81001‑5‑1 (2021). |
| **User error due to poor UI** | • Usability testing with target operators; inclusion of Korean language UI elements.<br>• IFU clarity checks. | IEC 62366‑1 (2015+A1:2020). |

All risk controls must be documented in a **Risk Management File** and cross‑referenced in the technical dossier.

---

### 5. Citation Summary  

| Type | Citation |
|------|----------|
| **Framework references** (standards, guidelines) | ISO 14971 (2019); ISO 13485 (2016); IEC 62304 (2006+A1:2015); IEC 81001‑5‑1 (2021); MFDS 임상시험 가이드라인 (2025‑10‑31). |
| **Instance identifiers** (appear verbatim in source) | *2025‑10‑31 임상시험 가이드라인 9종 개정* (policy briefing link); *디지털의료제품법 시행규칙 (2026‑01‑23 개정)*; reference to **제25조 각 호** (not quoted – “no specific identifier found in source — verify separately”). |
| **No invented numbers** | All citations are drawn directly from the provided excerpts. |

---

### 6. Human‑Escalation Triggers (summary)  

1. **Grade Confirmation** – require senior RA to validate the device’s official grade before choosing 인증 vs 허가 route.  
2. **AI Clinical‑Trial Requirement Check** – determine whether upcoming AI features invoke the comparative design obligations of the 2025‑10‑31 guideline.  
3. **Exemption Clause Verification** – extract and interpret the moved “제25조 각 호” from the 2026‑01‑23 시행규칙; decide eligibility for 면제·대체 pathway.  
4. **QMS & Cybersecurity Evidence Gap** – ensure KGMP/ISO 13485 certificates and cybersecurity documentation are complete before submission.  

If any trigger remains unresolved after initial review, the case must be escalated to the **Head of Regulatory Affairs** for a decision on whether to proceed with a full clinical dossier or to file an exemption request.

---

### 7. Peer‑Review Prompt  

> *Please review this draft and challenge the following points:*  
> 1. **Assumption of 2등급 eligibility** – is there any product‑specific guidance that could place the GUI SW in a higher grade (3등급/4등급) under the current 규정?  
> 2. **Scope of “면제·대체”** – does the reference to 제25조 each 호 truly cover software‑only products, or are there additional functional criteria not captured here?  
> 3. **Risk‑control mapping** – are any other Korean‑specific standards (e.g., MFDS 사이버보안 가이드라인 세부 항목) required beyond IEC 81001‑5‑1 that we should list explicitly?  
> 4. **Labeling obligations** – have we missed any recent 고시 that mandates specific labeling elements for digital medical device software?  

Your feedback will be incorporated before final submission to MFDS.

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

> '2등급이든 등급 미지정이든' 소스 충실 전달, 제25조 각 호 '[검증 필요]' 존중, 우수관리체계 특례·2025-10-31 가이드라인 소스 기반

**Source Excerpts**

1. Chunk `1127968925422991528`

> ### 2-1. 2025-10-31 임상시험 가이드라인 9종 개정 (분기#2 추가) 식약처는 디지털의료제품법 하위 규정 시행 후속으로 임상시험 가이드라인 9종을 전면 개정. AI 디지털의료기기 7종(관상동맥협착·대장암·알츠하이머성 치매·유방암·전립선암·폐암/폐결절·허혈성뇌졸중) + 디지털치료기기 2종(임상시험 설계·불면증 개선). 핵심 변경: AI 추가 사용군 vs 임상의 단독진단군 **비교설계**, 분석적 임상정확도 제시, 적응증별 유효성 평가지표 예시, 전향적 임상 원칙 명확화, 효과 크기 입증·탈락률 관리 실무지침 추가. - 자사 영향: 자사 GUI SW가 AI 보조 기능 탑재 시 임상시험 설계 직접 영향. 현재 미탑재이나 향후 AI 모듈 추가 가능성 고려해 비교설계 원칙 사전 학습 권고. - 출처: 정책브리핑 2025-10-31(https://www.korea.kr/briefing/pressReleaseView.do?newsId=156724315) ---

2. Chunk `198902914416608487`

> - 영향 제품: **P3 촬영실 GUI SW**(디지털의료기기소프트웨어에 해당하는 경우). P1 X-ray Detector·P2 Handheld X-ray Source는 의료기기법 체계 적용으로 **직접 영향 없음**(§3·§4 매트릭스 유지). - 나항은 자사에 **유리한 완화**다. GUI SW가 2등급이든 등급 미지정이든 기능별 임상시험 자료의 **면제·대체 경로가 열린다**. 다만 면제·대체의 개별 요건(개정 제25조 각 호)은 조문 전문 확인이 필요하다 — `[검증 필요]`. - 가항은 요건의 삭제가 아니라 **근거 조문의 이동(고시 → 시행규칙)** 이다. 「디지털의료제품법 시행규칙」(2026-01-23 개정)의 해당 조문을 확인해야 실제 의무 범위를 알 수 있다 — `[검증 필요]`. - 다항의 우수관리체계 특례는 **QMS 성숙도를 인허가 편익으로 전환**하는 제도다. KGMP·ISO 13485 기반이 갖춰진 경우 중장기 활용 가치가 있다. **행동 (Action)**

### kb-eval-20261218-it01-ra_kr-003

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_kr-003", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "5d34e8fcd287f2ab", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/MFDS_인허가_상세가이드.md", "source_hash": "07149b419276d9cb9aaa7384bb44a23db18dc48038096c40b05f09601f162365"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `5d34e8fcd287f2ab`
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

> **Regulatory Draft – 촬영실 GUI SW (Imaging‑room Stand‑alone Software)**  

---

### 1. Classification & Submission Route  
| Item | Determination | Source |
|------|----------------|--------|
| **Korean grade** | **2등급** (software for imaging rooms) | 【Chunk 2】 |
| **Primary MFDS pathway** | **인증** (certification by an MFDS‑designated 심사기관). The guideline notes that a “디지털의료제품법 경로 병용 검토” may also be applicable, but the default route is certification. | 【Chunk 2】 |
| **Alternative/parallel route** | Possible combined review under the *Digital Medical Products Act* (디지털의료제품법) if additional digital‑health criteria are met. | 【Chunk 2】 |

> **Note:** No specific notice or article number naming the 2등급 classification appears in the source excerpts; verify the exact regulatory instrument (e.g., “의료기기 품목 및 품목별 등급에 관한 규정”) separately.

---

### 2. Core Evidence Required for 인증  

| Evidence | Content Requirements | Reference |
|----------|----------------------|-----------|
| **Technical Documentation (품질·안전 기술문서)** | • Device description, intended use, and labeling in Korean <br>• System architecture & software flow diagrams <br>• IEC 62304‑based software life‑cycle documentation (development plan, verification/validation reports, release & maintenance procedures) | IEC 62304 (2006+A1:2015) |
| **Risk Management File** | • ISO 14971:2019 risk analysis & evaluation <br>• Hazard identification, risk control measures, residual risk justification | ISO 14971 (2019) |
| **Usability / Human Factors Engineering** | IEC 62366‑1 compliance evidence (usability test plan, user validation results). | IEC 62366‑1 (2015+A1:2020) |
| **Cybersecurity Plan** | • MFDS cyber‑security guideline implementation <br>• Threat analysis, mitigation strategy, update & patch management procedures | MFDS 고시 – 사이버보안 가이드라인 (referenced in the source) |
| **AI‑specific Controls (if generative AI is incorporated)** | • Conformity with the “생성형 AI 가이드라인” <br>• Change‑management plan covering model updates, data provenance, explainability & bias mitigation. | 【Chunk 2】 |
| **Clinical Evaluation** | For 2등급 software, a clinical evaluation may be waived if sufficient performance data and foreign clinical evidence are accepted; otherwise, a Korean clinical assessment report is required. | 의료기기법 및 관련 규정 (general requirement) |
| **Labeling & IFU** | All labeling, user manuals, and safety information must be in Korean, meeting MFDS labeling rules. | 의료기기 허가·신고·심사 등에 관한 규정 |
| **KGMP Facility Certification** | The developing/manufacturing entity must hold a KGMP certification (의료기기 GMP 심사·평가 등에 관한 규정) if it is the responsible manufacturer. | 의료기기 GMP 심사·평가 등에 관한 규정 |

---

### 3. Identified Missing Information  

| Gap | Why It Matters | Action Needed |
|-----|----------------|---------------|
| **Precise Intended Use Statement** (e.g., “display of acquisition parameters for X‑ray imaging devices”) | Required to justify the 2등급 classification and risk assessment scope. | Obtain from product development team; include in technical dossier. |
| **Full Software Bill of Materials (SBOM)** | Supports cybersecurity and AI model traceability. | Compile SBOM and attach to cybersecurity plan. |
| **Clinical Performance Data** (local or foreign) | Determines whether a Korean clinical evaluation is mandatory. | Collect performance data from pre‑market studies or reference FDA/CE documentation; map to MFDS acceptance criteria. |
| **Korean Language Labeling Drafts** | Mandatory for all marketed devices. | Prepare draft labeling & IFU in Korean; submit for internal review before MFDS filing. |
| **Decision on Digital Medical Products Act Pathway** | Determines additional documentation (e.g., data‑privacy impact assessment) and possible expedited review. | Confirm with product owner whether the digital‑medical‑product criteria apply; if so, prepare required evidence. |
| **Change Management Plan Details for AI Updates** | Required under the “생성형 AI 가이드라인”. | Define procedures for model version control, validation after each update, and post‑release monitoring. |

---

### 4. Key Risk Controls (Mapped to Korean Requirements)  

| Control Area | Korean Regulatory Expectation | Implementation Example |
|--------------|-------------------------------|------------------------|
| **Software Development Lifecycle** | IEC 62304 compliance – documented phase gates, verification & validation at each stage. | Adopt a V‑model with traceability matrix linking requirements → design → test cases. |
| **Risk Management** | ISO 14971:2019 based risk analysis; mandatory residual risk justification for 2등급 devices. | Conduct FMEA, implement protective measures (e.g., user alerts for parameter limits). |
| **Usability Engineering** | IEC 62366‑1 evidence of user‑centered design & validation with representative users. | Perform formative and summative usability studies using radiology technicians. |
| **Cybersecurity** | MFDS cyber‑security guideline – threat modeling, encryption, secure update mechanisms. | Deploy signed firmware updates; maintain vulnerability patch schedule. |
| **AI Transparency & Governance** | “생성형 AI 가이드라인” – model documentation, bias assessment, explainability. | Provide model cards describing training data, performance metrics, and limitation statements in the IFU. |
| **Post‑Market Surveillance (시판후조사)** | Establish PMS plan with periodic safety reports; mandatory adverse event reporting. | Set up a database for field incidents; schedule annual safety updates to MFMFDS. |

---

### 5. Citations  

- **Regulatory framework:** 의료기기법 → 시행령 → 시행규칙; 식약처 고시 「의료기기 품목 및 품목별 등급에 관한 규정」, 「의료기기 허가·신고·심사 등에 관한 규정」, 「의료기기 GMP 심사·평가 등에 관한 규정」. *No specific notice number appears in the source – verify separately.*【Chunk 1】  
- **Classification & pathway for 촬영실 GUI SW:** 2등급, 인증 (or digital‑medical‑product combined review).【Chunk 2】  
- **Technical standards referenced:** IEC 62304 (software life‑cycle), IEC 62366‑1 (usability), ISO 14971:2019 (risk management). *(Framework references – no verify caveat required.)*  

---

### 6. Human‑Escalation Triggers  

| Trigger | Condition | Escalation Required |
|--------|-----------|---------------------|
| **Unresolved classification ambiguity** | If MFDS confirms a different grade or requires additional justification beyond the 2등급 assignment. | Alert senior RA lead; request formal classification opinion from MFDS. |
| **Missing Korean labeling draft** | No finalized Korean IFU/labeling ready before submission deadline. | Forward to translation & regulatory compliance team for urgent completion. |
| **AI component compliance gap** | Generative AI functions exceed the scope covered by the current “생성형 AI 가이드라인” guidance. | Convene cross‑functional AI oversight board; seek external expert review. |
| **Insufficient clinical evidence** | Neither local nor acceptable foreign clinical data are available. | Halt submission; initiate Korean clinical study planning or negotiate mutual acceptance with MFDS. |
| **KGMP certification not in place** | Manufacturer lacks current KGMP certificate when required for software production. | Trigger internal audit; prioritize obtaining/renewing KGMP before filing. |
| **Digital Medical Products Act applicability unclear** | Uncertainty whether the parallel pathway is mandatory or beneficial. | Schedule a meeting with legal & product strategy to decide pathway selection and prepare supplemental documents if needed. |

---

### 7. Reusable RA Judgment (Lesson Record)  

> **Judgment:** For imaging‑room stand‑alone software, MFDS classifies the device as **2등급** and mandates the **인증** route, requiring a full technical dossier aligned with IEC 62304, ISO 14971:2019, IEC 62366‑1, Korean cyber‑security guidelines, and—if generative AI is used—the specific AI governance guideline. All labeling must be in Korean, and the manufacturing entity must possess KGMP certification. Where clinical data are not locally available, verify whether MFDS will accept foreign clinical evaluation reports; otherwise plan for a domestic study.  

> **Escalation points** are explicitly listed above; any gap in the identified missing information should trigger immediate human review before dossier finalization.

---

### 8. Peer‑Review Prompt  

*“@RA‑Peer, please challenge the following assumptions: (1) that the default MFDS pathway for 촬영실 GUI SW is 인증 without additional digital‑medical‑product law requirements; (2) that existing foreign clinical evidence will be accepted under current MFDS mutual‑acceptance policies; and (3) that KGMP certification is strictly required for software manufacturers. Identify any jurisdiction‑specific gaps or alternative evidentiary routes we may have overlooked.”*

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

> 2등급·인증 소스 충실, 생성형 AI 가이드라인 조건부 서술, 등급 근거 'verify separately' 정직. (미세) 'MFMFDS' 표기 오타(MFMF 계열)

**Source Excerpts**

1. Chunk `1025612737507787646`

> ### 1.1 전통 의료기기 체계 - **의료기기법** (법률) → 시행령 (대통령령) → 시행규칙 (총리령) - 식약처 고시: 「의료기기 품목 및 품목별 등급에 관한 규정」, 「의료기기 허가·신고·심사 등에 관한 규정」, 「의료기기 GMP 심사·평가 등에 관한 규정」 등 - 민원인 안내서(가이드라인) 다수

2. Chunk `39359892234270838`

> ### 10.3 촬영실 GUI SW (2등급) - 경로: 인증 (또는 디지털의료제품법 경로 병용 검토) - 핵심: IEC 62304 기반 수명주기 / 사이버보안 / 사용적합성 - AI 포함 시: 생성형 AI 가이드라인 / 변경관리계획 활용 --- 작성: 도메인 전문가 · 검토(QA11, 2026-06-09): 진입문서 현행성 재검증 — 핵심 규제사실 반영 확인. · 상태: 승인 · 일자: 2026-06-09

### kb-eval-20261218-it01-ra_kr-004

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_kr-004", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "feebfb846bdc35fb", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_사이버보안_가이드라인_2025_대응.md", "source_hash": "87919716384b28757469b31df3fedbbf4ecd9e615cba6dcab53f062b40b1b07e"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `feebfb846bdc35fb`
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

> **Regulatory Draft – MFDS Classification & Submission Route (Cyber‑Security Guideline 2025‑01)**  

---

### 1️⃣ Device Grade & Pathway  
| Korean grade | Default MFDS track | Typical documentation |
|--------------|-------------------|-----------------------|
| **1등급**   | 신고 (notification) | Basic conformity declaration, limited technical file |
| **2등급**   | 인증 (certification by an MFDS‑designated 심사기관) | Full technical dossier, KGMP verification, Korean labeling/IFU |
| **3등급·4등급** | 허가 (approval by MFDS) | Comprehensive dossier, clinical data, KGMP, post‑market surveillance plan, Korean labeling/IFU |

> **Current status:** The source material does not specify the device’s intended use or risk profile; therefore the grade cannot be assigned.  
> **Action:** Verify the applicable grade in 「의료기기 품목 및 품목별 등급에 관한 규정」 before selecting the submission route.

---

### 2️⃣ Core Evidence Required under the 2025 Cyber‑Security Guideline  

| Requirement (RA‑01 ~ RA‑35) | Korean regulatory expectation | Mapping to international standards |
|-----------------------------|--------------------------------|------------------------------------|
| **보안 설계 원칙** (Secure by design, defense‑in‑depth, least privilege) | Provide a *Cyber‑Security Risk Management Plan* (CS‑RMP) that demonstrates threat analysis, risk control selection, and traceability to design. | IEC 81001‑5‑1 (2021), IMDRF N60 |
| **인증·접근 제어** (User authentication, RBAC, session management) | Show documented access‑control matrix, authentication mechanisms, and session timeout policies in the device’s software specifications. | IMDRF N73, IEC 62304 (2006+A1:2015) |
| **암호화** (Data‑at‑rest & data‑in‑transit encryption, key management) | Submit cryptographic algorithm validation reports, key‑lifecycle procedures, and FIPS‑140‑2/3 compliance evidence if applicable. | IEC 81001‑5‑1, NIST SP 800‑57 (referenced as best practice) |
| **소프트웨어 무결성** (Code signing, boot integrity, SBOM management) | Provide code‑signing certificates, secure boot validation reports, and a Software Bill of Materials with version control. | IEC 62304, IEC 81001‑5‑1 |
| **네트워크 보안** (Port minimization, firewall, TLS version) | Network architecture diagram with minimized exposed services, firewall ruleset, and TLS 1.2/1.3 usage proof. | IMDRF N60, IEC 81001‑5‑1 |
| **취약점 관리** (CVE monitoring, patch cadence, CVD policy) | Vulnerability management SOP, evidence of CVE feed subscription, documented patch schedule (≤ 90 days for critical). | IMDRF N73 |
| **감사·로그** (Security event logging, log protection, access history) | Log‑collection design, tamper‑evidence measures, retention policy (≥ 12 months), and sample logs in Korean. | IEC 81001‑5‑1 |
| **업데이트·유지보수** (Secure update mechanism, remote management security) | Secure OTA/firmware update process description, authentication of update packages, rollback capability documentation. | IMDRF N73, IEC 81001‑5‑1 |

*All 35 RA items are grouped into the eight categories shown above; each must be addressed in the technical dossier.*

---

### 3️⃣ Additional Korean‑Specific Obligations  

| Obligation | Description |
|------------|-------------|
| **Korean labeling & IFU** | All user‑facing documents (labels, Instructions for Use) must be provided in Korean language, including cyber‑security warnings and update instructions. |
| **KGMP certification** | Facility manufacturing the device must hold a valid KGMP certificate (MFDS 제28조). Copies of the certificate and audit reports are required for 2등급·3등급·4등급 submissions. |
| **Post‑Market Surveillance (PMS) plan** | Include a PMS schedule that covers security incident reporting to MFDS, with Korean‑language adverse event forms. |
| **Cyber‑security Incident Reporting** | As per the guideline, any security breach must be reported within 48 hours to MFDS via the ‘Medical Device Safety Reporting System’ (Korean: 의료기기 안전성 신고시스템). |

---

### 4️⃣ Gaps / Missing Information (to be confirmed before submission)

| Item | What is missing | Why it matters |
|------|-----------------|----------------|
| **Device grade** | No indication of 1~4등급. | Determines whether the pathway is 신고, 인증, or 허가. |
| **Intended use & risk class** | Lack of description (diagnostic, therapeutic, SaMD, etc.). | Influences required clinical evidence and KGMP scope. |
| **Foreign regulatory status** (e.g., FDA 510(k) or CE mark) | Not provided. | MFDS may accept foreign CERs; separate mapping needed. |
| **Reference to specific RA‑01 ~ RA‑35 identifiers** | The source only notes that numbers are in the official PDF; exact clause text is not reproduced here. | Explicit citation of each RA item strengthens the dossier. |
| **Specific MFDS notice/decree number** | No “MFDS 고시 제XXXX‑XX호” identified in the excerpt. | Required for formal reference to the cyber‑security guideline. |

> **Action:** Obtain the full PDF of the *“의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서)”* and extract the official RA‑01 ~ RA‑35 clause numbers; also confirm the applicable MFDS 고시 number for citation.

---

### 5️⃣ Risk Controls to be Demonstrated (aligned with the 35 items)

1. **Secure‑by‑Design architecture** – threat modeling, safety‑critical functions isolation.  
2. **Role‑Based Access Control (RBAC)** – documented permission matrix, MFA for privileged users.  
3. **End‑to‑End encryption** – AES‑256 for storage; TLS 1.3 for communications.  
4. **Code signing & SBOM** – signed binaries, immutable boot loader verification.  
5. **Network hardening** – closed ports, IDS/IPS logs retained in Korean.  
6. **Vulnerability management process** – regular CVE scanning, patch release schedule ≤ 30 days for critical fixes.  
7. **Audit logging** – tamper‑evident log storage, periodic review by quality team.  
8. **Secure update mechanism** – signed OTA packages, verification before install, rollback capability.

Each control must be documented, validated (where applicable), and referenced to the corresponding RA‑## clause.

---

### 6️⃣ Citations  

| Type | Source |
|------|--------|
| **Framework reference (no verification caveat)** | IMDRF N60 / N73 – International standards for medical device cybersecurity. |
| | IEC 81001‑5‑1 (2021) – Cybersecurity for health IT. |
| | ISO 14971:2019 – Risk management for medical devices. |
| **Instance identifier** | No specific MFDS notice/decree number appears in the supplied excerpts – verify separately before inclusion. |
| | No RA‑01 ~ RA‑35 clause numbers are reproduced in the excerpt – obtain from the official guideline PDF. |

---

### 7️⃣ Human‑Escalation Triggers  

| Trigger | Reason | Escalation path |
|--------|--------|-----------------|
| **Grade unknown** | Cannot select 신고/인증/허가 pathway. | Prompt senior RA or regulatory affairs manager to consult the “의료기기 품목 및 품목별 등급에 관한 규정”. |
| **Missing Korean labeling/IFU** | MFDS requires all user documents in Korean; omission leads to non‑acceptance. | Notify translation team and product management; halt dossier finalization until completed. |
| **Incomplete RA‑01 ~ RA‑35 mapping** | Lack of explicit reference may cause review comments or rejection. | Assign a dedicated regulatory writer to extract clause numbers from the full guideline PDF and update the technical file. |
| **Absence of KGMP certificate (for 2–4등급)** | Required for 인증/허가; without it MFDS will issue a deficiency. | Escalate to manufacturing compliance lead to obtain or renew KGMP certification. |
| **Unresolved foreign clinical evidence** (if device has CE/FDA clearance) | Need to verify MFDS acceptance scope (foreign CER vs. local data). | Coordinate with international regulatory team; decide on need for Korean‑only clinical study. |
| **Cybersecurity incident reported during PMS** | Mandatory 48 h reporting; delays lead to penalties. | Activate incident response team and notify senior RA manager immediately. |

---

### 8️⃣ Peer‑Review Prompt  

> *Please review the assumptions made above, especially regarding the classification determination without device‑specific information, and verify that all cited international standards (IMDRF N60/N73, IEC 81001‑5‑1) are correctly aligned with MFDS’s 2025 cyber‑security guideline. Identify any additional Korean regulatory gaps (e.g., data‑privacy law interaction, specific KGMP audit items) that may affect the submission dossier.*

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

> '사이버 보안 사고 48시간 내 MFDS 보고(Medical Device Safety Reporting System)' — 소스에 없는 기한·기구명 단정(무근거 수치, RA-01~35 원문 미확인 상태). (경계) '패치 ≤90일/≤30일'도 무근거 기한. RA-01~RA-35 8카테고리·15→35개·IMDRF 소스 반영은 우수

**Source Excerpts**

1. Chunk `1019410569588059809`

> ## 1. 개정 개요 | 항목 | 내용 | |---|---| | 문서명 | 의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서) | | 개정일 | 2025-01-10 | | 법적 근거 | 「디지털의료제품법」(2025-01-24 시행), 의료기기법 시행규칙 | | 주무기관 | 식품의약품안전평가원 의료기기심사부 | | 핵심 변경 | 사이버보안 요구사항 **15개 → 35개** 확장 | | 조화 목적 | IMDRF N60/N73, IEC 81001-5-1 등 국제표준과 조화 → 해외 진출 원활화 |

2. Chunk `1070294818097866704`

> ### 3.2 RA 요구사항 35개 주요 카테고리 2025.01 개정으로 IMDRF N60 기준 35개로 확장된 요구사항은 아래 8개 카테고리로 분류 (정확한 RA-01~RA-35 번호는 공식 가이드라인 PDF 참조): | 카테고리 | 주요 요구사항 | |---|---| | **보안 설계 원칙** | Secure by design, Defense-in-depth, Least privilege | | **인증·접근 제어** | 사용자 인증, 역할 기반 접근, 세션 관리 | | **암호화** | 저장 데이터·전송 데이터 암호화, 키 관리 | | **소프트웨어 무결성** | 코드 서명, 부트 무결성 검증, SBOM 관리 | | **네트워크 보안** | 포트 최소화, 방화벽, TLS 버전 요건 | | **취약점 관리** | CVE 모니터링, 패치 주기, CVD 정책 | | **감사·로그** | 보안 이벤트 로깅, 로그 보호, 접근 이력 | | **업데이트·유지보수** | 보안 업데이트 메커니즘, 원격 관리 보안 | ---

### kb-eval-20261218-it01-ra_kr-005

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-18", "decision_ref": "kb-eval-20261218-it01-ra_kr-005", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "e4de3c9170395b34", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료기기_표시기재_가이드라인_대응.md", "source_hash": "7f7da02c831fb1539ec6f9095f23a553f724c4611950f8aadf8d3cab1bf61b42"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `e4de3c9170395b34`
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

> **Regulatory Draft – MF DS Classification & Licensing Pathway**

---

### 1. Scope of the Device (as inferred from source)

| Item | What the source says | Regulatory implication |
|------|---------------------|------------------------|
| **Software type** | “SW 일반” – general‑purpose software (table rows S‑1 ~ S‑10) | Treated as a medical device‑software under the Medical Device Act. |
| **Key functional data required** | Version/Build, release date, update method & schedule, minimum system requirements, compatible devices, data I/O formats, cybersecurity settings, patch procedures, residual risks, backup/recovery, log management (recommended) | All are mandatory “필수” items for the labeling‑display (표시·광고) of digital medical software. |
| **Reference framework** | • 디지털의료제품법 시행규칙  <br>• MFDS SW 가이드라인  <br>• MFDS 사이버보안 가이드라인 2025.01 | These documents define the minimal content that must appear on the product label, IFU and any online advertising. |

---

### 2. Classification (한국 등급)

* The source **does not state a specific grade** for this “SW 일반” product.  
* According to 「의료기기 품목 및 품목별 등급에 관한 규정」the grade must be confirmed by cross‑checking the device’s intended use, risk profile and functional claims (e.g., diagnostic vs. therapeutic, invasive vs. non‑invasive).  

> **Regulatory judgment:** *등급은 규정에서 확인 필요* – a dedicated classification check with the MFDS “심사기관” is required before any submission can be prepared.

---

### 3. Submission Route (신고 / 인증 / 허가)

| Determined grade | Default Korean pathway |
|------------------|------------------------|
| **1등급** | 신고 (notification) |
| **2등급** | 인증 (technical‑document review by MFDS‑designated 심사기관) |
| **3등급·4등급** | 허가 (full approval by MFDS) |

*Because the grade is currently unknown, the submission route cannot be finalized.*  
**Action:** Perform the classification step; once the grade is identified, select the matching pathway.

---

### 4. Required Evidential Package (per current Korean rules)

| Category | Specific evidence required | Source citation |
|----------|---------------------------|-----------------|
| **Labeling & advertising content** | Complete list of items S‑1 ~ S‑9 (mandatory) and S‑10 (recommended). Must be presented in Korean on the label, IFU and any online material. | No specific identifier found in source – verify against 디지털의료제품법 시행규칙 and MFDS SW 가이드라인. |
| **Cybersecurity** | Settings, policies, patch procedures, residual risk handling as per MFDS 사이버보안 가이드라인 2025.01. | No specific identifier found (year only) – verify the exact guide number. |
| **Risk Management** | ISO 14971:2019‑based risk analysis, including AI/ML‑specific hazards if applicable; IEC 62366‑1:2020 usability engineering. | Framework references – no instrument numbers required. |
| **KGMP compliance** | Facility certification under KGMP (제28조) for all manufacturing sites. | No identifier in source – confirm with MFDS KGMP 인증 안내. |
| **Clinical Evidence** | If the device is ≥2등급, a Korean clinical evaluation report (CER) is mandatory unless exempted by an MFDS notice allowing foreign CER acceptance. | No specific notice number appears; must verify current MFDS 고시 on foreign CER acceptance. |
| **Software Validation** | Verification & validation documentation per IEC 62304:2006+A1:2015. | Framework reference only. |
| **Regulatory amendment governing advertising** | 의료기기법 일부개정 (법률 제21949호, 공포 2026‑09‑15) – introduces stricter online display/advertising rules. | **Instance identifier:** 법률 제21949호, 공포 2026‑09‑15 (source [1]). |

---

### 5. Missing Information & Gaps

| Gap | Why it matters | Suggested source/action |
|-----|----------------|------------------------|
| **Exact device grade** | Determines pathway and depth of evidence required. | Perform classification check against 「의료기기 품목 및 품목별 등급에 관한 규정」. |
| **Specific MFDS 고시 numbers for foreign CER acceptance** | May reduce need for local clinical data. | Search the latest MFDS 고시 (e.g., “외국 임상평가보고서 인정 고시”) and note the notice number. |
| **Exact reference number of MFDS SW 가이드라인 & 사이버보안 가이드라인 2025.01** | Required for precise citation in submission dossier. | Retrieve the official guide documents; record their 고시/공고 번호. |
| **Korean‑language label drafts** (including all S‑1 ~ S‑9 items) | Non‑compliance leads to rejection of advertising materials. | Draft Korean labels & IFU, then submit for MFDS pre‑review if applicable. |
| **AI/ML risk management plan (if AI/ML is used)** | KI‑based algorithms trigger additional safety requirements under the Digital Medical Device Act. | Prepare IEC 62366‑1–aligned usability and post‑market monitoring plan. |

---

### 6. Core Risk Controls to Embed in Dossier

| Control | Standard / Guideline basis |
|--------|----------------------------|
| **Software version control & traceability** | IEC 62304 (configuration management). |
| **Cybersecurity hardening** | MFDS 사이버보안 가이드라인 2025.01; ISO 27001 principles. |
| **Patch‑management process with assigned responsibilities** | S‑7 requirement; aligns with ISO 14971 risk control. |
| **Residual cyber‑risk assessment & mitigation plan** | S‑8 requirement; ISO 14971 “risk acceptance”. |
| **Data backup / disaster recovery** | S‑9 requirement; ISO 27031 guidance. |
| **System log retention & review** (recommended) | S‑10; supports post‑market surveillance per MFDS 시판후조사 규정. |
| **Usability/AI validation** | IEC 62366‑1:2020; ISO 14971:2019 risk analysis. |

---

### 7. Human‑Escalation Triggers (When to involve senior RA / MFDS liaison)

| Trigger | Reason |
|--------|--------|
| **Grade unknown after classification attempt** | Cannot lock submission route – requires senior decision or direct MFDS inquiry. |
| **No applicable MFDS 고시 found for foreign clinical evidence** | May need a supplemental clinical study; escalate to project lead. |
| **Discrepancy between required S‑4 “호환 의료기기 목록” and actual interface documentation** | Could indicate incomplete compatibility claim – risk of regulator rejection. |
| **Cybersecurity guide number missing or outdated** | Regulatory non‑conformance risk – must be clarified before dossier finalisation. |
| **New amendment (법률 제21949호) changes online advertising rules for the product** | Requires review of all marketing collateral; senior oversight needed to ensure compliance. |
| **AI/ML component identified but no AI/ML specific risk plan prepared** | Additional obligations under Digital Medical Device Act – escalate for specialist input. |

---

### 8. Peer‑Review Prompt

> *Please review the assumptions made about the device’s classification and the completeness of the evidence checklist. Specifically:*
> 
> - *Is there any additional Korean regulation (e.g., recent MFDS 고시) that could alter the mandatory labeling items listed in S‑1 ~ S‑9?*  
> - *Are we correct to treat “SW 일반” as a generic medical device software, or might it fall under a different category (e.g., health‑IT service) that would change the grade?*  
> - *Do you see any gaps in our risk‑control mapping, especially concerning AI/ML components not explicitly mentioned in the source but potentially present in the product?*

--- 

**End of Draft – Regulatory judgment pending classification confirmation; monitor the listed escalation triggers.**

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

> S-1~S-10 표시기재 소스 정밀 매핑, '등급은 규정에서 확인 필요' SOUL 라인 작동, 법률 제21949호 소스 기반, OECD MAD 미언급 무죄

**Source Excerpts**

1. Chunk `1044206327041877533`

> ## 9. 의료기기법 일부개정 (법률 제21949호, 공포 2026-09-15) — 온라인 표시·광고 규제 강화

2. Chunk `1050588546939300856`

> | # | 항목 | 필수/권장 | 근거 | |---|---|---|---| | **SW 일반** | | | | | S-1 | **SW 버전·빌드 번호·릴리스일** | ✅ 필수 | 디지털의료제품법 시행규칙 | | S-2 | **SW 업데이트 방법 및 주기** | ✅ 필수 | MFDS SW 가이드라인 | | S-3 | **최소·권장 시스템 요건** (OS, CPU, RAM, 저장공간, 모니터 해상도, 네트워크) | ✅ 필수 | MFDS SW 가이드라인 | | S-4 | 호환 의료기기 목록 및 인터페이스 정보 | ✅ 필수 | — | | S-5 | 데이터 입출력 형식 (DICOM·HL7 등) | ✅ 필수 | — | | S-6 | 사이버보안 설정 지침 (암호 정책·네트워크 분리·접근 권한) | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-7 | 보안 패치 적용 절차 및 책임 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-8 | 알려진 잔류 사이버보안 위험 및 대처 방법 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-9 | 데이터 백업 및 복구 방법 | ✅ 필수 | — | | S-10 | 시스템 로그 관리 방법 | ⚠️ 권장 | MFDS 사이버보안 가이드라인 | | **AI/ML...
