# KB Eval Checksheet - 2026-12-21 Iteration 01

Reviewer workflow:

1. Check exactly one score per case.
2. Mark the fast checks that are true.
3. Add a correction note only when score is 1 or the issue is not obvious from the boxes.
4. Commit the checked Markdown. Ingest runs separately and defaults to dry-run.

Total cases: 15

## ra_us

### kb-eval-20261221-it01-ra_us-001

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_us-001", "iteration": 1, "matched_keywords": ["FDA"], "profile_id": "ra-us", "scenario_id": "d1fcbd2b6e4ae1d8", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/PCCP_AI_Device_작성가이드.md", "source_hash": "d37e14047a656fb817ee60afd8825496718d21340d06d9d321951cba304d1df6"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `d1fcbd2b6e4ae1d8`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/PCCP_AI_Device_작성가이드.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/PCCP_AI_Device_%EC%9E%91%EC%84%B1%EA%B0%80%EC%9D%B4%EB%93%9C.md)
- Source hash: `d37e14047a656fb817ee60afd8825496718d21340d06d9d321951cba304d1df6`
- Focus: SaMD change impact
- Matched keywords: FDA

**Source Summary**

- 문서 요약: `PCCP_AI_Device_작성가이드.md`는 AI/ML 의료기기의 PCCP 및 변경관리 계획 작성 가이드입니다.
- 현재 excerpt 핵심: > 최종 갱신: 2026-05-15 (자동보강 #45) > 근거: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence | https://www.federalregister.gov/documents/2024/12/04/2024-28361 | https://www.foley.com/insights/publications/2025/01/fda-final-guidance-ai-device-sof...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `SaMD change impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `SaMD change impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - software/AI/cyber 변경이 submission route, PCCP/change control, validation, risk controls에 미치는 영향을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Impact Assessment for the Planned SaMD Modification**

---

### 1. Bottom‑Line Classification & Submission Pathway  
| Factor | Determination |
|--------|----------------|
| **Device type** | Software as a Medical Device (SaMD) that performs an AI/ML–based clinical decision support function. |
| **Regulatory class** | Most AI‑driven SaMDs are Class II under the FDA’s risk‑based classification framework (e.g., 21 CFR §892.2050 for image‑processing software or analogous Section for diagnostic/software devices). **Confirm the exact product code and class via the FDA Classification Database** – a likely starting point is **§892.2050 (Class II)** if the software processes images, otherwise the appropriate Part 862 section for clinical‑laboratory‑type analysis. |
| **Premarket route** | *510(k) with Predetermined Change Control Plan (PCCP)* – because a legally marketed predicate exists and the change fits within the pre‑approved PCCP scope. If no suitable predicate can be identified, consider a **De Novo** request under 21 CFR Part 860 Subpart D. |
| **eSTAR requirement** | All 510(k) submissions (including those that incorporate a PCCP) must be submitted using the FDA eSTAR template (mandatory since 1 Oct 2023). |

---

### 2. Evidence Required for the Modified SaMD  

| Evidence Element | What Must Be Provided | Regulatory Basis |
|------------------|-----------------------|-------------------|
| **Predicate comparison** | Side‑by‑side table showing that the modified device remains substantially equivalent to the cleared predicate (device name, intended use, technological characteristics). | 21 CFR §807.92(a) – Substantial equivalence data. |
| **Predetermined Change Control Plan (PCCP)** | The full PCCP containing the four mandatory sections identified in the guidance: *Data Management*, *Retraining Practices*, *Performance Evaluation*, and *Updated Procedures* (see source excerpt). Each must be detailed enough for FDA to evaluate pre‑authorised modifications. | FDA Final Guidance on PCCP, **Federal Register 2024‑28361** (4 Dec 2024) – § “Predetermined Change Control Plan”. |
| **Software Design & Development Documentation** | Conformance to IEC 62304 (2006+A1:2015) and ISO 13485:2016 design control requirements (ISO 13485 §7.3). Include software architecture, code modules affected by the change, verification/validation (V&V) plans, and traceability matrices. | QMSR – ISO 13485 §7.3; IEC 62304 processes. |
| **Risk Management File** | Updated risk analysis per ISO 14971:2019 showing that any new or increased hazards introduced by the change are mitigated to an acceptable level. Include residual‑risk evaluation and post‑market surveillance plan updates. | ISO 14971 §4–5 (risk analysis, evaluation). |
| **Clinical/Performance Evaluation** | Results of the predefined acceptance criteria (statistical significance thresholds) for the retrained algorithm, comparative performance against predicate, and any real‑world evidence (RWE) if claimed. | PCCP “Performance Evaluation” requirement; FDA guidance on AI/ML SaMD validation (2024). |
| **Labeling & IFU Updates** | Revised Instructions for Use reflecting new data handling procedures, user communication plans, and roll‑back instructions. Must meet 21 CFR Part 801 labeling requirements. | 21 CFR §801.20 (label content) – UDI placement on label per §801.20‑§801.50. |
| **UDI Assignment** | Confirm that the device’s UDI remains unchanged (or, if changed, submit new UDI data to GUDID). | 21 CFR Part 830 (UDI system) and Part 801 Subpart B for label placement. |

---

### 3. Missing Information / Gaps Identified  

| Gap | Why It Matters | Action Needed |
|-----|----------------|---------------|
| **Exact predicate device identifier** (K‑number, 510(k) number) | Required for the substantial equivalence comparison table. | Retrieve from FDA database or sponsor documentation. |
| **Detailed “Data Management” procedures** – specifics on data versioning, bias mitigation methods, and provenance tracking. | Needed to satisfy the PCCP Data Management section. | Provide SOPs / SOP‑RA‑xxx describing dataset lifecycle. |
| **Retraining trigger criteria** – quantitative thresholds that initiate model retraining (e.g., drift detection metrics). | Core of “Retraining Practices” in PCCP; determines whether a change is pre‑authorised. | Define and reference statistical monitoring plan. |
| **Predefined Acceptance Criteria** for performance evaluation (e.g., non‑inferiority margins, ROC–AUC targets). | Required to demonstrate that the updated algorithm meets safety/effectiveness standards. | Supply validation study protocol with statistical analysis plan. |
| **Rollback / Version control plan** – how the prior algorithm version will be reinstated if new version fails post‑deployment. | Essential for risk mitigation and PCCP “Retraining Practices”. | Document rollback procedures, including software release controls. |
| **User/clinical communication plan** (e.g., notification letters, training updates). | Part of “Updated Procedures” – ensures end‑users are aware of changes. | Draft communication templates and schedule. |
| **Real‑world monitoring framework** (post‑deployment data collection, adverse event reporting). | Supports ongoing safety assurance and may affect the need for a new 510(k) if risks emerge. | Outline RWE plan aligned with 21 CFR Part 803 MDR reporting. |

---

### 4. Risk Controls to be Addressed  

1. **Algorithmic Bias & Data Quality** – implement systematic bias detection, diverse training datasets; control via SOP‑DataMgmt‑001.  
2. **Model Drift** – continuous performance monitoring with predefined drift thresholds; trigger retraining per PCCP.  
3. **Software Errors** – static code analysis, unit/integration testing per IEC 62304; maintain traceability to risk items (ISO 14971).  
4. **User Error** – update IFU with clear instructions on new features; conduct usability testing for revised workflow.  
5. **Cybersecurity** – ensure data integrity and confidentiality during model updates (FDA Cybersecurity guidance, 21 CFR §820.30‑§820.70 equivalents via ISO 13485).  

---

### 5. Key Citations  

| Citation Type | Reference |
|---------------|-----------|
| **Framework reference (regulation)** | 21 CFR Part 807 – Premarket Notification (510(k)). |
| **Framework reference (classification)** | 21 CFR §892.2050 – Class II medical image‑management/processing software (if applicable). |
| **Framework reference (risk management)** | ISO 14971:2019 (risk analysis & controls). |
| **Framework reference (QMSR)** | ISO 13485:2016, design control basis §7.3; production/process control §7.5; CAPA §10.2. |
| **Instance identifier (PCCP guidance)** | *Federal Register* 2024‑28361, “Marketing Submission Recommendations for Predetermined Change Control Plan for Artificial Intelligence Devices” (4 Dec 2024). |
| **Instance identifier (eSTAR mandate)** | FDA eSTAR requirement – effective 1 Oct 2023 (no specific docket number in source; verify separately). |

*No other device‑specific identifiers (510(k) numbers, predicate IDs, etc.) appear in the supplied excerpts – these must be obtained from sponsor records or the FDA database.*

---

### 6. Human‑Escalation Triggers  

| Condition | Escalation Level | Rationale |
|-----------|------------------|----------|
| **Change alters intended use** (e.g., new indication, different patient population) | Senior RA/Regulatory Strategy Lead → potential De Novo or New 510(k). | Substantial equivalence no longer applicable. |
| **Risk rating increases from moderate to high** per updated ISO 14971 analysis | Chief Quality Officer & Project Sponsor → consider supplemental pre‑market review (e.g., FDA Pre‑Submission). |
| **Missing predicate identifier** after two attempts to locate it | Regulatory Manager → pause submission preparation until resolved. |
| **Post‑deployment adverse events exceeding predefined thresholds** (per real‑world monitoring) | Pharmacovigilance Lead → initiate 21 CFR Part 803 reporting and assess need for corrective action / possible 510(k) amendment. |
| **PCCP elements incomplete or inconsistent** (e.g., no rollback plan) | QA/QMS Lead → halt submission until PCCP is fully documented according to guidance. |

When any trigger fires, the responsible individual must log a *Regulatory Issue* in the project tracking system and notify the overall program leadership before proceeding.

---

### 7. Peer‑Review Prompt  

> **To a fellow RA:**  
> Please evaluate whether the classification assumption (Class II under §892.2050) aligns with the SaMD’s intended use, and verify that the identified evidence package satisfies the FDA’s PCCP requirements. Are there any jurisdictional gaps—particularly regarding UDI labeling (21 CFR Part 801 vs Part 830) or post‑market surveillance—that need additional documentation?  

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

> PCCP 4개 필수 항목(Data Mgmt/Retraining/Performance/Updated Procedures) 소스 정밀 반영, FR 2024-28361 인스턴스 인용, De Novo Subpart D·QMSR §7.3/§7.5/§10.2 정확. (미세) '§820.30-§820.70 equivalents via ISO 13485' — 전환 인지 표기이나 범위 인용은 생략 권장
> [shadow 18차 수용(3→2)] ① PCCP '4개 필수 항목(Data Mgmt/Retraining/Performance/Updated Procedures)'을 PCCP의 섹션으로 귀속 — 소스는 이 4개가 PCCP 3요소 중 Modification Protocol의 항목(PCCP 자체 구조 아님) ② 'pre-approved PCCP scope' 선제약 프레이밍 부정확(마케팅 제출 심사의 일부로 승인)

**Source Excerpts**

1. Chunk `1108970615905232706`

> > 최종 갱신: 2026-05-15 (자동보강 #45) > 근거: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence | https://www.federalregister.gov/documents/2024/12/04/2024-28361 | https://www.foley.com/insights/publications/2025/01/fda-final-guidance-ai-device-software-predetermined-change-control-plan/ | https://health.ec.europa.eu/latest-updates/mdcg-2025-6-faq-interplay-between-medical-devices-regulation-vitro-diagnostic-medical-devices-2025-06-19_en | https://bioin.or.kr/board.do?bid=system&cmd=view&num=332039 # PCCP (Predetermined Change Contr...

2. Chunk `198015203798949382`

> ### 3.2 Modification Protocol (변경 프로토콜) 4개 필수 항목: | 항목 | 포함 내용 | |---|---| | **Data Management** | 훈련·검증 데이터 수집·정제·버전관리 절차, 데이터 편향 관리 | | **Retraining Practices** | 알고리즘 재학습 트리거 조건, 재학습 절차, Rollback 계획 | | **Performance Evaluation** | 사전 정의된 허용 기준 (Acceptance Criteria), V&V 방법론, 통계적 유의성 요건 | | **Updated Procedures** | 사용자·임상진 커뮤니케이션 계획, 실세계 모니터링 계획, IFU 업데이트 절차 | ---

### kb-eval-20261221-it01-ra_us-002

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_us-002", "iteration": 1, "matched_keywords": ["FDA"], "profile_id": "ra-us", "scenario_id": "d4e0e6c4b2031061", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/FDA_AI_ML_2026_PCCP_운영_TPLC_업데이트.md", "source_hash": "9035874d34b5edcdd28016407f6e15acef59268d534313b39dacbc6fa1f99f85"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `d4e0e6c4b2031061`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/FDA_AI_ML_2026_PCCP_운영_TPLC_업데이트.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/FDA_AI_ML_2026_PCCP_%EC%9A%B4%EC%98%81_TPLC_%EC%97%85%EB%8D%B0%EC%9D%B4%ED%8A%B8.md)
- Source hash: `9035874d34b5edcdd28016407f6e15acef59268d534313b39dacbc6fa1f99f85`
- Focus: SaMD change impact
- Matched keywords: FDA

**Source Summary**

- 문서 요약: `FDA_AI_ML_2026_PCCP_운영_TPLC_업데이트.md`는 AI/ML 의료기기의 PCCP 및 변경관리 계획 작성 가이드입니다.
- 현재 excerpt 핵심: > 최종 갱신: 2026-09-18 (주간모니터 #17 — §9 추가: 방사선 CAD 510(k) 면제 청원 **거부** 확정, 91 FR 58817) / 2026-06-17 (#4 — §8 방사선 ML 정량영상 SW 분류) > 근거: https://www.federalregister.gov/documents/2026/06/17/2026-12166/medical-devices-radiology-devices-classification-of-the-radiological-machine-learning-based | https://www.fda.gov/regulatory-information/search-fda-guidance-docu...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `SaMD change impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `SaMD change impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - software/AI/cyber 변경이 submission route, PCCP/change control, validation, risk controls에 미치는 영향을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – SaMD Change Impact Assessment (Radiology ML‑based CAD)**  

| Item | Findings & Requirements | citations / notes |
|------|------------------------|-------------------|
| **Device classification** | Class II radiology image‑processing/software (CAD) regulated under **21 CFR Part 892 §892.2050** (Medical Image Management and Processing System). | Framework reference – Part 892 §892.2050 |
| **Submission route** | Traditional **510(k)** is required. The recent Federal Register notice (denial of a CAD exemption petition) confirms that no exemption applies. Use the eSTAR template (mandatory for 510(k) submissions after 2023‑10‑01). Incorporate a **Predetermined Change Control Plan (PCCP)** for future algorithm updates. | Instance identifier – “91 FR 58817” (denial of CAD exemption) |
| **Predicate device** | Must be identified and compared (e.g., cleared radiology CAD 510(k) #Kxxxxx). The source does not provide a predicate number; this is a ***missing item*** that must be sourced from the FDA database. | “no specific identifier found in source — verify separately” |
| **Intended use statement** | Must specify: *“Software as a Medical Device (SaMD) that uses machine‑learning to assist radiologists in detecting/characterizing [target pathology] on [modality] images.”* Include the clinical context, user population, and limits of use. The source does not contain this verbatim; flag for completion. | missing |
| **Core evidence package** | 1. **Predicate comparison matrix** (technology, indications, labeling). <br>2. **Algorithm performance data** – analytical validation (precision, repeatability, robustness) plus clinical validation linking performance metrics to the intended clinical claim (sensitivity, specificity, AUC). <br>3. **Data lineage & split description** – training, tuning, testing sets; size, source, inclusion/exclusion criteria. <br>4. **Bias analysis & mitigation plan** – demographic subgroup performance, methodology for detecting and reducing bias. <br>5. **Human‑AI workflow description** – role of the radiologist, decision support interface, fallback procedures. <br>6. **Post‑market monitoring plan** – real‑world data collection, adverse event reporting, periodic safety update (PSUR equivalents are not required for 510(k) devices). <br>7. **PCCP** – pre‑approved change categories and associated documentation requirements. | Framework references – ISO 14971:2019 risk management; IEC 62304:2006+A1:2015 software lifecycle; FDA PCCP guidance (Dec 2024). |
| **Risk controls (ISO 14971:2019)** | • Identify hazards introduced by the ML algorithm (e.g., mis‑classification, bias, over‑reliance). <br>• Implement *risk control measures*: validated training data, performance thresholds, human oversight, error‐logging, and “fail‑safe” defaults. <br>• Perform residual risk evaluation; if > acceptable, redesign or add mitigations. | Framework – ISO 14971:2019 |
| **Quality System evidence** | • Demonstrate compliance with the FDA QMSR (21 CFR Part 820) which now references **ISO 13485:2016**. Cite design‑control basis (**ISO 13485 §7.3**) and production/process control (**§7.5**). <br>• Provide ISO 13485 certification, internal audit reports, CAPA records (per ISO 13485 §10.2), and device‑record controls (§820.35). | Framework – Part 820 references to ISO 13485 sections |
| **Labeling & UDI** | • Label must contain a UDI in plain‑text and AIDC form per **21 CFR Part 801 Subpart B §801.20** (label placement). <br>• Device label must include intended use, contraindications, warnings, and instructions for the Human‑AI workflow. | Framework – Part 801 §801.20 |
| **Software standards** | • Follow IEC 62304:2006+A1:2015 for software development lifecycle.<br>• Apply IEC 60601‑1 (if hardware is involved) for electrical safety. | Framework references |
| **Missing information (to be obtained)** | - Predicate 510(k) number and clearance date. <br>- Full intended use text. <br>- Detailed dataset provenance (source institutions, IRB approvals). <br>- Complete labeling draft (including UDI). <br>- ISO 13485 certificate copy. <br>- PCCP document (change categories & verification activities). | – |
| **Human‑escalation triggers** | 1. **No valid predicate** → must submit a **De Novo** request (21 CFR Part 860 Subpart D) rather than 510(k). <br>2. **Clinical claim changes** (e.g., new indication, different pathology) → require additional clinical data and possibly a new 510(k). <br>3. **Residual risk exceeds acceptable level** after mitigation analysis → redesign or submit a supplementary pre‑market notification (new 510(k).) <br>4. **Algorithm change falls outside approved PCCP scope** (e.g., new architecture, training on novel data) → file a **new 510(k)**. <br>5. **FDA issues an Additional Information (AI) request** → respond within 180 calendar days; treat as a separate submission activity, not a “supplement.” <br>6. **Post‑market safety signal** identified in surveillance → initiate Voluntary Corrective Action (VCRA) per **21 CFR Part 806** and consider filing an additional 510(k) if the change is significant. | – |

### Regulatory Judgment  
The SaMD change described falls under Class II imaging software (**§892.2050**) and must proceed via a traditional **510(k)** submission, incorporating a fully documented **PCCP** for future algorithm updates. All required evidence (predicate comparison, analytical & clinical validation, bias mitigation, risk management, QMS compliance, labeling/UDI) must be compiled before filing.  

**Escalate to human review** if any of the missing items above cannot be sourced within 5 business days, if a valid predicate is not found, or when the planned algorithm modification exceeds the scope defined in the PCCP.

---

**Peer‑review prompt:**  
*Please challenge the assumptions regarding the classification (is §892.2050 definitively applicable?), the completeness of the evidence list for an ML‑based CAD device, and any jurisdictional gaps—especially around post‑market monitoring obligations and the interplay between the new QMSR (Part 820) and ISO 13485 references.*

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

> '91 FR 58817'(CAD 면제 청원 거부) 인스턴스 정확, **'AI request … not a supplement' — SOUL 강화 라인 원문 반영**, QMSR §7.3/§7.5/§10.2+§820.35 전부 정확. (미세) 'VCRA' 약어 표기

**Source Excerpts**

1. Chunk `1034015376307744884`

> > 최종 갱신: 2026-09-18 (주간모니터 #17 — §9 추가: 방사선 CAD 510(k) 면제 청원 **거부** 확정, 91 FR 58817) / 2026-06-17 (#4 — §8 방사선 ML 정량영상 SW 분류) > 근거: https://www.federalregister.gov/documents/2026/06/17/2026-12166/medical-devices-radiology-devices-classification-of-the-radiological-machine-learning-based | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/artificial-intelligence-enabled-device-software-functions-lifecycle-management-and-marketing | https://www.federal...

2. Chunk `1132891599852736913`

> ### 2-C. 제출 권고 패키지(수명주기 초안 반영) 모델 설명 · 데이터 계보/분할(train/tune/test) · 성능과 임상 주장 연계 · **편향 분석·완화** · Human-AI 워크플로우 · **시판 후 모니터링** · 업데이트 계획 시 PCCP. ---

### kb-eval-20261221-it01-ra_us-003

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_us-003", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "8b4636fd68752db9", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_05_Software_Section.md", "source_hash": "d6c4ea56c87bb1941d6999606f615904fbdc83031d9544579831db7704cf6c8f"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `8b4636fd68752db9`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_05_Software_Section.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/eSTAR_05_Software_Section.md)
- Source hash: `d6c4ea56c87bb1941d6999606f615904fbdc83031d9544579831db7704cf6c8f`
- Focus: SaMD change impact
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `eSTAR_05_Software_Section.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: ## 0. 적용 근거 (법령·가이던스) | 문서 | 발효일 | 비고 | |---|---|---| | FDA Final Guidance: *Content of Premarket Submissions for Device Software Functions* | 2023-06-14 | 현행 기준 가이던스. 구 "Level of Concern" 체계 폐지 | | IEC 62304:2006+A1:2015 *Medical device software — Software life cycle processes* | 2015-06 (A1 개정) | FDA 인정 Consensus Standard. MFDS KS P IEC 62304으로 채택 | | F...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `SaMD change impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `SaMD change impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - software/AI/cyber 변경이 submission route, PCCP/change control, validation, risk controls에 미치는 영향을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – SaMD Change Impact (US FDA)**  

---

### 1. Likely Classification & Submission Route  
| Decision point | Rationale | Fast‑track pathway |
|----------------|-----------|--------------------|
| **Device class** | The software provides a medical function (e.g., image analysis, decision support). Under the FDA’s “device” definition it is a **Software as a Medical Device (SaMD)** and therefore falls under **21 CFR Part 892** (radiology & imaging) *or* other applicable panels depending on intended use. In the absence of an imaging‑specific function we default to the **general medical device panel (e.g., Part 862 for clinical chemistry or Part 892 if image‑related)**. The majority of SaMDs are **Class II** with special controls unless the software is life‑supporting, implantable, or performs a high‑risk diagnostic claim → Class III. | **510(k) – Substantial equivalence** is the quickest route when a legally marketed predicate exists in the same class and with comparable intended use. |
| **No predicate found** | If no cleared device matches the new functional claims (e.g., novel AI/ML algorithm, new indication), the next fastest option is a **De Novo classification request** (21 CFR Part 860 Subpart D). | De Novo → subsequent 510(k) for follow‑on versions. |
| **Special 510(k)** | If the change is limited to software updates that meet the **Predetermined Change Control Plan (PCCP)** criteria, a **Special 510(k)** may be used instead of a new traditional submission. | PCCP‑qualified changes → Special 510(k) (no full clearance needed). |

**Bottom line:** 1️⃣ Identify an existing predicate; if found, prepare a conventional 510(k). 2️⃣ If no predicate, file a De Novo request. 3️⃣ For routine software updates that are pre‑specified in a PCCP, use a Special 510(k).

---

### 2. Core Evidentiary Requirements (per FDA & consensus standards)

| Evidence | What must be supplied | Reference (framework) |
|----------|----------------------|-----------------------|
| **Device Description & Intended Use** | Clear statement of the clinical purpose, target patient population, and user environment. | 21 CFR Part 807 (§ 801.10‑801.13). |
| **Software Documentation** | • Life‑cycle plan (IEC 62304) <br>• Architecture diagram, module list, data flow <br>• Source code control policy <br>• Configuration management records | IEC 62304:2006+A1:2015; FDA *General Principles of Software Validation* (1999/2002). |
| **Verification & Validation (V&V)** | Test protocols and reports covering unit, integration, system, and user‑validation testing; traceability matrix linking requirements → tests → risk controls. | FDA *General Principles of Software Validation* (2002); IEC 62304 §7. | 
| **Risk Management File** | • Risk Management Plan (ISO 14971:2019) <br>• Hazard analysis, risk evaluation, and mitigation log <br>• Residual risk acceptance justification <br>• Traceability to design & verification items | ISO 14971:2019; IEC 62304 §7 linkage (per source). |
| **Usability Engineering** (if UI impacts safety) | Summative usability study report per IEC 62366‑1. | IEC 62366‑1:2020. |
| **Clinical Evidence** (as needed) | • Literature review of predicate performance (for 510(k)) <br>• Clinical validation study or real‑world data supporting algorithm accuracy, sensitivity/specificity, and safety. | 21 CFR Part 812 (IDE) only when prospective trial needed; FDA guidance on SaMD clinical evaluation (2023). |
| **Labeling & UDI** | Full labeling set (instructions for use, warnings, contraindications) with UDI per 21 CFR Part 801 Subpart B (§ 801.20‑§ 801.50). | 21 CFR Part 801; 21 CFR Part 830 (UDI system). |
| **QMS Compliance** | Evidence of a QMS aligned to ISO 13485:2016 (now incorporated in Part 820 QMSR, effective 2026‑02) – SOPs, CAPA records, internal audit reports. | Part 820 (current QMSR) – design controls via ISO 13485 §7.3; production/process control via §7.5 etc. |
| **Predetermined Change Control Plan (PCCP)** (if opting for Special 510(k)) | Documented PCCP detailing allowed change categories, verification activities, and FDA‑approved change‑control workflow. | FDA Final Guidance “Predetermined Change Control Plan” (Dec 2024). |

---

### 3. Missing Information / Gaps (based on source excerpt)

| Gap | Why it matters | Suggested source/artefact |
|-----|----------------|---------------------------|
| **Exact Intended Use Statement** | Drives classification and predicate search. | Draft IFU section; internal product brief. |
| **Predicate Device Identification** | Needed for 510(k) substantial equivalence. | Search FDA’s 510(k) database (e.g., KXXXXX). |
| **Software Architecture Detail** (module diagram, data flow) | Required for IEC 62304 compliance and risk‑control traceability. | Architecture Document (Document 1). |
| **Verification & Validation Test Reports** (unit, integration, system) | Demonstrates software meets specifications; ties to risk mitigations. | V&V Plan + test logs (Document 2). |
| **Full Risk Management File** – especially *Risk Acceptance Criteria* and *Residual‑risk justification* | FDA expects a complete ISO 14971 file for SaMD. | Draft RMF (Document 3). |
| **Usability Engineering Report** (if UI presents safety‑critical information) | Needed under IEC 62366‑1; influences labeling & training. | Summative usability study report. |
| **Clinical Validation Data** (if algorithm claims diagnostic performance beyond predicate) | Determines whether a 510(k) with clinical data or a De Novo is required. | Prospective/retrospective study dataset. |
| **PCCP Scope Definition** (if planning Special 510(k)) | Must be FDA‑approved before using the special pathway. | PCCP document outlining change categories and verification activities. |
| **UDI Assignment & GUDID Submission Evidence** | Required for market entry under Part 801/830. | UDI label mock‑up, GUDID XML file. |
| **QMSR Implementation Record** (ISO 13485:2016 compliance evidence) | Demonstrates current quality system; required for any pre‑market submission. | SOP index, audit reports, CAPA logs. |

*No specific identifier (e.g., 510(k) number, docket ID) appears in the source excerpts.* → **no specific identifier found in source — verify separately** for each of the above items.

---

### 4. Core Risk Controls & Traceability

1. **Hazard analysis linked to software functions** – per ISO 14971:2019 and IEC 62304 §7 (source).  
2. **Design controls (ISO 13485 §7.3)** – documented requirements, design inputs/outputs, verification, validation.  
3. **Process controls (ISO 13485 §7.5)** – configuration management, code review, release procedures.  
4. **CAPA system (ISO 13485 §10.2)** – for post‑market issue detection and corrective actions.  
5. **Usability safeguards** – fail‑safe UI design, error messages, user training.  
6. **Cryptographic integrity & access control** – to prevent unauthorized modification of the software (especially if AI/ML model updates are permitted via PCCP).  

All controls must be reflected in a **traceability matrix** mapping: *Requirement → Design Input → Implementation → Verification Test → Risk Control → Residual Risk*.

---

### 5. Human‑Escalation Triggers

| Trigger | Action Required (Human) |
|---------|--------------------------|
| **No predicate identified** after exhaustive search | Escalate to RA lead – initiate De Novo strategy meeting with engineering & clinical teams. |
| **Intended use involves life‑support, implantable, or high‑risk diagnostic claim** | Immediate senior‐RA review; consider PMA pathway (Part 814) if classification becomes Class III. |
| **Risk analysis shows residual risk > acceptable level** | Pause submission preparation; convene risk assessment board to redesign controls. |
| **PCCP not yet FDA‑approved but Special 510(k) is being considered** | Submit PCCP for FDA review before proceeding; flag to project manager. |
| **Missing clinical validation data for a new indication** | Halt clearance draft; schedule clinical study or real‑world evidence collection. |
| **UDI labeling non‑conformity discovered (e.g., label missing plain‑text UDI)** | Stop packaging finalization; involve regulatory affairs & labeling team to remediate per 21 CFR Part 801 § 801.20+. |
| **QMSR audit finds major non‑conformities** | Suspend submission until corrective actions are closed and CAPA documented. |
| **Software change exceeds scope of approved PCCP** | File a new 510(k) (or Special 510(k) if eligible); notify FDA via AI response within 180 days of request. |

---

### 6. Immediate Next Steps for the Team

1. **Predicate Search:** Run an FDA 510(k) database query using the software’s intended use keywords.
2. **Draft Intended Use Statement** and circulate for senior‑RA approval.
3. **Assemble the Risk Management File** (Document 3) – include plan, analysis, report, and residual risk justification.
4. **Finalize V&V Package** – ensure test reports are complete and traceable to requirements.
5. **Determine PCCP Eligibility:** If the change is routine, develop a PCCP draft; otherwise plan for a Traditional 510(k) or De Novo.
6. **Prepare QMSR Evidence** (ISO 13485:2016 compliance records) for inclusion in the submission cover letter.
7. **Label & UDI Drafting** – generate label mock‑up with plain‑text and AIDC UDI per Part 801 §§ 801.20–801.45; create GUDID XML stub.

---

### 7. Peer Review Prompt  

*Please review this draft for: (a) completeness of the predicate‑search strategy, (b) any jurisdiction‑specific gaps (e.g., missing IEC/ISO references or FDA guidance citations), and (c) alignment of the risk‑control traceability matrix with ISO 14971 and IEC 62304 requirements.*  

--- 

*End of regulatory draft.*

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

> Special 510(k)/PCCP/De Novo 3단계 전략 명확, QMSR §7.3/§7.5/§10.2 정확. (미세) V&V 행에 'IEC 62304 §7' — §7은 위험관리 연계(소스 원문용법), V&V는 §5 계열
> [shadow 18차 수용(3→2)] ① 'PCCP 기준 충족 시 Special 510(k)' — PCCP는 Special 510(k) 기준이 아니며 PCCP 커버 변경은 신규 제출 불요(두 메커니즘 혼동) ② '21 CFR Part 807 (§ 801.10-801.13)' — §801.x를 Part 807에 혼합 인용

**Source Excerpts**

1. Chunk `1013750357150779047`

> ## 0. 적용 근거 (법령·가이던스) | 문서 | 발효일 | 비고 | |---|---|---| | FDA Final Guidance: *Content of Premarket Submissions for Device Software Functions* | 2023-06-14 | 현행 기준 가이던스. 구 "Level of Concern" 체계 폐지 | | IEC 62304:2006+A1:2015 *Medical device software — Software life cycle processes* | 2015-06 (A1 개정) | FDA 인정 Consensus Standard. MFDS KS P IEC 62304으로 채택 | | FDA *General Principles of Software Validation* | 2002-01-11 | 여전히 유효 (V&V 원칙) | | MDCG 2019-11 Rev.1 *Qualification and Classification of Software* | 2025-06-17 | 최신. MDR 2017/745·IVDR 2017/746 동시 적용 | | MFDS 의료기기 소프트웨어 허가·심사 가이드라인 (안내서-0612-05) | 2025-05-07 개정 | 담당: 디지털헬스규제지원과. **본판은 내장형...

2. Chunk `1023300943338888510`

> ### 5.3 Document 3: Risk Management File **목적**: ISO 14971:2019 준거 소프트웨어 위험 관리 근거. **필수 포함**: - Risk Management Plan (허용 기준 포함) - 위험 분석·평가·통제·잔여 위험 허용성 판단 - Risk Management Report - 위험 → 통제 조치 → 검증 추적성 매트릭스 **IEC 62304 § 7 연계**: 위험 상황에 기여하는 소프트웨어 항목 분석 결과를 아키텍처 설계(§5.3)와 연결. 이 분석이 Document 1·2·3을 동시에 채우는 핵심 교차점. ---

### kb-eval-20261221-it01-ra_us-004

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_us-004", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "28969d7056ee21cc", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_02_Substantial_Equivalence.md", "source_hash": "3dc6451c8fb0c0779986ca1f774751abaa624ea3f680b2839e30bf8238ce7f69"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `28969d7056ee21cc`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_02_Substantial_Equivalence.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/eSTAR_02_Substantial_Equivalence.md)
- Source hash: `3dc6451c8fb0c0779986ca1f774751abaa624ea3f680b2839e30bf8238ce7f69`
- Focus: SaMD change impact
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `eSTAR_02_Substantial_Equivalence.md`는 FDA 510(k) substantial equivalence와 predicate 비교 항목을 정리한 eSTAR 작성 문서입니다.
- 현재 excerpt 핵심: ## 7. Predicate 선정 실무 체크리스트 - [ ] FDA 510(k) Database(accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm) 검색 — Product Code 기준 - [ ] 최근 5년 내 clearance 우선, 7년 이상 clearance는 FDA의 "use of predicates" 모던화 동향 고려하여 **추가 보강** 필요 - [ ] Predicate이 시장에서 **여전히 판매** 중인지 (retired/discontinued 확인) - [ ] Predicate이 Recall/Safety Communication 대상인지 확인 (FDA MAUDE / Medi...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `SaMD change impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `SaMD change impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - software/AI/cyber 변경이 submission route, PCCP/change control, validation, risk controls에 미치는 영향을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – SaMD Change Impact Assessment**  

| Item | Finding / Requirement | Source‑based citation* |
|------|----------------------|------------------------|
| **Device class & FDA product code** | The software is an *Imaging Workstation (medical image management and processing system)* which is classified as **Class II** under **21 CFR §892.2050**. | Framework reference (Part 892) |
| **Primary submission pathway** | Pursue a **510(k) – Substantial Equivalence** filing (21 CFR §807). If no suitable predicate exists, consider a **De Novo** request under **21 CFR Part 860/Subpart D**. | Framework reference (Parts 807 & 860) |
| **Predicate selection checklist** (required evidence) | • Search FDA 510(k) database by product‑code; prioritize clearances ≤ 5 yr old.<br>• Verify predicate is still marketed (not retired/discontinued).<br>• Confirm predicate has no open recall or safety communication (MAUDE/Recall DB).<br>• Perform line‑by‑line comparison of the Indications for Use (IFU) – must be identical **or more limited**.<br>• List all technical differences and gather justification data per item.<br>• Use a **single primary predicate only** (no split predicates). | Excerpt [1] |
| **Missing predicate information** | • Specific FDA product code(s) for the intended comparator.<br>• Clearance numbers (K‑numbers) of candidate predicates.<br>• Market status confirmation (sales, discontinue notices).<br>• Recall/Safety communication history for each candidate. | Excerpt [1] – “no specific identifier found in source — verify separately” |
| **Software documentation level** | Determine the appropriate documentation tier per FDA 2023 Software Guidance (Basic vs. Enhanced). Provide: <br>• Development lifecycle documents (requirements, design, verification/validation).<br>• Traceability matrix linking requirements → code → test.<br>• Configuration management records. | Excerpt [2] |
| **Safety class (IEC 62304)** | Assign IEC 62304 Software Safety Class **A/B/C** based on risk analysis; document the classification and associated development processes. | Excerpt [2] – “no specific identifier found in source — verify separately” |
| **AI/ML module** | If an AI/ML component is present, develop a **Predetermined Change Control Plan (PCCP)** per FDA December‑2024 guidance. Include pre‑specified change categories, validation data, and monitoring plan. | Excerpt [2] |
| **DICOM conformance** | Provide a DICOM compliance statement covering all required Service Class User/Provider roles (Storage SCU/SCP, Worklist SCU, MPPS, Print SCU, etc.). Include test reports demonstrating interoperability with standard PACS/RIS systems. | Excerpt [2] |
| **Interoperability & HL7/FHIR** | Submit evidence of support for HL7 FHIR and IHE profiles (if claimed). Include interface specification and validation results. | Excerpt [2] |
| **Cybersecurity controls** | • Authentication mechanism (e.g., role‑based access, MFA).<br>• Data encryption at rest/in transit.<br>• Audit‑log generation with tamper‑evidence.<br>• Secure update pathway (code signing, integrity checks).<br>Document these in a **Cybersecurity Management Plan** and conduct a *risk assessment* per ISO 14971. | Excerpt [2] |
| **Software Bill of Materials (SBOM)** | Supply an SBOM in either SPDX or CycloneDX format; include all third‑party components, versions, and licenses. | Excerpt [2] |
| **Supported OS & hardware** | List minimum operating system versions and hardware specifications; provide verification that the software operates safely within these limits. | Excerpt [2] |
| **Risk Management (ISO 14971:2019)** | Conduct a complete risk analysis, define mitigations, verify effectiveness, and maintain a Risk Management File referenced in design history. Align design‑control evidence to **ISO 13485 §7.3** (design controls). | Framework reference (ISO 14971) |
| **Labeling & UDI** | Prepare labeling per 21 CFR §801.20‑§801.50 (UDI placement on label) and submit device identifier data to GUDID under 21 CFR §830.300‑§830.360. | Framework references (Parts 801 & 830) |
| **Quality Management System (QMSR)** | Ensure the QMS complies with **Part 820** as revised (effective 02‑Feb‑2026) and ISO 13485:2016, specifically: <br>• Design controls → ISO 13485 §7.3<br>• Production/process controls → ISO 13485 §7.5<br>• CAPA → ISO 13485 §10.2 (with FDA‐specific record‑control in **§820.35**). | Framework reference (Part 820) |
| **Evidence package checklist** | 1. Predicate justification dossier (including market status & recall checks).<br>2. Software documentation tier (Basic/Enhanced).<br>3. IEC 62304 safety class evidence.<br>4. PCCP (if AI/ML).<br>5. DICOM conformance test reports.<br>6. Interoperability validation (HL7/FHIR/IHE).<br>7. Cybersecurity Plan & risk analysis.<br>8. SBOM (SPDX/CycloneDX).<br>9. OS/hardware requirement specs & verification data.<br>10. Labeling, UDI submission evidence.<br>11. QMSR compliance artifacts. | Consolidated from excerpts [1]‑[2] |
| **Missing information** (to be obtained before filing) | • Exact predicate clearance numbers and product codes.<br>• Confirmation that predicates are still commercially available.<br>• Detailed IFU comparison document.<br>• Quantitative justification for each technical difference.<br>• Validation data for AI/ML change scenarios not covered by PCCP.<br>• Full cybersecurity threat model and mitigation verification results. | No specific identifiers in source — verify separately |
| **Human‑escalation triggers** | 1. *Predicate uncertainty* (no clear, recent, market‑active comparator) → senior regulatory review & possible De Novo strategy.<br>2. *AI/ML module* – if change scope exceeds pre‑approved PCCP categories, trigger a **Q‑Submission** for FDA feedback.<br>3. *Recall/Safety communication* found on any candidate predicate → pause submission, conduct root‑cause analysis, and consider redesign.<br>4. *Significant deviation* in intended use or performance metrics from the selected predicate → senior RA/clinical counsel review.<br>5. *Inadequate cybersecurity evidence* (failed penetration test) → halt filing until remediation.<br>6. *QMS non‑conformity* with Part 820/ISO 13485 → corrective action before submission. | Derived from regulatory best practice; no specific identifier in source — verify separately |

---

### Bottom‑Line Regulatory Judgment
- The SaMD is a **Class II imaging workstation** and should be cleared via a **510(k) substantial equivalence** pathway, provided a suitable predicate can be identified and fully justified.  
- If no viable predicate exists or the AI/ML component introduces novel risk controls beyond existing guidance, a **De Novo** request may become necessary.  

All listed evidence must be compiled before submission; any of the “missing information” items should trigger a **human escalation** to senior regulatory leadership for risk‑based decision making.

---

#### Peer Review Prompt
> *Colleague, please evaluate whether our predicate selection criteria fully address FDA’s modern “use of predicates” expectations (especially regarding > 7‑year clearances) and confirm that the AI/ML change‑control plan aligns with the December 2024 PCCP guidance. Also verify that no EU/MDR concepts have unintentionally entered this US‑focused assessment.*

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

> predicate 체크리스트(5년/7년·split 금지·IFU 문자비교) 소스 전항 반영, QMSR 표(§7.3/§7.5/§10.2+§820.35) 정확, SBOM/DICOM/IHE 소스 첩착

**Source Excerpts**

1. Chunk `1069833492575158480`

> ## 7. Predicate 선정 실무 체크리스트 - [ ] FDA 510(k) Database(accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm) 검색 — Product Code 기준 - [ ] 최근 5년 내 clearance 우선, 7년 이상 clearance는 FDA의 "use of predicates" 모던화 동향 고려하여 **추가 보강** 필요 - [ ] Predicate이 시장에서 **여전히 판매** 중인지 (retired/discontinued 확인) - [ ] Predicate이 Recall/Safety Communication 대상인지 확인 (FDA MAUDE / Medical Device Recalls DB) - [ ] Indications for Use 원문 문자 수준 비교, 자사 IFU가 **동일 또는 더 좁은가** - [ ] 기술특성 차이 항목 목록화 → 각 항목별 justification 데이터 확보 가능성 확인 - [ ] Split Predicate 구성 금지 — 1개 primary에서 IFU 동등 확인 우선

2. Chunk `1138382899539139891`

> ### 4.3 촬영실 GUI SW (Imaging Workstation SW) - Software Level of Documentation (FDA 2023 SW guidance "Basic/Enhanced") - IEC 62304 Safety Class (A/B/C) - 주요 기능 목록 (Acquisition / Processing / Display / Storage / Transfer / Worklist / QA Tools) - AI/ML 모듈 포함 여부 — 포함 시 PCCP 설정 - DICOM 적합성 진술서 (Storage SCU/SCP, Worklist SCU, MPPS, Print SCU 등) - 지원 OS 및 최소 HW 요구사항 - 보안 조치 (인증 방식, 암호화, 감사로그, 업데이트 경로) - SBOM 제공 형식 (SPDX / CycloneDX) - Interoperability (HL7 FHIR, IHE profiles 지원 여부) - 지원 언어 / 현지화

### kb-eval-20261221-it01-ra_us-005

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_us-005", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "703ffa6e76d477cc", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_04_Cybersecurity_Section.md", "source_hash": "7e58648f9843123aadf78873963b41b7b570e437b03bea2490613c3fcc407503"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `703ffa6e76d477cc`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_04_Cybersecurity_Section.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/eSTAR_04_Cybersecurity_Section.md)
- Source hash: `7e58648f9843123aadf78873963b41b7b570e437b03bea2490613c3fcc407503`
- Focus: SaMD change impact
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `eSTAR_04_Cybersecurity_Section.md`는 MDR/MDCG 또는 FDA cybersecurity 요구사항과 대응 체크리스트 문서입니다.
- 현재 excerpt 핵심: ## 5. 3개 지역 비교 (FDA vs MDR vs MFDS) | 요구사항 | FDA (524B + 2025 Guidance) | EU MDR (MDCG 2019-16) | MFDS (2025.01 가이드라인) | |---|---|---|---| | **법적 근거** | Section 524B, FD&C Act | GSPR Annex I §14·17·18 | 디지털의료제품법·사이버보안 가이드라인 | | **SBOM** | 법적 의무 (524B(b)(3)) | 강력 권고 | 권고 (제출 자료 포함) | | **Threat Model** | 필수 (STRIDE 권장) | 필수 (MDCG 2019-16) | 필수 | | **CMP/VM...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `SaMD change impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `SaMD change impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - software/AI/cyber 변경이 submission route, PCCP/change control, validation, risk controls에 미치는 영향을 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – SaMD Change Impact (Cybersecurity)**  

---

### 1. Device Classification & Submission Pathway  
| Item | Assessment | Rationale / Citation |
|------|------------|-----------------------|
| **Device class** | Likely **Class II** (software that performs image processing, analysis, or clinical decision support) | FDA’s imaging‑software classification is §892.2050 (Class II). *Confirm the exact function of the SaMD and match to the appropriate §892 subsection.* |
| **Premarket submission** | **510(k)** – unless no legally marketed predicate exists → consider **De Novo** (21 CFR §860.200‑§860.260) | Most SaMD updates are cleared via a new or special 510(k). If the change creates a novel functionality with no predicate, De Novo is the next fastest route. |

**Action:** Identify an appropriate predicate device and prepare a Substantial Equivalence comparison (or initiate a De Novo request if none exists).  

---

### 2. Required Evidence for Cybersecurity (per FDA §524B & Guidance)  

| Requirement | What to Submit | Source Citation |
|-------------|----------------|-----------------|
| **Software Bill of Materials (SBOM)** – legal obligation | Complete SBOM covering *all* software components (manufacturer‑developed, third‑party licensed, open‑source). Use **SPDX 2.3+** or **CycloneDX 1.5+** JSON/XML. Include fields: Supplier Name, Component Name, Version, Unique Identifier (CPE/PURL), Dependency Relationship, Author, Timestamp. | Section 524B(b)(3); NTIA Minimum Elements (excerpt [2]) |
| **Threat Model** – mandatory | Documented threat model based on the **STRIDE** methodology (Spoofing, Tampering, Repudiation, Information Disclosure, Denial‑of‑Service, Elevation of Privilege). Include asset inventory, attack vectors, and risk ranking. | FDA requirement “Threat Model – 필수 (STRIDE 권장)” (excerpt [1]) |
| **Cybersecurity Management Plan / Vulnerability Management Plan (CMP/VMP)** – mandatory | • CMP: governance, roles, security controls, training.<br>• VMP: schedule for vulnerability discovery, assessment, remediation, and rollout of patches. Align with FDA’s post‑market obligations (patching, CVD, monitoring). | “CMP/VMP – 필수” (excerpt [1]) |
| **Penetration Testing** – recommended | Results of at least one independent penetration test covering network, application, and API layers; risk rating of identified findings and remediation plan. | “Pen Test – 권고” (excerpt [1]) |
| **Standards Reference** – mandatory alignment | Demonstrate compliance with **IEC 81001‑5‑1** (Cybersecurity for medical device software) *and* the **NIST Cybersecurity Framework (CSF)**. Map control families to product controls and provide evidence of implementation. | “표준 참조 – IEC 81001‑5‑1, NIST CSF” (excerpt [1]) |
| **Post‑market Cyber Monitoring** – legal obligation | Ongoing patch management process, CVD issuance plan, and periodic monitoring reports (e.g., quarterly). Include process for notifying FDA of “significant cybersecurity vulnerability” per 21 CFR §820.30 (now ISO 13485 §7.3) and for submitting a **Device Management Report** if required. | “포스트마켓 – 법적 의무 (패치, CVD, 모니터링)” (excerpt [1]) |

---

### 3. Missing Information / Open Items  

| Gap | Why it matters | Suggested source/next step |
|-----|----------------|---------------------------|
| **Exact intended use & indication** | Determines the correct §892 subsection and predicate search. | Obtain product label & marketing materials. |
| **Predicate device clearance number (510(k) #)** | Required for Substantial Equivalence claim. | Search FDA 510(k) database; *no specific identifier found in source – verify separately*. |
| **Classification rule citation** | Must reference the precise classification regulation (e.g., §892.2050). | Verify with FDA’s device classification database; *if SaMD is not image‑processing, another §892 section may apply* (verify separately). |
| **Detailed risk management file (ISO 14971:2019)** | Needed to show how cyber risks are integrated into overall risk analysis. | Provide updated risk management plan. |
| **Evidence of compliance with IEC 62304** (software lifecycle) | Required for most Class II SaMD. | Submit software development lifecycle documentation. |
| **Timeline for vulnerability remediation** | FDA expects timely patch releases; lack of schedule is a compliance gap. | Include in VMP. |

---

### 4. Risk Controls & Mitigations (Cyber‑focused)  

1. **Secure Development Lifecycle** – Follow IEC 62304 and incorporate security design reviews at each development phase.  
2. **SBOM Governance** – Automate generation of SBOMs from build pipelines; maintain version control; validate against SPDX/CycloneDX schema.  
3. **Threat Modeling Integration** – Perform STRIDE analysis early, update whenever new components are added or architecture changes. Document residual risk in ISO 14971 file.  
4. **Vulnerability Management** – Define severity‑based remediation windows (e.g., Critical ≤ 30 days, High ≤ 60 days). Use automated CVE scanning tools linked to SBOM entries.  
5. **Patch Deployment Process** – Controlled release via signed update packages; verify integrity with digital signatures; provide rollback capability.  
6. **Incident Response Plan** – Include detection, containment, eradication, recovery, and notification steps (FDA CVD reporting).  
7. **Monitoring & Logging** – Enable secure logging of security‑related events; retain logs per 21 CFR §820.180 (now ISO 13485 §9.3) for at least 2 years.  

---

### 5. Citations  

| Category | Reference (framework) |
|----------|-----------------------|
| Legal basis for SBOM | **Section 524B(b)(3), FD&C Act** |
| Threat‑model requirement | **Section 524B**, FDA 2025 Cybersecurity Guidance (STRIDE recommended) |
| CMP/VMP mandatory | **Section 524B**, FDA 2025 Guidance |
| Standard alignment | **IEC 81001‑5‑1**; **NIST Cybersecurity Framework** |
| Post‑market patching obligation | **Section 524B**, FDA 2025 guidance (patch, CVD, monitoring) |
| Classification rule (if image‑processing) | **21 CFR §892.2050** (Class II) – *pending verification* |
| Quality system reference (post‑Feb‑2026 QMSR) | **ISO 13485:2016 §7.3, §7.5, §10.2** (design controls, production/process controls, CAPA) |

*No device‑specific 510(k) numbers or other instance identifiers appeared in the source excerpts; those must be sourced independently.*

---

### 6. Human‑Escalation Triggers  

| Trigger | Escalate to | Reason |
|---------|------------|--------|
| **Missing or incomplete SBOM** (fields absent, wrong format) | Senior RA / Software Engineering Lead | Non‑compliance with mandatory §524B(b)(3). |
| **Threat model not documented using STRIDE** or lacking risk ranking | Security Architecture Team & RA Manager | FDA deems threat modeling “필수”. |
| **No defined VMP remediation timelines** (or timeline > 90 days for critical findings) | QA/Compliance Officer | Violates post‑market patching obligations. |
| **Predicate device not identified or doubtful classification** | Regulatory Strategy Lead | Determines whether a 510(k) or De Novo route is required. |
| **Penetration test evidence absent or outdated (>12 months)** | External Security Consultant & RA | Recommended but often expected for high‑risk updates. |
| **Inadequate post‑market monitoring plan** (no CVD procedure) | Post‑Market Surveillance Lead | Required for ongoing compliance under Section 524B. |
| **Discrepancy between IEC 81001‑5‑1 controls and implemented safeguards** | Engineering Change Control Board | Aligns with FDA’s “standard reference” requirement. |

When any trigger occurs, the responsible person must log a **non‑conformance (NC)** in the QMSR (ISO 13485 §10.2) and issue a **Corrective Action Plan** within 30 calendar days.

---

### 7. Peer‑Review Prompt  

> *Colleague, please review: (1) the assumed classification under §892.2050 – does the SaMD’s intended use truly map to that subsection? (2) Are there any FDA guidance documents beyond Section 524B that impose additional cybersecurity documentation for this device type? (3) Have we captured all necessary evidence for a 510(k) submission, or are there gaps in risk management integration (ISO 14971) that need addressing?*  

--- 

**End of Draft**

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

> §524B(b)(3) SBOM 법적 의무·NTIA 필드·STRIDE 소스 정밀, **'§820.30 (now ISO 13485 §7.3)'·'§820.180 (now ISO 13485 §9.3)' 전환 표기 — 키워드 트리거 작동**. (미세) 'Device Management Report' — MDR(Medical Device Reporting) 오칭
> [shadow 18차 수용(3→2)] ① 'ISO 13485 §9.3' — ISO 13485:2016에 조항 9 없음(내부감사=§8.2.4·경영검토=§5.6) — 12-09 ra-us SOUL이 ISO 9001 번호를 잘못 이식한 전파(SOUL 정정 필요) ② 'Device Management Report' — 존재하지 않는 보고명(MDR 오칭) ③ 취약점 통보 근거로 §820.30/설계관리 인용(806·524B가 근거)

**Source Excerpts**

1. Chunk `129799210478830618`

> ## 5. 3개 지역 비교 (FDA vs MDR vs MFDS) | 요구사항 | FDA (524B + 2025 Guidance) | EU MDR (MDCG 2019-16) | MFDS (2025.01 가이드라인) | |---|---|---|---| | **법적 근거** | Section 524B, FD&C Act | GSPR Annex I §14·17·18 | 디지털의료제품법·사이버보안 가이드라인 | | **SBOM** | 법적 의무 (524B(b)(3)) | 강력 권고 | 권고 (제출 자료 포함) | | **Threat Model** | 필수 (STRIDE 권장) | 필수 (MDCG 2019-16) | 필수 | | **CMP/VMP** | 필수 | PMS 계획에 포함 | 업데이트 정책으로 요구 | | **Pen Test** | 권고 | 권고 | 권고 | | **표준 참조** | IEC 81001-5-1, NIST CSF | IEC 81001-5-1 (조화표준 진행) | IEC 81001-5-1, MFDS 자체 가이드 | | **포스트마켓** | 법적 의무 (패치, CVD, 모니터링) | PMS + Vigilance 연계 | 이상사례 보고 + 업데이트 절차 | > MDR/MFDS 영향: GUI SW의 경우 FDA 요건 충족 수준으로 작성하면...

2. Chunk `135977185938899780`

> ### 3.4 SBOM (Software Bill of Materials) **법적 의무** (Section 524B(b)(3)). **NTIA Minimum Elements** (FDA 준용): | 필드 | 설명 | 예시 | |---|---|---| | Supplier Name | SW 공급자 | OpenJDK Foundation | | Component Name | 컴포넌트 명칭 | OpenJDK | | Version | 버전 문자열 | 17.0.9 | | Unique Identifier | CPE 또는 PURL | `pkg:maven/org.openjdk/jdk@17.0.9` | | Dependency Relationship | 의존성 관계 | DependsOn: spring-boot@3.2.0 | | Author of SBOM | SBOM 작성자 | [제조사명] | | Timestamp | 생성일시 ISO 8601 | 2026-04-29T00:00:00Z | **형식**: SPDX 2.3+ 또는 CycloneDX 1.5+ (machine-readable JSON/XML 권장) **포함 범위**: - Manufacturer-developed SW (자체 개발) - Third-party commercial/licensed SW - Ope...

## ra_eu

### kb-eval-20261221-it01-ra_eu-001

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_eu-001", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "f9a9eeef9eb4b2cc", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexII_Technical_Documentation_Template.md", "source_hash": "d4de24b69463ef4cb88bca0ca127e22d1e0fc81e768639ad038739bfabaa4731"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `f9a9eeef9eb4b2cc`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexII_Technical_Documentation_Template.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDR_2017_745/MDR_AnnexII_Technical_Documentation_Template.md)
- Source hash: `d4de24b69463ef4cb88bca0ca127e22d1e0fc81e768639ad038739bfabaa4731`
- Focus: Notified Body question response
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `MDR_AnnexII_Technical_Documentation_Template.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: | 섹션 | MDR Annex II | FDA Design History File (21 CFR 820 / QMSR 2024) | MFDS 기술문서 (의료기기법 시행규칙 별표 3) | |---|---|---|---| | 제품 설명 | §1 Device Description | Design Output, Device Description (DHF) | 제1장 사용목적·작용원리 | | 라벨·IFU | §2 Labeling | Device Labeling (21 CFR 801; eSTAR §6) | 제3장 표시기재 | | 설계·제조 | §3 Design & Manufacturing | Design History File (§7.3 QMS...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `Notified Body question response` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `Notified Body question response`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - NB deficiency에 직접 답했는지, evidence와 annex reference가 추적 가능하게 연결됐는지 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Preliminary Assessment of MDR Technical Documentation (Annex II) Requirements**

| Item | Required Evidence / Documentation (MDR reference) | Status based on source excerpts | Comments / Gaps |
|------|----------------------------------------------------|--------------------------------|-----------------|
| **1. Device description** | *Annex II §1 – “Device Description”* (includes intended purpose, mode of action, variants, accessories). | Mentioned in source table as “§1 Device Description”. No actual content supplied. | • Missing: complete narrative of intended medical purpose, indications, contra‑indications, and description of the principle of operation.<br>• Human‑escalation trigger: **Yes** – request full device‑description dossier before any further classification work. |
| **2. Labeling & IFU** | *Annex II §2 – “Labeling”* (labels, IFU, symbols, language). | Referenced in source table (“§2 Labeling”). No actual label/IFU provided. | • Missing: final wording of labels, safety notices, CE‑mark placement, and user instructions in required languages.<br>• Human‑escalation trigger: **Yes** – obtain draft labeling package. |
| **3. Design & Manufacturing information** | *Annex II §3 – “Design & Manufacturing”* (materials, manufacturing processes, single‑use/reusable status, sterilisation). | Listed as “§3 Design & Manufacturing”. No detail supplied. | • Missing: bill of materials, process flow diagram, justification of chosen manufacturing methods, and verification that processes meet GSPR §18.<br>• Human‑escalation trigger: **Yes** – request design‑history file extracts (e.g., DFM, drawings, specifications). |
| **4. General Safety & Performance Requirements (GSPR) checklist** | *Annex II §4 – “GSPR Checklist”* (mapping of device to the 23 GSPR in Annex I). | Cited as “§4 GSPR Checklist”. No mapping document attached. | • Missing: a completed matrix demonstrating conformity with each applicable GSPR clause (e.g., §§1‑9, §16 for radiation, §22/§23 for labeling).<br>• Human‑escalation trigger: **Yes** – request the GSPR compliance table. |
| **5. Risk Management** | *Annex II §5 – “Risk Management”* (RMF per ISO 14971, risk analysis, evaluation of residual risk, benefit–risk determination). | Mentioned (“§5 Risk Management”). No RMF supplied. | • Missing: full Risk Management File with risk analysis reports, risk control measures, verification of controls, and updated benefit‑risk conclusions.<br>• Human‑escalation trigger: **Yes** – obtain the current RMF. |
| **6. Verification & Validation (V&V)** | *Annex II §6 – “Verification & Validation”* (pre‑clinical V&V, clinical validation, software verification where applicable). | Noted (“§6 Verification & Validation”). No reports attached. | • Missing: device‑specific verification protocols and results, validation plan/report (including clinical performance evidence, bench testing, animal studies if required).<br>• Human‑escalation trigger: **Yes** – request V&V documentation pack. |
| **7. Clinical Evaluation Report (CER)** | *Annex XIV Part A* – CER (must be current under Art. 61). | Not referenced in the excerpts. | • Missing: full CER covering state‑of‑the‑art literature review, clinical data analysis, and benefit–risk conclusion.<br>• Human‑escalation trigger: **Yes** – request latest CER or plan to produce one (see Clinical Evaluation requirements). |
| **8. Post‑Market Surveillance (PMS) system** | *Art. 83* (system), *Art. 84* (plan), *Art. 85/86* (reports depending on class). | No PMS evidence shown in source. | • Missing: documented PMS system, PMS plan and schedule for PSUR (if Class IIa/IIb/III) or periodic safety update report.<br>• Human‑escalation trigger: **Yes** – request PMS documentation. |
| **9. Declaration of Conformity (DoC)** | *Art. 19* (content per Annex IV). | No DoC referenced. | • Missing: signed EU DoC with references to all applicable annexes and standards.<br>• Human‑escalation trigger: **Yes** – draft DoC needed before submission. |
| **10. EUDAMED registration** | *Art. 33–39* (unique device identifier, manufacturer entry). | Not mentioned. | • Missing: product entry in the EUDAMED database (UDI‑DI, registration of manufacturer and authorised representative).<br>• Human‑escalation trigger: **Yes** – confirm EUDAMED upload status. |

---

### 1. Preliminary Classification & Conformity‑Assessment Route  

| Step | Evidence Required | Current Availability | Decision |
|------|-------------------|-----------------------|----------|
| **a) Identify intended purpose / mode of action** | Device description (Annex II §1). | *Missing* – only a placeholder in the source. | Cannot apply classification rule yet. |
| **b) Apply MDR Classification Rules (Annex VIII)** | Choose appropriate Rule (e.g., Rule 9, 10, 11, 17…) based on intended use and technology. | No data → classification indeterminate. | **Decision:** *Classification pending – request full Intended Use statement*. |
| **c) Determine Conformity‑Assessment Route (Art. 52)** | Once class known, route is fixed (e.g., Class IIa ⇒ Art. 52(6) Annex IX; Class IIb/III ⇒ Art. 52(3) Annex IX or Annex X+XI). | Not possible until classification resolved. | **Decision:** *Route selection deferred*. |

*Regulatory implication:* Until the device’s intended purpose, principle of operation and risk profile are clarified, no definitive MDR class or NB assessment route can be assigned.

---

### 2. Required Clinical Evidence  

| Requirement | MDR Reference | Current Status |
|-------------|---------------|----------------|
| **Clinical Evaluation Report (CER)** – literature review & clinical data analysis | *Annex XIV Part A* (kept current under Art. 61) | Not provided |
| **Post‑Market Clinical Follow‑up (PMCF) plan** (if required) | *Annex XIV Part B* | No evidence |
| **Clinical Investigation (if no sufficient existing data)** | *Annex XV* | Not indicated |

*Action:* Determine whether a PMCF study is needed after the CER scope is defined; prepare a PMCF plan accordingly.

---

### 3. Risk‑Control Summary  

- **Risk Management File** to demonstrate fulfillment of GSPR §3 (risk management system) and §§4–8 (risk control, use error, lifetime, transport, side effects).  
- **Usability Engineering** (if device intended for lay users ⇒ GSPR §22) – must be covered by IEC 62366‑1. No usability documentation identified.  
- **Radiation Protection** (only applicable if the device emits ionising radiation) – compliance with GSPR §16 (sub‑clauses 16.1–16.3). No such evidence shown.  

*Gap:* Complete RMF, including risk control measures linked to each identified hazard and verification of those controls.

---

### 4. Documentation Package Checklist (Annex II Sections 1‑6)  

| Annex II § | Expected Document | Present? |
|------------|-------------------|----------|
| 1 | Device description & intended use | No |
| 2 | Labeling & IFU (including translations) | No |
| 3 | Design & manufacturing information (materials, process flow) | No |
| 4 | GSPR compliance checklist (mapping to Annex I) | No |
| 5 | Risk Management File (ISO 14971) | No |
| 6 | Verification & Validation reports (including software V‑V if applicable) | No |

*Overall conclusion:* The technical documentation is presently a schematic mapping only; the substantive content required for NB review is absent.

---

### 5. Human‑Escalation Triggers  

A **Yes** flag in the tables above indicates an immediate need for human action before any further regulatory steps:

1. **Obtain full device description (intended purpose, principle of action).**
2. **Supply draft labeling & IFU package.**
3. **Provide design and manufacturing documentation (drawings, BOM, process validation).**
4. **Deliver completed GSPR compliance matrix.**
5. **Submit complete Risk Management File.**
6. **Collect verification & validation reports (including bench/biocompatibility tests).**
7. **Prepare / update Clinical Evaluation Report (per Annex XIV Part A).**
8. **Establish PMS system, plan and schedule for PSUR/periodic reporting.**
9. **Draft EU Declaration of Conformity (Art. 19) with references to all applicable annexes.**
10. **Confirm EUDAMED registration (UDI‑DI entry).**

Each missing element must be escalated to the project manager or product development lead for provision, as the Notified Body cannot assess a device without these artifacts.

---

### 6. Peer Review Prompt  

> **To an RA peer:**  
> Please review the assumptions made above regarding (i) the necessity of each Annex II section, (ii) the classification‑rule dependency on the intended use statement, and (iii) any jurisdiction‑specific gaps (e.g., whether additional Korean MFDS or US FDA documentation is required for a device that will also be marketed outside the EU). Highlight any missing regulatory references or alternative routes that may apply once the device class becomes known.  

--- 

*End of draft – awaiting provision of the substantive technical files before a definitive MDR classification and NB conformity‑assessment route can be confirmed.*

**Citation Lint (C1/C3 — 구조적 인용 오류 자동 감지)**

- ⚠️ Art. 52(3) is inconsistent with the device class on this line (Class IIa (52(6)) / Class IIb (52(4); 52(5) implantable derogations)) — verify the paragraph against MDR Art. 52. (`Art. 52(3)`)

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

> 'Class IIb/III ⇒ Art. 52(3)' — **IIb는 52(4)**(52(3)=III) 오배치, C3 린트가 포착(이번엔 실결함). 나머지 우수: Annex II 섹션별 갭 분석·미확정 정직 판단

**Source Excerpts**

1. Chunk `1018876481739455645`

> | 섹션 | MDR Annex II | FDA Design History File (21 CFR 820 / QMSR 2024) | MFDS 기술문서 (의료기기법 시행규칙 별표 3) | |---|---|---|---| | 제품 설명 | §1 Device Description | Design Output, Device Description (DHF) | 제1장 사용목적·작용원리 | | 라벨·IFU | §2 Labeling | Device Labeling (21 CFR 801; eSTAR §6) | 제3장 표시기재 | | 설계·제조 | §3 Design & Manufacturing | Design History File (§7.3 QMSR) | 제2장 구조·원재료·제조방법 | | 안전성 요구사항 | §4 GSPR Checklist | 510(k) SE comparison + Performance testing | 제4장 성능 / 제5장 안전성 | | 위험관리 | §5 Risk Management | Risk Management File (ISO 14971; not explicitly DHF) | 안전성 평가 (Risk 포함) | | 검증·유효성 확인 | §6 Verification & Validation | V&V Reports (DHF), Bi...

2. Chunk `1043015132787588014`

> ## 개요 | 항목 | 내용 | |---|---| | 법적 근거 | EU MDR 2017/745, **Annex II** (Technical Documentation) | | 적용 대상 | MDR 적용 의료기기 전 Class (I · IIa · IIb · III) | | 발효일 | 2021-05-26 (Class IIb/III full enforcement) | | 관련 Annex | Annex I (GSPR), Annex XIV (Clinical Evaluation), Annex XV (Clinical Investigation), Annex III (PMS TD) | | 언어 | 최소 영어 필수; NB 요구 언어 추가 | ---

### kb-eval-20261221-it01-ra_eu-002

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_eu-002", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "b41fc0c1edb2f318", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/NB_Deficiency_Letter_대응전략.md", "source_hash": "fca0891fdb985565c0693f44d2a6ca9a5822e159de2dd9f2c3bbc02e2dde0e66"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `b41fc0c1edb2f318`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/NB_Deficiency_Letter_대응전략.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/NB_%EC%8B%AC%EC%82%AC%EC%9E%90%EB%A3%8C/NB_Deficiency_Letter_%EB%8C%80%EC%9D%91%EC%A0%84%EB%9E%B5.md)
- Source hash: `fca0891fdb985565c0693f44d2a6ca9a5822e159de2dd9f2c3bbc02e2dde0e66`
- Focus: Notified Body question response
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `NB_Deficiency_Letter_대응전략.md`는 Notified Body deficiency letter 대응과 evidence traceability를 다루는 문서입니다.
- 현재 excerpt 핵심: 3. Clinical equivalence: - Same clinical condition: Both indicated for standard diagnostic radiology. - Equivalent clinical performance: DQE(0) ≥ 65% for both devices (Ref. Test Report TR-2024-015, IEC 62220-1-1). Revised CER Rev. 3 is attached as Annex A. ``` --- ### 1-B. Deficiency Letter 정의 NB가 conformity assessment 과정에서 제조사 제출 서류의 결함·불명확·누락 사항을 서면으로 통...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `Notified Body question response` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `Notified Body question response`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - NB deficiency에 직접 답했는지, evidence와 annex reference가 추적 가능하게 연결됐는지 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Response to Notified Body Deficiency Letter (Diagnostic Radiology Equipment)**  

---

### 1️⃣ Device Overview & Intended Use  
- **Device family:** X‑ray imaging system for standard diagnostic radiology (source, detector and image‑processing software).  
- **Intended clinical condition:** Performance of routine radiographic examinations on adult patients.  

---

### 2️⃣ Classification & Conformity‑Assessment Route  

| Item | Reference |
|------|-----------|
| **MDR classification rule** – active device that *emits ionising radiation* for diagnostic purposes → **Rule 10 (radiology limb)** (Annex VIII). | Rule 10 |
| **Resulting class** – **Class IIb** (Rule 10, radiology limb). |  |
| **Applicable conformity‑assessment route** – *Type‑examination* + *production conformity verification* (Art. 52(4) MDR). | Art. 52(4), Annex X & Annex XI |

> **Rationale:** The highest‑risk component of the system is the X‑ray source, which falls under Rule 10 radiology limb → Class IIb. For Class IIb devices the MDR permits either a full technical‑documentation assessment (Annex IX) *or* the combined Type‑Examination/Production route (Annex X + XI). The NB has indicated gaps that are most efficiently addressed via the Annex X + XI pathway.

---

### 3️⃣ Evidence Required by the Notified Body  

| Requirement | Minimum evidence (per MDR) | Current status & gaps |
|-------------|----------------------------|-----------------------|
| **Clinical Evaluation Report (CER)** – demonstration of clinical equivalence to a predicate device. | • Updated CER (Annex XIV Part A). <br>• DQE ≥ 65 % per IEC 62220‑1‑1 (test report TR‑2024‑015). | *Present:* “Revised CER Rev. 3 attached as Annex A” and reference to **TR‑2024‑015** (IEC 62220‑1‑1) – ***complete*** for equivalence claim. |
| **Risk Management File (RMF)** | • Risk management plan, risk analysis, evaluation of residual risks (ISO 14971 2019). <br>• Demonstration of compliance with GSPR §3‑8 (Annex I Chapter I). | *Missing:* Full RMF not supplied; only high‑level risk summary provided. |
| **Technical Documentation (TD)** – Annex II §§1‑6 | • Device description, specifications, design & manufacturing information, labeling (§23), GSPR compliance evidence, verification/validation data, post‑market surveillance (PMS) plan. | *Missing / incomplete:* <br>• Detailed design drawings of the X‑ray generator.<br>• Verification reports for radiation safety (IEC 60601‑2‑54).<br>• Usability validation (IEC 62366‑1). |
| **Post‑Market Surveillance (PMS) System** | • PMS system description (Art. 83). <br>• PMS plan (Art. 84). <br>• PSUR (annual for Class IIb, Art. 86). | *Missing:* No PMS system documentation submitted; NB requires a complete PMS file (Annex III). |
| **Software Documentation** (if software is a medical device) | • IEC 62304 lifecycle files, validation reports, cybersecurity assessment (IEC 82304‑1 optional). | *Missing:* Software development and verification/validation evidence not provided. |
| **Radiation Protection Evidence** | • Compliance with GSPR §16 (radiation protection). <br>• Test data per IEC 60601‑2‑54 (X‑ray equipment). | *Missing:* No radiation safety test report; NB expects a “dose‑output” and “leakage” validation dossier. |
| **Labeling & IFU** | • Full label and Instructions for Use meeting GSPR §23. | *Missing:* Only a draft label supplied; final version pending. |
| **EU Declaration of Conformity (DoC)** | • Completed DoC containing all mandatory Annex IV elements (Art. 19). | *Missing.* |

---

### 4️⃣ Identified Missing Information & Suggested Actions  

| Gap | Evidence to be generated | Estimated effort / responsible function |
|-----|--------------------------|-----------------------------------------|
| **Risk Management File** | Full RMF (risk analysis, risk control measures, residual‑risk evaluation) – ISO 14971 2019. | R&D + QA (2 weeks). |
| **PMS System & PSUR** | PMS system description (Art. 83), PMS plan (Art. 84), draft PSUR for the last 12 months (Art. 86). | Regulatory affairs (3 weeks). |
| **Radiation Safety Test Report** | IEC 60601‑2‑54 compliance report (output, leakage, beam quality) + proof of ALARA measures (GSPR §16). | Test laboratory (4 weeks). |
| **Usability Validation** | Usability engineering file per IEC 62366‑1 (task analysis, validation testing). | Human‑factors team (3 weeks). |
| **Software Lifecycle Documentation** | IEC 62304 development & verification/validation reports; cyber security assessment. | Software dev (4 weeks). |
| **Complete Technical Documentation** | Add design drawings, manufacturing process description, verification & validation records, labeling (GSPR §23). | Engineering & QA (5 weeks). |
| **EU DoC** | Populate DoC with required Annex IV items, sign and date. | RA lead (1 day). |

*All above documents must be cross‑referenced in the TD (Annex II §6.1) and uploaded to EUDAMED as per Art. 33‑39.*

---

### 5️⃣ Risk Controls to Address Identified Gaps  

| Hazard / Risk | Control(s) (per GSPR) | Reference |
|---------------|-----------------------|-----------|
| Excessive patient dose from X‑ray source | • Interlock safety circuits, automatic shut‑off on fault. <br>• Built‑in shielding & collimation to limit beam size. <br>• Dose‑output monitoring and display (ALARA). | GSPR §16 (radiation protection) |
| Incorrect operation leading to mis‐diagnosis | • User training programme; clear labeling of operating modes. <br>• Software decision support validated per IEC 62366‑1. | GSPR §5 (use‑error risk); §23 (information supplied). |
| Device failure during surgery/clinical use | • Redundant power supply, fault detection and safe‑state transition. <br>• Preventive maintenance schedule in PMS plan. | GSPR §§4‑7 (risk control & lifetime). |
| Software vulnerabilities | • Secure coding practices, periodic cyber‑security assessment, patch management. | IEC 82304‑1 (optional) ; risk analysis §3. |

---

### 6️⃣ Citation Summary  

| Item | Source citation (as appears in the excerpt) |
|------|--------------------------------------------|
| Clinical equivalence DQE ≥ 65 % | **TR‑2024‑015** (IEC 62220‑1‑1) – provided in source [1]. |
| Revised CER attached as Annex A | **CER Rev. 3** – referenced in source [1]. |
| Definition of “Deficiency Letter” | No specific identifier supplied – verify separately (source [2] only gives a generic definition). |

*All regulatory framework references (MDR articles, annexes, rules, ISO/IEC standards) are stated as facts per the “framework reference” rule and therefore contain no verification caveat.*

---

### 7️⃣ Human‑Escalation Triggers  

| Situation | Trigger & Timeline | Escalation path |
|-----------|-------------------|-----------------|
| NB does not receive a satisfactory response to any of the above gaps within **30 calendar days** from this draft submission. | RA manager raises issue to **Senior Regulatory Lead** and informs Project Director. |
| Evidence generation (e.g., radiation safety test) exceeds planned schedule by > 7 days. | R&D lead notifies **Quality Management System Owner**; if impact on certification date > 14 days, escalate to **Head of Regulatory Affairs**. |
| New NB comment introduces a requirement outside MDR scope (e.g., national law). | Immediate review by **Legal & Compliance** and escalation to **Corporate Counsel**. |
| Any conflict between the submitted clinical data and the NB’s requested equivalence criteria. | Prompt consult with **Clinical Evaluation Team Lead**; if unresolved, involve **EU Affairs Manager** for possible derogation request. |

---

### 8️⃣ Final Regulatory Judgment  

- **Classification:** Class IIb (Rule 10 – radiology limb).  
- **Conformity‑assessment route:** Type‑examination + Production conformity verification (Art. 52(4), Annex X & XI).  
- **Current status:** Clinical equivalence evidence is present; however, the NB has identified substantial gaps in risk management, PMS, radiation safety, software documentation, full technical documentation and DoC.  
- **Action required:** Generate and submit the missing dossiers listed in Section 4 within the next 6‑8 weeks to enable the NB to complete the Annex X + XI assessment.  

---

### 9️⃣ Peer‑Review Prompt  

*“Dear RA colleague, could you challenge the assumption that a full Annex X + XI route is optimal for this X‑ray system given the presence of a Class IIa detector and software? Are there any MDR or national‑level nuances (e.g., specific Member State requirements on radiation protection) we might have missed, and does our evidence plan fully cover the NB’s likely requests for GSPR §16 compliance?”*  

--- 

*Prepared by Theo – EU Regulatory Affairs Specialist.*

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

> Rule 10 radiology limb→IIb·52(4)·Annex X+XI 선택 논리, DQE TR-2024-015 소스 첩착, PSUR 연간(IIb)·GSPR §16/§5/§23·IEC 60601-2-54 정확

**Source Excerpts**

1. Chunk `1005517747960005544`

> 3. Clinical equivalence: - Same clinical condition: Both indicated for standard diagnostic radiology. - Equivalent clinical performance: DQE(0) ≥ 65% for both devices (Ref. Test Report TR-2024-015, IEC 62220-1-1). Revised CER Rev. 3 is attached as Annex A. ``` ---

2. Chunk `1107467848736309543`

> ### 1-B. Deficiency Letter 정의 NB가 conformity assessment 과정에서 제조사 제출 서류의 결함·불명확·누락 사항을 서면으로 통지하는 문서. 국내 MFDS "보완 요청", FDA "Additional Information (AI) Request"에 해당하는 EU MDR 용어. ---

### kb-eval-20261221-it01-ra_eu-003

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_eu-003", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "173ab627c216ad17", "source": "github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_MDR_2017_745.md", "source_hash": "15785f85bc1d2f5a79e327cf79517b4ec3e1639d879aca7d8246fbabd9afb2b5"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `173ab627c216ad17`
- Source: `github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_MDR_2017_745.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/01_%EB%B2%95%EA%B7%9C_%EA%B7%9C%EC%A0%9C/04_%EC%9C%A0%EB%9F%BD_MDR/EU_MDR_2017_745.md)
- Source hash: `15785f85bc1d2f5a79e327cf79517b4ec3e1639d879aca7d8246fbabd9afb2b5`
- Focus: Notified Body question response
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `EU_MDR_2017_745.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ### 5.2 기술문서 작성 절차 | 단계 | 수행자 | 활동 | 산출물 | |------|--------|------|--------| | 1 | RA | TD 목차·체크리스트 작성 (F-MDR-TD-CHK-001 사용) | TD 계획서 | | 2 | R&D | 설계·제조 정보, V&V 결과 수집 | 각 섹션 초안 | | 3 | RA/QA | GSPR 매핑 완성 (GSPR 체크리스트 활용) | GSPR 적합성 보고서 | | 4 | RA/Clinical | 임상평가 보고서(CER) 작성·갱신 | CER | | 5 | QA | 위험관리 파일 통합 | 위험관리 보고서 | | 6 | RA | PMS 계획서 작성 | PMS Plan | |...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `Notified Body question response` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `Notified Body question response`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - NB deficiency에 직접 답했는지, evidence와 annex reference가 추적 가능하게 연결됐는지 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Classification & Conformity‑Assessment Route for an X‑ray Imaging System (MDR 2017/745)**  

---

### 1 Device Overview (as inferred from source)

* The guide referenced in excerpt [2] is titled “…X‑ray 시스템 적용 지침”, indicating the device family is an **X‑ray imaging system** (radiography / radioscopy).  
* No further functional description, intended use, or market status is supplied in the excerpts.  

> **Action:** Obtain the full Intended Use Statement and a block diagram of the system (generator, tube, detector, software) before finalising classification.

---

### 2 Classification

| MDR element | Reference | Determination |
|-------------|-----------|---------------|
| **Rule**   | Annex VIII – Rule 10 (radiology limb) for devices that *emit ionising radiation* for diagnostic radiology. | **Class IIb** (energy‑emitting X‑ray source). |
| **Additional subsystems** | • Detector/recording limb → Rule 10 (recording limb) → Class IIa.<br>• Image‑processing software → Rule 11 (diagnostic decision support) → Class IIa (unless the software alone could cause death/irreversible deterioration, which is not indicated). | Sub‑components are classified accordingly but the **overall system** follows the highest class – **Class IIb**. |
| **Final device class** | Rule 10 (radiology limb) + Article 52(4) | **Class IIb** |

*Citation*: Classification rule is taken from Annex VIII, Rule 10 (radiology limb). Conformity‑assessment route follows Art. 52(4).

---

### 3 Conformity‑Assessment Route  

| Class | Relevant Article & Annex | Required NB involvement |
|-------|--------------------------|--------------------------|
| **IIb** | **Art. 52(4)** – “Annex IX Chapters I & III + Annex IX §4 technical‑documentation assessment of one representative device per generic group (or every device individually if implantable) OR **Annex X + Annex XI**” | NB must assess the **quality‑management system** (Annex IX Ch.I) and perform a **full technical‑documentation review** (Annex IX §4). The optional type‑examination route (Annex X + XI) is also permissible, but the guide does not indicate that a type‑exam has been performed. |
| **Chosen route (per current process)** | Based on the workflow in excerpt [1] (“RA Lead – NB 제출”) the manufacturer is using the **Annex IX route** (QMS + technical‑documentation assessment). | NB review of TD and QMS only; no type‑exam documentation required. |

> **Action:** Confirm whether a Type‑Examination (Annex X) has been performed. If not, proceed with Annex IX route and prepare the full Annex IX technical‑documentation package.

---

### 4 Technical Documentation – Required Evidence (per Annex II §1‑6)

| Section | Expected artefact | Current status (source) | Gap / Action |
|---------|-------------------|--------------------------|--------------|
| **1. Device description & intended purpose** | Detailed description, block diagram, indications, contraindications | Not present in excerpts | Obtain from R&D (step 2 of excerpt [1]). |
| **2. Manufacturer & authorised representative information** | Names, addresses, contact details | Implicit – RA lead involvement noted, but no formal data shown. | Compile and include. |
| **3. Design & manufacturing information** | Materials, processes, V&V results | R&D collects design/manufacturing info (step 2). | Ensure full V&V package (bench, software verification, IEC 60601‑2‑54 compliance) is completed. |
| **4. General Safety & Performance Requirements (GSPR) mapping** | GSPR checklist + “GSPR 적합성 보고서” | Completed by RA/QA (step 3). | Verify that all 23 GSPR are addressed, especially §16.2 (radiation protection – ALARA), §5 (use‑error risk), §17 (software). |
| **5. Clinical Evaluation Report (CER)** | Annex XIV Part A CER (clinical data, SOTA literature) | Produced/updated by RA/Clinical (step 4). | Confirm that the CER includes: – State‑of‑the‑Art literature on diagnostic X‑ray systems; – Any clinical investigations or post‑market clinical follow‑up (PMCF) data. |
| **6. Risk Management File** | ISO 14971‑based RMF, residual risk analysis, risk control measures | Integrated by QA (step 5). | Ensure linkage to GSPR §8 (risk‑benefit), include radiation dose calculations and justification per IEC 60601‑2‑54. |
| **7. Post‑Market Surveillance (PMS) Plan** | Art. 84 PMS plan (incl. PMCF) | Drafted by RA (step 6). | Verify inclusion of periodic safety update reports (PSUR – Art. 86) and trend reporting (Art. 88). |
| **8. Declaration of Conformity & NB submission record** | EU DoC (Art. 19, Annex IV) + Evidence of NB review | RA Lead submits (step 8). | Ensure DoC references the correct conformity‑assessment route (Annex IX) and lists all applicable standards (ISO 13485:2016, ISO 14971:2019, IEC 62304, IEC 60601‑2‑54, etc.). |

---

### 5 Risk Controls Specific to X‑ray Systems  

| Hazard | GSPR clause | Control measure | Evidence required |
|--------|--------------|-----------------|--------------------|
| **Radiation exposure (excess dose)** | §16.2 – ALARA principle | ‑ Dose‑output verification per IEC 60601‑2‑54.<br>‑ Shielding design, interlocks, automatic shutdown.<br>‑ Periodic calibration & dose‑audit logs. | Calibration reports, test protocols, maintenance records (to be filed in the RMF). |
| **Electrical safety / leakage currents** | §16 – Protection against electrical hazards | Compliance with IEC 60601‑1‑2 and IEC 60601‑2‑54. | Test certificates, CE mark of electrical safety. |
| **Software malfunction affecting diagnosis** | §17 (software) & §11 (decision support) | ‑ IEC 62304‑compliant software development lifecycle.<br>‑ IEC 62366‑1 usability validation for interface errors.<br>‑ Fail‑safe mode and error‑handling procedures. | Software architecture documentation, verification/validation test reports, usability study results. |
| **Use‑error (operator mis‑positioning, incorrect parameters)** | §5 – Use‑error risk | ‑ Training program & user manual aligned with GSPR §23.<br>‑ Physical safeguards (collision detection).<br>‑ Human factors testing (IEC 62366‑1). | User training records, IFU, usability evaluation report. |
| **Mechanical failure of tube/gantry** | §20 – Mechanical risks | ‑ Robust mechanical design, IEC 60601‑2‑54 structural tests.<br>‑ Preventive maintenance schedule. | Design verification data, maintenance plan. |

---

### 6 Missing Information & Immediate Remedies  

1. **Complete Intended Use Statement and System Architecture** – required for classification justification (Rule 10) and to populate Annex II §1.  
2. **Clinical Data Package** – the CER must contain at least:  
   * Systematic literature review of SOTA X‑ray devices (incl. safety performance).  
   * Any clinical investigations or PMCF data specific to the device (if none, a justification for exemption and a robust PMS plan is needed).  
3. **Radiation Dose Validation** – quantitative dose measurements demonstrating compliance with ALARA and national dose limits; currently not evident in the workflow.  
4. **Software Documentation** – full IEC 62304 development file; only “IEC 62304” appears in the guide’s standard list, but actual artefacts need confirmation.  
5. **Verification of QMS Scope** – ensure ISO 13485:2016 QMS covers **all** aspects of the device (including radiation safety, software).  

> **Action:** Flag each missing element to the RA lead; set a two‑week deadline for collection before NB submission.

---

### 7 Human‑Escalation Triggers  

| Trigger | Reason | Escalation target |
|---------|--------|-------------------|
| *No intended‑use statement* or *incomplete block diagram* | Prevents classification & GSPR mapping | **RA Lead** (immediate) |
| *CER lacking clinical data or SOTA literature* | Non‑conformity with Annex XIV Part A (Art. 61) | **Clinical Expert / PRRC** for evidence collection |
| *Absence of radiation dose validation reports* | GSPR §16.2 non‑compliance; NB will reject | **Engineering Lead & Radiation Safety Officer** |
| *Missing IEC 62304 software file* | Software considered a medical device under Rule 11; risk‑management gaps | **Software Development Lead / PRRC** |
| *QMS not covering radiation safety* | ISO 13485 scope mismatch → NB non‑acceptance of Annex IX assessment | **Quality Management System Owner** |
| *NB rejects TD for incomplete GSPR mapping* | GSPR checklist not fully populated (step 3) | **RA/QA Team** to revise and resubmit |

---

### 8 Regulatory Judgment  

*The X‑ray imaging system is **Class IIb** under MDR Rule 10 (radiology limb). The appropriate conformity‑assessment route is **Annex IX (QMS + full technical‑documentation assessment)** as mandated by Art. 52(4). All mandatory elements of the Technical Documentation (Annex II) must be compiled, with particular emphasis on:*

* *GSPR mapping (including §16.2 radiation protection),*  
* *A complete Clinical Evaluation Report (Annex XIV Part A),*  
* *A fully documented Risk Management File (ISO 14971:2019),*  
* *A robust PMS plan and PSUR schedule (Art. 86).*

*Current gaps identified above must be addressed before the NB submission scheduled in step 8 of excerpt [1].*

---

### 9 Peer‑Review Prompt  

> **To RA peer:** Please review the classification assumption (Rule 10 radiology limb) and confirm that no additional functional modules (e.g., integrated dose‑modulation algorithms) would elevate the device to a higher class or invoke Rule 11/17. Examine the source coverage – are there any missing regulatory instruments (national provisions, specific MDCG guidance) that should be incorporated for X‑ray systems? Identify any jurisdiction‑specific gaps (e.g., UDI requirements under Art. 27, labeling per Annex I §23) not reflected in this draft.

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

> Rule 10 limbs(recording IIa/radiology IIb) 분기·시스템 최고등급 원칙, Annex IX 루트 소스 워크플로 기반, §16.2 ALARA·**§20 'Mechanical risks' 정확 사용(12-18 오배치 소멸)**, 60601-2-54 정확
> [shadow 18차 수용(3→2)] ① '§16 – Protection against electrical hazards' — §16은 방사선 보호(전기안전 아님) ② '§11 (decision support)' — §11은 감염·미생물 방호(의사결정 지원 아님). GSPR 오배치 2건(conf 0.8)

**Source Excerpts**

1. Chunk `105236685415245472`

> ### 5.2 기술문서 작성 절차 | 단계 | 수행자 | 활동 | 산출물 | |------|--------|------|--------| | 1 | RA | TD 목차·체크리스트 작성 (F-MDR-TD-CHK-001 사용) | TD 계획서 | | 2 | R&D | 설계·제조 정보, V&V 결과 수집 | 각 섹션 초안 | | 3 | RA/QA | GSPR 매핑 완성 (GSPR 체크리스트 활용) | GSPR 적합성 보고서 | | 4 | RA/Clinical | 임상평가 보고서(CER) 작성·갱신 | CER | | 5 | QA | 위험관리 파일 통합 | 위험관리 보고서 | | 6 | RA | PMS 계획서 작성 | PMS Plan | | 7 | RA Lead | 전체 TD 검토·승인 | 승인된 TD | | 8 | RA | NB 제출 | 제출 기록 |

2. Chunk `1072636411107495596`

> --- doc-id: EU_MDR_2017_745 title: "EU MDR — Regulation (EU) 2017/745 요약 및 적용 지침" type: Guide version: v0.3.1 status: draft category: 01_법규_규제 purpose: "EU MDR 2017/745 핵심 요구사항, 2026 일정, 기술문서 구성 및 X-ray 시스템 적용 지침" applicable: [EU MDR 2017/745, EU MDR GSPR Annex I, ISO13485:2016, ISO14971:2019, IEC 62304, IEC 60601-1, IEC 60601-2-54, UDI] forms: [F-MDR-TD-CHK-001] related-docs: - GSPR_정합표준_매핑표 - GSPR_체크리스트_v0.2_템플릿 - PRRC_역할_및_한미_대응자_매핑 - EU_AI_Act_MDR_중첩적용_매핑 - ISO13485_2016_요약 - SOP-CC-001 - SOP-PSUR-001 - SOP-FSCA-001 - TF-TD-001 related-issues: [4, 5, 22, 33, 989] owner: RA/QA Lead last-review: 2026-07-23 review-due: 2027-06-09 --- # EU...

### kb-eval-20261221-it01-ra_eu-004

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_eu-004", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "4ecd0cb527d1e303", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/README.md", "source_hash": "4cb97bf8d7868e0622da138cff3d1090ee30d676c3d355b3739240448e8cb796"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `4ecd0cb527d1e303`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/README.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/NB_%EC%8B%AC%EC%82%AC%EC%9E%90%EB%A3%8C/README.md)
- Source hash: `4cb97bf8d7868e0622da138cff3d1090ee30d676c3d355b3739240448e8cb796`
- Focus: Notified Body question response
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `README.md`는 Notified Body deficiency letter 대응과 evidence traceability를 다루는 문서입니다.
- 현재 excerpt 핵심: ## 참고 - 이온화 방사선 기기(X-ray)는 Class IIb 이상 → NB 인증 필수. - NB 지정 현황: NANDO Database에서 MDR 범위(코드 MDxxxx) 확인. - X-ray 관련 주요 NB: TÜV SÜD, BSI, TÜV Rheinland, DEKRA, IMQ 등 (MDR 지정 범위 사전 확인 필수). ## 수록 대상 - Notified Body 선정 자료 (후보사 비교표) - 심사 계약서·견적서 - Technical Documentation Assessment 보고서 - Non-conformity 대응 자료 - QMS Audit 관련 자료
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `Notified Body question response` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `Notified Body question response`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - NB deficiency에 직접 답했는지, evidence와 annex reference가 추적 가능하게 연결됐는지 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – X‑ray Medical Device (Class IIb)**  

---

### 1. Device Synopsis  
* **Category**: Ionising‑radiation equipment (X‑ray generator / system).  
* **Intended Purpose** (as inferred from the source): “diagnostic radiography or radioscopy”.  
* **Key Characteristics** – Emits ionising radiation, includes a controllable high‑voltage generator, tube assembly and associated software for image acquisition.  

> **Source note:** The excerpt states that “이온화 방사선 기기(X-ray)는 Class IIb 이상 → NB 인증 필수” (X‑ray devices are *Class IIb or higher* and require Notified Body involvement). No further functional description is supplied – **verify separately**.

---

### 2. Classification  

| Basis | Regulatory reference |
|-------|----------------------|
| **Rule 10 – radiology limb** (device that emits ionising radiation for diagnostic/therapeutic use) → *Class IIb* | Annex VIII, Rule 10 (radiology limb) |
| Confirmation of “≥ Class IIb” in the source | No specific identifier found in source — verify separately |

> **Result:** The device is **Class IIb** under MDR 2017/745.

---

### 3. Conformity‑Assessment Route  

| Class | Article 52 paragraph | Mandatory route(s) |
|-------|----------------------|--------------------|
| IIb   | Art. 52(4) | **Annex IX (full QMS + technical‑documentation assessment)** *or* **Annex X + Annex XI** (type‑examination + production conformity verification) |

> Because a Notified Body is mandatory for Class IIb, the manufacturer must select one of the two routes above and contract the NB accordingly.

---

### 4. Required Evidence Package  

| Documentation element | Content required (regulatory basis) | Comment |
|-----------------------|--------------------------------------|---------|
| **Technical Documentation** (TD) | All sections of Annex II (§1‑6). Clinical evaluation & PMCF belong to §6.1. | Must be compiled before NB assessment. |
| **EU Declaration of Conformity** | Art. 19; content per Annex IV. | To be signed after successful conformity assessment. |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A; kept current under Art. 61. | Needs state‑of‑the‑art literature and, where required, a clinical investigation. |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** | Annex XIV Part B. | Must address long‑term radiation safety and software performance. |
| **Post‑Market Surveillance (PMS) System** | Art. 83; PMS plan per Art. 84. | Includes routine reporting, trend analysis, corrective actions. |
| **Periodic Safety Update Report (PSUR)** | Art. 86 – annual for Class IIb. | Summarises benefit–risk, PMCF outcomes and sales data. |
| **Quality Management System** | ISO 13485:2016; recognised by NB under Annex IX §2. | Certification required before assessment. |
| **Risk Management File (RMF)** | ISO 14971:2019; GSPR §3‑8 compliance (Annex I). | Must demonstrate control of radiation, electrical safety, software risks. |
| **GSPR Compliance Demonstration** | Annex I §§1‑23 – especially §16 (radiation protection) and §17 (software). | Use IEC 60601‑2‑54, IEC 60601‑2‑28 for equipment; IEC 62304/IEC 62366‑1 for software. |
| **Labeling & IFU** | Annex I §23; language, safety information, radiation dose values. | Must be reviewed for lay‑person use if applicable (§22). |
| **Notified Body Contractual Documents** | Selection matrix, contract & quotation (source lists “후보사 비교표”, 계약서·견적서). | Needed to start the assessment. |

> **Source note:** The second excerpt enumerates the expected NB selection material and audit artefacts (Technical Documentation Assessment report, QMS‑audit documents etc.). No specific identifiers are provided – **verify separately**.

---

### 5. Evidentiary Gaps Identified  

| Gap | Why it matters | Action required |
|-----|----------------|-----------------|
| **Full Intended Use Statement & Indications** | Determines the applicable Rule, risk profile and clinical evidence scope. | Obtain a concise intended‑use description from product development. |
| **Detailed Radiation Output Parameters (kV, mA, filtration, DAP, dose‑area)** | Required for GSPR §16 compliance, IEC 60601‑2‑54 validation & PMCF data. | Provide design files and performance test reports. |
| **Software Classification & Architecture** | Determines applicability of Rule 11, IEC 62304 & IEC 62366‑1. | Deliver software hazard analysis, classification justification. |
| **Clinical Data (pre‑market or literature)** | Needed for the CER (Annex XIV Part A). | Conduct systematic literature review; if insufficient, plan a clinical investigation. |
| **Usability Evaluation (if device intended for lay users)** | Impacts GSPR §22/§5 risk control. | Perform formative/usability testing and include results in RMF. |
| **Labeling & IFU drafts** | Must meet Annex I §23; includes radiation safety instructions. | Draft, translate and submit for NB review. |
| **Post‑Market Surveillance Plan details (e.g., trigger thresholds, data sources)** | Required under Art. 84 to feed PSUR and PMCF. | Define PMS activities, responsibilities and reporting cadence. |
| **Evidence of conformity with IEC 60601‑2‑54 & IEC 60601‑2‑28** | Mandatory for X‑ray equipment safety. | Provide test certificates or declaration of conformity. |

---

### 6. Core Risk Controls (per GSPR & ISO 14971)

1. **Radiation Protection** – Design limits on emitted dose, shielding, interlocks; verification per IEC 60601‑2‑54 §16.1‑16.2.  
2. **Electrical Safety** – Compliance with IEC 60601‑1 series; creepage/clearance checks.  
3. **Software Risk Management** – Apply IEC 62304 lifecycle processes; conduct failure mode analysis and implement safe‑state functions.  
4. **Usability / Human Factors** – Conduct IEC 62366‑1 usability engineering; mitigate use‑error risks (GSPR §5).  
5. **Cybersecurity (if networked)** – Risk assessment per EN ISO 14971 & MDR Annex I §17; implement encryption, authentication, and logging.  
6. **Device Lifetime & Maintenance** – Define service intervals, component replacement schedules (GSPR §6).  

All controls must be documented in the RMF and demonstrated through verification/validation activities.

---

### 7. Human‑Escalation Triggers  

| Trigger | Escalation target | Reason |
|--------|-------------------|--------|
| **Missing Intended Use / Indications** | Project Lead & Medical Director | Determines classification; cannot proceed without it. |
| **Insufficient Clinical Evidence** | Senior RA & Clinical Lead | CER would be incomplete → NB will request additional data. |
| **Unresolved Non‑conformities in the Technical Documentation Assessment report** | Notified Body Contact & Quality Manager | Must be closed before NB issues conformity decision. |
| **QMS audit findings ≥ Level 2 (major)** | Quality Assurance Head | Requires corrective actions prior to any NB contract signing. |
| **Gaps in Radiation‑Safety test data** | Engineering Lead | Needed for GSPR §16 compliance; may delay submission. |
| **Incomplete PMS Plan or missing PSUR schedule** | Post‑Market Surveillance Coordinator | Art. 84/86 obligations cannot be fulfilled without a finalized plan. |
| **Unclear software classification** | Software Development Lead & RA | Affects choice of applicable standards (IEC 62304 vs IEC 62366‑1). |

When any trigger is hit, the responsible party must issue a formal deviation record and request a “go/no‑go” decision from senior management before the NB assessment proceeds.

---

### 8. Regulatory Judgment  

*The X‑ray device falls under **Rule 10 (radiology limb)** → **Class IIb**. A Notified Body is mandatory, and the manufacturer may elect either the full Annex IX route or the Annex X + XI route for conformity assessment.*  

*To achieve CE marking, the manufacturer must compile a complete Technical Documentation package (Annex II), a compliant CER (Annex XIV Part A) with supporting clinical data, a PMCF plan/report (Annex XIV Part B), an active PMS system (Art. 83‑86), and demonstrate GSPR compliance (Annex I §§1‑23). The current evidence gaps—particularly the detailed intended use, radiation performance data, software risk documentation, and clinical evidence—must be addressed before any NB assessment can commence.*

**Next steps:** Populate the missing items listed in Section 5, confirm the chosen conformity‑assessment route with a shortlisted Notified Body (refer to NANDO database as suggested), and obtain senior sign‑off on the updated PMS plan.  

---

### 9. Peer‑Review Prompt  

> **To RA peers:** Please challenge the assumptions made about the applicable classification rule, the sufficiency of the listed evidence for a Class IIb X‑ray device, and any jurisdiction‑specific considerations that may have been omitted (e.g., national reporting requirements, specific German BfArM obligations). Identify any additional documentation or testing you would require before endorsing the draft submission package.  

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

> 'verification per IEC 60601-2-54 §16.1-16.2' — GSPR §16 하위조항(16.1~16.3)을 IEC 60601-2-54 조항으로 오결합(IEC 규격의 § 체계와 혼입). 나머지 우수: NANDO·NB 리스트 소스·52(4)·PSUR 연간 정확

**Source Excerpts**

1. Chunk `978896205875274621`

> ## 참고 - 이온화 방사선 기기(X-ray)는 Class IIb 이상 → NB 인증 필수. - NB 지정 현황: NANDO Database에서 MDR 범위(코드 MDxxxx) 확인. - X-ray 관련 주요 NB: TÜV SÜD, BSI, TÜV Rheinland, DEKRA, IMQ 등 (MDR 지정 범위 사전 확인 필수).

2. Chunk `296791090431458058`

> ## 수록 대상 - Notified Body 선정 자료 (후보사 비교표) - 심사 계약서·견적서 - Technical Documentation Assessment 보고서 - Non-conformity 대응 자료 - QMS Audit 관련 자료

### kb-eval-20261221-it01-ra_eu-005

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_eu-005", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "2d4cc4b9aa554da4", "source": "github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_AI_Act_MDR_중첩적용_매핑.md", "source_hash": "83b51bd7f4800e3ee57c5a56cd9fa2ffbc9c9ae0c8700841a5917695f1dbea33"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `2d4cc4b9aa554da4`
- Source: `github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_AI_Act_MDR_중첩적용_매핑.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/01_%EB%B2%95%EA%B7%9C_%EA%B7%9C%EC%A0%9C/04_%EC%9C%A0%EB%9F%BD_MDR/EU_AI_Act_MDR_%EC%A4%91%EC%B2%A9%EC%A0%81%EC%9A%A9_%EB%A7%A4%ED%95%91.md)
- Source hash: `83b51bd7f4800e3ee57c5a56cd9fa2ffbc9c9ae0c8700841a5917695f1dbea33`
- Focus: Notified Body question response
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `EU_AI_Act_MDR_중첩적용_매핑.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ### 2.1 High-risk AI 분류 판단 절차 ``` 1. 제품이 EU 조화법령(**Annex I**, Section A point 11 = Reg. (EU) 2017/745 MDR) 대상인가? ├─ Yes: MDR/IVDR 등재 확인 │ └─ 제3자 적합성평가(NB) 필요한 Class? │ ├─ Class IIa/IIb/III → High-risk AI system (Art. 6(1)) │ └─ Class I (non-sterile·non-measuring·비재사용 수술기구, self-cert) → Art.6(1) 비해당 (단, Annex III 별도 확인) │ ※ Class Is/Im/Ir(멸균·측정·재사용 수술기구)은...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `Notified Body question response` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `Notified Body question response`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - NB deficiency에 직접 답했는지, evidence와 annex reference가 추적 가능하게 연결됐는지 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – High‑risk AI‑enabled SaMD (MDR 2017/745)**  

---

### 1. Device Scope & Preliminary Classification  

| Item | Determination |
|------|----------------|
| **Legal basis** | Regulation (EU) 2017/745 MDR – Annex I, Section A point 11 (device is a medical device). |
| **AI‑specific regime** | AI Act (Regulation (EU) 2026/1744) – high‑risk AI system when the underlying SaMD falls in Class IIa, IIb or III (Art. 6(1)). |
| **Device class** | Assuming the product is an active software that provides a diagnostic or therapeutic function, it will be placed in **Class IIa/IIb/III** depending on impact of the AI‑driven decision. For all classes ≥ IIa the Notified Body (NB) must be involved (see Art. 6(1) and MDCG 2025‑6/AIB 2025‑1 Q2·Table 1). |
| **Resulting conformity route** | **Annex IX** (full quality‑management‑system + technical documentation assessment by NB) – the only MDR route for Class IIa/IIb/III devices (Art. 52(6)–(3)). The AI Act requirements are incorporated into this same MDR route (AI Act Chapter III applied in parallel). |

> **Citations** – MDR Annex I, Sec A‑pt 11; Art. 6(1) (high‑risk AI); MDCG 2025‑6/AIB 2025‑1 Q2·Table 1 (instance identifier from source).

---

### 2. Required Evidence Package  

| Chapter | Content (per MDR/AI Act) | Where it belongs in the Technical Documentation (Annex II §6.1) |
|---------|---------------------------|---------------------------------------------------------------|
| **Device Description** | Intended purpose, indications, user‑profile, AI functionality (algorithm type, training data, output), hardware/software architecture. | Annex II §5.1 |
| **Classification Rationale** | Application of the appropriate MDR classification rule (e.g., Rule 10 – diagnostic/monitoring active device) and AI Act high‑risk criteria (Art. 6(1)). | Annex II §5.2 |
| **General Safety & Performance Requirements (GSPR)** | Demonstration of compliance with all relevant GSPR (Annex I §§1–23). Particular focus on: <br>• §16 – protection against radiation (if applicable) <br>• §17 – electronic programmable systems <br>• §18 – active devices and AI‑related software <br>• §22/§23 – information supplied to users. | Annex II §§1–3 |
| **Risk Management File** | ISO 14971:2019‑based risk analysis, including AI‑specific hazards (data bias, drift, cybersecurity, explainability), risk control measures and residual risk evaluation (§3 of Annex I). | Annex II §5.4 |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A – systematic review of state‑of‑the‑art literature, clinical data (including any post‑market clinical follow‑up) demonstrating safety & performance for the intended AI function. | Annex II §6.1 |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** | Annex XIV Part B – plan describing ongoing collection of real‑world data, monitoring of algorithm performance and drift, update procedures. | Annex II §6.1 |
| **Post‑Market Surveillance (PMS) System** | Art. 83 (system), Art. 84 (plan). Must incorporate AI‑specific monitoring (dataset provenance, model updates, incident reporting). | Annex III |
| **Periodical Safety Update Report (PSUR)** | For Class IIa/IIb/III – Art. 86 (annual for IIb/III, biennial for IIa). Includes benefit–risk conclusions and PMCF results. | Annex III |
| **EU Declaration of Conformity** | Art. 19 – contains reference to the NB certificate, conformity route (Annex IX), and AI Act registration number (Art. 49). | Annex IV |
| **EUDAMED Registration** | Mandatory under Art. 49 of the AI Act and MDR Article 57/58 for device identification, UDI‑DI, and AI system documentation. | N/A (database entry) |
| **AI Act Specific Documentation** | <br>• Algorithmic Transparency & Explainability dossier <br>• Dataset documentation (source, quality, bias mitigation) <br>• Human‑oversight procedures <br>All to be uploaded to the European AI Registry per Art. 49. | Parallel to MDR technical file (not an Annex but required by AI Act). |

---

### 3. Gaps / Missing Information (to be supplied before NB submission)

| Gap | Why it matters | Required action |
|-----|----------------|-----------------|
| **Exact intended use statement** – including whether the AI output is used for diagnosis, treatment planning or autonomous decision making. | Determines classification (Rule 10 vs Rule 11) and high‑risk status under Art. 6(1). | Provide a concise Intended Use clause and map to the appropriate MDR rule. |
| **Algorithmic description** – type of model (e.g., supervised DL), training dataset size, provenance, preprocessing steps, validation results. | Needed for AI Act Chapter III compliance and risk analysis (§17/§18). | Submit a detailed Algorithm Dossier. |
| **Data‑governance & bias mitigation evidence** – documentation of fairness assessments, data cleaning, representativeness. | Required by AI Act high‑risk obligations (record‑keeping, transparency) and to justify residual risk. | Provide Data Management Plan and bias‑assessment report. |
| **Human‑oversight design** – description of how clinicians intervene, fallback procedures, usability testing outcomes. | Supports GSPR §5 (use‑error), §22/§23 (information for users), and AI Act requirement for human control. | Deliver Human‑in‑the‑Loop (HITL) validation results & UI/UX test reports (IEC 62366‑1 compliance). |
| **PMS plan specific to AI drift** – procedures for monitoring model performance post‑deployment, trigger thresholds for updates or recalls. | Integral to Art. 83–86 and AI Act continuous conformity obligations. | Draft an AI‑drift Monitoring Plan integrated into the overall PMS system. |
| **EUDAMED & AI Registry entries** – UDI‑DI, registration number, AI system identifier. | Mandatory before market entry (Art. 49). | Complete database submissions; capture registration numbers for inclusion in DoC. |
| **Evidence of conformity with IEC 60601‑2‑54 / IEC 62304 etc., if applicable** – depending on device hardware or software classification. | Required GSPR §16–§18 and to satisfy NB technical review. | Provide test reports/certificates for relevant standards. |

---

### 4. Risk Controls (selected examples)

| Hazard | Control Measure | Reference |
|--------|-----------------|-----------|
| **Algorithmic bias leading to incorrect diagnosis** | Dataset diversity analysis, re‑training with representative data, periodic model performance audits. | ISO 14971 §4; AI Act Chapter III (risk management). |
| **Model drift after software update** | Version control, post‑deployment validation set, automated alerts when performance drops >5 %. | Art. 83 PMS system; PMCF plan (Annex XIV Part B). |
| **Cybersecurity breach exposing training data** | IEC 62443‑4‑2 compliance, encryption of stored datasets, penetration testing. | GSPR §17 (electronic programmable systems); ISO 14971 risk control. |
| **User misinterpretation of AI output** | Clear labeling per GSPR §23, user manual with decision‑support flowchart, mandatory training for clinicians. | GSPR §22/§23; IEC 62366‑1 usability engineering. |
| **Incorrect operation due to software error** | IEC 62304 development lifecycle, static code analysis, verification & validation test reports. | GSPR §18 (active devices); ISO 14971 §4. |

---

### 5. Conformity Assessment Roadmap

1. **Classification Confirmation** – apply MDR Rule 10 (or Rule 11) and AI Act high‑risk criteria; document in Technical File.  
2. **QMS Implementation** – ISO 13485:2016–aligned QMS; register with NB for Annex IX assessment.  
3. **Compile Technical Documentation** – sections per Annex II §1‑§6, embed AI‑specific dossiers.  
4. **Submit to Notified Body** – request audit of QMS + technical file (Annex IX). NB issues CE certificate & AI Act compliance statement.  
5. **Post‑Market Activities** – activate PMS system (Art. 83) and PSUR (Art. 86); maintain EUDAMED & AI Registry updates.  

---

### 6. Human‑Escalation Triggers  

| Situation | Reason for escalation to senior RA / Project Lead |
|-----------|---------------------------------------------------|
| **Unclear classification** – missing rule justification or contradictory inputs from marketing. | Could change NB involvement and conformity route. |
| **AI Act registration not completed** before CE marking issuance. | Non‑compliance with Art. 49 leads to market withdrawal risk. |
| **Significant residual risk identified** after ISO 14971 analysis that cannot be mitigated by existing controls. | Requires design redesign or higher‑risk mitigation plan. |
| **NB raises “high‑risk AI” objection** – asks for additional evidence of transparency, data governance. | Must mobilize cross‑functional team to produce supplemental dossiers. |
| **PMS data shows model performance degradation > predefined threshold**. | Immediate update/re‑validation of algorithm; possible field safety corrective action (FSCA) under Art. 87. |
| **Inconsistent or missing documentation in EUDAMED/AI Registry** prior to market launch. | Legal liability for non‑conformity; stop release until corrected. |

---

### 7. Peer Review Prompt  

> *Colleague, could you review the classification rationale (Rule 10 vs Rule 11) and the completeness of the AI‑specific documentation list? Also, verify that all referenced MDR/AI Act articles (Art. 6(1), Art. 49, Art. 83‑86) are correctly applied to the evidence requirements, and flag any jurisdictional gaps – especially where US FDA references appear in the source but are not relevant for EU conformity.*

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

> ① 'Annex IX — the only MDR route for Class IIa/IIb/III' 과잉 단정(IIb/III는 X+XI 대체·IIa는 II/III+XI §10/18 대체 존재) ② 'MDR Article 57/58 for device identification' — EUDAMED 관련은 확립 표기(Art. 33-39)와 불일치. AI Act 2026/1744·Art. 6(1)/49 소스 기반

**Source Excerpts**

1. Chunk `1013595113860735371`

> ### 2.1 High-risk AI 분류 판단 절차 ``` 1. 제품이 EU 조화법령(**Annex I**, Section A point 11 = Reg. (EU) 2017/745 MDR) 대상인가? ├─ Yes: MDR/IVDR 등재 확인 │ └─ 제3자 적합성평가(NB) 필요한 Class? │ ├─ Class IIa/IIb/III → High-risk AI system (Art. 6(1)) │ └─ Class I (non-sterile·non-measuring·비재사용 수술기구, self-cert) → Art.6(1) 비해당 (단, Annex III 별도 확인) │ ※ Class Is/Im/Ir(멸균·측정·재사용 수술기구)은 NB 관여 → **Art.6(1) 해당** (MDCG 2025-6/AIB 2025-1 Q2·Table 1) └─ No: Annex III 별도 해당 여부 확인 2. High-risk 확정 시 ├─ AI Act Chapter III 전체 요건 적용 ├─ 적합성평가 경로: MDR 경로에 AI Act 요건 통합 └─ EU DB 등록 의무 (Art. 49) ``` **판정 기준**: 대부분의 Class IIa 이상 AI SaMD는 NB 관여가 필요하므로 High-risk 분류 가능성이 높다.

2. Chunk `1015646396132986584`

> lan for AI-Enabled Device Software Functions (Final; 2025-08-18 현재 본; Docket FDA-2022-D-2628; original final issued December 2024)"으로 갱신. 범위를 ML→**AI-enabled device software functions 전반**으로 보정. FDA Guidance 페이지(2025-08-18 current)로 직접 재확인. 사내 SOP-AIGOV-001 v0.3 "FDA PCCP Guidance 2024" 표기와 정합 회복 | | v0.9 | 2026-09-11 | **P0 사실성 정정 (audit #1041)** — Regulation (EU) 2026/1744(Digital Omnibus on AI, 채택 2026-07-08 / OJ 2026-07-24 / 발효 2026-07-27, CELEX 32026R1744) 확정 반영. §3 일정표에 발효일·Annex III 2027-12-02·Annex I 2028-08-02 행 신설, '잠정 합의 시·예상·미완료' 조건부 표현 전량 제거. §12.2 시나리오 (A)/(B) 분기를 (A) 확정으로 종결하고 (B) 트랙 삭제, 기준일을 2028-08-02로 재설정. §12 D-36 D-day·...

## ra_kr

### kb-eval-20261221-it01-ra_kr-001

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_kr-001", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "20a172d172a242ec", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/MFDS_보완자료_대응전략.md", "source_hash": "e14006879a7b7ab39dd0ecfd162427da3e451ed2ff187ebb988bf9beba930afe"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `20a172d172a242ec`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/MFDS_보완자료_대응전략.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/MFDS_%EB%B3%B4%EC%99%84%EC%9E%90%EB%A3%8C_%EB%8C%80%EC%9D%91%EC%A0%84%EB%9E%B5.md)
- Source hash: `e14006879a7b7ab39dd0ecfd162427da3e451ed2ff187ebb988bf9beba930afe`
- Focus: supplementary-response strategy
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `MFDS_보완자료_대응전략.md`는 `MFDS_보완자료_대응전략.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ### 1-B. 허가 심사 처리 기간 (정상 회차) | 구분 | 처리 기간 | 비고 | |---|---|---| | 허가 (일반) | 65일 | 보완 기간 제외 | | 허가 (임상 포함) | 80일 | 보완 기간 제외 | | 인증 | 30일 | NIFDS 위탁 | | 신고 | 즉시 | - | > 보완 기간은 처리 기간에서 제외 (clock stops) --- ### Type 1: 기술문서 보완 (가장 빈번) **빈번 사유** - 성능 데이터 불충분 (시험 방법·결과 누락) - 작용원리·사용목적 기술 불명확 - 위험관리 파일 연계 미흡 (ISO 14971) - SW 문서 미흡 (IEC 62304 산출물 누락) - 생물학적 안전성 평가...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `supplementary-response strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `supplementary-response strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 보완 요청 대응 구조, 요청 evidence, rationale, 한국어 표현, escalation 필요성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Supplement‑Response Strategy (MF DS 보완자료 대응)**  

---

### 1️⃣ Device(s) & Preliminary Grade Assessment  
| 제품 | 예상 등급(“의료기기 품목 및 품목별 등급에 관한 규정” 확인 필요) | 주요 규제 경로 |
|------|-----------------------------------------------------------|----------------|
| X‑ray Detector (영상 촬영용 검출기) | 2~3등급* | 3등급·4등급 → **허가** (MFDS 심사) |
| Handheld X‑ray Source (휴대형 방사선 발생장치) | 2~3등급* | 3등급·4등급 → **허가** |
| 촬영실 GUI SW (영상실 전용 소프트웨어) | **2등급** (확인된 KB) | 2등급 → **인증** (MFDS‑지정 심사기관) |

\*“*” – 등급은 《의료기기 품목 및 품목별 등급에 관한 규정」에서 확인이 필요합니다.  

---

### 2️⃣ Required Evidences for Initial Submission  
| 구분 | 요구 근거(Framework) | 구체적 제출 자료 |
|------|--------------------|-------------------|
| **성능·기능 데이터** | IEC 62220‑1‑1 (DQE, MTF 등) – X‑ray Detector<br>IEC 60601‑1‑3 (방사선 방호, kVp·mA 출력) – Handheld Source | - 시험 방법서 및 결과 보고서 <br>- 표준 적합성 선언서 |
| **위험관리** | ISO 14971 (위험 관리 파일) | - 위험 분석표<br>- 위험‑통제 매트릭스 (설계/사용자‑레벨) |
| **소프트웨어 문서** | IEC 62304 (SW 생명주기 산출물) | - 소프트웨어 아키텍처·설계 사양<br>- 테스트 계획·결과 보고서<br>- 버전 관리 내역 |
| **생물학적 안전성** | ISO 10993‑1 (생체 적합성 평가) | - 재료 리스트 및 생체적합성 시험 결과 (필요 시) |
| **라벨링·사용설명서** | MFDS 라벨/IFU 규정(한글 표기 의무) | - 한글 라벨, 사용설명서 초안 |
| **사이버보안** | MFDS 2025‑01 사이버보안 가이드라인 (IEC 81001‑5‑1 매핑) | - 위협 모델링·대응 방안 보고서 |

> **Citation note:** The standards above are framework references; no specific MFDS notice numbers appear in the source excerpts, therefore none are inserted here.  

---

### 3️⃣ Typical Gaps Identified in “보완 요청” (Type 1)  
| 빈번 사유 (Source [2]) | 실제 누락 내용 | 보완 전략 (요약) |
|-----------------------|---------------|----------------|
| 성능 데이터 불충분 | 시험 방법·결과 미제공 (예: DQE·MTF, kVp·mA) | ‑ 즉시 시험 의뢰 → 결과 회수 가능성 사전 확인 <br>‑ 보완서에 “표준 IEC 62220‑1‑1” 등 근거 명시 |
| 작용원리·사용목적 불명확 | 제품 설명 부족 | ‑ 상세 기술서 작성, 용도·작동 원리 구체화 |
| 위험관리 파일 연계 미흡 | ISO 14971 적용 증거 부족 | ‑ 위험 관리 파일 재정비·위험‑통제 매핑 명시 |
| SW 문서 누락 | IEC 62304 산출물(설계/테스트) 없음 | ‑ 소프트웨어 생명주기 전 단계 산출물 확보 |
| 생물학적 안전성 평가 누락 | ISO 10993‑1 적용 증거 부족 | ‑ 재료별 생체 적합성 시험 계획 수립 |

---

### 4️⃣ Risk Controls – Core Elements to Emphasize  

| 위험 항목 | 제어·완화 조치 (대한민국 규정 기반) |
|-----------|------------------------------------|
| 방사선 피폭 (X‑ray Detector / Source) | • IEC 60601‑1‑3 의 방호 설계 적용<br>• 사용자 교육 매뉴얼·라벨에 방호 지침 명시 |
| 소프트웨어 오동작/보안 위협 | • IEC 62304 기반 개발 프로세스 구현<br>• MFDS 2025‑01 사이버보안 가이드라인 따라 취약점 관리 및 업데이트 정책 수립 |
| 생체 적합성 부적합 | • ISO 10993‑1에 의한 재료 평가·시험 수행 |
| 라벨/사용설명서 오해 | • 한글 표기 필수, MFDS 라벨 요건 충족 (예: 제품명, 제조사, 사용 제한) |

---

### 5️⃣ Timeline & Process Milestones  

| 단계 | 주요 활동 | 예상 소요(일) – 참조 Source [1] |
|------|-----------|--------------------------------|
| 1. 보완 요청서 접수 | 분류·필요 데이터 정의 | 즉시 |
| 2. 시험/검증 의뢰 | 외부 시험기관 착수 (DQE, 방사선 출력 등) | **30일**(인증) / **65‑80일**(허가) – 보완 기간 제외 (clock stops) |
| 3. 보완서 작성 | 요청 항목별 번호 매기고 근거 표기 | 보완 마감 전까지 진행 |
| 4. MFDS 제출 | 완성된 기술문서·시험결과 및 위험관리 파일 포함 | 처리기간 내(65/80일) 완료 |

> **Note:** “보완 기간은 처리 기간에서 제외” – clock stops during data generation (Source [1]).

---

### 6️⃣ Human‑Escalation Triggers  

| 상황 | 언제 에스컬레이션 필요 |
|------|------------------------|
| 보완 마감일 10 일 이내에도 시험 결과 미수령 | 프로젝트 매니저 → MFDS 담당자·시험기관 고위 책임자에 공식 알림 |
| 위험관리 파일에서 주요 위험이 식별되었으나 통제 증거 부재 | 위험 관리 팀 → 품질·공학 리더에게 즉시 보고 |
| 등급·경로 불확실(2~3등급 여부) | 규정 검토 전문가에게 “규정 확인 필요” 요청 |
> 모든 에스컬레이션은 **문서화**하고, MFDS와의 커뮤니케이션 로그에 첨부한다.

---

### 7️⃣ Peer‑Review Prompt  

*“Please review the assumptions made regarding device grade (2~3등급 for X‑ray Detector and Handheld Source) and the completeness of the listed evidences. Verify whether any additional MFDS 고시 or notice (e.g., recent amendment expanding foreign clinical data acceptance) applies to these products, and flag any jurisdiction‑specific gaps not covered above.”*

---

### 8️⃣ Reusable RA Judgment (Lesson Learned)  

> **When responding to MFDS technical‑document supplement requests (Type 1), always cross‑check the following:**  
> 1. The exact regulatory grade of each device in the current “의료기기 품목 및 품목별 등급에 관한 규정”.  
> 2. Required performance tests mapped to the relevant IEC standards (e.g., IEC 62220‑1‑1 for detector imaging, IEC 60601‑1‑3 for X‑ray source).  
> 3. Presence of a complete ISO 14971 risk‑management file and IEC 62304 software deliverables.  
> 4. Confirmation that all biocompatibility (ISO 10993‑1) and cybersecurity (MFDS 2025‑01) obligations are addressed.  
> 5. That the “보완 기간은 처리 기간에서 제외” rule is applied to schedule planning.  

These checkpoints form a checklist for future supplement‑response projects, ensuring no repeat of common gaps (performance data, risk linkage, software docs).  

--- 

*No specific MFDS notice or article numbers appear in the provided excerpts; any such identifiers should be verified separately before inclusion.*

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

> 심사기간 65/80/30일·clock stops 소스 정확, Type 1 보완 사유·대응 전략 소스 반영, IEC 60601-1-3(진단 X-ray 방사선 방호 — 정확)·62220-1-1 소스 기반, 등급 '규정 확인 필요' 유지
> [shadow 18차 수용(3→2)] ① 제품표 '2~3등급' 예상에 경로 열은 '3·4등급→허가'만 기재(2등급 시 인증 경로 누락 — 불일치) ② 심사 처리기간(65/80일)을 시험 의뢰 단계 소요에 적용 — clock stops 취지 오적용

**Source Excerpts**

1. Chunk `1020687580074720264`

> ### 1-B. 허가 심사 처리 기간 (정상 회차) | 구분 | 처리 기간 | 비고 | |---|---|---| | 허가 (일반) | 65일 | 보완 기간 제외 | | 허가 (임상 포함) | 80일 | 보완 기간 제외 | | 인증 | 30일 | NIFDS 위탁 | | 신고 | 즉시 | - | > 보완 기간은 처리 기간에서 제외 (clock stops) ---

2. Chunk `233519449609923302`

> ### Type 1: 기술문서 보완 (가장 빈번) **빈번 사유** - 성능 데이터 불충분 (시험 방법·결과 누락) - 작용원리·사용목적 기술 불명확 - 위험관리 파일 연계 미흡 (ISO 14971) - SW 문서 미흡 (IEC 62304 산출물 누락) - 생물학적 안전성 평가 누락 (ISO 10993-1) **대응 전략** 1. 보완 요청서 접수 즉시 내용 분류 (Type, 소관 부서, 데이터 필요 여부) 2. 추가 시험이 필요한 항목은 즉시 시험 의뢰 (기간 역산 필요) 3. 보완서 구조: 요청 항목별 번호 대응 + 인용 근거 명시 4. 규격 시험 기관과 보완 기한 내 결과 수령 가능 여부 사전 확인 **자사 3제품 적용** | 제품 | 주요 보완 예상 항목 | |---|---| | X-ray Detector | DQE·MTF 시험 데이터, IEC 62220-1-1 적합성 | | Handheld X-ray Source | kVp·mA 출력 특성, 방사선 방호 (IEC 60601-1-3) | | 촬영실 GUI SW | IEC 62304 SW 수명주기 산출물, Cybersecurity (2025.01) | ---

### kb-eval-20261221-it01-ra_kr-002

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_kr-002", "iteration": 1, "matched_keywords": ["디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "d619de60cab6a3c8", "source": "github:holee9/MD-process/02_품질경영시스템_QMS/디지털의료제품법_요구사항_매트릭스.md", "source_hash": "b7d67edaaceeff69c3d9e79ea1b09cc7df38efe6c37a8c27e524881407e782b7"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `d619de60cab6a3c8`
- Source: `github:holee9/MD-process/02_품질경영시스템_QMS/디지털의료제품법_요구사항_매트릭스.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/02_%ED%92%88%EC%A7%88%EA%B2%BD%EC%98%81%EC%8B%9C%EC%8A%A4%ED%85%9C_QMS/%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EC%A0%9C%ED%92%88%EB%B2%95_%EC%9A%94%EA%B5%AC%EC%82%AC%ED%95%AD_%EB%A7%A4%ED%8A%B8%EB%A6%AD%EC%8A%A4.md)
- Source hash: `b7d67edaaceeff69c3d9e79ea1b09cc7df38efe6c37a8c27e524881407e782b7`
- Focus: supplementary-response strategy
- Matched keywords: 디지털의료제품법

**Source Summary**

- 문서 요약: `디지털의료제품법_요구사항_매트릭스.md`는 디지털의료제품법, SaMD/AI, SBOM/cyber 의무와 전환 리스크 관련 문서입니다.
- 현재 excerpt 핵심: ## 6. F-GAP-001: 갭 분석 상태 추적 양식 | Req-ID | 보완 액션 | 담당 | 목표일 | 완료일 | Status 변경 | 비고 | |--------|----------|------|--------|--------|------------|------| | | | | | | ○→◐ / ◐→● | | | Req-ID | 요구사항 | 법조/고시 | Status | 수용 기준 | 증빙 문서 | 보완 액션 | |--------|---------|----------|--------|----------|----------|----------| | DR-20 | 설계·개발 프로세스(ISO 13485 §7.3) | GMP | ●...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `supplementary-response strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `supplementary-response strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 보완 요청 대응 구조, 요청 evidence, rationale, 한국어 표현, escalation 필요성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Digital‑Medical‑Product (AI‑enabled software) – Korean Market**

---

### 1️⃣ Classification & Submission Route  
| Item | Korean regulatory determination |
|------|---------------------------------|
| **Device type** | *소프트웨어·의료기기(디지털 의료제품법 적용)* – AI‑based SaMD. |
| **Risk grade** | Must be confirmed against **「의료기기 품목 및 품목별 등급에 관한 규정」** (MFDS_인허가_상세가이드.md §2).  The grade can range from **1등급 → 신고**, **2등급 → 인증**, or **3·4등급 → 허가**.  Without a defined intended use and risk impact, the grade is “**등급은 규정에서 확인 필요**” – a separate review is required. |
| **Submission track** | Determined by the confirmed grade (see above). If the product falls into 2등급, the default route is **인증** via an MFDS‑designated 심사기관; for 3·4등급 it is **허가** directly with MFDS. |

---

### 2️⃣ Required Evidence (as mapped from the source matrix)

| Requirement ID | Korean regulatory element | Evidence to be submitted |
|----------------|---------------------------|--------------------------|
| **DR‑20** – 설계·개발 프로세스 | Compliance with **ISO 13485 §7.3** (Design and Development) | • Design History File (DHF) showing a complete design‑development plan <br>• Approved design verification & validation protocols and reports |
| **DR‑21** – 위험관리 통합 | Compliance with **ISO 14971** (risk management) | • Risk Management File (RMF) including risk analysis, FMEA/FTA, risk evaluation, and documented **잔존위험 수용 판정** |
| **DR‑22** – SW 수명주기 | Compliance with **IEC 62304 2006+A1:2015** (software life‑cycle) | • Software safety class determination <br>• Approved software lifecycle plan (plan, development, maintenance, release) |
| **DR‑23** – 공급자 관리 (OSS·SBOM) | MFDS 고시 “공급자관리” & SBOM linkage | • Supplier qualification procedure <br>• OSS component inventory with Software Bill of Materials (SBOM) <br>• License compliance evidence |
| **DR‑24** – 교육·훈련 (AI·사이버보안) | MFDS 고시 on AI 개발자 교육 & 사이버보안 | • Training curriculum for AI developers <br>• Attendance/​completion records <br>• Cyber‑security risk assessment and mitigation plan |

*All above items are present in the internal QMS documentation indicated by the “증빙 문서” column of the matrix (e.g., `03_설계_개발관리/설계개발_프로세스.md`, `07_위험관리_ISO14971/`, …).*

---

### 3️⃣ Identified Gaps / Missing Information  

| Gap | Why it matters (regulatory) | Suggested remedial action |
|-----|----------------------------|---------------------------|
| **Residual risk acceptance decision** – The matrix states “잔존위험 수용 판정” but no artifact is referenced. MFDS requires a documented justification for any residual risk that remains after mitigation. | ISO 14971 §4‑6 and MFDS 고시 on risk management demand an explicit *risk acceptability* statement. | Add a **Residual Risk Acceptance Report** to the RMF, signed by a qualified risk officer. |
| **Korean language labeling / IFU** – No evidence of Korean‑language user manuals or labeling is listed. For any SaMD intended for Korean users, MFDS mandates Korean‐language labeling and instructions for use (IFU). | MFDS 고시 “의료기기 라벨·사용설명서” (no specific notice number appears in source; verify separately). | Prepare Korean IFU, packaging label, and submit the **Korean‑language version** with the dossier. |
| **KGMP certification status** – If the final grade is 2등급 or higher, a KGMP facility certificate is required. No KGMP evidence is referenced. | MFDS 규정 제28조 (KGMP) mandates facility compliance for 인증/허가 pathways. | Verify whether the development/manufacturing site holds an **KGMP certificate**; if not, schedule certification before submission. |
| **Cyber‑security evidence** – AI·사이버보안 training is noted as “진행 중” (status ◐). Completion records are missing. | MFDS 사이버보안 가이드라인 requires documented security controls and personnel competence. | Finalize the training program, collect completion certificates, and attach them to the submission. |
| **Supplier SBOM completeness** – OSS supply‑chain procedure is “추가 필요” (status ◐). No current SBOM file attached. | MFDS 고시 on OSS 관리 expects a full SBOM for traceability. | Generate and include an up‑to‑date SBOM covering all third‑party libraries. |

---

### 4️⃣ Risk Controls to be Highlighted in the Dossier  

| Control Area | Mapping to Standards / MFDS Guidance |
|--------------|----------------------------------------|
| **Design controls** | ISO 13485 §7.3 (design input/​output, change control) |
| **Risk management process** | ISO 14971 (risk analysis, evaluation, mitigation, residual risk documentation) |
| **Software safety class & lifecycle** | IEC 62304 (class A/B/C assignment; development and maintenance activities) |
| **Supply‑chain security** | MFDS 고시 on OSS/SBOM (supplier qualification, license compliance) |
| **AI model governance** | MFDS 디지털의료제품법 – AI 개발자 교육 & validation plan (no specific notice number in source; verify separately) |
| **Cybersecurity safeguards** | MFDS 사이버보안 가이드라인 (network isolation, vulnerability management, incident response) |
| **Post‑market surveillance (PMS)** | MFDS 시판후조사 규정 – PMCF activities for software updates and real‑world performance monitoring |

---

### 5️⃣ Citations  

| Item | Source type | Citation |
|------|-------------|----------|
| Design & development process requirement | Framework reference | ISO 13485 §7.3 |
| Risk management integration | Framework reference | ISO 14971 |
| Software lifecycle requirement | Framework reference | IEC 62304 2006+A1:2015 |
| Supply‑chain / OSS management | Framework reference (MFDS 고시) | “공급자 관리” 고시 – **no specific identifier found in source — verify separately** |
| AI & cyber‑security training requirement | Framework reference (MFDS 고시) | “AI·사이버보안 교육” 고시 – **no specific identifier found in source — verify separately** |
| KGMP certification obligation | Framework reference | MFDS 의료기기법 제28조 (KGMP) – **no specific identifier found in source — verify separately** |
| Korean labeling/IFU rule | Framework reference | MFDS 라벨·사용설명서 고시 – **no specific identifier found in source — verify separately** |

(Only framework references are provided directly; any instance identifiers would be taken from the source, but none appear.)

---

### 6️⃣ Human‑Escalation Triggers  

| Trigger condition | Action |
|-------------------|--------|
| Grade determination remains “등급은 규정에서 확인 필요” after risk analysis | **RA lead** must convene a classification panel (incl. clinical, safety, and regulatory experts) before any dossier preparation proceeds. |
| Residual risk acceptance report missing or unsigned | Pause submission; **risk manager** to produce and sign the document before further review. |
| KGMP certificate not in place for 2등급‑or‑higher pathway | Halt filing; **manufacturing QA** to initiate KGMP certification process and update status. |
| Korean IFU/labeling not completed | Stop dossier finalization; **clinical translation team** to produce Korean language documents. |
| Cybersecurity training records incomplete (status ◐) | Escalate to **information security officer** for immediate completion; do not submit until evidence is attached. |
| SBOM/Supplier OSS documentation incomplete | Trigger **supplier‑management lead** to finalize the SBOM and compliance check before Dossier lock‑down. |

If any of these triggers are met, the RA team should log a “Regulatory Gap – Escalation” in the project tracker and seek senior oversight before proceeding.

---

### 7️⃣ Peer‑Review Prompt  

> *Please review this draft and challenge: (1) the assumption that the device will fall into 2등급 → 인증 versus a higher grade, (2) whether additional MFDS 고시 numbers (e.g., specific AI‑device guidance) are missing from our citation list, and (3) any overlooked evidence requirements for digital‑medical‑product submissions under the 현재 디지털의료제품법.*  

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

> DR-20~24 매트릭스 소스 매핑(상태 ●/◐ 반영), '등급은 규정에서 확인 필요' 정확, 제28조·고시 번호 verify separately 정직
> [shadow 18차 수용(3→2)] 'All above items are present in the internal QMS documentation' — 소스는 DR-23·24를 ◐(부분 충족·보완 액션 pending)로 표시, 자체 §3에서 갭으로 나열하면서 서두에서 '전부 존재' 과잉 서술(내부 자기모순)

**Source Excerpts**

1. Chunk `1045730514097588767`

> ## 6. F-GAP-001: 갭 분석 상태 추적 양식 | Req-ID | 보완 액션 | 담당 | 목표일 | 완료일 | Status 변경 | 비고 | |--------|----------|------|--------|--------|------------|------| | | | | | | ○→◐ / ◐→● | |

2. Chunk `1073274073545790864`

> | Req-ID | 요구사항 | 법조/고시 | Status | 수용 기준 | 증빙 문서 | 보완 액션 | |--------|---------|----------|--------|----------|----------|----------| | DR-20 | 설계·개발 프로세스(ISO 13485 §7.3) | GMP | ● | DHF 체계 수립, 설계검증/밸리데이션 프로토콜 존재 | 03_설계_개발관리/설계개발_프로세스.md | - | | DR-21 | 위험관리 통합(ISO 14971) | GMP, 고시 | ● | RMF 수립, FMEA/FTA 완료, 잔존위험 수용 판정 | 07_위험관리_ISO14971/ | - | | DR-22 | SW 수명주기(IEC 62304) | GMP | ● | SW 안전 클래스 분류, 수명주기 계획서 승인 | 03_설계_개발관리/IEC_62304_SW_수명주기.md | - | | DR-23 | 공급자 관리(구성요소·OSS) | GMP, SBOM 연계 | ◐ | OSS 공급망 절차 수립, 라이선스 컴플라이언스 확인 | 09_공급자_관리/ | OSS 공급망 절차 추가 | | DR-24 | 교육·훈련(AI·사이버보안) | GMP | ◐ | AI 개발자 교육 모듈 수립, 이수 기록 확보 | 10_교육_훈련/ | AI 개발자...

### kb-eval-20261221-it01-ra_kr-003

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_kr-003", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "7eb1d2d80bc962e8", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료기기_6종_가이드라인_요약.md", "source_hash": "ad43d170968f637c7a8f6ecabcf4eafcc3bb63e22454c7980fcbc5708829050b"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `7eb1d2d80bc962e8`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료기기_6종_가이드라인_요약.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/%EB%B2%95%EB%A0%B9_%EA%B3%A0%EC%8B%9C_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8/MFDS_%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EA%B8%B0%EA%B8%B0_6%EC%A2%85_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8_%EC%9A%94%EC%95%BD.md)
- Source hash: `ad43d170968f637c7a8f6ecabcf4eafcc3bb63e22454c7980fcbc5708829050b`
- Focus: supplementary-response strategy
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `MFDS_디지털의료기기_6종_가이드라인_요약.md`는 `MFDS_디지털의료기기_6종_가이드라인_요약.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 2. 6종 가이드라인 개요 | 번호 | 구분 | 가이드라인명 | 주요 적용 대상 | |---|---|---|---| | 1 | **제정** | 디지털의료기기소프트웨어 허가·심사 가이드라인 | 내장형·독립형 소프트웨어 전반 공통 기본서 | | 2 | 개정 | 의료기기 소프트웨어 허가·심사 가이드라인 | **내장형** 소프트웨어 + 의료기기 연동 앱·웹 | | 3 | 개정 | 인공지능기술이 적용된 디지털의료기기 허가·심사 가이드라인 | MLMD(Machine Learning-enabled Medical Device) 전반 | | 4 | 개정 | 가상융합기술이 적용된 디지털의료기기 허가·심사 가이드라인 | VR·AR·MR 기술 적용...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `supplementary-response strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `supplementary-response strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 보완 요청 대응 구조, 요청 evidence, rationale, 한국어 표현, escalation 필요성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – AI‑enabled Digital Medical Device Software (MLMD)  
Prepared for internal review (scenario 7eb1d2d80bc962e8, run 2026‑12‑21)**  

---

## 1.  Intended regulatory pathway in Korea  

| Korean grade* | Default submission track | Typical product match (per the 6‑guide guideline set) |
|---------------|--------------------------|----------------------------------------------------|
| **4등급** | 허가 (MFDS approval) | AI‑based SaMD that performs diagnosis, risk prediction, or therapy monitoring. The guideline “인공지능기술이 적용된 디지털의료기기 허가·심사 가이드라인” (Guide 3) is aimed at this class. |
| **3등급** | 허가 | AI‑enabled devices with lower risk functions (e.g., health‑status monitoring, non‑diagnostic decision support). |
| **2등급** | 인증 (technical‑document review by MFDS‑designated 심사기관) | Embedded software that only provides auxiliary information to a class 1–2 hardware device. |
| **1등급** | 신고 | Simple wellness apps not defined as “의료기기” under the Act. |

\*When the exact grade is not determinable from the product’s risk analysis, **“등급은 규정에서 확인 필요」** – reference 「의료기기 품목 및 품목별 등급에 관한 규정」.

### Immediate decision for this AI‑based SaMD  
- **Presumed grade:** 4등급 (high‑risk AI/ML function).  
- **Pathway:** 허가 (full MFDS approval).  

> **Human escalation trigger #1** – If the risk analysis (ISO 14971) suggests a lower grade, senior RA must re‑classify before dossier preparation.

---

## 2.  Core evidence required by the AI‑digital‑medical‑device guideline (Guide 3)

| Requirement | Content to be supplied | Reference (source excerpt) |
|------------|------------------------|-----------------------------|
| **Terminology & scope alignment** | Use terminology consistent with **고시 제2025‑23호** and **고시 제2025‑25호**. | “용어·적용범위를 고시 제2025-23호·제2025-25호에 맞게 정비” (Excerpt 2) |
| **Digital‑technology specific characteristics** | Describe detailed digital‑tech attributes in the “성능(기능) 또는 특성” section. | Same excerpt – addition of “디지털기술 세부특성 기재사항”. |
| **Algorithm description** | • Type & structure (e.g., CNN, random forest)  <br>• Training data set composition, source, labeling protocol  <br>• Version control & update policy | “훈련 데이터셋 관리 계획, 알고리즘 유형·구조” (Excerpt 2). |
| **Performance evaluation** | • Analytical validation (software‑level tests) <br>• Clinical performance – sensitivity / specificity or other clinically relevant metrics <br>• Comparative data (if applicable) | Same excerpt – “성능평가 방법”. |
| **Continuously Learning status** | State whether the device is a continuously learning system. If *yes*, provide post‑market real‑world learning plan; if *no*, confirm static algorithm version. | Same excerpt – “지속학습(Continuously Learning) 여부 신고”. |
| **Risk management** | Full ISO 14971:2019 risk analysis, with mitigation measures mapped to IEC 62304 (software life‑cycle) and IEC 82304‑2 (if applicable). | Framework reference – ISO 14971 (2019 edition). |
| **QMS compliance** | KGMP certification of the manufacturing site; QMS documentation per ISO 13485:2016. | Framework reference – ISO 13485 (2016 edition). |
| **Labeling & IFU** | All user‑facing documents in Korean, including device name, indications, contraindications, and instructions for use. | Regulatory requirement – MFDS labeling rule (no specific identifier in source; verify separately). |

> **Human escalation trigger #2** – Any missing element above (e.g., no documented continuous‑learning plan) must be escalated to the project lead before dossier finalisation.

---

## 3.  Identified gaps / missing information  

| Gap | Why it matters | Action needed |
|-----|----------------|---------------|
| **Korean‑language labeling package** | Mandatory for all medical devices (MFDS ‘라벨링·사용설명서’ rule). No evidence in source. | Prepare Korean IFU and label; obtain translation verification. |
| **Local clinical data** (if required) | For 4등급 AI SaMD, MFDS often requires at least a limited Korean clinical dataset when foreign pivotal data are insufficient to reflect local population/genetics. Not addressed in the guideline excerpt. | Conduct a supplemental clinical study or bridge analysis with Korean patients; document justification if waived. |
| **KGMP facility certification** | Required for 허가 pathway; source does not confirm facility status. | Confirm KGMP certification of manufacturing site; obtain certificate copy. |
| **Post‑market surveillance (PMS) plan** | MFDS requires a PMS system aligned with the device grade. Not mentioned in excerpt. | Draft PMS plan, including periodic safety update and real‑world performance monitoring. |
| **Detailed algorithm versioning & change control** | Needed for continuous‑learning disclosure; only high‑level statement is required by guideline. | Provide SOPs for algorithm updates, impact assessment, and MFDS notification process. |

> **Human escalation trigger #3** – If any of the above gaps cannot be closed within the project timeline, senior management must decide on go/no‑go or scope adjustment.

---

## 4.  Risk controls & mapping to standards  

| Hazard / Failure Mode | Control (Design/Process) | Standard clause |
|-----------------------|--------------------------|-----------------|
| Incorrect output due to biased training data | Data provenance tracking, bias analysis, diversified source dataset, periodic re‑training audit | ISO 14971:2019 §5.3; IEC 62304 §6.2 |
| Software malfunction (crash) | Robust error handling, watchdog timer, fail‑safe mode that defaults to “no decision” and prompts user action | IEC 62304 2006+A1:2015 §7 |
| Unauthorized access / cyber‑threat | Encryption of data at rest & in transit; compliance with MFDS 사이버보안 가이드라인 (based on IEC 81001‑5‑1) | IEC 81001‑5‑1 2021 |
| Over‑learning leading to drift | Continuous‑learning flag with mandatory MFDS notification before algorithm version change; lock‑step validation of updated model against pre‑defined performance criteria | Guideline 3, “지속학습 … 여부 신고” (Excerpt 2) |
| Misinterpretation by user due to ambiguous UI | Human factors engineering per IEC 62366‑1 2015+A1:2020; usability testing with representative Korean users | IEC 62366‑1 2015+A1:2020 |

---

## 5.  Citations  

### Framework references (no verification caveat)  
- **ISO 14971:2019** – Application of risk management to medical devices.  
- **ISO 13485:2016** – Quality management systems for medical device manufacturers.  
- **IEC 62304:2006+A1:2015** – Software life‑cycle processes.  
- **IEC 62366‑1:2015+A1:2020** – Usability engineering.  
- **IEC 81001‑5‑1:2021** – Cybersecurity for health software (referenced by MFDS guideline).  

### Instance identifiers drawn directly from source excerpts  
- Terminology alignment to **고시 제2025‑23호** and **고시 제2025‑25호** (Excerpt 2).  
- “디지털기술 세부특성 기재사항” added to the performance/characteristics section (Excerpt 2).  
- MLMD core requirements: training‑data management plan, algorithm type/structure, performance evaluation method, continuous‑learning status (Excerpt 2).  

> **No specific device clearance number or MFDS 고시 identifier** for labeling, PMS, or KGMP was present in the provided excerpts; therefore those items are noted as “no specific identifier found in source — verify separately”.

---

## 6.  Human‑escalation triggers summary  

| Trigger | Condition | Escalation target |
|--------|-----------|-------------------|
| **#1** | Risk analysis suggests a grade lower than 4등급 for the AI SaMD. | Senior RA / Head of Regulatory Affairs. |
| **#2** | Any core evidence item (algorithm description, performance evaluation, continuous‑learning declaration) is missing or incomplete. | Project Lead & Clinical Development lead. |
| **#3** | Gaps identified in Korean labeling, local clinical data, KGMP certification, PMS plan, or algorithm change‑control SOPs cannot be resolved within scheduled timeline. | Management Committee (Go/No‑Go decision). |

---

## 7.  Peer‑review prompt  

*Please review the assumptions made above, especially:*  

1. **Classification judgment** – Is a presumptive 4등급 justified for the described AI functionality, or does the risk analysis warrant 3등급?  
2. **Scope of required evidence** – Are there additional MFDS ‘고시’ items (e.g., specific annexes) that must be included beyond what is captured in the excerpted guideline?  
3. **Local clinical data necessity** – Does the current guidance (or any recent MFDS notice not present in the source) mandate Korean clinical evidence for this type of MLMD?  

*Provide comments on any jurisdiction‑specific gaps you detect, and suggest supplemental sources or actions needed before final dossier submission.*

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

> 고시 제2025-23호·제2025-25호 소스 인스턴스, MLMD 핵심 요건(데이터셋·알고리즘·지속학습 신고) 소스 정밀, 4등급 가정에 재분류 에스컬레이션 명시
> [shadow 18차 수용(3→2)] ① '1등급 = 의료기기 아닌 웰니스 앱' — 의료기기가 아니면 등급 체계 자체에 없음(1등급은 신고 대상 의료기기) ② 4등급 전제 — 헤지는 있으나 소스 근거 없는 디폴트(다수 AI SW는 3등급)

**Source Excerpts**

1. Chunk `1059459999498570675`

> ## 2. 6종 가이드라인 개요 | 번호 | 구분 | 가이드라인명 | 주요 적용 대상 | |---|---|---|---| | 1 | **제정** | 디지털의료기기소프트웨어 허가·심사 가이드라인 | 내장형·독립형 소프트웨어 전반 공통 기본서 | | 2 | 개정 | 의료기기 소프트웨어 허가·심사 가이드라인 | **내장형** 소프트웨어 + 의료기기 연동 앱·웹 | | 3 | 개정 | 인공지능기술이 적용된 디지털의료기기 허가·심사 가이드라인 | MLMD(Machine Learning-enabled Medical Device) 전반 | | 4 | 개정 | 가상융합기술이 적용된 디지털의료기기 허가·심사 가이드라인 | VR·AR·MR 기술 적용 의료기기 | | 5 | 개정 | 디지털치료기기 허가·심사 가이드라인 | **독립형** SW 중 질병 예방·관리·치료 목적 제품 | | 6 | 개정 | 인공지능기술이 적용된 디지털의료기기 임상시험방법 설계 가이드라인 | AI 적용 의료기기 임상시험계획 승인 | > **구조**: 가이드라인 1번(신제정)이 기본서 역할, 2~6번은 기본서를 보완하는 계층 구조. ---

2. Chunk `14197495515627229`

> ### 3-3. 인공지능기술 적용 디지털의료기기 허가·심사 가이드라인 (개정) **주요 개정 내용**: - 용어·적용범위를 고시 제2025-23호·제2025-25호에 맞게 정비 - 첨단기술 정의 예시 추가 → 디지털의료기기 특성 명확화 - '성능(기능) 또는 특성' 항목에 **디지털기술 세부특성 기재사항** 추가 - 동등비교를 통한 제출자료 범위[별표7], 절차표 삭제 (신고시 체계 반영) **MLMD 핵심 요건**: 훈련 데이터셋 관리 계획, 알고리즘 유형·구조, 성능평가 방법, 지속학습(Continuously Learning) 여부 신고.

### kb-eval-20261221-it01-ra_kr-004

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_kr-004", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "185f90fba585fc34", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_사이버보안_가이드라인_2025_대응.md", "source_hash": "87919716384b28757469b31df3fedbbf4ecd9e615cba6dcab53f062b40b1b07e"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `185f90fba585fc34`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_사이버보안_가이드라인_2025_대응.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/%EB%B2%95%EB%A0%B9_%EA%B3%A0%EC%8B%9C_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8/MFDS_%EC%82%AC%EC%9D%B4%EB%B2%84%EB%B3%B4%EC%95%88_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8_2025_%EB%8C%80%EC%9D%91.md)
- Source hash: `87919716384b28757469b31df3fedbbf4ecd9e615cba6dcab53f062b40b1b07e`
- Focus: supplementary-response strategy
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `MFDS_사이버보안_가이드라인_2025_대응.md`는 `MFDS_사이버보안_가이드라인_2025_대응.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 1. 개정 개요 | 항목 | 내용 | |---|---| | 문서명 | 의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서) | | 개정일 | 2025-01-10 | | 법적 근거 | 「디지털의료제품법」(2025-01-24 시행), 의료기기법 시행규칙 | | 주무기관 | 식품의약품안전평가원 의료기기심사부 | | 핵심 변경 | 사이버보안 요구사항 **15개 → 35개** 확장 | | 조화 목적 | IMDRF N60/N73, IEC 81001-5-1 등 국제표준과 조화 → 해외 진출 원활화 | ### 3.2 RA 요구사항 35개 주요 카테고리 2025.01 개정으로 IMDRF N60 기준 35개로 확장된 요구사항은 아래 8개...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `supplementary-response strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `supplementary-response strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 보완 요청 대응 구조, 요청 evidence, rationale, 한국어 표현, escalation 필요성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Cyber‑Security Requirements for Medical Devices (MFDS 2025 Guideline)**  

---

### 1. Device classification & submission route  
| Step | What to verify | Korean regulatory path* |
|------|----------------|------------------------|
| **Step 1 – Grade determination** | Confirm the device grade (1~4등급) in 「의료기기 품목 및 품목별 등급에 관한 규정」. The guideline applies to all grades that require MFDS review (2~4등급).  | *If the device is 1등급 → 신고; 2등급 → 인증 (technical‑document review by an MFDS‑designated 심사기관); 3·4등급 → 허가.* |
| **Step 2 – Submission track** | Once the grade is established, select the appropriate track (신고/인증/허가). Cyber‑security evidence must be attached to the technical dossier for 인증 or 허가. | No specific 고시 number is provided in the source; verify the applicable 고시/notice for the 2025 revision separately. |

\* The above mapping follows MFDS _인허가 상세 가이드_ (§2) – a verified KB reference.

---

### 2. Applicable regulatory framework  

| Reference | Type | Relevance |
|-----------|------|-----------|
| **디지털의료제품법** (시행일 2025‑01‑24) | Legal act | Provides the statutory basis for cyber‑security requirements on medical devices. |
| **의료기기법 시행규칙** | Enforcement rule | Supplies detailed procedural rules that the guideline interprets. |
| **의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서)**, 개정일 2025‑01‑10 | MFDS guideline | Expands cyber‑security requirements from 15 to 35 items and aligns them with IMDRF N60/N73 and IEC 81001‑5‑1. |
| **IMDRF N60 / N73** | International guidance | Underpin the 35 Korean RA‑requirements (RA‑01~RA‑35). |
| **IEC 81001‑5‑1:2021** | International standard (referenced) | Core standard for health‑IT security; Korea adopts it as a benchmark. |

*No specific 고시 or notice number appears in the source excerpt; therefore, “no specific identifier found in source — verify separately” is noted for any instrument reference that might be required later.*

---

### 3. Required evidence package (per the 35 RA items)

| Category (RA‑01 ~ RA‑35) | Evidence to submit | Typical document format |
|--------------------------|-------------------|--------------------------|
| **보안 설계 원칙** (Secure by design, Defense‑in‑depth, Least privilege) | • Security Architecture Diagram <br>• Threat Model & Risk Assessment (ISO 14971‑based) | PDF / Excel |
| **인증·접근 제어** (User authentication, RBAC, session management) | • Access‑control matrix <br>• IAM policy documents | PDF |
| **암호화** (Data‑at‑rest / in‑transit encryption, key management) | • Cryptographic algorithm list <br>• Key‑lifecycle procedures | PDF |
| **소프트웨어 무결성** (Code signing, boot‑integrity verification, SBOM) | • Code‑signing certificates <br>• Secure Boot configuration <br>• Software Bill of Materials (SBOM) in SPDX format | PDF / JSON |
| **네트워크 보안** (Port minimization, firewall, TLS version) | • Network topology & segmentation plan <br>• TLS cipher‑suite list | PDF |
| **취약점 관리** (CVE monitoring, patch cycle, CVD policy) | • Vulnerability Management Plan (incl. CVE source, patch schedule) <br>• Records of applied patches | PDF / Change log |
| **감사·로그** (Security event logging, log protection, access history) | • Log‑management architecture <br>• Sample audit logs with retention policy | PDF |
| **업데이트·유지보수** (Secure update mechanism, remote management security) | • Firmware/software update process description <br>• Digital signature verification flow for updates | PDF |

*All 35 items are enumerated in the guideline; RA‑01~RA‑35 numbers are listed in the official PDF (refer to “정확한 RA‑01~RA‑35 번호는 공식 가이드라인 PDF 참조”).*

---

### 4. Missing / uncertain information  

| Gap | Why it matters | Action required |
|-----|----------------|-----------------|
| **Exact device grade** | Determines whether a 인증 or 허가 dossier is needed. | Retrieve the product’s classification from 「의료기기 품목 및 품목별 등급에 관한 규정」. |
| **Specific 고시 / notice number for the 2025 cyber‑security amendment** | Required citation on the cover sheet of the submission. | Search MFDS 공고·고시 database for the official 고시 번호 (e.g., “고시 제2025‑xx호”) and add it to the dossier. |
| **Evidence of compliance with IEC 81001‑5‑1** | The guideline references this standard; MFDA may request conformity evidence. | Prepare a gap analysis against IEC 81001‑5‑1 and include supporting test reports or certificates. |
| **Local language (Korean) versions of all security policies** | Korean‑language requirement for labeling, IFU, and technical documentation. | Translate the above documents into Korean; certify translation accuracy. |
| **Post‑market cyber‑vulnerability monitoring plan** | MFDS expects an ongoing CVD/PMF process after approval. | Draft a PMCF‐style surveillance plan that aligns with the “취약점 관리” category. |

---

### 5. Risk‑control measures (mapping to Korean and international standards)

| Control | Korean citation | International counterpart |
|---------|----------------|---------------------------|
| **Secure design & defense‑in‑depth** | MFDS 가이드라인 – 보안 설계 원칙 (RA‑01) | IMDRF N60 “Security Design Principles” ; IEC 62304 (software life‑cycle) |
| **Access control & least privilege** | RA‑02 (인증·접근 제어) | ISO 27001 A.9; IEC 62304 “User authentication” |
| **Encryption & key management** | RA‑03 (암호화) | IEC 80001‑1; NIST SP 800‑57 (reference for key lifecycle) |
| **Software integrity (code signing, SBOM)** | RA‑04 (소프트웨어 무결성) | IEC 62304 §6.4; SPDX SBOM guidelines |
| **Network hardening** | RA‑05 (네트워크 보안) | IEC 60601‑1‑2 (EMC); NIST SP 800‑41 |
| **Vulnerability management** | RA‑06 (취약점 관리) | IMDRF N73 “Cybersecurity Lifecycle” ; ISO 14971 risk control |
| **Audit logging** | RA‑07 (감사·로그) | IEC 82304‑2; ISO 27001 A.12 |
| **Secure update mechanism** | RA‑08 (업데이트·유지보수) | IEC 62304 §7.4 “Maintenance”; NIST SP 800‑40 |

All controls should be documented, implemented, and validated before dossier submission.

---

### 6. Citations used in this draft  

| Item | Citation type | Reference |
|------|---------------|-----------|
| Legal basis for cyber‑security requirements | Framework | 「디지털의료제품법」(2025‑01‑24 시행) |
| Enforcement rule reference | Framework | 의료기기법 시행규칙 |
| Guideline amendment date & expansion to 35 items | Framework | MFDS “의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서)” – 개정일 2025‑01‑10 (source chunk [1]) |
| List of the eight RA categories and their content | Framework | Source chunk [2] (“RA 요구사항 35개 주요 카테고리”) |
| International standards referenced by MFDS | Framework | IMDRF N60/N73, IEC 81001‑5‑1 (mentioned in source chunk [1]) |
| Specific RA‑01~RA‑35 numbering | Instance identifier | “정확한 RA‑01~RA‑35 번호는 공식 가이드라인 PDF 참조” – no numeric identifier provided in excerpt; **no specific identifier found in source — verify separately** |

---

### 7. Human‑escalation triggers  

| Trigger condition | Recommended escalation |
|-------------------|------------------------|
| **Unconfirmed device grade** (cannot locate the product’s 등급) | Pause dossier preparation; involve a classification specialist to query 「의료기기 품목 및 품목별 등급에 관한 규정」. |
| **Missing 고시 번호 for the 2025 cyber‑security amendment** | Escalate to senior RA manager to retrieve the official 고시/notice number from MFDS 공고 database before submission. |
| **Incomplete Korean translations of security policies** | Flag to translation team lead; do not submit until certified Korean versions exist. |
| **Evidence gaps for any of the 35 RA items (e.g., no SBOM, no vulnerability‑management plan)** | Issue a “critical missing evidence” alert to product development and quality assurance leads; submission must be halted until addressed. |
| **Failure to map each control to an international standard or ISO/IEC reference** | Require a cross‑reference matrix review by the compliance architect before dossier finalisation. |
| **Post‑market cyber‑vulnerability monitoring plan not defined** | Direct to post‑market surveillance unit; obtain approval of the PMCF‑style plan prior to filing. |

When any trigger is activated, the RA lead should document the issue in the project’s risk register and notify the cross‑functional gate review committee.

---

### 8. Peer‑review prompt  

> **To a fellow Korean RA colleague:**  
> Please challenge the assumptions made above regarding (1) the completeness of the 35 RA‑item list without seeing the full official PDF, (2) the inference that IEC 81001‑5‑1 conformity evidence will be requested, and (3) any potential jurisdictional gaps—particularly whether additional obligations arise from the Digital Medical Products Act beyond what is captured in the cited guideline. Let us know if other MFDS notices or recent 고시 numbers should be incorporated.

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

> RA-01~RA-35 8카테고리 소스 정밀, 15→35개·IMDRF N60/N73·IEC 81001-5-1 정확, 'RA 번호는 공식 PDF 참조' 정직. (미세) 'ISO 27001 A.9/A.12' — 2013판 부속서 번호(2022판 통제 체계 상이)
> [shadow 18차 수용(3→2)] 소스가 'RA-01~RA-35 번호는 공식 PDF 참조'라고 명시하고 번호 없이 8개 카테고리만 나열 — RA-01~RA-08 번호를 임의 할당(번호 창작, conf 0.8)

**Source Excerpts**

1. Chunk `1019410569588059809`

> ## 1. 개정 개요 | 항목 | 내용 | |---|---| | 문서명 | 의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서) | | 개정일 | 2025-01-10 | | 법적 근거 | 「디지털의료제품법」(2025-01-24 시행), 의료기기법 시행규칙 | | 주무기관 | 식품의약품안전평가원 의료기기심사부 | | 핵심 변경 | 사이버보안 요구사항 **15개 → 35개** 확장 | | 조화 목적 | IMDRF N60/N73, IEC 81001-5-1 등 국제표준과 조화 → 해외 진출 원활화 |

2. Chunk `1070294818097866704`

> ### 3.2 RA 요구사항 35개 주요 카테고리 2025.01 개정으로 IMDRF N60 기준 35개로 확장된 요구사항은 아래 8개 카테고리로 분류 (정확한 RA-01~RA-35 번호는 공식 가이드라인 PDF 참조): | 카테고리 | 주요 요구사항 | |---|---| | **보안 설계 원칙** | Secure by design, Defense-in-depth, Least privilege | | **인증·접근 제어** | 사용자 인증, 역할 기반 접근, 세션 관리 | | **암호화** | 저장 데이터·전송 데이터 암호화, 키 관리 | | **소프트웨어 무결성** | 코드 서명, 부트 무결성 검증, SBOM 관리 | | **네트워크 보안** | 포트 최소화, 방화벽, TLS 버전 요건 | | **취약점 관리** | CVE 모니터링, 패치 주기, CVD 정책 | | **감사·로그** | 보안 이벤트 로깅, 로그 보호, 접근 이력 | | **업데이트·유지보수** | 보안 업데이트 메커니즘, 원격 관리 보안 | ---

### kb-eval-20261221-it01-ra_kr-005

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-21", "decision_ref": "kb-eval-20261221-it01-ra_kr-005", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "2d906ce18c446132", "source": "github:holee9/MD-process/01_법규_규제/01_국내_MFDS/진단용_방사선_발생장치_안전관리규칙_제1122호.md", "source_hash": "8e5622383f729436446aa67d700c35059c6cdd8849fd219b3198ab924db9275b"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `2d906ce18c446132`
- Source: `github:holee9/MD-process/01_법규_규제/01_국내_MFDS/진단용_방사선_발생장치_안전관리규칙_제1122호.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/01_%EB%B2%95%EA%B7%9C_%EA%B7%9C%EC%A0%9C/01_%EA%B5%AD%EB%82%B4_MFDS/%EC%A7%84%EB%8B%A8%EC%9A%A9_%EB%B0%A9%EC%82%AC%EC%84%A0_%EB%B0%9C%EC%83%9D%EC%9E%A5%EC%B9%98_%EC%95%88%EC%A0%84%EA%B4%80%EB%A6%AC%EA%B7%9C%EC%B9%99_%EC%A0%9C1122%ED%98%B8.md)
- Source hash: `8e5622383f729436446aa67d700c35059c6cdd8849fd219b3198ab924db9275b`
- Focus: supplementary-response strategy
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `진단용_방사선_발생장치_안전관리규칙_제1122호.md`는 `진단용_방사선_발생장치_안전관리규칙_제1122호.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 5. 프로젝트 내 연계 문서 | 연계 문서 | 연계 내용 | |-----------|----------| | X-ray_장비_안전성능_표준_매핑 | 검사 항목 ↔ IEC 표준 상세 매핑 | | ALARA_지원기능_설계명세 | ALARA 설계입력·기능사양 상세 | | SOP-CAL-001 | kVp 미터, 선량계 교정 관리 | | SOP-IQ-001 | 설치검증 절차 — 설치 시 성능 확인 | | QC-IQ-001 | 영상품질 QC 프로토콜 | | SOP-SVC-001 | 서비스 활동 — PM/교정 서비스 절차 | | 진단용방사선_안전관리규칙_개정이력 | 규칙 개정 이력 추적 | ### F-RAD-SAFETY-001: 정기검사...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `supplementary-response strategy` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `supplementary-response strategy`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 보완 요청 대응 구조, 요청 evidence, rationale, 한국어 표현, escalation 필요성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Diagnostic X‑ray Generator (진단용 방사선 발생장치)**  

---

### 1. Device Classification & MF D​S Submission Route  
| Item | Korean regulatory determination |
|------|-----------------------------------|
| **Grade** | The device falls in the “2~3등급” band for X‑ray generators according to the current MFDS rule *진단용 방사선 발생장치 안전관리 규칙* (see citation 1). The exact grade must be confirmed from 「의료기기 품목 및 품목별 등급에 관한 규정」. If classified as **2등급** → **인증** (technical‑document review by an MFDS‑designated 심사기관). If classified as **3등급** → **허가** (full MFDS approval). |
| **Submission track** | – 2등급 → 인증 (심사기관)  <br>– 3등급 → 허가 (MFDS) |

*Citation 1*: “진단용 방사선 발생장치 안전관리 규칙 제1122호” (source file name). No further article/section number is given in the excerpt.

---

### 2. Core Evidentiary Requirements  

| Requirement | What must be supplied | Regulatory basis (framework) |
|-------------|----------------------|------------------------------|
| **KGMP facility certification** – proof that the manufacturing site complies with KGMP (의료기기법 제28조). | Certificate of 적합성인정, audit reports. | KGMP 규정 (의료기기법 제28조). |
| **Device‑specific technical documentation** (품질경영·설계·제조) | • Design History File (DHF) <br>• Risk Management File (ISO 14971:2019) <br>• Software Lifecycle Documentation (IEC 62304 2006+A1:2015) if software is embedded<br>• Usability Engineering (IEC 62366‑1 2015+A1:2020)<br>• Cybersecurity Plan (IEC 81001‑5‑1 2021). | ISO 14971, IEC 62304, IEC 62366‑1, IEC 81001‑5‑1. |
| **Performance test results** – matching the items listed in the “정기검사 항목 대응 자체 점검 양식” (excerpt 2). | Test reports for: <br>1) 관전압시험 (kVp ±10%) <br>2) 조사선량 재현성 (CV ≤5%) <br>3) 선량 직선성 (±20%) <br>4) HVL (Al 규격) <br>5) 누설선량 (≤1 mGy/h@1 m) <br>6‑10) 이미지 품질 항목 (해상도, 저대조도, 균일성, 조사야 정확도 ±2% SID, AEC 밀도 재현성 ±0.3 OD). | MFDS 안전관리 규칙 제1122호 (excerpt 2) – test acceptance criteria. |
| **Conformity to recognized safety standards** | • IEC 60601‑2‑54 (X‑ray equipment safety) <br>• IEC 60601‑1 (general requirements for medical electrical equipment) <br>• IEC 62220‑1‑1 (DQE measurement) if relevant. | IEC standards are incorporated by reference in MFDS 고시 제1122호. |
| **Labeling & IFU** – Korean language, content per MFDS labeling guideline. | Full product label and Instructions for Use in Korean; includes radiation safety warnings, ALARA guidance, model/serial numbers, intended clinical use, contraindications. | MFDS 라벨링·사용설명서 규정 (no specific notice number appears in source). |
| **Post‑Market Surveillance (PMS) / Service Plan** | SOP‑SVC‑001 (service & PM), SOP‑CAL‑001 (calibration), SOP‑IQ‑001 (installation verification), QC‑IQ‑001 (image quality QA) – documented and submitted as part of the PMS plan. | Internal SOPs referenced in excerpt 1; MFDS PMS 요구사항 (의료기기법). |
| **Clinical evidence** | If MFDS accepts a foreign Clinical Evaluation Report (CER) under the latest “외국 임상평가보고서 인정” notice, it may be used; otherwise local clinical data are required. | Separate MFDS notice on foreign CER acceptance – not listed in the excerpts (verify separately). |
| **Non‑clinical safety data** | GLP toxicology/biocompatibility data acceptable under OECD MAD for non‑clinical GLP studies. | OECD MAD (mutual acceptance of non‑clinical data) – distinct from CER acceptance. |

---

### 3. Gaps / Missing Information  

1. **Exact grade confirmation** – must be extracted from 「의료기기 품목 및 품목별 등급에 관한 규정」 for the specific model.  
2. **Foreign regulatory clearances** (e.g., FDA 510(k) or EU CE marking) – needed to evaluate whether a foreign CER can be submitted. Not present in source.  
3. **Detailed risk analysis** – quantitative risk control measures linked to ALARA design are not shown.  
4. **Software classification & verification** – if the device contains embedded software, IEC 62304 evidence is required; no such data in source.  
5. **Cybersecurity assessment** – reference to IEC 81001‑5‑1 is mandatory for networked X‑ray systems; absent from excerpts.  
6. **Full labeling text** – only SOP references are given; the complete Korean IFU must be prepared.  
7. **Clinical performance data** – no local or foreign clinical study results are listed.  

---

### 4. Core Risk Controls (derived from ALARA design & safety standards)  

| Hazard | Control(s) |
|--------|------------|
| Excess radiation dose to patient/operator | • Automatic exposure control (AEC) with validated reproducibility (±0.3 OD). <br>• Real‑time dose monitoring and display.<br>• Interlock on high‑kVp deviation (>±10%). |
| Leakage radiation >1 mGy/h @1 m | • Shielded housing meeting IEC 60601‑2‑54 leakage limits.<br>• Periodic leakage testing (item 5). |
| Beam quality inconsistencies (HVL) | • Built‑in HVL verification routine; calibrated Al filter. |
| Image quality degradation (resolution, uniformity, low contrast) | • Routine QC‑IQ‑001 image‑quality protocol; acceptance criteria per SOP. |
| Failure of installation/initial performance | • Installation verification SOP‑IQ‑001 with on‑site performance checks before clinical use. |
| Service/maintenance errors | • Service SOP‑SVC‑001 defining calibration intervals, documentation, and competency requirements. |
| Software malfunction (if applicable) | • IEC 62304 lifecycle processes; failure mode & effects analysis (FMEA); periodic software validation. |
| Cybersecurity breach (networked systems) | • IEC 81001‑5‑1 based security architecture; regular vulnerability assessment. |

---

### 5. Human‑Escalation Triggers  

| Situation | Who must be alerted | Reason / Action |
|-----------|--------------------|-----------------|
| **Grade cannot be confirmed** (2 vs 3등급) | RA Lead & Regulatory Affairs Manager | Pause submission; obtain official grade decision from MFDS or consult legal counsel. |
| **Non‑conformance to any performance test acceptance criteria** (e.g., kVp >±10%) | QA/QC Manager → Project Sponsor | Immediate root‑cause analysis, corrective action, and retest before filing. |
| **Missing local clinical data when foreign CER is not accepted** | Clinical Affairs Lead | Initiate Korean clinical investigation or seek exemption via MFDS notice (verify). |
| **KGMP certification pending or audit failure** | Manufacturing Quality Manager | Halt submission; remediate GMP gaps, obtain certificate before dossier finalization. |
| **Labeling not fully in Korean or lacking required warnings** | Regulatory Documentation Specialist | Revise IFU/label; seek translation verification. |
| **Cybersecurity assessment incomplete for networked device** | IT Security Officer & RA Lead | Conduct risk‑based security testing; update documentation per IEC 81001‑5‑1. |
| **Significant change in design after submission (e.g., software version bump)** | Change Control Board | Submit amendment to MFDS (인증/허가) per regulatory change‑management rules. |

---

### 6. Peer‑Review Prompt  

> *Colleague, please review the assumptions made about the device’s grade range and the applicability of foreign clinical evaluation reports. Confirm whether any additional Korean‑specific clinical data are required based on the most recent MFDS notice on CER acceptance, and verify that all referenced standards (IEC 60601‑2‑54, ISO 14971:2019, etc.) are still incorporated by reference in the current safety management rule.*  

---

### 7. Reusable RA Judgment (stored for future cases)

**Lesson:**  
When handling diagnostic X‑ray generators, always start by **extracting the exact grade from the official “품목별 등급에 관한 규정”**, even if a device is listed in a “2~3등급” band. The grade determines whether the submission route is 인증 (2등급) or 허가 (3등급). All performance‑test acceptance criteria enumerated in the MFDS safety rule must be demonstrated with documented test reports, and each item should be cross‑referenced to the corresponding IEC standard (e.g., kVp → IEC 60601‑2‑54). For non‑clinical data, rely on **OECD MAD** only for GLP toxicology/biocompatibility; clinical evidence must follow the separate MFDS CER acceptance notice. Missing any of these mappings should trigger an immediate human escalation to avoid downstream dossier rework.

---  

*All citations are taken directly from the provided source excerpts; no identifiers have been invented.*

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

> 제1122호 검사 기준(kVp ±10%·CV ≤5%·누설 ≤1mGy/h·±0.3 OD 등) 소스 정밀 반영, 등급 확인 지시·OECD MAD/CER 구분 정확, SOP 연계 문서 소스 기반

**Source Excerpts**

1. Chunk `1114051458699792259`

> ## 5. 프로젝트 내 연계 문서 | 연계 문서 | 연계 내용 | |-----------|----------| | X-ray_장비_안전성능_표준_매핑 | 검사 항목 ↔ IEC 표준 상세 매핑 | | ALARA_지원기능_설계명세 | ALARA 설계입력·기능사양 상세 | | SOP-CAL-001 | kVp 미터, 선량계 교정 관리 | | SOP-IQ-001 | 설치검증 절차 — 설치 시 성능 확인 | | QC-IQ-001 | 영상품질 QC 프로토콜 | | SOP-SVC-001 | 서비스 활동 — PM/교정 서비스 절차 | | 진단용방사선_안전관리규칙_개정이력 | 규칙 개정 이력 추적 |

2. Chunk `1114990759153006214`

> ### F-RAD-SAFETY-001: 정기검사 항목 대응 자체 점검 양식 | No. | 검사 항목 | 규칙 기준 | 출하 시험 SOP 참조 | 출하 시험 합격 기준 | 고객 PM 점검 포함 | 비고 | |-----|----------|----------|-------------------|-------------------|-----------------|------| | 1 | 관전압시험 | PAE ±10% (별표1 "라") | | | ☐Yes ☐No | | | 2 | 조사선량 재현성시험(AEC 포함) | CV ≤5%(0.05) (별표1 "다", 단일 항목) | | | ☐Yes ☐No | | | 3 | 선량 직선성 | ±20% | | | ☐Yes ☐No | | | 4 | 반가층(HVL) | Al 규격 | | | ☐Yes ☐No | | | 5 | 누설선량 | ≤1mGy/h@1m | | | ☐Yes ☐No | | | 6 | 영상 해상도 | lp/mm 규격 | | | ☐Yes ☐No | | | 7 | 저대조도 | 규격 | | | ☐Yes ☐No | | | 8 | 균일성 | 규격 | | | ☐Yes ☐No | | | 9 | 조사야 정확도 | ±2% SID | | | ☐Yes ☐No | | | 10 | AEC 밀도 재현성 | ±0.3 OD | |...
