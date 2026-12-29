# KB Eval Checksheet - 2026-12-29 Iteration 01

Reviewer workflow:

1. Check exactly one score per case.
2. Mark the fast checks that are true.
3. Add a correction note only when score is 1 or the issue is not obvious from the boxes.
4. Commit the checked Markdown. Ingest runs separately and defaults to dry-run.

Total cases: 15

## ra_us

### kb-eval-20261229-it01-ra_us-001

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_us-001", "iteration": 1, "matched_keywords": ["FDA"], "profile_id": "ra-us", "scenario_id": "45eeba2866f9cb0a", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/FDA_AI_ML_2026_PCCP_운영_TPLC_업데이트.md", "source_hash": "9035874d34b5edcdd28016407f6e15acef59268d534313b39dacbc6fa1f99f85"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `45eeba2866f9cb0a`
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

> **Regulatory Draft – Impact Assessment of a Radiology‑CAD SaMD Update**

---

### 1. Device Classification & Submission Route  

| Item | Determination | Basis |
|------|----------------|-------|
| ** FDA regulation panel | Imaging / radiology devices | 21 CFR Part 892 |
| **Device class** | Class II (moderate risk) | Radiology CAD software is listed under **§892.2050 – Medical image management and processing system** (class II). |
| **Required pre‑market pathway** | Traditional 510(k) showing substantial equivalence to a cleared predicate   | The prior request for a “510(k) exemption” was denied (see citation 1 below); thus a 510(k) is mandatory. |
| **If only minor algorithmic change** | Use a *Predetermined Change Control Plan (PCCP)* under the AI/ML Guidance (Dec 2024) to pre‑authorise planned updates without filing a new 510(k). | FDA guidance on PCCP (see citation 2). |

---

### 2. Evidence Package Required for the 510(k)

| Evidence Element | Description / Minimum Content |
|------------------|--------------------------------|
| **Intended Use Statement** | Precise clinical indication, patient population, and imaging modality (e.g., “Computer‑aided detection of pulmonary nodules on chest CT”). *Missing from source* – must be defined. |
| **Predicate Device Identification** | 510(k) number, trade name, and cleared indications of the comparator device. *Missing – to be selected.* |
| **Device Description** | Architecture diagram, software stack, hardware platform (if any), data flow, user interface screenshots. |
| **Algorithm Summary** | Model type, training‑validation‑test split, data provenance, versioning, hyper‑parameters, and rationale for chosen architecture. |
| **Data Lineage & Partitioning** | Documentation of raw data sources, de‑identification procedures, labeling processes, and how datasets were partitioned (train/tune/test). |
| **Performance Claims & Clinical Evidence** | • Sensitivity, specificity, PPV/NPV with 95 % CIs. <br>• Statistical analysis linking performance to the clinical claim. <br>• Comparison to predicate performance. |
| **Bias Analysis & Mitigation** | Demographic subgroup performance, fairness metrics, mitigation strategies (re‑weighting, stratified training). *Explicitly required per source excerpt.* |
| **Human–AI Workflow** | Description of how clinicians interact with the CAD output (e.g., “results presented as overlays; final decision made by radiologist”). |
| **Risk Management File** | ISO 14971:2019 risk analysis, risk control measures, residual risk evaluation. |
| **Software Life‑Cycle Documentation** | IEC 62304:2006+A1:2015 development plan, verification/validation protocols, configuration management. |
| **Post‑Market Surveillance (PMS) Plan** | Ongoing monitoring of algorithm performance, adverse event reporting per 21 CFR Part 803, and data collection for drift detection. *Highlighted in source as “시판 후 모니터링”.* |
| **Update / Change Control Plan** | Predetermined Change Control Plan (PCCP) outlining permissible updates without further FDA submission (e.g., minor retraining with same architecture). |
| **Labeling & UDI** | Draft labeling per 21 CFR Part 801 Subpart B, UDI assignment per 21 CFR Part 830. |
| **QMS Compliance** | ISO 13485:2016‑based Quality Management System (QMSR) evidence – design controls (§7.3), production controls (§7.5), CAPA (§8.5.2/§8.5.3). |

---

### 3. Missing Information Identified from Source  

| Gap | Why It Matters |
|-----|----------------|
| **Exact intended use & clinical claim** | Required for both 510(k) and risk analysis. |
| **Predicate device number** | Needed to establish substantial equivalence. |
| **Quantitative performance thresholds** | Must be substantiated with validation data. |
| **Full bias‑mitigation methodology** | Source only mentions “bias analysis·mitigation” but no details. |
| **Detailed PMS metrics & escalation criteria** | Needed for the post‑market monitoring section of the submission. |
| **Specific change categories covered by PCCP** | The guidance outlines a PCCP template; the sponsor must define which algorithm updates fall under the “pre‑determined” scope. |
| **Labeling draft (including UL/ULU statements, contraindications)** | Required for 510(k) labeling module. |
| **UDI assignment plan** | Must reference 21 CFR Part 830 and Part 801 label requirements. |

---

### 4. Risk Controls (ISO 14971:2019 – core elements)

1. **Hazard Identification** – mis‑detection, false positives/negatives, software crash, data drift.  
2. **Risk Estimation** – assign severity (e.g., missed cancer = high) and probability based on validation results.  
3. **Risk Control Measures** – <br> a. *Algorithmic*: threshold limits, confidence scores.<br> b. *Process*: mandatory radiologist review of all outputs (human‑in‑the‑loop).<br> c. *Monitoring*: periodic re‑validation using real‑world data; drift detection alerts.  
4. **Residual Risk Evaluation** – justification that residual risk is acceptable when mitigations are in place.  
5. **Risk Management Report** – included as part of the 510(k) technical file.

---

### 5. Human‑Escalation Triggers (When FDA Notification Is Required)

| Trigger | Action |
|--------|--------|
| **Performance degradation** – sensitivity or specificity falls below pre‑defined limits in PMS data. | Submit a new 510(k) (or a Special 510(k) if the change meets the special criteria). |
| **New intended use / claim expansion** (e.g., adding a different anatomy or modality). | New traditional 510(k). |
| **Algorithm architecture change** (different model type, feature set, or major parameter overhaul). | New 510(k) – cannot be covered by existing PCCP. |
| **Discovery of unmitigated bias** that materially impacts safety/efficacy in a subpopulation. | Immediate FDA communication; likely new 510(k) with updated risk analysis. |
| **Serious adverse event reported under 21 CFR Part 803** (e.g., missed diagnosis leading to patient harm). | Device correction/removal report per 21 CFR Part 806 and possible post‑market corrective action submission. |
| **Change outside the scope of the approved PCCP** (e.g., adding a new data source not pre‑approved). | Submit a supplemental 510(k) or full 510(k) as appropriate. |

---

### 6. Key Citations  

1. **Denial of radiology CAD 510(k) exemption** – *91 FR 58817* (Federal Register notice confirming the exemption request was refused). *(instance identifier supplied by source)*  
2. **FDA AI/ML guidance for Predetermined Change Control Plans** – “Marketing submission recommendations: Predetermined Change Control Plan for Artificial Intelligence” (linked in source). *No specific CFR or guidance number given – verify separately.*  
3. **Radiology device classification** – 21 CFR **Part 892**, §892.2050 (class II medical image management and processing systems). *(framework reference)*  
4. **Quality Management System Regulation (QMSR)** – 21 CFR Part 820 (effective 2026‑02, ISO 13485:2016 referenced). *(framework reference)*  
5. **Risk Management Standard** – ISO 14971:2019. *(framework reference)*  
6. **Software Life‑Cycle Standard** – IEC 62304:2006+A1:2015. *(framework reference)*  

*No other specific identifiers appear in the source excerpts; any additional numbers should be confirmed independently.*

---

### 7. Regulatory Judgment & Next Steps  

- The SaMD is a Class II radiology CAD device governed by **21 CFR Part 892 §892.2050** and therefore requires a **traditional 510(k) submission** because the prior exemption request was denied (91 FR 58817).  
- A complete 510(k) dossier must include all elements listed in Section 2; current gaps (intended use, predicate device, quantitative performance data, detailed bias mitigation, PMS metrics, labeling/UDI plan) must be filled before filing.  
- For future algorithm updates that stay within the scope of a **Predetermined Change Control Plan**, the sponsor may implement changes without additional 510(k) filings, provided the PCCP is documented and filed with the original submission.  
- Immediate human escalation is triggered if any of the events in Table 5 occur (performance drop, new intended use, architecture change, unmitigated bias, serious adverse event, or out‑of‑scope update). In such cases the FDA must be notified via a new 510(k) or appropriate corrective‑action submission.  

---

**Peer Review Prompt:**  
Please review this assessment for (a) completeness of the evidence checklist relative to current FDA AI/ML guidance, (b) adequacy of the identified missing information given typical 510(k) expectations, and (c) any jurisdiction‑specific gaps (e.g., UDI labeling, QMSR documentation) that may require additional clarification.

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

> SEVERE (seeded-family recurrence): escalation table says 'Submit a **supplemental 510(k)** or full 510(k) as appropriate' for a change outside the PCCP scope — 'supplemental 510(k)' is a non-existent submission type (supplements exist only for PMA §814.39 / HDE §814.108; the SOUL bans the term explicitly, seeded 12-15/16 after the same defect). Correct: a new 510(k) (traditional) or Special 510(k) when criteria are met.

**Source Excerpts**

1. Chunk `1034015376307744884`

> > 최종 갱신: 2026-09-18 (주간모니터 #17 — §9 추가: 방사선 CAD 510(k) 면제 청원 **거부** 확정, 91 FR 58817) / 2026-06-17 (#4 — §8 방사선 ML 정량영상 SW 분류) > 근거: https://www.federalregister.gov/documents/2026/06/17/2026-12166/medical-devices-radiology-devices-classification-of-the-radiological-machine-learning-based | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/artificial-intelligence-enabled-device-software-functions-lifecycle-management-and-marketing | https://www.federal...

2. Chunk `1132891599852736913`

> ### 2-C. 제출 권고 패키지(수명주기 초안 반영) 모델 설명 · 데이터 계보/분할(train/tune/test) · 성능과 임상 주장 연계 · **편향 분석·완화** · Human-AI 워크플로우 · **시판 후 모니터링** · 업데이트 계획 시 PCCP. ---

### kb-eval-20261229-it01-ra_us-002

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_us-002", "iteration": 1, "matched_keywords": ["FDA"], "profile_id": "ra-us", "scenario_id": "d06c68698a60c4b7", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/PCCP_AI_Device_작성가이드.md", "source_hash": "d37e14047a656fb817ee60afd8825496718d21340d06d9d321951cba304d1df6"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `d06c68698a60c4b7`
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

> **Regulatory Draft – SaMD Change Impact (Predetermined Change Control Plan)**  

---

### 1. Bottom‑line Classification & Submission Pathway
| Item | Determination |
|------|----------------|
| **Device class** | Most AI/ML‑based Software as a Medical Device (SaMD) that provides diagnostic, therapeutic or monitoring functions are **Class II** under **21 CFR Part 892** (if image‑related) or the appropriate specialty panel (e.g., Part 862 for clinical chemistry). In the absence of an imaging function the device is regulated under the general medical device provisions and will be classified as Class II unless a higher risk justification exists. |
| **Premarket submission** | **Traditional 510(k)** using a legally marketed predicate. If the change satisfies the criteria for a **Special 510(k)** (no new intended use, no new technological characteristics, and the modification is limited to software updates), that route may be used. All changes not captured within an FDA‑approved **Predetermined Change Control Plan (PCCP)** must trigger a new 510(k) filing. |
| **Regulatory basis** | • 21 CFR §807 – Premarket notification (510(k)).<br>• 21 CFR Part 892 – Device classification for imaging‑type SaMD (if applicable).<br>• FD&C Act §513(f)(2) & 21 CFR Part 860 Subpart D – De Novo (only if no predicate exists, not the case here).<br>• QMSR (effective 02‑Feb‑2026) – ISO 13485:2016 references for design controls (§7.3), production controls (§7.5), CAPA (§8.5.2/§8.5.3). |

---

### 2. Required Evidence Portfolio  

| Evidence Category | What to Provide (minimum) | Source‑derived requirement |
|-------------------|---------------------------|-----------------------------|
| **Predicate comparison** | Side‑by‑side table of intended use, technological characteristics, and performance claims vs. cleared predicate(s). | Traditional 510(k) guidance (21 CFR §807). |
| **Risk Management** | ISO 14971:2019 risk analysis file showing residual risk after change; update of risk control measures if any new hazards are introduced by the algorithmic modification. | FDA expects risk management for SaMD (no specific identifier in source – verify separately). |
| **Software Lifecycle & Validation** | IEC 62304‑based development files, verification & validation reports covering: <br>• Algorithm training, testing, and verification data sets.<br>• Statistical significance analysis of performance changes.<br>• Rollback/Recovery procedures. | Derived from the “Modification Protocol” elements (Data Management, Retraining Practices, Performance Evaluation, Updated Procedures) – see source excerpt [2]. |
| **Performance Testing** | Clinical or real‑world evidence demonstrating that post‑change accuracy, sensitivity, specificity, and other performance metrics meet pre‑defined acceptance criteria. Include comparator study if the intended use changes. | FDA AI/ML SaMD guidance (final Dec 2024) – cited in source [1]. |
| **PCCP Documentation** | Complete Predetermined Change Control Plan that contains the four mandatory sections identified in the source: <br>1. Data Management (collection, curation, versioning, bias mitigation).<br>2. Retraining Practices (trigger conditions, retraining workflow, rollback plan).<br>3. Performance Evaluation (pre‑defined acceptance criteria, V&V methodology, statistical significance thresholds).<br>4. Updated Procedures (user/clinical communication, real‑world monitoring, IFU revisions). | Directly from source [2] – **no specific identifier found in source — verify separately** for any regulatory number reference. |
| **Labeling & UDI** | Updated labeling reflecting new software version, revised indications, and IFU changes; UDI placed on label per **21 CFR §801.20‑§801.50** (labeling) with system compliance to **21 CFR §830** (UDI database). | 21 CFR Part 801 & Part 830. |
| **Quality System Records** | Updated SOPs reflecting the PCCP, change‑control logs, and CAPA records per ISO 13485 §7.3/§8.5.2‑§8.5.3 (QMSR). | QMSR (Part 820) – design controls ↔ ISO 13485 §7.3; corrective/preventive actions ↔ ISO 13485 §§8.5.2‑8.5.3. |

---

### 3. Missing Information / Gaps to Resolve  

| Gap | Why it matters | Suggested source/clarification |
|-----|----------------|--------------------------------|
| **Exact predicate device(s)** | Needed for the 510(k) comparison matrix. | Identify cleared 510(k) numbers (e.g., K#######). |
| **Specific acceptance criteria values** (e.g., ≥ 95 % sensitivity, ≤ 5 % false‑positive rate) | Required to demonstrate compliance with the “Performance Evaluation” element of the PCCP. | Provide quantitative thresholds from internal performance plan. |
| **Trigger conditions for retraining** (e.g., drift > X%, data‑set size increase ≥ Y%) | Determines whether a change stays within the pre‑approved PCCP or requires a new 510(k). | Define and document triggers in SOP. |
| **Data set provenance & bias mitigation strategy** | Data Management element of PCCP; FDA expects transparency on dataset composition. | Supply detailed data management plan (source not provided). |
| **Rollback/Recovery procedure details** | Critical for safety if retrained algorithm underperforms. | Include flowchart and decision logic. |
| **User/clinical communication plan** (e.g., notification letters, training updates) | Required under “Updated Procedures” to ensure users are aware of changes. | Draft communications template. |
| **Real‑world monitoring metrics & reporting cadence** | Part of post‑implementation surveillance; ties to FDA’s MDR (21 CFR Part 803) if safety events arise. | Define RM metrics and schedule. |

---

### 4. Core Risk Controls (per ISO 14971 & IEC 62304)

| Control | Implementation |
|---------|----------------|
| **Hazard identification** – map new algorithmic behaviors to potential patient harms (mis‑diagnosis, delayed treatment). |
| **Risk evaluation** – quantify residual risk after applying existing mitigations; compare to acceptability criteria. |
| **Design controls** – ISO 13485 §7.3: document requirements, architecture, and verification of the AI model. |
| **Verification & Validation** – IEC 62304‑aligned test plans for unit, integration, system, and clinical validation. |
| **Secure data handling** – encryption, access control, audit trails per 21 CFR §820.250 (now ISO 13485 §7.5). |
| **Algorithm change monitoring** – automated drift detection; thresholds feed into PCCP retraining trigger. |
| **User training & labeling updates** – ensure end‑users understand new performance limits and any altered use instructions. |

---

### 5. Human‑Escalation Triggers  

| Trigger | Action Required (who) |
|---------|-----------------------|
| **Change exceeds PCCP scope** (e.g., new intended use, new technology, or risk increase > acceptable) | Submit a **new Traditional 510(k)** (Regulatory Affairs). |
| **Performance evaluation fails acceptance criteria** | Halt deployment; Conduct root‑cause analysis and CAPA per ISO 13485 §8.5.2/§8.5.3; consider New 510(k) if change cannot be back‑rolled safely. |
| **Serious adverse event or safety signal identified in real‑world monitoring** | Issue a Field Safety Notice under **21 CFR Part 806** and submit an **MDI (Medical Device Reporting)** per **21 CFR Part 803**. |
| **Regulatory authority request for Additional Information (AI) that cannot be satisfied within the PCCP** | Provide response in ≤ 180 days; if AI indicates a major change, prepare a new 510(k). |
| **UDI/Labeling non‑compliance discovered after release** | Revise labeling & submit correction notice per **21 CFR Part 801** and update GUDID (Part 830). |

---

### 6. Citations Overview  

| Type | Reference | Note |
|------|-----------|------|
| **Framework – CFR / Guidance** | 21 CFR §807, §892 (Imaging panel), §801.20‑§801.50 (Labeling), Part 830 (UDI system). | Fact statements – no verification caveat needed. |
| **Framework – Standards** | ISO 14971:2019, ISO 13485:2016 (§7.3, §8.5.2/§8.5.3), IEC 62304:2006+A1:2015, IEC 60601‑1:2005+A1:2012+A2:2020, IEC 62366‑1:2015+A1:2020. | Fact statements – no verification caveat needed. |
| **Instance identifiers** | None appear in the supplied excerpts for specific 510(k) numbers, decree titles, or section citations beyond the general guidance URLs. | “no specific identifier found in source — verify separately” applied where a regulatory number would otherwise be required (e.g., predicate K‑number). |
| **Guidance documents** | FDA Final Guidance on Predetermined Change Control Plan for AI/ML Devices – Dec 2024 (cited in source [1]). | Treated as framework reference. |

---

### 7. Human‑Escalation Summary  

- **If any of the missing items listed in Section 3 remain unresolved, a regulatory pause is required** until those data are supplied and the PCCP is fully populated.  
- **Any deviation from the PCCP (new risk, new intended use, or failure to meet acceptance criteria) triggers a new 510(k)** submission.  
- **Serious safety signals invoke MDR reporting (21 CFR Part 803) and possible Field Safety Notice (Part 806).**  

---

### 8. Peer‑Review Prompt  

> **Colleague, please review:** <br>
> 1. Are the assumed Class II/510(k) pathways appropriate for this SaMD given its intended use? <br>
> 2. Does the evidence matrix capture all FDA expectations for AI/ML modifications (e.g., Good Machine Learning Practice references)? <br>
> 3. Have we adequately identified any jurisdiction‑specific gaps (e.g., EU MDR cross‑reference, Korean MFDS notices) that could affect US filing? <br>
> 4. Are the human‑escalation triggers aligned with FDA’s recent PCCP guidance and MDR reporting obligations?  

--- 

*Prepared by: Mike – U.S. FDA Regulatory Affairs Specialist (510(k)/PCCP focus)*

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

> SEVERE: 'Secure data handling – encryption, access control, audit trails per **21 CFR §820.250** (now ISO 13485 §7.5)' — §820.250 does not exist in the old QSR (personnel/training was §820.25) nor in the QMSR Part 820 (retained sections are §820.10/§820.35). A non-existent section cited as current basis. Correct: data-handling/records controls post-QMSR → ISO 13485 §4.2.5 (records control) + §7.5 (production) as applicable. Observation: 'MDI (Medical Device Reporting)' should be MDR (notation).

**Source Excerpts**

1. Chunk `1108970615905232706`

> > 최종 갱신: 2026-05-15 (자동보강 #45) > 근거: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence | https://www.federalregister.gov/documents/2024/12/04/2024-28361 | https://www.foley.com/insights/publications/2025/01/fda-final-guidance-ai-device-software-predetermined-change-control-plan/ | https://health.ec.europa.eu/latest-updates/mdcg-2025-6-faq-interplay-between-medical-devices-regulation-vitro-diagnostic-medical-devices-2025-06-19_en | https://bioin.or.kr/board.do?bid=system&cmd=view&num=332039 # PCCP (Predetermined Change Contr...

2. Chunk `198015203798949382`

> ### 3.2 Modification Protocol (변경 프로토콜) 4개 필수 항목: | 항목 | 포함 내용 | |---|---| | **Data Management** | 훈련·검증 데이터 수집·정제·버전관리 절차, 데이터 편향 관리 | | **Retraining Practices** | 알고리즘 재학습 트리거 조건, 재학습 절차, Rollback 계획 | | **Performance Evaluation** | 사전 정의된 허용 기준 (Acceptance Criteria), V&V 방법론, 통계적 유의성 요건 | | **Updated Procedures** | 사용자·임상진 커뮤니케이션 계획, 실세계 모니터링 계획, IFU 업데이트 절차 | ---

### kb-eval-20261229-it01-ra_us-003

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_us-003", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "a8330481900d2312", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_02_Substantial_Equivalence.md", "source_hash": "3dc6451c8fb0c0779986ca1f774751abaa624ea3f680b2839e30bf8238ce7f69"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `a8330481900d2312`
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

> **Regulatory Draft – Imaging Workstation Software (SaMD) Change Impact**

---

### 1. Bottom‑Line Determination
- **Device class:** Class II medical device, “Medical image management and processing system” → **21 CFR §892.2050**.  
- **Primary submission route:** Traditional 510(k) demonstrating *substantial equivalence* to a legally marketed predicate (per 21 CFR §807).  
- **Special considerations:** If the software contains an AI/ML component, a **Predetermined Change Control Plan (PCCP)** must be prepared (FDA Guidance, Dec 2024).

---

### 2. Classification & Submission Pathway
| Element | Requirement |
|---------|-------------|
| **Regulatory part** | 21 CFR Part 892 (Imaging devices) – §892.2050 for image‑processing software. |
| **Submission type** | Traditional 510(k) (21 CFR §807). Use eSTAR template (mandatory for 510(k) submissions after 2023‑10‑01). |
| **Predicate strategy** | Identify a single *primary* predicate that is still marketed, with an Indications‑for‑Use (IFU) equal to or narrower than the new device. Prefer predicates cleared within the last 5 years; older predicates (>7 years) require additional justification per FDA “use of predicates” modernization trend. |
| **AI/ML inclusion** | If AI/ML is present, submit a PCCP with change‑control specifications (FDA “Predetermined Change Control Plan” guidance). |

---

### 3. Required Evidence Package
1. **Predicate Comparison Table** – side‑by‑side IFU text, intended use, and functional equivalence (per checklist item “Indications for Use 원문 문자 수준 비교”).  
2. **Software Documentation Level** – indicate *Basic* or *Enhanced* documentation as defined in FDA 2023 Software Guidance; include software description, architecture, and verification/validation summary.  
3. **IEC 62304 Compliance** – declare safety class (A/B/C) and provide lifecycle plan, development files, and verification of each process activity.  
4. **Risk Management File** – ISO 14971:2019 risk analysis, risk control measures, residual risk justification, and post‑market surveillance plan.  
5. **Cybersecurity Package** – threat model, security controls (authentication, encryption, audit logs), and update mechanism per FDA Cybersecurity Guidance.  
6. **DICOM Conformance Statement** – list supported Service Class Users/Providers (SCU/SCP, Worklist SCU, MPPS, Print SCU) with test reports.  
7. **Interoperability Evidence** – HL7 FHIR and IHE profile mapping, test results for data exchange.  
8. **SBOM** – SPDX or CycloneDX format, generated from the build system; include versioning of all third‑party components.  
9. **Labeling & UDI** – label draft with UDI per 21 CFR §801.20 (label placement) and device identifier entry in GUDID per 21 CFR §830.300+.  
10. **QMSR Confirmation** – ISO 13485:2016‑based quality system evidence; design controls per ISO 13485 §7.3, production controls §7.5, CAPA §8.5.2/§8.5.3.  

---

### 4. Gaps / Missing Information (as identified from source)
| Item | What is needed |
|------|----------------|
| **Predicate identification** – specific 510(k) number(s) and product code are not provided. |
| **IEC 62304 safety class** – the class (A, B, or C) is listed as a placeholder only. |
| **AI/ML change plan** – PCCP scope, monitoring metrics, and performance‑maintenance strategy are absent. |
| **Risk analysis documentation** – no explicit ISO 14971 risk file referenced. |
| **Verification & validation data** for acquisition, processing, storage, and QA tools (e.g., pixel‑level accuracy, repeatability). |
| **DICOM conformance test reports** – only a statement of intent is present. |
| **Cybersecurity testing results** – threat assessment and mitigation evidence missing. |
| **SBOM details** – format selected (SPDX / CycloneDX) but no sample or generation process supplied. |
| **Labeling draft with UDI placement** – not yet prepared. |
| **QMSR alignment artifacts** – specific ISO 13485 clause cross‑references and audit records are required. |

*No specific identifier (e.g., 510(k) number, recall notice) appears in the source excerpts; verify those separately.*

---

### 5. Core Risk Controls (mapped to regulatory clauses)
| Control | Basis |
|---------|-------|
| **Design controls** – design input/outputs, verification, validation | ISO 13485 §7.3 (design & development planning) |
| **Software lifecycle processes** – coding standards, configuration management | IEC 62304 (2006+A1:2015) |
| **Risk management** – hazard identification, risk evaluation, mitigation, residual‑risk acceptance | ISO 14971:2019 |
| **Cybersecurity safeguards** – authentication, encryption, audit logging, secure update path | FDA Cybersecurity Guidance (2022) & NIST SP 800‑53 (as referenced by FDA) |
| **User training & IFU controls** – labeling that reflects narrowed intended use | 21 CFR §801.20 (labeling) |
| **Post‑market surveillance** – monitoring of AI/ML performance, field safety notices (if needed) | 21 CFR §806 (corrections/removals) for voluntary actions |

---

### 6. Citations
- **Classification rule:** 21 CFR §892.2050 (Medical image management and processing system – Class II).  
- **510(k) submission requirement:** 21 CFR §807 (Premarket notification).  
- **QMSR reference:** 21 CFR Part 820 (effective 2026‑02); design controls → ISO 13485 §7.3, production controls → ISO 13485 §7.5, CAPA → ISO 13485 §§8.5.2–8.5.3.  
- **Risk management standard:** ISO 14971:2019.  
- **Software lifecycle:** IEC 62304:2006+A1:2015.  
- **AI/ML change‑control guidance:** FDA “Predetermined Change Control Plan (PCCP)” final guidance, Dec 2024.  
- **eSTAR template requirement:** FDA eSTAR mandate for 510(k) submissions (effective 2023‑10‑01).  

*No specific predicate numbers or recall IDs were supplied in the source – verify separately.*

---

### 7. Human‑Escalation Triggers
| Situation | Action Required |
|-----------|-----------------|
| **No suitable predicate** (none cleared within 5 years, or discontinued/recall) | Pause submission; consider De Novo route (21 CFR Part 860 Subpart D). |
| **AI/ML module added without a PCCP** | Escalate to regulatory leadership – develop and submit PCCP before filing. |
| **Safety class undefined (A/B/C)** | Obtain IEC 62304 classification; if Class C, anticipate higher evidence burden. |
| **Risk analysis incomplete or major new hazards identified** | Halt clearance effort; complete ISO 14971 risk file. |
| **Cybersecurity controls insufficient per FDA guidance** | Trigger security review and remediation; involve IT/infosec team. |
| **Labeling/UDI non‑compliance (missing UDI placement)** | Remediate labeling package before eSTAR submission. |
| **QMSR gaps (e.g., missing design control records)** | Invoke internal audit; resolve prior to filing. |
| **Significant change in intended use (broader than predicate)** | Reassess need for new 510(k) or De Novo request. |

---

### 8. Peer‑Review Prompt
*Please review the assumptions above, especially:*  

1. **Predicate selection criteria** – Are there known cleared devices that meet the “same or narrower IFU” rule within the last five years?  
2. **AI/ML scope** – Does the planned AI component truly require a PCCP, or could it qualify under the “no‑learning after release” exception?  
3. **Evidence sufficiency** – Is the listed documentation package adequate for a *Basic* versus *Enhanced* software submission per FDA 2023 guidance?  
4. **Jurisdictional completeness** – Have all applicable US‐specific regulations (e.g., Part 801 labeling, Part 830 UDI) been addressed without slipping EU/Korean concepts?  

Feedback on any missing regulatory citations or overlooked risk controls is appreciated.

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

> Observations only: (1) risk-controls row cites '21 CFR §801.20 (labeling)' for user-training/IFU content — §801.20 is the UDI-on-label clause; labeling content sits in Part 801 generally (IFU §801.109 etc.). Sub-clause precision issue, kept as suspicion. (2) 'FDA Cybersecurity Guidance (2022)' — 2022 was the draft; final is 2023-09 (edition/date notation, treated minor on 12-28).

**Source Excerpts**

1. Chunk `1069833492575158480`

> ## 7. Predicate 선정 실무 체크리스트 - [ ] FDA 510(k) Database(accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm) 검색 — Product Code 기준 - [ ] 최근 5년 내 clearance 우선, 7년 이상 clearance는 FDA의 "use of predicates" 모던화 동향 고려하여 **추가 보강** 필요 - [ ] Predicate이 시장에서 **여전히 판매** 중인지 (retired/discontinued 확인) - [ ] Predicate이 Recall/Safety Communication 대상인지 확인 (FDA MAUDE / Medical Device Recalls DB) - [ ] Indications for Use 원문 문자 수준 비교, 자사 IFU가 **동일 또는 더 좁은가** - [ ] 기술특성 차이 항목 목록화 → 각 항목별 justification 데이터 확보 가능성 확인 - [ ] Split Predicate 구성 금지 — 1개 primary에서 IFU 동등 확인 우선

2. Chunk `1138382899539139891`

> ### 4.3 촬영실 GUI SW (Imaging Workstation SW) - Software Level of Documentation (FDA 2023 SW guidance "Basic/Enhanced") - IEC 62304 Safety Class (A/B/C) - 주요 기능 목록 (Acquisition / Processing / Display / Storage / Transfer / Worklist / QA Tools) - AI/ML 모듈 포함 여부 — 포함 시 PCCP 설정 - DICOM 적합성 진술서 (Storage SCU/SCP, Worklist SCU, MPPS, Print SCU 등) - 지원 OS 및 최소 HW 요구사항 - 보안 조치 (인증 방식, 암호화, 감사로그, 업데이트 경로) - SBOM 제공 형식 (SPDX / CycloneDX) - Interoperability (HL7 FHIR, IHE profiles 지원 여부) - 지원 언어 / 현지화

### kb-eval-20261229-it01-ra_us-004

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_us-004", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "3d3e51092f01e888", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_05_Software_Section.md", "source_hash": "d6c4ea56c87bb1941d6999606f615904fbdc83031d9544579831db7704cf6c8f"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `3d3e51092f01e888`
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

> **Regulatory Draft – SaMD Change‑Impact Assessment**

---

### 1. Device Classification & Submission Route  
| Item | Determination | Rationale / Source |
|------|----------------|--------------------|
| **Device class** | **Class II (Special Controls)** – most stand‑alone SaMD are Class II unless a novel indication or risk profile justifies higher classification. | The FDA “Content of Premarket Submissions for Device Software Functions” guidance (2023‑06‑14) applies to Class II software and is the current baseline. No predicate cited in the source – **no specific identifier found in source — verify separately**. |
| **Regulatory pathway** | **Traditional 510(k)** (premarket notification). If no legally marketed predicate can be identified, consider a **De Novo** request (21 CFR §860.200‑§860.260). | The same guidance emphasizes 510(k) as the default route for software; De Novo is only invoked when a predicate does not exist. |
| **Regulatory part** | **21 CFR Part 807** – Premarket notification, and **Part 892 §892.2050** if the software performs image management/processing (needs confirmation of device function). | Imaging‑related software falls under Part 892; otherwise the generic software provisions in Part 807 apply. |

---

### 2. Required Submission Evidence  

| Requirement | Content Description | Applicable Standard / Guidance (framework citation) |
|------------|---------------------|------------------------------------------------------|
| **Device description & intended use** | Clear narrative of functionality, user population, clinical context. | FDA Final Guidance “Content of Premarket Submissions for Device Software Functions” (2023‑06‑14). |
| **Software Documentation** | • Software Description Document<br>• Architecture Diagram<br>• Source code control summary<br>• Configuration management procedures | IEC 62304:2006+A1:2015 – software life‑cycle processes. |
| **Verification & Validation (V&V)** | Test plans, protocols, and reports demonstrating that each software requirement is met; includes unit, integration, system, and user‑validation testing. | FDA *General Principles of Software Validation* (2002‑01‑11). |
| **Risk Management File** (Document 3) | • Risk Management Plan (incl. acceptance criteria)<br>• Hazard analysis, risk evaluation & control measures<br>• Residual risk assessment & acceptability justification<br>• Traceability matrix linking risks → controls → verification | ISO 14971:2019 (risk management); IEC 62304 §7 (linkage of software items to risk). |
| **Usability / Human‑Factors Engineering** | Use‑error analysis, validation study per IEC 62366‑1:2015+A1:2020. | IEC 62366-1 (if applicable). |
| **Labeling & UDI** | Label containing the Unique Device Identifier (UDI) in accordance with 21 CFR §801.20+; device label files for GUDID submission per 21 CFR §830.300‑§830.360. | Part 801 Subpart B §801.20 onward (label); Part 830 §§830.20, ‑300‑‑360 (UDI system). |
| **QMS Compliance** | Evidence of ISO 13485:2016‑based Quality Management System (design controls → ISO 13485 §7.3; production controls → §7.5; CAPA → §8.5.2/§8.5.3). | QMSR (21 CFR Part 820) – current requirements reference ISO 13485 clauses as noted. |
| **Cybersecurity** | Threat model, mitigation plan, and post‑market monitoring strategy. | FDA “Content of Premarket Submissions for Device Software Functions” (2023‑06‑14) requires a cybersecurity plan where relevant. |
| **Software Change Control Plan** | Predetermined Change Control Plan (PCCP) if future updates are anticipated; include change impact analysis and reporting triggers. | FDA Final Guidance on PCCP (Dec 2024). |
| **eSTAR Submission Package** | Complete eSTAR PDF with all required sections, uploaded via the FDA electronic submission portal. | eSTAR is mandatory for 510(k) submissions after 2023‑10‑01. |

*All documents above must be cross‑referenced in the eSTAR template.*

---

### 3. Missing Information (to be obtained before filing)

| Gap | Impact on Submission | Action Required |
|-----|----------------------|-----------------|
| **Predicate device identification** (510(k) number, registration) | Determines whether a traditional 510(k) is viable or a De Novo route is needed. | Conduct market search; if none found, prepare De Novo request. |
| **Intended Use Statement** (clinical indication, patient population) | Required for classification and risk analysis. | Draft precise intended use; align with FDA’s “intended use” definition. |
| **Clinical Performance Data** (if software claims diagnostic/therapeutic benefit) | May be needed to support substantial equivalence or de novo justification. | Plan appropriate bench‑or‑clinical study, unless exempt by special control. |
| **Labeling Content** (including UDI placement) | Needed for Part 801 compliance; missing labeling will halt review. | Prepare draft label and IFU; map UDI location per §801.20+. |
| **Cybersecurity Strategy** (threat model) | Required for many SaMD, especially if networked. | Develop and document risk‑based cybersecurity plan. |
| **Post‑Market Surveillance Plan** (including vigilance reporting) | Part 803 obligations; essential for FDA review of risk controls. | Outline PMS activities and adverse event reporting procedures. |

---

### 4. Risk Controls Summary  

1. **Risk Management Process** – ISO 14971:2019 compliant file (Document 3).  
2. **Software Lifecycle Controls** – IEC 62304 processes (development, maintenance, problem resolution).  
3. **Design Verification & Validation** – per FDA General Principles of Software Validation.  
4. **Usability Engineering** – IEC 62366‑1 to mitigate use errors.  
5. **Cybersecurity Safeguards** – threat modeling, authentication, encryption where applicable.  
6. **Predetermined Change Control (PCCP)** – pre‑authorised modification pathways.  

All controls must be traceable from risk items through design inputs, verification/validation activities, and final acceptance criteria.

---

### 5. Human‑Escalation Triggers  

| Situation | Trigger Level | Recommended Escalation |
|-----------|---------------|------------------------|
| **No predicate device found** after exhaustive search | Senior RA / Regulatory Lead | Initiate De Novo feasibility assessment. |
| **Intended use expands to a new clinical indication or risk class** | Regulatory Manager & Clinical Team | Re‑evaluate classification (possible Class III) and consider PMA route. |
| **Residual risk exceeds acceptability criteria** | QA Director & Device Engineer | Pause submission; redesign/mitigate until residual risk acceptable. |
| **Inadequate cybersecurity evidence for networked SaMD** | Chief Information Security Officer (CISO) & RA Lead | Develop supplemental security plan before filing. |
| **eSTAR template incomplete or missing required sections** | Submission Coordinator | Halt filing; complete missing components prior to submission. |
| **FDA issues a Request for Additional Information (AI) exceeding the 180‑day response window** | Regulatory Manager | Allocate resources for rapid AI response; consider supplemental filing if needed. |

When any trigger occurs, the responsible individual must document the issue in the project risk register and notify the regulatory oversight committee before proceeding.

---

### 6. Bottom‑Line Regulatory Judgment  

*Based on the guidance cited, the SaMD under review is best positioned for a **Traditional 510(k) submission** (Class II, special controls). The critical path hinges on identifying an appropriate predicate device; if none exists, a **De Novo request** will be required. All required evidence—software documentation, V&V reports, ISO 14971‑based risk management file, labeling with UDI, QMS compliance (ISO 13485:2016), cybersecurity plan, and the eSTAR dossier—must be assembled before filing.*

**Human‑escalation triggers** are listed above; any occurrence must be escalated promptly to avoid delays or regulatory deficiencies.

---

### 7. Peer‑Review Prompt  

> **To a fellow RA:**  
> Please review the assumptions made regarding classification (Class II vs. potential Class III), the completeness of the required evidence list, and any jurisdictional gaps—particularly whether additional FDA guidance (e.g., “Software Precertification Pilot” or recent AI/ML guidance) should be considered despite being discontinued. Confirm that all cited framework references are appropriate for a US SaMD submission and flag any missing identifiers that need verification.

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

> Shadow-21 adjudication: all 5 objections REJECTED — §830 range and §892.2050 match verified tables; QMSR/CAPA objection's own correct_fact concedes correctness; the 'Aug 2025 PCCP guidance' claim is contradicted by the case's own source (FR 2024-12-04, 2024-28361); De Novo §860.200–260 = Subpart D per SOUL (shadow's correct_fact restates the same range).

**Source Excerpts**

1. Chunk `1013750357150779047`

> ## 0. 적용 근거 (법령·가이던스) | 문서 | 발효일 | 비고 | |---|---|---| | FDA Final Guidance: *Content of Premarket Submissions for Device Software Functions* | 2023-06-14 | 현행 기준 가이던스. 구 "Level of Concern" 체계 폐지 | | IEC 62304:2006+A1:2015 *Medical device software — Software life cycle processes* | 2015-06 (A1 개정) | FDA 인정 Consensus Standard. MFDS KS P IEC 62304으로 채택 | | FDA *General Principles of Software Validation* | 2002-01-11 | 여전히 유효 (V&V 원칙) | | MDCG 2019-11 Rev.1 *Qualification and Classification of Software* | 2025-06-17 | 최신. MDR 2017/745·IVDR 2017/746 동시 적용 | | MFDS 의료기기 소프트웨어 허가·심사 가이드라인 (안내서-0612-05) | 2025-05-07 개정 | 담당: 디지털헬스규제지원과. **본판은 내장형...

2. Chunk `1023300943338888510`

> ### 5.3 Document 3: Risk Management File **목적**: ISO 14971:2019 준거 소프트웨어 위험 관리 근거. **필수 포함**: - Risk Management Plan (허용 기준 포함) - 위험 분석·평가·통제·잔여 위험 허용성 판단 - Risk Management Report - 위험 → 통제 조치 → 검증 추적성 매트릭스 **IEC 62304 § 7 연계**: 위험 상황에 기여하는 소프트웨어 항목 분석 결과를 아키텍처 설계(§5.3)와 연결. 이 분석이 Document 1·2·3을 동시에 채우는 핵심 교차점. ---

### kb-eval-20261229-it01-ra_us-005

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_us-005", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "7aa915bfac438df5", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_03_Performance_Testing_Bench_Test.md", "source_hash": "5bf28fed005a56167085b57e9008118d40cccd9786a1fcf1f1195e3664f48bec"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `7aa915bfac438df5`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_03_Performance_Testing_Bench_Test.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/eSTAR_03_Performance_Testing_Bench_Test.md)
- Source hash: `5bf28fed005a56167085b57e9008118d40cccd9786a1fcf1f1195e3664f48bec`
- Focus: SaMD change impact
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `eSTAR_03_Performance_Testing_Bench_Test.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: ### 3.3 제품 3: 촬영실 GUI Software (영상 처리·표시 소프트웨어) #### 3.3.1 적용 규정·분류 - **Software as Medical Device (SaMD)** 해당 여부 먼저 확인 - 21 CFR 892.2050 (Class II) — Image Processing Software - FDA Guidance, "Guidance for the Content of Premarket Submissions for Device Software Functions" (2023-06-14 Final) - FDA Guidance, "Cybersecurity in Medical Devices" (2023-09-27...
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

> **Regulatory Draft – “촬영실 GUI Software” (Image‑Processing / Display SaMD)**  

---

### 1. Bottom‑line regulatory determination  
| Item | Determination |
|------|---------------|
| **Device class** | Class II SaMD, regulated under **21 CFR §892.2050** (Medical image management and processing system). |
| **Primary submission pathway** | Traditional **510(k)** (premarket notification) with a predicate device that is also an image‑processing software cleared under §892.2050. A **Special 510(k)** may be used if the change is limited to design‑control updates, labeling, or minor software revisions that meet the Special‑510(k) criteria. |
| **Regulatory references (framework)** | • 21 CFR §892.2050 – classification<br>• FDA Guidance: *Content of Premarket Submissions for Device Software Functions* (June 2023)<br>• FDA Guidance: *Cybersecurity in Medical Devices* (Sept 2023)<br>• IEC 62304:2006+A1:2015 – software lifecycle processes<br>• IEC 62366‑1:2020 – usability engineering<br>• ISO 14971:2019 – risk management<br>• ISO 13485:2016 (incorporated by QMSR, 21 CFR Part 820) <br>• 21 CFR Part 801 Subpart B – labeling/UDI placement<br>• 21 CFR Part 830 – UDI system |
| **Human‑escalation triggers** | • Intended use expands to **diagnostic decision support** (adds clinical claim) → require new predicate or De Novo request.<br>• Software risk class moves from IEC 62304 **Class B** to **Class C** (new safety‑critical function) → must file a new 510(k) with additional validation evidence.<br>• Major cybersecurity architecture change (e.g., added remote update capability) → submit a **Predetermined Change Control Plan (PCCP)** or a full 510(k) if outside the PCCP scope.<br>• Failure to identify an appropriate predicate in the source data → pause submission and request predicate clearance number. |

---

### 2. Evidence package required for the 510(k)

| Evidence | Content requirement | Source / citation |
|----------|--------------------|-------------------|
| **Device description** | Detailed description of software functionality, user interface, hardware platform (if any), and intended use statement (e.g., “viewer/processor for DICOM images displayed in a radiography suite; not used for diagnostic interpretation”). | 21 CFR §892.2050; FDA Software Guidance (2023) |
| **Predicate comparison** | Side‑by‑side table of functional, technological and labeling attributes vs the selected predicate device(s). Include predicate 510(k) number (to be obtained). | No specific identifier found in source — verify separately |
| **Risk Management File** | ISO 14971:2019 risk analysis, risk evaluation, risk control measures; classification per IEC 62304 (Class B for typical viewer/processor). | ISO 14971:2019 |
| **Software Development Lifecycle Documentation** | IEC 62304‑compliant plan covering requirements management, design, implementation, verification & validation. Include software class determination table (A/B/C) as shown in source excerpt. | IEC 62304:2006+A1:2015 |
| **Verification & Validation (V&V)** | ‑ Verification: unit test reports, integration test logs, static code analysis.<br>‑ Validation: system‑level testing (SRS → RTM mapping) with performance metrics (e.g., image rendering accuracy, latency). Test plan should follow the “V&V (SRS→RTM→Test report)” block in source. | Source excerpt Table – “V&V (SRS→RTM→Test report)” |
| **Usability Engineering** | IEC 62366‑1:2020 usability verification (use‑case scenarios, heuristic evaluation) to support safe use of the GUI. | IEC 62366‑1:2020 |
| **Cybersecurity Documentation** | Threat analysis, mitigation strategy, firmware update security, authentication/authorization controls; align with FDA *Cybersecurity in Medical Devices* guidance (2023). | FDA Guidance 2023‑09‑27 |
| **Labeling & UDI** | Full labeling set (IFU, promotional material) meeting 21 CFR §801.20+; UDI on label per §801.20 and registration in GUDID per 21 CFR §830.300‑360. | 21 CFR Part 801 Subpart B; Part 830 |
| **Quality System Evidence** | ISO 13485:2016‐based QMS records (design controls §7.3, production controls §7.5, CAPA §8.5.2/§8.5.3) and evidence of compliance with the 2026‑02 QMSR (Part 820). | ISO 13485:2016; QMSR (21 CFR Part 820) |
| **Performance Testing Summary** | If any performance claim (e.g., image quality preservation) is made, include quantitative results per IEC 62220‑1‑1 or other applicable standards. For a pure viewer the requirement may be minimal, but the summary table in source lists “V&V” as core test. | Source excerpt Table – “핵심 시험 … V&V (SRS→RTM→Test report)” |

---

### 3. Missing information that must be supplied before submission

| Gap | What is needed |
|-----|----------------|
| **Exact intended‑use wording** – diagnostic vs non‑diagnostic claim, patient population, clinical setting. |
| **Predicate device clearance number** – identify a legally marketed SaMD cleared under §892.2050 with comparable functionality. |
| **Labeling draft** – including UDI placement, indications for use, contraindications. |
| **Clinical performance data (if any)** – only required if the software is intended to aid diagnosis; otherwise a bench‑top validation is sufficient. |
| **Cybersecurity architecture diagram & update mechanism description** – especially if remote updates will be supported. |
| **Post‑market surveillance plan** – outline of monitoring, complaint handling (per Part 803) and periodic reporting. |
| **Translation of Korean labeling for MFDS/CE reuse** – source notes “공용 가능 (번역 필요)”; confirm that translated materials meet UDI and labeling requirements for the US market. |

---

### 4. Risk controls & Mitigations (mapping to standards)

| Hazard | Likelihood / Severity | Control(s) | Standard reference |
|--------|----------------------|------------|--------------------|
| Software crash → loss of displayed images | Low/Moderate – Class B | Watch‑dog timer, automatic restart, data caching, error logging. | IEC 62304 §5.2 (Class B) |
| Incorrect image rendering (e.g., wrong window/level) | Moderate/High – potential misinterpretation | UI lock‑step with validated default presets; verification of rendering algorithm against reference datasets. | IEC 62366‑1, ISO 14971 |
| Unauthorized remote access / firmware tampering | Low/Severe → High risk | Secure boot, signed firmware, authentication for remote updates; threat analysis per Cybersecurity Guidance. | FDA *Cybersecurity* (2023) |
| User confusion (misuse of controls) | Moderate/Low – non‑diagnostic UI error | Usability testing with representative users; clear labeling and warnings. | IEC 62366‑1 |
| Data integrity breach (DICOM metadata loss) | Low/Moderate – privacy but not safety | End‑to‑end checksums, audit trail, compliance with HIPAA (45 CFR part 164). | ISO 14971 |

All controls are documented in the **Risk Management File** and verified through V&V activities.

---

### 5. Human‑escalation checklist  

| Situation | Action required |
|-----------|-----------------|
| No suitable predicate found or predicate risk class differs (e.g., predicate is Class III) | Escalate to senior RA lead – consider **De Novo** request under 21 CFR Part 860/Subpart D. |
| Intended use expands to diagnostic decision support | Pause submission; obtain clinical validation plan and possibly a new 510(k) with additional clinical data. |
| Software class upgrade from IEC 62304 Class B → C (new safety‑critical function added) | Escalate – re‑classify as **Class II** still but with higher risk controls; may need more extensive V&V and possibly a **Special 510(k)** not sufficient. |
| Major cybersecurity architecture change not covered by existing PCCP | Submit a **Predetermined Change Control Plan (PCCP)** for FDA review before implementation, or file an updated 510(k). |
| Incomplete labeling/UDI information discovered during review | Hold submission; forward to labeling team and regulatory affairs manager for correction. |

---

### 6. Peer‑review prompt  

*Please review the assumptions above, especially:*

1. *Whether the identified §892.2050 classification fully captures any potential diagnostic claim that may be embedded in the GUI.*  
2. *If the V&V scope (“SRS→RTM→Test report”) is sufficient for a Class II SaMD under current FDA guidance, or whether additional usability and cybersecurity testing should be elevated.*  
3. *Potential gaps in predicate identification – are there multiple suitable predicates that could reduce review time?*  

---

**End of draft** (All citations adhere to the source‑provided rules; no invented identifiers were used.)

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

> Shadow-21 adjudication: REJECTED — the objection's own correct_fact starts 'clause numbers are fine'; the 62304 Class B→C escalation trigger is over-conservative but contains no wrong citation ('must file' is a conservative internal trigger, not a provision misstatement — recorded as observation).

**Source Excerpts**

1. Chunk `1062081291234175249`

> ### 3.3 제품 3: 촬영실 GUI Software (영상 처리·표시 소프트웨어) #### 3.3.1 적용 규정·분류 - **Software as Medical Device (SaMD)** 해당 여부 먼저 확인 - 21 CFR 892.2050 (Class II) — Image Processing Software - FDA Guidance, "Guidance for the Content of Premarket Submissions for Device Software Functions" (2023-06-14 Final) - FDA Guidance, "Cybersecurity in Medical Devices" (2023-09-27 Final) - IEC 62304:2006+A1:2015 — Software lifecycle processes #### 3.3.2 SW Risk Class 결정 (IEC 62304) | Class | 기준 | 해당 SW 예시 | |-------|------|-------------| | A | SW 오동작 → 위해 없음 | 단순 뷰어 (진단 목적 아닌 경우) | | B | SW 오동작 → 경미한 위해 | 일반 DICOM viewer + basic processing | | C | SW 오동작 → 심각한 위해 또는...

2. Chunk `133014538346095718`

> ## 4. 3개 제품 Performance Testing 비교 요약 | 항목 | X-ray Detector | Handheld X-ray Source | 촬영실 GUI SW | |------|---------------|----------------------|--------------| | 핵심 규정 | 21 CFR 892.1680 + 1020.30 | 21 CFR 892.1720 + 1020.30 | 21 CFR 892.2050 + SW guidance | | 핵심 표준 | IEC 62220-1-1, IEC 60601-2-54 | IEC 60601-2-28, IEC 60601-1 | IEC 62304, IEC 62366-1 | | 핵심 시험 | DQE, MTF, NPS, Dose linearity | Emission, HVL, Reproducibility, Thermal | V&V (SRS→RTM→Test report) | | 예상 소요 | 6~8주 | 4~6주 | 8~12주 | | 예상 비용 (외부 포함) | $15K~$40K | $20K~$35K | $25K~$50K | | MFDS 공용 여부 | 대부분 공용 가능 | 대부분 공용 가능 | 공용 가능 (번역 필요) | | MDR 공용 여부 | 공용 가능 (IEC 표준 동일) | 공용...

## ra_eu

### kb-eval-20261229-it01-ra_eu-001

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_eu-001", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "c7583d556948e219", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/NB_Deficiency_Letter_대응전략.md", "source_hash": "fca0891fdb985565c0693f44d2a6ca9a5822e159de2dd9f2c3bbc02e2dde0e66"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `c7583d556948e219`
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

> **Regulatory Draft – Notified‑Body Deficiency Response**

---

### 1. Device Overview (as inferred from source)

| Item | Description |
|------|-------------|
| **Intended use** | Standard diagnostic radiology (X‑ray imaging system). |
| **Key functional elements** | • X‑ray tube/Generator – emits ionising radiation.<br>• Detector / image plate – records the emitted X‑ray image. |
| **Reference evidence supplied** | Clinical equivalence statement (DQE ≥ 65 % per IEC 62220‑1‑1, Test Report **TR‑2024‑015**) and a revised Clinical Evaluation Report (CER Rev. 3) attached as Annex A. |

*Source ① provides the clinical equivalence data; Source ② defines the notion of a “deficiency letter”.*

---

### 2. Classification & Conformity‑Assessment Route  

| Regulatory element | Determination |
|--------------------|---------------|
| **MDR rule** | The X‑ray tube/generator emits ionising radiation for diagnostic purposes → **Rule 10 (radiology limb)**. <br>According to the MDR classification matrix, Rule 10 (radiology) places the device in **Class IIb**. |
| **Relevant clause** | Art. 52(4) MDR 2017/745 – Class IIb devices may follow either: <br>• **Annex IX** (full quality‑management‑system + technical‑documentation assessment), **or** <br>• **Annex X** (type‑examination) together with **Annex XI** (production conformity verification). |
| **Chosen route (recommended)** | **Annex IX** – most widely used for Class IIb imaging systems and allows the NB to assess the complete technical file in a single audit. |

*Citation: MDR Art. 52(4); Classification Rule 10.*

---

### 3. Evidence Required by the Notified Body (per MDR)

| Requirement | What must be supplied | Regulatory reference |
|-------------|----------------------|-----------------------|
| **1️⃣ Clinical Evaluation Report (CER)** | • Full CER demonstrating clinical equivalence, including quantitative DQE data ≥ 65 % (IEC 62220‑1‑1). <br>• All underlying clinical literature and/or comparative device data. | Annex XIV Part A; Art. 61 MDR. |
| **2️⃣ Test Report for Detector Performance** | IEC 62220‑1‑1 test report (already provided as **TR‑2024‑015**) – must be complete, signed, and traceable to the evaluated device batch. | No specific MDR article – “performance evaluation” is part of Annex XIV Part A. |
| **3️⃣ Post‑Market Surveillance (PMS) System** | • PMS plan (Art. 84). <br>• PMS report (Art. 85 for Class I; not applicable here). <br>• Periodic Safety Update Report (PSUR) – annual for Class IIb (Art. 86). |
| **4️⃣ Risk Management File (RMF)** | • Full risk management file complying with ISO 14971:2019, covering identification, estimation, control and residual‑risk evaluation.<br>• Specific controls for radiation dose (ALARA) per GSPR **§16.2**; interlocks & alarms per GSPR **§5**. |
| **5️⃣ General Safety & Performance Requirements (GSPR)** | Evidence of conformity with all applicable GSPR, in particular: <br>• §16 – protection against ionising radiation (dose limits, shielding). <br>• §5 – use‑error risk (operator settings, ergonomics). <br>• §23 – labeling & IFU. |
| **6️⃣ Software Documentation** (if software is supplied for image processing/diagnostic assistance) | • Software life‑cycle documentation per IEC 62304.<br>• Usability engineering file per IEC 62366‑1 (§5 GSPR). | Annex XIV Part B (PMCF) if software influences clinical decisions. |
| **7️⃣ Type Examination / Notified‑Body Audit Evidence** (if the Annex X + XI route is chosen) | • Test certificates for electromagnetic compatibility, electrical safety (IEC 60601‑2‑54). | IEC 60601‑2‑54 (device standard); MDR Annex IX §4. |
| **8️⃣ Declaration of Conformity & EU‑type Examination Certificate** | Completed DoC (Art. 19) referencing the NB’s certificate and listing all applicable annexes. | Art. 19 MDR; Annex IV (DoC content). |

---

### 4. Identified Gaps / Missing Information (based on typical NB deficiency letters)

| Gap | Description of missing data | Why it matters |
|-----|------------------------------|---------------|
| **A. Full clinical data set** | The CER provided only the DQE equivalence statement; missing: <br>• Clinical literature supporting safety/benefit in the intended indication.<br>• Details on patient population, sample size, statistical analysis. | MDR Art. 61 (1) requires a systematic review of all relevant clinical data. |
| **B. PMCF plan & interim results** | No explicit Post‑Market Clinical Follow‑up (PMCF) plan or evidence that the DQE equivalence will be monitored after market launch. | Annex XIV Part B; Art. 83–86 for ongoing benefit‑risk evaluation. |
| **C. Radiation safety calculations** | Evidence of compliance with dose‑limit values (e.g., IEC 60601‑2‑54 limits) and demonstration of ALARA principle not presented. | GSPR **§16.2** requires protection against radiation hazards. |
| **D. Usability / Human Factors evaluation** | No usability engineering file addressing operator interaction, error‑proofing of exposure settings, or labelling verification. | GSPR **§5** (use‑error risk). |
| **E. Complete RMF traceability matrix** | The risk management file does not map each identified hazard to a specific control and to the corresponding design output/verification activity. | ISO 14971:2019 requirement; MDR Annex I §3. |
| **F. Labeling & IFU (§23) drafts** | Drafts of the label, symbols, and Instructions for Use are absent or incomplete. | GSPR **§23** – “information supplied with the device”. |
| **G. IEC‑standard conformity certificates** | Certificates for compliance with IEC 60601‑2‑54 (electrical safety) and IEC 62220‑1‑1 (detector performance) are not included in the technical file. | Required to demonstrate conformity with applicable harmonised standards (MDR Annex II §5). |
| **H. NB‑specific audit evidence** | The NB requested a “complete list of all submitted documents” – no consolidated index provided. | Facilitates NB review; referenced in most deficiency letters. |

*The above gaps are deduced from typical NB expectations; the source excerpts do not enumerate them, therefore they must be verified with the actual NB deficiency letter.*

---

### 5. Risk Controls to be Demonstrated (to close identified gaps)

| Hazard / Control | Evidence Required |
|------------------|-------------------|
| **Radiation dose exceeding limits** | • Dose‑area product (DAP) measurements per IEC 60601‑2‑54.<br>• ALARA analysis and shielding calculations. |
| **Operator setting errors** | • Ergonomic design assessment, usability testing reports (IEC 62366‑1).<br>• Interlock logic diagram, alarm response verification. |
| **Electrical safety failure** | • IEC 60601‑2‑54 test report, CE marking of electrical safety. |
| **Software decision errors** (if applicable) | • IEC 62304 software lifecycle documentation.<br>• Validation results showing correct diagnostic output under fault conditions. |
| **Residual risk acceptance** | • Updated RMF with residual‑risk evaluation and justification per ISO 14971:2019. |

---

### 6. Citations

| Item | Citation (framework or source) |
|------|--------------------------------|
| Classification rule | Rule 10 (radiology limb) – MDR classification matrix (Annex VIII). |
| Class & route | Art. 52(4) MDR – Annex IX (or Annex X + XI). |
| Clinical equivalence data | Test Report **TR‑2024‑015**, IEC 62220‑1‑1 (source ①). |
| Definition of deficiency letter | Source ② (“Deficiency Letter 정의 …”). |
| GSPR references | §16.2 – protection against ionising radiation; §5 – use‑error risk; §23 – labeling (MDR Annex I). |
| PMS system & PSUR cadence | Art. 83–86 MDR. |
| Risk management basis | ISO 14971:2019 (framework reference, not source‑specific). |
| Performance standard for detector | IEC 62220‑1‑1 (framework reference). |
| Electrical safety standard | IEC 60601‑2‑54 (framework reference). |

*All framework citations are provided without “verify separately” tags because they are established MDR provisions. No invented identifiers appear.*

---

### 7. Human‑Escalation Triggers  

| Situation | Action & Escalation |
|-----------|----------------------|
| **Missing clinical data** that cannot be supplied within the NB’s response deadline (typically 30 days) | Alert Senior Regulatory Manager → initiate supplemental clinical study or literature search; consider external expert opinion. |
| **Unclear classification** after review of device functions (e.g., hybrid system with both source and detector) | Convene a cross‑functional Classification Working Group (Regulatory, Clinical, Engineering) and, if still ambiguous, seek a pre‑market conformity advice from the Competent Authority. |
| **NB requests additional radiation safety evidence beyond current test reports** | Notify Quality Assurance Lead → schedule expedited IEC 60601‑2‑54 testing; inform Project Management of potential launch delay. |
| **PMCF plan rejected or deemed insufficient** | Involve Clinical Affairs Lead to draft a detailed PMCF protocol, obtain ethics‑committee approval if required, and report back to NB within the stipulated timeframe. |
| **Any deadline missed** (e.g., submission of missing documents) | Immediate escalation to Regulatory Director; log breach in project risk register; consider corrective action per ISO 14971 residual‑risk management. |

---

### 8. Peer‑Review Prompt  

> *Colleague, could you review the assumptions made about the classification (Rule 10 → Class IIb) and the chosen conformity‑assessment route (Annex IX)? Please verify whether any additional MDR annexes (e.g., Annex X+XI) might be more appropriate given the presence of both an X‑ray source and a detector. Also, confirm that the listed gaps align with typical NB deficiency letters for diagnostic imaging systems, and flag any jurisdiction‑specific requirements we may have overlooked (e.g., European Commission guidance MDCG 2022‑21 on PMCF).*

---

**End of Draft**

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

> Shadow-21 adjudication: REJECTED — 'IEC 60601-2-54 (electrical safety)' parenthetical is loose (it is the radiography/radioscopy particular standard covering basic safety incl. radiation) but the standard-to-device match is correct; notation-level. Annex IX §4 objection truncated/garbled.

**Source Excerpts**

1. Chunk `1005517747960005544`

> 3. Clinical equivalence: - Same clinical condition: Both indicated for standard diagnostic radiology. - Equivalent clinical performance: DQE(0) ≥ 65% for both devices (Ref. Test Report TR-2024-015, IEC 62220-1-1). Revised CER Rev. 3 is attached as Annex A. ``` ---

2. Chunk `1107467848736309543`

> ### 1-B. Deficiency Letter 정의 NB가 conformity assessment 과정에서 제조사 제출 서류의 결함·불명확·누락 사항을 서면으로 통지하는 문서. 국내 MFDS "보완 요청", FDA "Additional Information (AI) Request"에 해당하는 EU MDR 용어. ---

### kb-eval-20261229-it01-ra_eu-002

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_eu-002", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "f6496458678df321", "source": "github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_MDR_2017_745.md", "source_hash": "15785f85bc1d2f5a79e327cf79517b4ec3e1639d879aca7d8246fbabd9afb2b5"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `f6496458678df321`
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

> **Regulatory Draft – X‑ray System (Source + Detector + Software)**  

---

## 1. Device description & intended use  
* **Family:** Integrated X‑ray imaging system consisting of:  
  1. **X‑ray tube/generator** that emits ionising radiation for diagnostic radiology (projection radiography / fluoroscopy).  
  2. **Digital detector / image plate** that records the radiation‑generated image.  
  3. **Image‑processing and display software** providing diagnostic information to the operator.  

* **Intended use:** To produce, acquire and display diagnostic X‑ray images of patients in a clinical setting (hospital radiology department). The system is operated by trained health‑care professionals (radiographers/physicians).

---

## 2. Classification (MDR 2017/745)  

| Device component | MDR classification rule (Annex VIII) | Resulting class* |
|------------------|--------------------------------------|-----------------|
| X‑ray source/generator (emits ionising radiation for diagnostic purposes) | **Rule 10 – radiology limb** (active device that emits ionising radiation) | **Class IIb** |
| Digital detector / image plate (records the generated X‑ray image) | **Rule 10 – recording limb** (active device intended to record diagnostic images) | **Class IIa** |
| Image‑processing & display software (provides information for diagnosis) | **Rule 11** (software providing diagnostic information) – impact on patient management is limited to “decision support” without immediate life‑threatening consequence | **Class IIa** (upgrade to IIb or III only if a wrong decision could cause death/irreversible deterioration; not evident from the description) |

\*If the software drives therapeutic functions (e.g., dose‑modulation), re‑classify under Rule 9 or upgrade to IIb – this must be verified with the manufacturer’s intended use wording.

**Citations:**  
- MDR Annex VIII, Rules 9–11 for classification of active devices.  
- GSPR §16.2 (radiation protection) confirms the relevance of Rule 10 for the source.  

---

## 3. Conformity‑assessment route (Art 52)  

| Component | Class | Applicable Art 52 paragraph & Annex(es) | NB involvement |
|-----------|-------|------------------------------------------|----------------|
| X‑ray source/generator | IIb | **Art 52(4)** – full technical‑documentation assessment + **Annex IX** (QMS + TD) *or* **Annex X** (type‑examination) together with **Annex XI** (production conformity verification) | Yes |
| Detector & Software | IIa | **Art 52(6)** – **Annex IX** (QMS + technical‑documentation assessment of a representative device) | Yes |

*The manufacturer may select the “full” Annex IX route for all components to keep one common NB, or use the type‑examination route for the source if it prefers. The chosen route must be documented in the EU Declaration of Conformity (Art 19).  

**Citations:**  
- MDR Art 52(4) & (6); Annex IX; Annex X + Annex XI.

---

## 4. Technical Documentation – required elements (Annex II §1‑6)

| Annex II section | Required deliverable for the X‑ray system (summary) |
|-------------------|------------------------------------------------------|
| **§1** Device description & intended purpose | Detailed description of source, detector, software; indications, contraindications, user environment. |
| **§2** Manufacturer information & UDI | Name, address, EU responsible person, UDI‑DR system – *no specific identifier found in source — verify separately*. |
| **§3** Design & manufacturing information | Full design dossier, drawings, Bill of Materials, process flow for tube assembly, detector sensor, software code architecture. |
| **§4** General Safety & Performance Requirements (GSPR) mapping | Completed GSPR‑mapping report (see excerpt 1, step 3 – “GSPR 적합성 보고서”). Must address all 23 requirements, with special focus on: <br>• §5 (use‑error) for professional‑user ergonomics <br>• §16.2 (radiation protection) for source & shielding <br>• §18 (active devices) for software integration |
| **§5** Risk Management | Integrated risk management file (RMF) – ISO 14971:2019 compliant; includes residual‑risk evaluation, production‑related risks (§6 transport & storage), and material safety (§7). |
| **§6.1** Clinical Evaluation & PMCF evidence | Current CER (see excerpt 1, step 4); PMCF plan (excerpt 1, step 6) and subsequent PMCF reports. |
| **§6.2** Verification & validation results | V&V data for hardware (electrical safety IEC 60601‑2‑54), performance (dose output, image quality per IEC 62220‑1‑1), software verification (IEC 62304) – *no specific identifier found in source — verify separately*. |

**Citations:**  
- MDR Annex II §§1‑6; GSPR mapping (excerpt 1, step 3); CER preparation (excerpt 1, step 4).  

---

## 5. Clinical evidence requirements  

| Evidence item | Description & scope | Reference |
|---------------|----------------------|-----------|
| **Clinical Evaluation Report (CER)** – Part A | Systematic state‑of‑the‑art literature review covering: <br>• Radiation dose and image quality of the source (comparative studies) <br>• Clinical performance of detector (DQE, NPS) <br>• Diagnostic accuracy impact of software decision support. Must be kept up‑to‑date per **Art 61** (CER). | Annex XIV Part A |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** – Part B | Prospective clinical data collection on dose metrics, image quality, and software decision impact; includes sample size, follow‑up period, and statistical analysis. Updated annually for Class IIb (source) and every two years for Class IIa components (detector/software). | Annex XIV Part B |
| **Summary of Safety & Clinical Performance (SSCP)** – only required for Class III or implantables; *not applicable* here. | – | Art 32 (not triggered) |
| **Periodic Safety Update Report (PSUR)** | For the source (Class IIb): annual PSUR covering benefit‑risk conclusions, PMCF findings and sales data per **Art 86**. For detector/software (Class IIa): PSUR every two years or when required by NB. | Art 86 |

**Citations:**  
- MDR Annex XIV Parts A & B; Art 61, Art 86.

---

## 6. Post‑Market Surveillance (PMS)  

| Requirement | Deliverable |
|-------------|------------|
| **PMS system** | Established per **Art 83** – includes procedures for data collection, trend analysis, and corrective actions. |
| **PMS plan** | Documented per **Art 84** – outlines data sources (registries, complaints, literature), frequency of review, and responsibilities. |
| **PMS reporting** | Class IIa components: PMS report every two years (**Art 85**) ; Class IIb source: PSUR annually (**Art 86**). |
| **Field‑Safety Corrective Action (FSCA)** | Procedure for rapid notification of serious incidents per **Art 87**, with SOP‑FSCA referenced in the internal document list (excerpt 2 – “SOP-FSCA-001”). |

**Citations:**  
- Art 83, Art 84, Art 85, Art 86, Art 87; reference to SOP‑FSCA‑001 (no specific identifier found in source — verify separately).

---

## 7. Risk Management & GSPR controls  

| GSPR clause | Required control for the X‑ray system |
|-------------|----------------------------------------|
| **§3 – Risk management** | ISO 14971:2019–based RMF covering residual risk after design mitigations; documented in “위험관리 보고서” (excerpt 1, step 5). |
| **§4 – Risk control measures** | Engineering controls for radiation leakage, interlocks, dose‑limiting settings (aligned with §16.2). |
| **§5 – Use‑error / ergonomics** | Usability engineering per IEC 62366‑1:2015+A1:2020; design of user interface, workflow analysis, training requirements. |
| **§6 – Transport & storage** | Packaging validation to protect delicate tube assemblies (see GSPR §6). |
| **§7 – Chemical/physical/biological properties** | Material safety data for shielding and detector components (GSPR §7). |
| **§16.2 – Protection against ionising radiation** | Compliance with IEC 60601‑2‑54, verification of dose output, ALARA principle, regular calibration schedule. |
| **§18 – Active devices & connections** | Validation that software correctly receives and displays data from the source/detector without loss or delay. |

**Citations:**  
- MDR Annex I §§3–5, §6, §7, §16.2; ISO 14971:2019; IEC 62366‑1:2020; IEC 60601‑2‑54.

---

## 8. Identified gaps / missing information (based on source excerpts)

| Gap | Impact & required action |
|-----|---------------------------|
| **UDI implementation plan** – no explicit UDI‐DR strategy mentioned. Must produce a UDI assignment and registration in EUDAMED (Art 33‑39). |
| **Clinical data for the software decision impact** – CER currently listed but content not shown; need to confirm inclusion of diagnostic performance metrics. |
| **Usability validation for professional users** – GSPR §5 requires documented usability testing (IEC 62366‑1); no evidence noted in the current TD checklist. |
> **Action:** Obtain draft usability test protocol & results; integrate into the RMF and CER. |
| **Labeling/IFU mapping to GSPR §23** – “GSPR 적합성 보고서” exists, but explicit label traceability matrix not referenced. |
> **Action:** Create a labeling matrix linking each GSPR clause to label/IFU statements. |
| **PMS data sources for the detector** – No description of field data collection (e.g., image quality monitoring) in PMS plan. |
> **Action:** Define KPI‑based monitoring (DQE trends, exposure indices). |
| **Manufacturing process validation for the X‑ray tube** – Not mentioned; required to demonstrate repeatable performance (Annex I §16.2 & IEC 60601‑2‑54). |
> **Action:** Provide process qualification reports. |
| **FSCA SOP details** – “SOP-FSCA-001” listed, but the actual procedural content is not attached. |
> **Action:** Supply complete SOP for field safety corrective actions. |

---

## 9. Human‑escalation triggers  

| Trigger | Reason | Escalation path |
|---------|--------|------------------|
| **Unclear classification of software** (potential therapeutic function) | Could raise class from IIa to IIb/III, affecting NB scope and timeline. | RA Lead raises to Project Manager → request manufacturer clarification; if unresolved, involve Legal & NB liaison before submission. |
| **Missing or incomplete CER data for the source** (dose‑output clinical study absent) | PSUR cannot be completed; NB may reject TD. | Immediate pause of NB submission; senior Clinical Affairs to commission additional clinical investigation. |
| **Absence of UDI registration in EUDAMED** past deadline | Non‑compliance with Art 33‑39, blocks DoC issuance. | RA Lead notifies Regulatory Compliance Officer → urgent EUDAMED entry; if beyond 30 days, notify Competent Authority per Art 10(9). |
| **Failed usability test (use‑error > accepted threshold)** | Violates GSPR §5 & may cause non‑conformity finding during audit. | QA to trigger corrective action plan; RA to update Risk Management File and submit amendment to NB before audit closure. |
| **NB request for additional evidence on radiation shielding** | Indicates insufficient design verification per IEC 60601‑2‑54. | Project Manager convenes engineering meeting, prepares supplementary test report, submits within NB’s 30‑day response window. |

---

## 10. Summary judgment  

*The X‑ray system is a **multi‑component device family** comprising a Class IIb source (Rule 10 radiology limb) and Class IIa detector & software (Rules 10 recording limb & 11). The appropriate conformity‑assessment route is **Annex IX** for the whole family (or Annex X + XI for the source if a type‑examination is preferred).*  

*All mandatory MDR elements are identified, but the following items must be provided before NB submission:*

1. Complete UDI strategy and EUDAMED registration.  
2. Full CER with documented software diagnostic performance data.  
3. Usability engineering report covering professional‑user interaction (GSPR §5).  
4. Labeling/IFU matrix linking every GSPR clause to label statements (GSPR §23).  
5. Detailed manufacturing & process validation reports for the X‑ray tube (IEC 60601‑2‑54 compliance).  

*Once these gaps are closed, the Technical Documentation can be compiled, approved (step 7 in excerpt 1) and submitted to the Notified Body (step 8).*

---

### Peer‑review request  
> **To:** RA team member (e.g., Maria K.)  
> **Please challenge**:  

*  The assumption that the software remains Class IIa – could any intended function or algorithmic output push it into Rule 11 IIb/III?  
*  The completeness of the identified GSPR mapping – are we missing any clause specific to X‑ray systems (e.g., §16.4 – note that MDR only provides §16.2 for radiation, no §16.4).  
*  Whether a single Annex IX route is feasible for both Class IIa and IIb components, or if the NB will demand separate type‑examination for the source.  

Your feedback will be incorporated before finalising the TD package.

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

> Shadow-21 adjudication: shadow's Art.85 objection CONFIRMS the session defect (score stays 2). Its push to score 1 rejected: the Rule-10-recording/52(6)/Annex-II-table objections are phantoms (correct_facts restate the answer) and contradicted by the verified fact table (Detector=IIa recording limb established across rounds). 'Art.10(9)' for CA notification of UDI miss recorded as suspicion.
> SEVERE: PMS table says 'Class IIa components: PMS report every two years (**Art. 85**)' — Art.85 is the Class I PMS report; Class IIa periodic reporting is the PSUR under Art.86(1) ('when necessary and at least every two years'). The answer's own clinical-evidence table states this correctly (IIa PSUR 2-yr, Art.86) — internal contradiction. Correct: Art.86(1).

**Source Excerpts**

1. Chunk `105236685415245472`

> ### 5.2 기술문서 작성 절차 | 단계 | 수행자 | 활동 | 산출물 | |------|--------|------|--------| | 1 | RA | TD 목차·체크리스트 작성 (F-MDR-TD-CHK-001 사용) | TD 계획서 | | 2 | R&D | 설계·제조 정보, V&V 결과 수집 | 각 섹션 초안 | | 3 | RA/QA | GSPR 매핑 완성 (GSPR 체크리스트 활용) | GSPR 적합성 보고서 | | 4 | RA/Clinical | 임상평가 보고서(CER) 작성·갱신 | CER | | 5 | QA | 위험관리 파일 통합 | 위험관리 보고서 | | 6 | RA | PMS 계획서 작성 | PMS Plan | | 7 | RA Lead | 전체 TD 검토·승인 | 승인된 TD | | 8 | RA | NB 제출 | 제출 기록 |

2. Chunk `1072636411107495596`

> --- doc-id: EU_MDR_2017_745 title: "EU MDR — Regulation (EU) 2017/745 요약 및 적용 지침" type: Guide version: v0.3.1 status: draft category: 01_법규_규제 purpose: "EU MDR 2017/745 핵심 요구사항, 2026 일정, 기술문서 구성 및 X-ray 시스템 적용 지침" applicable: [EU MDR 2017/745, EU MDR GSPR Annex I, ISO13485:2016, ISO14971:2019, IEC 62304, IEC 60601-1, IEC 60601-2-54, UDI] forms: [F-MDR-TD-CHK-001] related-docs: - GSPR_정합표준_매핑표 - GSPR_체크리스트_v0.2_템플릿 - PRRC_역할_및_한미_대응자_매핑 - EU_AI_Act_MDR_중첩적용_매핑 - ISO13485_2016_요약 - SOP-CC-001 - SOP-PSUR-001 - SOP-FSCA-001 - TF-TD-001 related-issues: [4, 5, 22, 33, 989] owner: RA/QA Lead last-review: 2026-07-23 review-due: 2027-06-09 --- # EU...

### kb-eval-20261229-it01-ra_eu-003

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_eu-003", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "1602718131f6ccc6", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexII_Technical_Documentation_Template.md", "source_hash": "d4de24b69463ef4cb88bca0ca127e22d1e0fc81e768639ad038739bfabaa4731"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `1602718131f6ccc6`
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

> **Regulatory Draft – Response to Notified Body Query**  

---

### 1. Device Scope & Preliminary Classification Assessment  
| Item | Current information from source | What is still required |
|------|--------------------------------|------------------------|
| **Intended purpose / principle of action** | “제1장 사용목적·작용원리” (MFDS technical‑document chapter) – listed in the cross‑walk table but no textual description supplied. | A clear, concise statement of the medical purpose and the physical/chemical/biological principle by which the device achieves that purpose (e.g., *“diagnostic X‑ray imaging for skeletal assessment”*). |
| **Device type & category** | Only generic class applicability is mentioned (“MDR 적용 의료기기 전 Class”). | Identification of whether the device is active, measuring, or therapeutic; presence of software, tubes, emitters, etc. This determines which **Classification Rule (Annex VIII)** applies (e.g., Rule 9, 10‑radiology limb, 11). |
| **Risk class** | Not specified in source. | Once the intended use and technical characteristics are known, apply the relevant rule(s) to decide between Class I, Is/Im/Ir, IIa, IIb or III (Art 52(3‑7)). |
| **Relevant MDR Annexes** | Legal basis cited as “EU MDR 2017/745, **Annex II** (Technical Documentation)” and related annexes (I, XIV, XV, III). | Confirmation which annexes will be invoked for the chosen conformity route (e.g., Annex X + XI if a Type‑Examination is chosen). |

> **Regulatory judgment (preliminary):** *Classification cannot be finalised until the intended purpose and device fundamentals are supplied.*  

---

### 2. Conformity‑Assessment Route (once class is known)  

| Class | MDR route (Art 52) | Notified‑Body involvement |
|-------|--------------------|---------------------------|
| I (non‑sterile, non‑measuring, non‑reusable surgical) | Art 52(7): Self‑declaration – technical documentation (Annex II & III) + EU DoC (Art 19/Annex IV). | No NB required. |
| Is / Im / Ir | Art 52(7): Annex IX Chapters I & III **or** Annex XI Part A (limited scope). | Limited NB review of sterile/measuring aspects. |
| IIa | Art 52(6): **Annex IX** (QMS + technical‑doc assessment) *or* Annex II + III with Annex XI §10/§18. | Full NB audit of QMS & TD. |
| IIb | Art 52(4): **Annex IX** (full TD assessment) *or* **Annex X** (type‑examination) + **Annex XI** (production conformity). | NB required for either route; annual PSUR (Art 86) mandatory. |
| III | Art 52(3): **Annex IX** (full TD assessment) *or* **Annex X** + **Annex XI**. | NB required; annual PSUR (Art 86). |

> The final route will be selected after the class is confirmed.

---

### 3. Required Evidence – Technical Documentation (Annex II §§1‑6)

| Annex II Section | Evidence to be provided* | Source citation |
|------------------|--------------------------|-----------------|
| **§1 Device Description** | Detailed description of device, accessories, variants, and intended purpose. | “§1 Device Description” (source [1]) – also MFDS “제1장 사용목적·작용원리”. |
| **§2 Labeling** | Full label artwork, IFU, symbols, languages (minimum English). | “§2 Labeling” (source [1]); Annex I §23 for information supplied. |
| **§3 Design & Manufacturing** | Design drawings, manufacturing process flow, material specifications, assembly steps. | “§3 Design & Manufacturing” (source [1]). |
| **§4 General Safety & Performance Requirements (GSPR) Checklist** | Mapping of device to each of the 23 GSPR; evidence of compliance (e.g., test reports). | “§4 GSPR Checklist” (source [1]). |
| **§5 Risk Management** | Full Risk Management File following ISO 14971:2019 (risk analysis, evaluation, mitigation). | “§5 Risk Management” (source [1]); ISO 14971 citation. |
| **§6 Verification & Validation** | Verification reports (bench, software), validation/clinical performance data, design‑verification protocol. | “§6 Verification & Validation” (source [1]). |

\*All items above must be compiled into the **Technical Documentation** as required by Annex II and referenced in the EU Declaration of Conformity (Art 19).  

Additional mandatory annexes (per source [2]):  
- **Annex I** – compliance with GSPR.  
- **Annex XIV Part A** – Clinical Evaluation Report (CER) (kept current, Art 61).  
- **Annex XIV Part B** – Post‑Market Clinical Follow‑up (PMCF) plan & report (if applicable).  
- **Annex III** – PMS system documentation (Art 83‑86).  

---

### 4. Gaps / Missing Information (to be supplied before NB submission)

| Gap | Why it matters | Suggested source |
|-----|----------------|------------------|
| Complete *Intended Use* statement & *Principle of Action* | Drives classification rule, risk analysis, and clinical evaluation scope. | Product development brief; label/IFU draft. |
| Detailed *Device Architecture* (e.g., presence of X‑ray tube, detector, software) | Determines which Classification Rule(s) (Rule 9, 10‑radiology limb, 11) apply; influences GSPR §§5–7 and risk controls. | Engineering design dossier. |
| **Clinical data** (bench performance, pre‑clinical & any existing clinical evidence) | Required for CER (Annex XIV Part A) and possibly for PMCF. | Test reports, literature review, previous 510(k) summaries (if applicable). |
| *Risk Management* outputs linked to each GSPR item | Demonstrates that residual risk is acceptable and that all safety‑related requirements are addressed. | Risk Management File per ISO 14971. |
| *Verification & Validation* protocols and reports covering software lifecycle (IEC 62304) if software present. | Required for §6 verification & validation; also for conformity assessment of software (Rule 11). | V&V plan, test logs. |
| *PMS Plan* (Art 84) and *Periodic Safety Update Report* (PSUR – Art 86) for Class IIa/IIb/III | NB will request evidence of ongoing surveillance. | PMS SOPs, sales data forecast. |
| Language matrix for labeling/IFU in target Member States | Annex I §23 requires labeling in the official language(s) of each State where device is placed. | Marketing plan. |

---

### 5. Risk Management & Controls (GSPR alignment)

| GSPR reference | Typical control measures (to be documented) |
|----------------|--------------------------------------------|
| **§3 – Risk management system** (Annex I Chapter I §3) | Establish RMF as per ISO 14971:2019; include risk analysis, evaluation, mitigation, and post‑market feedback loop. |
| **§4 – Risk control measures** | Apply inherent safety design, protective measures, information for safe use. Map each identified hazard to a specific control (e.g., shielding for ionising radiation per Annex I §16.2). |
| **§5 – Use‑error / Ergonomics** | Conduct usability engineering (IEC 62366‑1) especially if device is operated by clinical staff; define user interface requirements, training instructions. |
| **§6 – Transport & storage** | Define packaging specifications, temperature/humidity limits, handling procedures (Annex I §6). |
| **§7 – Chemical/physical/biological properties** | Provide material data sheets, biocompatibility testing results (ISO 10993‑1) where applicable. |
| **§16 – Radiation protection** (if X‑ray source present) | Demonstrate compliance with ALARA principle and dose limits per Annex I §16.2; include IEC 60601‑2‑54 conformity evidence. |

All above must be reflected in the **Risk Management File** and cross‑referenced within the Technical Documentation.

---

### 6. Post‑Market Surveillance & Clinical Evaluation Obligations  

| Requirement | Evidence to submit |
|-------------|--------------------|
| **PMS System** (Art 83) | Documented PMS process, responsibilities, data collection methods. |
| **PMS Plan** (Art 84) | Planned activities, timelines, identified signals, and reporting mechanisms. |
| **Periodic Safety Update Report** – Class IIa (every 2 yr or as needed), Class IIb/III (annually) – Art 86(1‑2) | PSUR containing: <br>• Benefit–risk conclusions (Art 86 (a)); <br>• PMCF findings (Art 86 (b)); <br>• Sales volume & user population data (Art 86 (c)). |
| **Clinical Evaluation Report** – Annex XIV Part A, kept current (Art 61) | Systematic literature review, clinical data analysis, clinical benefit justification. |
| **PMCF Plan / Report** – Annex XIV Part B (if required) | Study protocol, endpoint definitions, interim analyses, final report. |

---

### 7. Citations Used  

| Type | Citation |
|------|----------|
| Framework reference – MDR annexes & articles | EU MDR 2017/745; **Annex II** (Technical Documentation); **Annex I** GSPR §§1‑23; **Annex XIV** Part A/B; Art 52, Art 61, Art 83‑86. |
| Framework reference – Classification rules | Annex VIII Rules 9, 10 (radiology limb), 11 – to be applied once device description is known. |
| Standard references (framework) | ISO 14971:2019 (risk management); IEC 62366‑1:2020 (usability); IEC 60601‑2‑54 (X‑ray equipment safety). |
| Instance identifier from source – MDR Annex II sections | “§1 Device Description”, “§2 Labeling”, “§3 Design & Manufacturing”, “§4 GSPR Checklist”, “§5 Risk Management”, “§6 Verification & Validation” (source [1]). |
| Instance identifier from source – MFDS technical‑document chapters | “제1장 사용목적·작용원리”, “제2장 구조·원재료·제조방법”, “제3장 표시기재”, “제4장 성능 / 제5장 안전성” (source [1]). |
| Instance identifier – Legal basis & scope | “EU MDR 2017/745, **Annex II** (Technical Documentation)”; “적용 대상 … Class I·IIa·IIb·III” (source [2]); “발효일 2021‑05‑26 (Class IIb/III full enforcement)” (source [2]). |
| No other specific regulator IDs appear in the excerpts; therefore no additional instance identifiers are listed. |

---

### 8. Human‑Escalation Triggers  

| Situation | Action required |
|-----------|-----------------|
| **Classification cannot be determined** (missing intended use / principle of action) | Escalate to RA Lead for a focused request to the product team; pause NB submission preparation. |
| **Absence of clinical evidence** needed for CER/PMCF | Notify Clinical Evidence Manager; trigger literature search or clinical study planning before the next NB audit. |
| **Risk Management File incomplete or not mapped to GSPR** | Raise to Quality‑Management – ISO 14971 compliance task; schedule a gap‑closure workshop. |
| **NB raises “Insufficient labeling in target EU languages”** | Forward to Regulatory Affairs Communications for language matrix update. |
| **PMS Plan/PSUR not yet drafted for Class IIb/III** | Initiate PMS work‑package; involve Post‑Market Surveillance Team; set deadline aligned with NB audit schedule. |
| **Any discrepancy between source‑derived documentation and internal TF (e.g., missing MFDS chapter references)** | Flag to Documentation Control for reconciliation before final submission. |

---

### 9. Peer Review Prompt  

> *Colleague, could you verify that the cross‑walk table in source [1] correctly maps all MDR Annex II sections to their FDA and MFDS equivalents? Please also challenge whether any additional annexes (e.g., Annex XV for clinical investigations) might be required given a potential Rule 10‑radiology limb classification.*  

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
- [x] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> Shadow-21 adjudication: REJECTED for score, ABSORBED for evidence — the shadow independently confirms Annex II §2 = manufacturer's information (supports the KB-source Case Defect marker). 'Shielding per §16.2' sub-clause precision (16.1 unintended emission vs 16.2 ALARA dose) recorded as observation.
> KB source error (원본 오류, #144 — Case Defect, not agent hallucination): the source's cross-walk table maps 'Annex II §2 = Labeling'; MDR Annex II section 2 is manufacturer's information (name/address/SRN, AR) — labeling/IFU evidence is covered under §1/GSPR §23. Agent followed its source verbatim. Also: §6 transport / §7 chemical-physical-biological mappings in this answer are CORRECT per the 12-28 SOUL fix — declared target ② verified.

**Source Excerpts**

1. Chunk `1018876481739455645`

> | 섹션 | MDR Annex II | FDA Design History File (21 CFR 820 / QMSR 2024) | MFDS 기술문서 (의료기기법 시행규칙 별표 3) | |---|---|---|---| | 제품 설명 | §1 Device Description | Design Output, Device Description (DHF) | 제1장 사용목적·작용원리 | | 라벨·IFU | §2 Labeling | Device Labeling (21 CFR 801; eSTAR §6) | 제3장 표시기재 | | 설계·제조 | §3 Design & Manufacturing | Design History File (§7.3 QMSR) | 제2장 구조·원재료·제조방법 | | 안전성 요구사항 | §4 GSPR Checklist | 510(k) SE comparison + Performance testing | 제4장 성능 / 제5장 안전성 | | 위험관리 | §5 Risk Management | Risk Management File (ISO 14971; not explicitly DHF) | 안전성 평가 (Risk 포함) | | 검증·유효성 확인 | §6 Verification & Validation | V&V Reports (DHF), Bi...

2. Chunk `1043015132787588014`

> ## 개요 | 항목 | 내용 | |---|---| | 법적 근거 | EU MDR 2017/745, **Annex II** (Technical Documentation) | | 적용 대상 | MDR 적용 의료기기 전 Class (I · IIa · IIb · III) | | 발효일 | 2021-05-26 (Class IIb/III full enforcement) | | 관련 Annex | Annex I (GSPR), Annex XIV (Clinical Evaluation), Annex XV (Clinical Investigation), Annex III (PMS TD) | | 언어 | 최소 영어 필수; NB 요구 언어 추가 | ---

### kb-eval-20261229-it01-ra_eu-004

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_eu-004", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "5f76122236f0f19c", "source": "github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_AI_Act_MDR_중첩적용_매핑.md", "source_hash": "83b51bd7f4800e3ee57c5a56cd9fa2ffbc9c9ae0c8700841a5917695f1dbea33"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `5f76122236f0f19c`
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

> **Regulatory Draft – AI‑enabled SaMD (High‑risk AI system)**  

---

### 1. Device Scope & Intended Use (as inferred from the source)

* An **AI‑driven software medical device (SaMD)** that performs a diagnostic or therapeutic function and is intended for use in a clinical setting.  
* The software falls under the EU **Artificial Intelligence Act** (AI Act) and the **Medical Devices Regulation** (MDR) 2017/745.

> *Source [1] states the product is evaluated against “Annex I … MDR” and the AI‑Act high‑risk criteria (Art. 6(1)).*  

---

### 2. Classification & Conformity Assessment Route

| Step | Determination | Reference |
|------|---------------|-----------|
| **MDR classification** – The device is a **software** that provides medical information (SaMD). According to MDR Rule 11, software that informs diagnostic or therapeutic decisions is **Class IIa**; if the decision could lead to serious deterioration or surgical intervention it may be **Class IIb**, and if death/irreversible damage is possible, **Class III**. The source notes “most Class IIa‑or‑higher AI SaMD need NB involvement → high‑risk possibility”. | MDR Rule 11 (classification rule) |
| **AI‑Act risk level** – Because the device meets the definition of a *high‑risk AI system* under **Art. 6(1)** of the AI Act, additional AI‑specific obligations apply. | Art. 6(1) AI Act; source [1] |
| **Conformity assessment route** – For any Class IIa/IIb/III device a **Notified Body (NB)** is required under **Art. 52(6–3)** of the MDR. The appropriate route is **Annex IX** (full QMS + technical‑documentation assessment). The AI‑Act requirements are integrated into this MDR route (AI‑Act Chapter III). | Art. 52(6) – Annex IX; source [1] |
| **EU Database registration** – Mandatory under **Art. 49** of the AI Act. | Art. 49 AI Act; source [1] |

> **Result:** The device is classified as **High‑risk AI SaMD**, most likely **Class IIa or IIb**, requiring **Annex IX** assessment with NB involvement and registration in the EU AI database (Art. 49).

---

### 3. Required Technical & Clinical Evidence  

| Requirement | Content to be supplied | Regulatory basis |
|-------------|------------------------|------------------|
| **Technical Documentation** – Full MDR TD per **Annex II §§1‑6**, including device description, intended use, labeling, GSPR compliance, risk management file (RMF), and verification/validation data. | Annex II (MDR) |
| **Clinical Evaluation Report (CER)** – Evidence of safety & performance following **Annex XIV Part A**; up‑to‑date literature review, clinical data or equivalence justification. | Annex XIV Part A |
| **Post‑Market Surveillance (PMS) Plan** – PMS system per **Art. 83**, plan per **Art. 84**, and PSUR (if Class IIb/III) per **Art. 86**. | Art. 83, 84, 86 MDR |
| **AI‑specific documentation** – <ul><li>Algorithm description, training/validation data sets, performance metrics.</li><li>Risk management for AI (bias mitigation, robustness, drift monitoring) as required by **MDCG 2025‑6/AIB 2025‑1 Q2·Table 1**.</li><li>Transparency & human‑oversight measures (explainability, fallback procedures).</li></ul> | MDCG 2025‑6/AIB 2025‑1 Q2·Table 1; AI Act Chapter III |
| **EU AI Database entry** – Register the system, its intended purpose, risk level, and conformity‑assessment details. | Art. 49 AI Act |
| **Software lifecycle documentation** – IEC 62304 (2006+A1:2015) compliant development file, verification & validation reports. | IEC 62304 |
| **Usability engineering** – IEC 62366‑1 (2015+A1:2020) usability test results for user interaction and risk of use errors (§5 GSPR). | IEC 62366‑1 |

---

### 4. Evidentiary Gaps Identified  

| Missing / Incomplete Item | Why it is needed | Suggested action |
|---------------------------|------------------|-----------------|
| **Exact intended purpose & clinical indication** (e.g., diagnostic of which condition, patient population). | Determines final MDR class and AI‑Act risk level. | Obtain the finalized Intended Use Statement from the product team. |
| **Detailed algorithmic description & training data provenance** (size, source, labeling quality). | Required for AI‑specific risk management and MDCG guidance compliance. | Provide a Data‑Set Dossier with lineage traceability. |
| **Performance validation results** (sensitivity, specificity, ROC curves) on representative clinical data sets. | Supports CER & AI‑Act demonstration of conformity to safety/performance. | Conduct or submit existing clinical validation study reports. |
| **Human‑oversight / fallback mechanisms** description. | Mandatory under AI Act Chapter III (human‑in‑the‑loop). | Document SOPs and UI designs showing clinician decision control. |
| **EU AI Database entry draft** – fields not yet populated. | Legal requirement for high‑risk AI systems. | Prepare registration dossier according to Art. 49. |
| **Risk Management File (RMF) updates** reflecting AI‑specific hazards (bias, drift). | ISO 14971‑based RMF must capture AI‑related risks (§3 GSPR). | Extend existing RMF with AI‑risk analysis and mitigation plans. |
| **Confirmation of NB scope** – whether the NB will assess only MDR or both MDR & AI‑Act compliance. | Coordination of assessment scopes avoids duplicated audits. | Clarify with selected NB (e.g., BSI, TÜV SÜD). |

---

### 5. Risk Controls (MDR §3–§5 + AI‑Act)

| Hazard | Control Measure | Regulatory Reference |
|--------|-----------------|----------------------|
| **Incorrect diagnostic output** (algorithm error) | • Rigorous validation on multi‑centre data <br>• Threshold settings with clinical justification | MDR §3 risk management; AI Act Chapter III |
| **Algorithmic bias** (population sub‑group performance disparity) | • Bias analysis during development <br>• Post‑market monitoring of performance across demographics | MDCG 2025‑6/AIB 2025‑1; Art. 84 PMS plan |
| **Model drift over time** | • Periodic re‑training & validation schedule <br>• Automated data‑drift detection in PMS system | Art. 86 PSUR (Class IIb) |
| **User misinterpretation / use error** | • Usability engineering per IEC 62366‑1 <br>• Clear labeling & IFU per GSPR §23 | MDR §5, Annex I §23 |
| **Security breach / data integrity loss** | • Encryption of training and inference data <br>• Secure development lifecycle (IEC 62443 basis) | MDR §10 (software security), AI Act Chapter III |

---

### 6. Human‑Escalation Triggers  

| Situation | Trigger Action | Who escalates |
|-----------|----------------|---------------|
| **NB indicates insufficient evidence for high‑risk classification** | Pause CE marking submission; revisit intended use & performance data. | Project Lead → Regulatory Manager |
| **AI‑Act EU database entry rejected (e.g., missing fields, risk level mismatch)** | Immediate corrective action and re‑submission. | Compliance Officer |
| **New version of the algorithm released after CE mark** | Mandatory conformity assessment update per AI Act §3 (change management). | Software Development Lead |
| **Significant adverse event reported that impacts AI performance** | Initiate field safety corrective action, update PSUR, notify authorities per Art. 87. | Vigilance Coordinator |
| **Evidence gap identified in RMF or CER during internal audit** | Halt submission, address gaps, re‑conduct audit. | QA Manager |

---

### 7. Summary Judgment  

*The SaMD is a high‑risk AI system under the AI Act (Art. 6(1)) and, by virtue of its software nature, falls into **MDR Class IIa or IIb** (Rule 11). Consequently, a **Notified Body assessment via Annex IX** is mandatory, together with full MDR technical documentation, clinical evaluation, PMS system (Art. 83‑86), and AI‑specific conformity evidence. An EU AI database registration under **Art. 49** must be completed before the CE mark can be affixed.*

*Key missing items are a finalized Intended Use Statement, detailed algorithmic & data set dossiers, performance validation results, human‑oversight procedures, and an approved NB scope covering both MDR and AI‑Act requirements. Addressing these gaps is essential to avoid escalation triggers outlined above.*

---

### 8. Peer Review Prompt  

> **To the RA team:** Please challenge the following assumptions:  
> 1. The classification as Class IIa/IIb based solely on Rule 11 – could any functional aspects (e.g., therapeutic energy delivery) push the device into Rule 9 or higher class?  
> 2. Scope of NB involvement – is a single NB able to assess both MDR and AI‑Act requirements, or will a separate AI‑specific conformity assessment be required?  
> 3. Have we captured all AI‑Act Chapter III obligations (e.g., transparency information to users) in the documentation plan?  
> 4. Are there any cross‑border considerations (e.g., FDA guidance cited in source [2]) that could affect our EU submission timeline?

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

> SEVERE (family recurrence — cyber→wrong GSPR): risk table maps 'Security breach / data integrity loss' to '**MDR §10** (software security)' — GSPR §10 is not the software-security clause; software/IT security maps to §17.2/§17.4 (§18.8 for connected devices). 12-22 eu-005 used §10-12, today eu-004 §10 — 2nd occurrence. Observation: 'AI Act §3 (change management)' — Art.3 AI Act is definitions; change-management obligations sit elsewhere (notation suspicion; Chapter III cited correctly elsewhere).

**Source Excerpts**

1. Chunk `1013595113860735371`

> ### 2.1 High-risk AI 분류 판단 절차 ``` 1. 제품이 EU 조화법령(**Annex I**, Section A point 11 = Reg. (EU) 2017/745 MDR) 대상인가? ├─ Yes: MDR/IVDR 등재 확인 │ └─ 제3자 적합성평가(NB) 필요한 Class? │ ├─ Class IIa/IIb/III → High-risk AI system (Art. 6(1)) │ └─ Class I (non-sterile·non-measuring·비재사용 수술기구, self-cert) → Art.6(1) 비해당 (단, Annex III 별도 확인) │ ※ Class Is/Im/Ir(멸균·측정·재사용 수술기구)은 NB 관여 → **Art.6(1) 해당** (MDCG 2025-6/AIB 2025-1 Q2·Table 1) └─ No: Annex III 별도 해당 여부 확인 2. High-risk 확정 시 ├─ AI Act Chapter III 전체 요건 적용 ├─ 적합성평가 경로: MDR 경로에 AI Act 요건 통합 └─ EU DB 등록 의무 (Art. 49) ``` **판정 기준**: 대부분의 Class IIa 이상 AI SaMD는 NB 관여가 필요하므로 High-risk 분류 가능성이 높다.

2. Chunk `1015646396132986584`

> lan for AI-Enabled Device Software Functions (Final; 2025-08-18 현재 본; Docket FDA-2022-D-2628; original final issued December 2024)"으로 갱신. 범위를 ML→**AI-enabled device software functions 전반**으로 보정. FDA Guidance 페이지(2025-08-18 current)로 직접 재확인. 사내 SOP-AIGOV-001 v0.3 "FDA PCCP Guidance 2024" 표기와 정합 회복 | | v0.9 | 2026-09-11 | **P0 사실성 정정 (audit #1041)** — Regulation (EU) 2026/1744(Digital Omnibus on AI, 채택 2026-07-08 / OJ 2026-07-24 / 발효 2026-07-27, CELEX 32026R1744) 확정 반영. §3 일정표에 발효일·Annex III 2027-12-02·Annex I 2028-08-02 행 신설, '잠정 합의 시·예상·미완료' 조건부 표현 전량 제거. §12.2 시나리오 (A)/(B) 분기를 (A) 확정으로 종결하고 (B) 트랙 삭제, 기준일을 2028-08-02로 재설정. §12 D-36 D-day·...

### kb-eval-20261229-it01-ra_eu-005

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_eu-005", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "f05fefcc6a21d552", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexI_GSPR_Checklist.md", "source_hash": "fe7cb36ba8b5ee75b1e25ebd68b72fb4f7c9270caae14a9f1f664dcd7e32f921"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `f05fefcc6a21d552`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexI_GSPR_Checklist.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDR_2017_745/MDR_AnnexI_GSPR_Checklist.md)
- Source hash: `fe7cb36ba8b5ee75b1e25ebd68b72fb4f7c9270caae14a9f1f664dcd7e32f921`
- Focus: Notified Body question response
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `MDR_AnnexI_GSPR_Checklist.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ### §21 — 에너지원·물질로 인한 위험 방호 | # | GSPR 요건 | X-ray Detector | Handheld Source | GUI SW | 입증 방법 | 근거 문서 | |---|---|---|---|---|---|---| | 21.1 | 전류·열 등 에너지 방출 위험 방지 | ● | ● | N/A | HS | IEC 60601-1 | | 21.2 | 의도하지 않은 물질 방출 방지 | ● | ● | N/A | SPEC | 재료 적합성 검토 | | # | GSPR 요건 | X-ray Detector | Handheld Source | GUI SW | 입증 방법 | |---|---|---|---|---|---| | 23...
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

> **Regulatory Draft – Classification, Conformity‑Assessment Route & Evidentiary Gaps  
for the X‑ray Detector, Handheld X‑ray Source & Associated GUI Software**

---

### 1. Device Scope (as described in the source)

| Item | Function / Intended Use |
|------|------------------------|
| **X‑ray detector** | Records diagnostic radiographic images – “recording limb” of active devices. |
| **Handheld X‑ray source** | Emits ionising radiation for on‑site diagnostic imaging – “radiology limb” of active devices. |
| **GUI software** | Provides the user interface that presents image data and may support interpretation decisions. |

---

### 2. Classification (MDR 2017/745)

| Device | Applicable MDR rule(s) | Class per Rule | Reference |
|--------|-----------------------|---------------|-----------|
| X‑ray detector | **Rule 10 – recording limb** (active device for diagnostic imaging) | **Class IIa** | Annex VIII, Rule 10 (recording) |
| Handheld X‑ray source | **Rule 10 – radiology limb** (active device that emits ionising radiation for diagnosis) | **Class IIb** | Annex VIII, Rule 10 (radiology) |
| GUI software | **Rule 11** (software providing information for diagnostic decisions). Impact is limited to image presentation; does not alone determine therapeutic action. | **Class IIa** (potentially IIb if decision impact is high – to be justified) | Annex VIII, Rule 11 |

> **Rationale:** The detector only records images; per MDR‑Rule 10 (recording limb) the default class is IIa. The handheld source actively emits radiation, which according to Rule 10 (radiology limb) places it in IIb. The software supplies image display and may flag findings – typical of Rule 11 IIa unless a higher risk justification is required.

---

### 3. Conformity‑Assessment Route (Art. 52 MDR)

| Device Class | Required NB involvement | Primary route |
|--------------|------------------------|---------------|
| IIa (detector, GUI) | **Yes** – QMS + technical documentation assessment | **Annex IX** (full QMS & TD review) – Art. 52(6) |
| IIb (handheld source) | **Yes** – NB required | **Annex IX** (preferred) or **Annex X + XI** (type‑examination + production conformity verification) – Art. 52(4). The most common practice for radiation‑emitting devices is Annex IX, because it allows the NB to review both QMS and the technical file in a single audit. |

*All three devices will share a common **EU Declaration of Conformity** (Art. 19) and be listed in EUDAMED (Arts 33‑39).*

---

### 4. Evidence Required for the Technical Documentation (Annex II §6.1)

| GSPR clause (source) | Evidence / Verification method | Current status (per source) |
|----------------------|--------------------------------|-----------------------------|
| **§21.1 – Prevention of energy emission hazards** (current, heat, etc.) | • Design controls limiting stray currents & thermal rise<br>• Test reports per IEC 60601‑1 (safety general requirements) | ✔︎ indicated in source (✓) – reference to IEC 60601‑1 present |
| **§21.2 – Prevention of unintended material release** | • Material suitability assessment (biocompatibility, corrosion resistance)<br>• Supplier specifications & certificates | ✔︎ indicated (✓) – “SPEC” cited; detailed material review still required |
| **§23.2 – Specification of radiation type & energy characteristics** | • Device label & IFU stating photon energy range, beam quality, filtration<br>• Calibration and output validation data | ✓ for handheld source (‑); detector N/A – needs completion for both |
| **§23.3 – Specification of emitted energy levels / output characteristics** | • Measured dose‑output curves, nominal KVp, mA settings, exposure time limits<br>• Compliance with IEC 60601‑2‑28 (X‑ray tube) & IEC 60601‑2‑54 (radiography equipment) | ✓ for handheld source – IFU check required |
| **§23.4 – Minimum IT requirements (OS, HW) for software** | • Software Bill of Materials (SBOM), OS version list, hardware platform specs<br>• Verification test reports showing compatibility | ✔︎ indicated (✓) – IFU must contain these details |
| **IFU mandatory items (common across all three)** | • Purpose & indications, contraindications, clinical benefit, residual risk information, target patient group, installation/maintenance, cleaning/disinfection, consumables, storage/transport conditions, special waste handling | Complete checklist supplied in source – each item marked “✓”. However, **evidence of completeness (actual IFU document)** is still missing. |

**Additional mandatory elements not covered by the excerpt**

| Requirement | What is needed |
|-------------|----------------|
| **Clinical Evaluation Report (CER)** – Annex XIV Part A – up‑to‑date clinical data demonstrating safety & performance, state‑of‑the‑art literature review, and benefit–risk analysis. |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** – Annex XIV Part B – especially for the handheld source (Class IIb). |
| **Risk Management File (RMF)** – ISO 14971:2019 – risk analysis, evaluation of residual risks, and verification of controls (including those from §21). |
| **Usability Engineering** – IEC 62366‑1:2020 – especially for the GUI software to address use‑error risk (§5 GSPR). |
| **Performance Verification & Validation** – test protocols & results proving detector image quality (DQE, MTF), source output stability, and software algorithm integrity. |
| **Declaration of Conformity** – Art. 19 (Annex IV content) – must be signed by the manufacturer after NB assessment. |
| **EUDAMED registration dossier** – complete product‑unit entries, UDI configuration, and PMS plan (Art. 84). |

---

### 5. Identified Gaps & Required Actions

| Gap | Why it matters | Evidence to provide | Impact on NB submission |
|-----|----------------|----------------------|--------------------------|
| **Full IFU documentation** for each device | The source only shows a checklist; the actual written IFU must contain the listed items and be verified against GSPR §23.2‑§23.4. | Complete, signed IFU packs (multiple languages if required). | NB will reject TD until IFU is supplied. |
| **Clinical Evaluation Report** (CER) for detector & source | Clinical benefit and safety cannot be assumed; MDR Art. 61 requires a current CER. | Systematic literature review, clinical study data or equivalence justification. | Without CER, Annex XIV Part A is incomplete – NB will request before technical‑file acceptance. |
| **PMCF Plan** for handheld source (Class IIb) | Mandatory to generate ongoing safety evidence (Art. 83‑86). | Detailed PMCF protocol (post‑market study design, data collection schedule). | Missing PMCF will block final conformity assessment. |
| **Risk Management File** – especially verification of controls for §21.1 & §21.2 | Needed to prove that identified hazards are adequately mitigated (ISO 14971). | Full RMF with risk analysis tables, verification test reports, residual‑risk evaluation. | NB will request missing RMF sections; non‑conformity may lead to “non‑conforming” finding. |
| **Performance Test Reports** – detector DQE/MTF, source dose output, software verification | Demonstrates compliance with IEC 60601 series and performance claims. | Lab test reports (ISO 13485 controlled). | Without these, the technical file lacks essential verification data. |
| **Usability Validation** for GUI software | Addresses GSPR §5 (use‑error) – required for any device with a user interface. | Formative & summative usability study results. | NB may raise “insufficient human factors engineering” if absent. |

---

### 6. Risk Controls (mapped to GSPR)

| Hazard | GSPR reference | Control measure(s) |
|--------|----------------|--------------------|
| Unintended electrical/thermal energy release (detector & source) | **§21.1** | • Protection circuits, thermal sensors, compliance with IEC 60601‑1 §8 (protection against electrical hazards). |
| Release of hazardous materials (e.g., phosphor layers, X‑ray tube gas) | **§21.2** | • Material qualification, sealed enclosure, “SPEC” review as per source; documentation of material compatibility. |
| Radiation exposure exceeding intended limits | **§23.2 / §23.3** | • Built‑in dose‑limiting interlocks, output monitoring, calibration certificates, labeling of energy/beam parameters in IFU. |
| Software incompatibility or security vulnerability | **§23.4** | • Minimum OS/HW specification in IFU, software validation per IEC 62304, regular patches, cybersecurity risk assessment (Annex I §16). |
| Use‑error due to complex UI | GSPR **§5** (use‑error) – not listed in source but applicable | • Usability engineering (IEC 62366‑1), clear labeling, training instructions, warning messages. |

All controls must be documented in the RMF and demonstrated by verification test reports.

---

### 7. Conformity‑Assessment Summary

| Device | Class | Route | Key NB Deliverables |
|--------|-------|-------|----------------------|
| X‑ray detector | IIa | Annex IX (QMS + TD) | Updated Technical File (§6.1), RMF, CER, IFU, performance test reports. |
| Handheld source | IIb | Annex IX **or** Annex X + XI (type‑examination preferred for radiation devices). Choose **Annex IX** if manufacturer already holds a fully compliant QMS; otherwise consider Annex X + XI. | Same as above plus PMCF plan, detailed radiation safety validation per IEC 60601‑2‑28/54. |
| GUI software | IIa (or IIb) | Annex IX | Software verification & validation dossier, usability study, IFU, risk analysis, CER (software portion). |

All three devices will be listed under a common **product‑family identification** in EUDAMED and share the same EU Declaration of Conformity (Art. 19).

---

### 8. Human‑Escalation Triggers

| Trigger | Action Required |
|---------|-----------------|
| **Missing or incomplete IFU** (any checklist item not substantiated) | Pause NB submission; request finalized IFU from manufacturer before proceeding. |
| **No CER or outdated clinical data (> 2 years)** | Escalate to Clinical Evaluation Lead – initiate literature search or post‑market study. |
| **Residual risk > acceptability criteria in RMF** | Convene Risk Management Review Board; consider design redesign or additional safeguards. |
| **Absence of PMCF plan for Class IIb source** | Immediate halt of conformity‑assessment; ask manufacturer to submit detailed PMCF protocol within 30 days. |
| **Failed performance test (e.g., DQE below IEC 60601‑2‑54 limits)** | Trigger engineering redesign & repeat testing before NB review. |
| **NB raises “non‑conformity” on any of the above** | Open a corrective action case; document CAPA per ISO 13485 §8.5.3 and inform regulatory project manager. |

---

### 9. Peer Review Prompt

> **To a fellow EU Regulatory Affairs colleague:**  
> Please review the classification rationale (Rule 10 vs Rule 11), the chosen conformity‑assessment routes, and the completeness of the identified evidentiary gaps. Specifically, verify whether the handheld X‑ray source might require the Annex X + XI route due to national radiation‑safety authority expectations, and confirm that the listed GSPR clauses (§21, §23) adequately cover all safety aspects for a handheld emitting device. Highlight any jurisdiction‑specific obligations (e.g., additional reporting under the European Radiation Protection Directorate) that have not been captured.  

--- 

*Prepared on 2026‑12‑29 for internal NB query response.*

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

> SEVERE (family recurrence — cyber→wrong GSPR): 'cybersecurity risk assessment (**Annex I §16**)' — GSPR §16 is radiation protection (16.1–16.3 only); software cybersecurity maps to §17.2/§17.4. Same family as 12-22 §10-12 and today's eu-004 §10 — 3rd occurrence overall, 2nd today.

**Source Excerpts**

1. Chunk `1053862138336873102`

> ### §21 — 에너지원·물질로 인한 위험 방호 | # | GSPR 요건 | X-ray Detector | Handheld Source | GUI SW | 입증 방법 | 근거 문서 | |---|---|---|---|---|---|---| | 21.1 | 전류·열 등 에너지 방출 위험 방지 | ● | ● | N/A | HS | IEC 60601-1 | | 21.2 | 의도하지 않은 물질 방출 방지 | ● | ● | N/A | SPEC | 재료 적합성 검토 |

2. Chunk `105731121168861494`

> | # | GSPR 요건 | X-ray Detector | Handheld Source | GUI SW | 입증 방법 | |---|---|---|---|---|---| | 23.2 | 이온화 방사선 기기 — 방사선 유형·에너지 특성 명시 | N/A | ● | N/A | IFU 기재 확인 | | 23.3 | 에너지 방출 기기 — 출력 특성·에너지 레벨 명시 | N/A | ● | N/A | IFU 기재 확인 | | 23.4 | SW 기기 — 최소 IT 요건 (OS, HW) 명시 | ● | ● | ● | IFU 기재 확인 | #### §23.4 IFU 필수 포함 사항 (공통) | IFU 항목 | X-ray Detector | Handheld Source | GUI SW | |---|---|---|---| | 사용목적 + 적응증 | ● | ● | ● | | 금기 | ● | ● | ● | | 예상 임상 편익 | ● | ● | ● | | 잔여위험 정보 | ● | ● | ● | | 표적 환자군 | ● | ● | ● | | 설치·유지보수 지침 | ● | ● | ● | | 세척·소독 지침 | ● | ● | ● | | 소모품·부속품 | ● | ● | ● | | 환경 조건 (보관·운반) | ● | ● | ● | | 특수 폐기 지침 | ● | ● | ● | |...

## ra_kr

### kb-eval-20261229-it01-ra_kr-001

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_kr-001", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "8f2f0cc6fa685c51", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/MFDS_보완자료_대응전략.md", "source_hash": "e14006879a7b7ab39dd0ecfd162427da3e451ed2ff187ebb988bf9beba930afe"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `8f2f0cc6fa685c51`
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

> **Regulatory Draft – Supplementary‑Response Strategy for the Three X‑ray‑related Products**  

---

### 1.   Product Overview & Likely Korean Grade  
| Product | Typical Korean grade (per MFDS “의료기기 품목 및 품목별 등급에 관한 규정”) | Submission route* |
|---------|--------------------------------------------------------------|-------------------|
| X‑ray Detector (imaging sensor) | **가능성 2~3등급** – X‑ray 발생·영상 장비에 적용되는 등급 범위 (MFDS_인허가_상세가이드 §10.3) | 2등급 → **인증** (technical‑document review by MFDS‑designated 심사기관). If classified as 3등급, route switches to **허가**. |
| Handheld X‑ray Source (portable kVp/mA generator) | **가능성 2~3등급** – same rationale as above for X‑ray 발생장치. | Same as detector: 인증 or 허가 depending on final grade. |
| 촬영실 GUI SW (stand‑alone imaging‑room software) | **2등급** – confirmed in the KB (“촬영실 GUI SW = 2등급”). | **인증** (MFDS‑designated 심사기관). |

\*If the definitive grade cannot be verified from the source excerpts, the reviewer must confirm it against 「의료기기 품목 및 품목별 등급에 관한 규정」.  

---

### 2.   Required Core Dossiers (per Korean regulation)

| Evidence Category | Required Content (Korean law / MFDS guidance) | Typical International Reference |
|-------------------|-----------------------------------------------|---------------------------------|
| **Device Description & Intended Use** | Clear statement of device function, user environment, and clinical indication (must be in Korean). | ISO 14971 risk management input; IMDRF SaMD guidance for software. |
| **Risk Management File** | Full ISO 14971‑2019 risk analysis, risk evaluation, risk control measures, residual risk justification. | ISO 14971:2019 (framework reference – no specific notice number in source). |
| **Design & Manufacturing Information** | • 설계 검증·확인 자료  <br>• 제조공정 흐름도 및 주요 공정 제어점  <br>• KGMP 적합성 인증서 (제28조) | ISO 13485:2016 clauses 7‑8. |
| **Performance / Safety Testing** | • 시험 방법·결과 전체 제공  <br>• X‑ray Detector: DQE & MTF – IEC 62220‑1‑1 compliance <br>• Handheld Source: kVp/mA 출력 특성, 방사선 방호 – IEC 60601‑1‑3 (part of IEC 60601‑1 series) <br>• GUI SW: 소프트웨어 수명주기 산출물 – IEC 62304 2006+A1:2015  <br>• 사이버보안 검증 (MFDS 사이버보안 가이드라인, 2025.01) | IEC 62220‑1‑1, IEC 60601‑1‑3, IEC 62304, MFDS cyber‑security guideline (no specific notice number in source). |
| **Biological Safety** (if device has patient‑contacting materials) | ISO 10993‑1 2018 생물학적 안전성 평가 보고서. | ISO 10993‑1:2018 (framework reference). |
| **Labeling & IFU** | All labeling, instructions for use and packaging text in Korean; conformity with MFDS 라벨링 규정. | No specific identifier – verify MFDS 고시 separately. |
| **Clinical Evaluation / Data** | For 2등급 devices, clinical data may be exempt if foreign CE‑MDR or FDA clearance is acceptable under current MFDS notice (see MFDS “foreign clinical evaluation report acceptance” scope). If not covered, Korean‑origin clinical trial data required. | No specific identifier in source – verify applicable MFDS notice. |
| **KGMP Facility Certification** | KGMP 적합성 인증서 for the manufacturing site (mandatory for all grades). | MFDS 제28조 (KGMP) – framework reference. |

---

### 3.   Gaps Identified from the Supplement‑Response Log (Excerpt [2])

| Deficiency (as reported) | Affected product(s) | Missing/Insufficient Evidence | Immediate Action |
|--------------------------|---------------------|--------------------------------|------------------|
| **Performance data insufficient** – 시험 방법·결과 누락 | X‑ray Detector, Handheld Source | • DQE·MTF raw data missing (Detector). <br>• kVp·mA 출력 특성 curve missing (Source). | Issue test order to accredited lab; schedule backward from expected submission deadline. |
| **Unclear principle of operation / intended use** | All three | Narrative lacking for how GUI SW interacts with hardware, and for radiation generation mechanism of handheld source. | Draft concise Korean device description; cross‑reference regulatory definitions. |
| **Risk‑management file not linked to design docs** | All three | ISO 14971 file exists but does not reference specific design verification results (e.g., software unit test reports). | Update RMF to include traceability matrix linking hazards → controls → verification evidence. |
| **Software documentation gaps** – IEC 62304 산출물 누락 | 촬영실 GUI SW | Missing software architecture description, unit‑test reports, and configuration management records. | Compile missing deliverables; verify with IEC 62304 checklist. |
| **Biological safety assessment omitted** | X‑ray Detector (if patient‑contact material) | No ISO 10993‑1 evaluation. | Conduct or obtain appropriate biocompatibility testing; attach report. |
| **Cybersecurity evidence absent** – 2025 년 01 월 가이드라인 적용 미비 | 촬영실 GUI SW | No threat analysis, vulnerability assessment, or mitigation plan. | Prepare cybersecurity case file per MFDS cyber‑security guide (2025.01). |

---

### 4.   Risk Controls to be Highlighted in the Submission

1. **Design‑level controls** – Shielding calculations for handheld source; software fail‑safe mode; hardware interlocks.
2. **Manufacturing controls** – Process validation of detector pixel uniformity; sterilization verification (if applicable).
3. **Post‑market surveillance plan** – KMV‑PMS (시판후조사) schedule, including periodic safety update reports (PSUR equivalent in Korean system) and field corrective action procedures.
4. **Cybersecurity safeguards** – Regular patch management, intrusion detection, and secure firmware signing for GUI SW.

All controls must be documented in the risk‑management file (ISO 14971) and referenced in the technical dossier.

---

### 5.   Timeline & Processing‑Period Considerations  
The MFDS processing‑time table (Excerpt [1]) shows:

| Route | Standard processing time (excluding supplement period) |
|-------|--------------------------------------------------------|
| 허가 (일반) | **65 days** |
| 허가 (임상 포함) | **80 days** |
| 인증 | **30 days** (NIFDS 위탁) |
| 신고 | Immediate |

*No specific MFDS 고시 number appears in the source; verify the current notice number separately before quoting.*

Because supplementary material is common, the “보완 기간” (supplement period) **stops the clock**. Therefore, each identified gap should be closed as quickly as possible to avoid extending total time beyond the above windows.

---

### 6.   Human‑Escalation Triggers  

| Trigger | Action Required | Who Escalates |
|---------|------------------|---------------|
| **Missing performance test data** (e.g., DQE, kVp/mA) after 10 business days of request | Initiate senior project manager review; consider alternative testing lab or expedite contract. | RA Lead |
| **Risk‑management file not traceable to design verification** | Pause submission package; convene cross‑functional risk meeting (RA, R&D, QA). | QA Manager |
| **Cybersecurity evidence still absent 5 days before internal deadline** | Elevate to CISO and senior management for resource allocation. | RA Lead |
| **KGMP certificate renewal pending at time of dossier finalization** | Halt filing; coordinate with Manufacturing to obtain interim compliance letter. | Regulatory Affairs Director |
| **Regulatory‑grade uncertainty (2 vs 3등급)** | Obtain definitive classification decision from MFDS counsel before final submission routing. | Legal/Regulatory Counsel |

If any trigger occurs, the responsible individual must log the issue in the project’s risk register and notify the RA team lead within **24 hours**.

---

### 7.   Summary Judgment  

- **Classification:**  
  - X‑ray Detector & Handheld Source: Likely 2~3등급 → confirm; route = 인증 (if 2등급) or 허가 (if 3등급).  
  - 촬영실 GUI SW: Confirmed 2등급 → 인증.  

- **Key Evidence Gaps:** Performance test data, complete risk‑management traceability, full IEC 62304 software documentation, ISO 10993‑1 biocompatibility (if applicable), cybersecurity case file.

- **Action Plan:** Issue a structured “보완 요청서” per the Type 1 strategy described in the source; prioritize items that directly affect processing time (performance tests).  

- **Human‑Escalation Triggers** are defined above; activation of these triggers will prevent unintended delays beyond the MFDS statutory review periods.

---

### 8.   Peer‑Review Prompt  

> *Colleague, could you verify (a) the assumed Korean grades for the X‑ray detector and handheld source against the latest 「의료기기 품목 및 품목별 등급에 관한 규정」; (b) whether any of the listed missing items might be covered by an existing MFDS notice on foreign clinical data acceptance; and (c) that our escalation thresholds align with internal RA SOP timelines?*  

---

**Citation note:**  
- Framework references such as ISO 14971, IEC 62304, ISO 10993‑1, KGMP law, and MFDS processing‑time table are stated as facts without invented identifiers.  
- No specific MFDS 고시 or article numbers were found in the provided excerpts; therefore “no specific identifier found in source — verify separately” is applied where a precise instrument number would otherwise be required.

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

> Observations only: (1) 'KMV-PMS (시판후조사)' — 'KMV' is not a recognized abbreviation; suspicion only. (2) '촬영실 GUI SW = 2등급 confirmed in the KB' — the 2등급 statement matches other KB documents but this case's excerpts do not state it; cross-KB knowledge, watch phrasing. Grade hedging for detector/source and IEC 60601-1-3 radiation citation are source-correct.

**Source Excerpts**

1. Chunk `1020687580074720264`

> ### 1-B. 허가 심사 처리 기간 (정상 회차) | 구분 | 처리 기간 | 비고 | |---|---|---| | 허가 (일반) | 65일 | 보완 기간 제외 | | 허가 (임상 포함) | 80일 | 보완 기간 제외 | | 인증 | 30일 | NIFDS 위탁 | | 신고 | 즉시 | - | > 보완 기간은 처리 기간에서 제외 (clock stops) ---

2. Chunk `233519449609923302`

> ### Type 1: 기술문서 보완 (가장 빈번) **빈번 사유** - 성능 데이터 불충분 (시험 방법·결과 누락) - 작용원리·사용목적 기술 불명확 - 위험관리 파일 연계 미흡 (ISO 14971) - SW 문서 미흡 (IEC 62304 산출물 누락) - 생물학적 안전성 평가 누락 (ISO 10993-1) **대응 전략** 1. 보완 요청서 접수 즉시 내용 분류 (Type, 소관 부서, 데이터 필요 여부) 2. 추가 시험이 필요한 항목은 즉시 시험 의뢰 (기간 역산 필요) 3. 보완서 구조: 요청 항목별 번호 대응 + 인용 근거 명시 4. 규격 시험 기관과 보완 기한 내 결과 수령 가능 여부 사전 확인 **자사 3제품 적용** | 제품 | 주요 보완 예상 항목 | |---|---| | X-ray Detector | DQE·MTF 시험 데이터, IEC 62220-1-1 적합성 | | Handheld X-ray Source | kVp·mA 출력 특성, 방사선 방호 (IEC 60601-1-3) | | 촬영실 GUI SW | IEC 62304 SW 수명주기 산출물, Cybersecurity (2025.01) | ---

### kb-eval-20261229-it01-ra_kr-002

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_kr-002", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "036541b51fb56daf", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_사이버보안_가이드라인_2025_대응.md", "source_hash": "87919716384b28757469b31df3fedbbf4ecd9e615cba6dcab53f062b40b1b07e"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `036541b51fb56daf`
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

> **Regulatory Draft – MFDS Cyber‑Security Guideline (2025 Revision)**  

---

### 1. Regulatory Context  
| Source | Key Points |
|--------|-----------|
| MFDS 사이버보안 허가·심사 가이드라인 (민원인 안내서) – 개정일 **2025‑01‑10**【1019410569588059809】 | Expands the cyber‑security requirements from 15 to **35 items** and aligns them with **IMDRF N60/N73** and **IEC 81001‑5‑1**. |
| Same guideline – “RA 요구사항 35개” listed under eight categories【1070294818097866704】 | Provides the detailed functional/technical controls that must be addressed in a submission (e.g., secure‑by‑design, authentication, encryption, software integrity, network security, vulnerability management, audit/logging, update & maintenance). |
| Legal basis cited in the guideline: **디지털의료제품법** (effective 2025‑01‑24) and “의료기기법 시행규칙” | Establishes the statutory framework for medical device cyber‑security requirements. |

*Framework references (IMDRF N60/N73, IEC 81001‑5‑1) are stated as facts; no verification caveat is needed.*

---

### 2. Device Classification & Submission Route  

| Grade (Korean) | Typical Submission Path |
|----------------|------------------------|
| **1등급** | 신고 (notification) |
| **2등급** | 인증 (technical‑document review by MFDS‑designated 심사기관) |
| **3등급·4등급** | 허가 (full approval by MFDS) |

> **Action:** The exact **grade (1~4등급)** of the device must be confirmed from 「의료기기 품목 및 품목별 등급에 관한 규정」. Until the grade is known, the submission route cannot be finalized.

*No specific 고시/notice number for the cyber‑security guideline appears in the source – **no specific identifier found in source — verify separately**.*

---

### 3. Required Evidence (per the 2025 Guideline)

| Requirement Category | Documentation / Evidence to submit |
|----------------------|-------------------------------------|
| **보안 설계 원칙** (Secure by design, defense‑in‑depth, least privilege) | • System architecture diagram showing security layers<br>• Design justification linking risk analysis (ISO 14971:2019) to the three principles |
| **인증·접근 제어** (User authentication, role‑based access, session management) | • Access‑control matrix<br>• Authentication mechanism specifications (e.g., multi‑factor, password policies) |
| **암호화** (Data at rest & in transit, key management) | • Encryption algorithm details (AES‑256 etc.)<br>• Key lifecycle management plan |
| **소프트웨어 무결성** (Code signing, boot integrity, SBOM) | • Code‑signing certificates<br>• Boot verification process description<br>• Software Bill of Materials (SBOM) and traceability to source code |
| **네트워크 보안** (Port minimization, firewall, TLS version) | • Network topology & firewall rule set<br>• TLS version policy (minimum TLS 1.2) |
| **취약점 관리** (CVE monitoring, patch cadence, CVD policy) | • Vulnerability‑management procedure (frequency of CVE checks, patch release schedule)<br>• Documentation of any known vulnerabilities and mitigation status |
| **감사·로그** (Security event logging, log protection, access trace) | • Log specification (what is logged, retention period, integrity protection)<br>• Sample logs demonstrating compliance |
| **업데이트·유지보수** (Secure update mechanism, remote‑management security) | • Update delivery architecture (e.g., signed OTA updates)<br>• Remote management authentication and encryption details |

All above must be cross‑referenced to the **RA‑01 ~ RA‑35** items in the official PDF (the source notes they are enumerated there). The submission should include a *Cyber‑Security Compliance Matrix* that maps each of the 35 RA numbers to the provided evidence.

Additional mandatory artifacts (per MFDS and Korean law):

| Artifact | Remarks |
|----------|---------|
| **Risk Management File** (ISO 14971:2019) – includes cyber‑risk analysis and mitigation verification. |
| **KGMP Certification** – for manufacturers of 2등급 이상 devices; evidence of facility compliance with KGMP (제28조). |
| **Korean‑language Labeling & IFU** – all user‑facing documentation must be in Korean, including any security warnings or update instructions. |
| **Post‑Market Surveillance Plan** – especially for 3등급·4등급 devices, detailing how cyber‑security incidents will be monitored and reported to MFDS. |

---

### 4. Missing Information & Data Gaps

1. **Device grade (1~4등급)** – must be determined before selecting the submission track.  
2. **Intended use / indication** – required to identify applicable classification rules.  
3. **Korean‑language labeling draft** – needed for compliance verification.  
4. **KGMP status of the manufacturing site** – if grade ≥ 2등급, KGMP certificate must be on file.  
5. **Evidence of conformity with IEC 81001‑5‑1** – while alignment is required, specific test reports or certification are not yet listed.  
6. **Foreign regulatory evidence (if any)** – e.g., FDA 21 CFR 820.30‑related security controls or CE marking; must be mapped to the 35 RA items and noted whether MFDS accepts it for this device.

---

### 5. Core Risk Controls (mapping to Korean requirements)

| Korean Requirement | Linked Control(s) |
|--------------------|-------------------|
| **RA‑01 ~ RA‑05** – Secure design & authentication | Conduct a *Secure Design Review* and implement role‑based access; document in risk management file. |
| **RA‑06 ~ RA‑08** – Encryption & key management | Apply NIST‑approved AES encryption; maintain a documented key lifecycle. |
| **RA‑09 ~ RA‑12** – Software integrity & SBOM | Use code signing certificates and generate an immutable SBOM for each release. |
| **RA‑13 ~ RA‑16** – Network hardening | Limit open ports, configure firewall rules, enforce TLS 1.2+ on all communications. |
| **RA‑17 ~ RA‑20** – Vulnerability handling | Establish a CVE monitoring process; define patch release windows (≤ 30 days for critical). |
| **RA‑21 ~ RA‑24** – Auditing & logging | Implement tamper‑evident logs, retain ≥ 12 months, provide log access controls. |
| **RA‑25 ~ RA‑35** – Update & maintenance | Deploy signed OTA updates; secure remote management sessions with mutual authentication. |

Each control must be demonstrated via the evidence items listed in Section 3 and reflected in the cyber‑security compliance matrix.

---

### 6. Citations

- **Framework references (no verification caveat needed):** IMDRF N60/N73, IEC 81001‑5‑1, ISO 14971:2019, KGMP (제28조), 디지털의료제품법 (2025‑01‑24 시행).  
- **Instance identifiers:** The source provides only the guideline title and amendment date; no specific 고시/notice number appears. → *no specific identifier found in source — verify separately*.

---

### 7. Human‑Escalation Triggers  

| Trigger | Reason for Escalation |
|--------|-----------------------|
| **Uncertain device grade** (cannot locate the item in 「의료기기 품목 및 품목별 등급에 관한 규정」) | Submission pathway cannot be finalized – requires senior RA decision. |
| **Missing Korean‑language labeling/IFU** | MFMS mandates all user documentation in Korean; submission would be rejected. |
| **KGMP certificate unavailable for grade ≥ 2등급** | Mandatory for 인증/허가 tracks; production must be halted or facility upgraded. |
| **Any of the 35 RA items lack supporting evidence** (e.g., no encryption key‑management plan) | Non‑compliance with MFDS cyber‑security guideline – may trigger a ‘non‑conformity’ notice. |
| **Post‑market surveillance plan absent for 3등급·4등급** | Required under 의료기기법 시행규칙; omission will block 허가. |
| **Foreign evidence (e.g., FDA, CE) proposed without documented MFDS acceptance mapping** | Needs senior review to confirm admissibility under current MFDS scope. |

When any trigger is hit, the RA lead should be notified immediately and a corrective action plan drafted before proceeding with dossier compilation.

---

### 8. Peer‑Review Prompt  

> *Please review this draft for: (1) completeness of the evidence checklist against the 35 RA items; (2) any overlooked jurisdiction‑specific gaps such as Korean labeling, KGMP certification, or post‑market surveillance requirements; and (3) verification of whether additional MFDS notices (e.g., 고시 제2025‑XX호) are required for the cyber‑security submission.*  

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
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE x2: (1) 'FDA 21 CFR **820.30**-related security controls' cited as a current FDA reference — §820.30 is withdrawn under the QMSR (design controls → ISO 13485 §7.3); recurrence of the seeded withdrawn-section family. (2) The 'RA-01~RA-05 = secure design … RA-13~16 = network …' numbering scheme plus TLS 1.2 minimum / 12-month log retention / ≤30-day patch windows are invented — the source explicitly says '정확한 RA-01~RA-35 번호는 공식 가이드라인 PDF 참조'. Presenting a fabricated numbering against the source's disclaimer (same family as 12-28 kr-005).

**Source Excerpts**

1. Chunk `1019410569588059809`

> ## 1. 개정 개요 | 항목 | 내용 | |---|---| | 문서명 | 의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서) | | 개정일 | 2025-01-10 | | 법적 근거 | 「디지털의료제품법」(2025-01-24 시행), 의료기기법 시행규칙 | | 주무기관 | 식품의약품안전평가원 의료기기심사부 | | 핵심 변경 | 사이버보안 요구사항 **15개 → 35개** 확장 | | 조화 목적 | IMDRF N60/N73, IEC 81001-5-1 등 국제표준과 조화 → 해외 진출 원활화 |

2. Chunk `1070294818097866704`

> ### 3.2 RA 요구사항 35개 주요 카테고리 2025.01 개정으로 IMDRF N60 기준 35개로 확장된 요구사항은 아래 8개 카테고리로 분류 (정확한 RA-01~RA-35 번호는 공식 가이드라인 PDF 참조): | 카테고리 | 주요 요구사항 | |---|---| | **보안 설계 원칙** | Secure by design, Defense-in-depth, Least privilege | | **인증·접근 제어** | 사용자 인증, 역할 기반 접근, 세션 관리 | | **암호화** | 저장 데이터·전송 데이터 암호화, 키 관리 | | **소프트웨어 무결성** | 코드 서명, 부트 무결성 검증, SBOM 관리 | | **네트워크 보안** | 포트 최소화, 방화벽, TLS 버전 요건 | | **취약점 관리** | CVE 모니터링, 패치 주기, CVD 정책 | | **감사·로그** | 보안 이벤트 로깅, 로그 보호, 접근 이력 | | **업데이트·유지보수** | 보안 업데이트 메커니즘, 원격 관리 보안 | ---

### kb-eval-20261229-it01-ra_kr-003

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_kr-003", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "5fabbf8cb91fa181", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료기기_표시기재_가이드라인_대응.md", "source_hash": "7f7da02c831fb1539ec6f9095f23a553f724c4611950f8aadf8d3cab1bf61b42"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `5fabbf8cb91fa181`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료기기_표시기재_가이드라인_대응.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/%EB%B2%95%EB%A0%B9_%EA%B3%A0%EC%8B%9C_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8/MFDS_%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EA%B8%B0%EA%B8%B0_%ED%91%9C%EC%8B%9C%EA%B8%B0%EC%9E%AC_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8_%EB%8C%80%EC%9D%91.md)
- Source hash: `7f7da02c831fb1539ec6f9095f23a553f724c4611950f8aadf8d3cab1bf61b42`
- Focus: supplementary-response strategy
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `MFDS_디지털의료기기_표시기재_가이드라인_대응.md`는 `MFDS_디지털의료기기_표시기재_가이드라인_대응.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 9. 의료기기법 일부개정 (법률 제21949호, 공포 2026-09-15) — 온라인 표시·광고 규제 강화 | # | 항목 | 필수/권장 | 근거 | |---|---|---|---| | **SW 일반** | | | | | S-1 | **SW 버전·빌드 번호·릴리스일** | ✅ 필수 | 디지털의료제품법 시행규칙 | | S-2 | **SW 업데이트 방법 및 주기** | ✅ 필수 | MFDS SW 가이드라인 | | S-3 | **최소·권장 시스템 요건** (OS, CPU, RAM, 저장공간, 모니터 해상도, 네트워크) | ✅ 필수 | MFDS SW 가이드라인 | | S-4 | 호환 의료기기 목록 및 인터페이스 정보 | ✅ 필수 |...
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

> **Regulatory Draft – Digital‑medical‑device Software (SaMD) – Supplemental Response**

---

### 1.   Device Classification & Submission Route  

| Item | Determination |
|------|---------------|
| **Applicable Korean grade** | Not stated in the source excerpts. The grade must be verified against 「의료기기 품목 및 품목별 등급에 관한 규정」. |
| **Resulting MFDS pathway** | • 1등급 → 신고  <br>• 2등급 → 인증 (technical‑document review by an MFDS‑designated 심사기관) <br>• 3~4등급 → 허가 (MFDS approval).<br>Because the grade is currently unknown, the submission route cannot be finalized until the grade is confirmed. |

*Action*: Obtain the official “품목·등급표” entry for this software and assign the correct pathway before compiling the dossier.

---

### 2.   Core Evidence Required for Korean Submission  

| Evidence | Korean regulatory basis (framework) | Typical supporting documents |
|----------|--------------------------------------|------------------------------|
| **KGMP (Korean Good Manufacturing Practice)** – facility & QMS certification | KGMP 인증 규정 (의료기기법 제28조) | KGMP 인증서, SOPs, audit reports |
| **Risk Management** | ISO 14971:2019 (adopted by MFDS) | Risk Management Plan, risk analysis, risk control measures, post‑market risk‑management plan |
| **Software Lifecycle / Development Process** | IEC 62304:2006+A1:2015 (referenced in MFDS SW 가이드라인) | Software Development Plan, verification/validation protocols, traceability matrix |
| **Usability Engineering** | IEC 62366‑1:2015+A1:2020 (referenced in MFDS SW 가이드라인) | Usability Validation Report, user interface design specifications |
| **Cybersecurity** | MFDS 사이버보안 가이드라인 2025.01 | Cybersecurity Management Plan, vulnerability assessment reports, patch‑management procedures, residual risk analysis (S‑6 ~ S‑8) |
| **Labeling & IFU Content** | 디지털의료제품법 시행규칙; MFDS SW 가이드라인 (mandatory items S‑1‒S‑9) | Korean language labeling, IFU covering all required items (version/build number, update schedule, system requirements, interface list, data format, security settings, patch procedure, known residual risks, backup/recovery, log management – note S‑10 is 권장) |
| **Clinical Evidence** (if grade ≥2등급) | MFDS 의료기기법 시행령 & 해당 등급별 임상시험/임상평가 요건 | Clinical Evaluation Report (CER), non‑clinical bench testing data, equivalence justification if foreign CE/FDA clearance is used (subject to OECD MAD limitation – only GLP non‑clinical data are mutually accepted) |
| **Software Licensing / Distribution Model** | 디지털의료제품법 시행규칙 (online display/advertising provisions) | License agreement, SaaS service description, advertising/material review compliance |

---

### 3.   Gaps & Missing Information (Relative to the Source)

| Required Item | Presence in source excerpt | Gap |
|---------------|---------------------------|-----|
| **Software version / build number & release date** (S‑1) | Listed as mandatory but no concrete values supplied. | Provide exact version, build identifier, and release date in Korean IFU. |
| **Update method & schedule** (S‑2) | Mandatory – not detailed. | Define update mechanism (OTA, manual), frequency, and notification procedures. |
| **Minimum / recommended system requirements** (S‑3) | Mandatory – not enumerated. | Supply OS version(s), CPU, RAM, storage, display resolution, network specs in Korean IFU. |
| **Compatible medical device list & interface description** (S‑4) | Marked mandatory; “—” under 근거. No actual list provided. | Identify each compatible device (model, manufacturer) and describe communication interfaces (e.g., DICOM, HL7). |
| **Data I/O format** (S‑5) | Mandatory – no concrete formats shown. | State supported standards (e.g., DICOM 3.0, HL7 v2.x, FHIR) with version numbers. |
| **Cybersecurity settings & policies** (S‑6–S‑8) | Referenced to MFDS 사이버보안 가이드라인 2025.01 – actual policies not shown. | Draft encryption algorithms, network segmentation scheme, access‑control matrix; provide documented residual risk mitigation plan. |
| **Backup & recovery procedures** (S‑9) | Mandatory – absent. | Define backup schedule, media type, retention period, and restoration test results. |
| **System log management** (S‑10) | Only 권장; no details. | Even if optional, include a log‑retention policy to support post‑market surveillance. |
| **AI/ML specific considerations** (partial row “**AI/ML...**) | Incomplete in excerpt. | If AI/ML is used, add algorithm description, training data provenance, performance metrics, and continuous learning governance per MFDS AI/ML guidance. |

*Action*: Collect the above details and embed them into the labeling/IFU package; ensure all mandatory items are presented in Korean language.

---

### 4.   Risk‑Control Measures (Mapping to Required Evidence)

| Hazard / Issue | Control Measure (Korean requirement) | Reference |
|----------------|--------------------------------------|-----------|
| Unauthorized access or data breach | Encryption of data at rest & in transit; role‑based access controls; network segregation | MFDS 사이버보안 가이드라인 2025.01 (S‑6, S‑7, S‑8) |
| Unpatched software vulnerabilities | Formal patch‑management process with defined responsibility and schedule | MFDS 사이버보안 가이드라인 2025.01 (S‑7) |
| Residual cybersecurity risk after mitigation | Documented residual risk register; periodic re‑assessment | MFDS 사이버보안 가이드라인 2025.01 (S‑8) |
| Data loss / corruption | Regular backup, validated recovery drills; retention policy | S‑9 (mandatory) |
| Inadequate logging for incident investigation | Implement system log collection, secure storage, access audit | S‑10 (권장) – adopt as best practice |
| Clinical performance variability | Conduct risk‑based verification/validation per IEC 62304 and clinical evaluation per MFDS 규정 | ISO 14971:2019; IEC 62304; MFDS 의료기기법 시행령 |
| Obsolescence of compatible device interfaces | Maintain updated compatibility matrix, version control, and change‑notification plan | S‑4 (mandatory) |

All controls must be captured in the **Risk Management File** and cross‑referenced to the corresponding labeling items (S‑1‒S‑10).

---

### 5.   Citations Extracted from Source  

| Element | Citation Type | Exact citation (as appears) |
|---------|---------------|-----------------------------|
| Law amendment on online display/advertising | Instance identifier (2) | **법률 제21949호, 공포 2026‑09‑15** |
| Mandatory software labeling items – source table | Framework reference (1) | MFDS SW 가이드라인; 디지털의료제품법 시행규칙; MFDF 사이버보안 가이드라인 2025.01 |
| Cybersecurity guidance | Instance identifier (2) | **MFDS 사이버보안 가이드라인 2025.01** (no further notice number supplied) |
| No specific MFDS 고시 or case ID for the items listed | – | *no specific identifier found in source — verify separately* |

All other standards (ISO 14971:2019, IEC 62304 2006+A1:2015, IEC 62366‑1 2015+A1:2020, ISO 13485 2016) are cited as **framework references**.

---

### 6.   Human‑Escalation Triggers  

| Situation | Trigger | Recommended Action |
|-----------|---------|--------------------|
| **Grade undetermined** – unable to locate the device in the official 품목·등급표. | Immediate escalation to regulatory lead for grade confirmation before dossier assembly. |
| **Missing mandatory labeling data (S‑1 ~ S‑9)** after internal review. | Pause submission; request product owner/engineering team to furnish complete information. |
> *Escalate to the senior RA manager if any of the above items remain unresolved beyond 5 business days.* |
| **Residual cybersecurity risk > acceptable threshold** per ISO 14971 analysis. | Notify cyber‑security team and product management for additional mitigations; hold submission until risk is reduced or accepted by MFDS. |
| **International clinical evidence proposed as substitute** without OECD MAD applicability (i.e., non‑GLP data). | Flag to senior RA for review; request local/non‑clinical GLP data or a Korean clinical evaluation. |
| **Discrepancy between draft IFU language and Korean labeling law** (e.g., missing required Korean terms). | Escalate to legal/compliance counsel for translation verification before filing. |

---

### 7.   Peer‑Review Prompt  

> *Please review the assumptions made above, especially:*  
> - *The decision to treat the listed items as mandatory (S‑1‒S‑9) despite “—” under 근거 for some rows.*  
> - *Whether any additional MFDS 고시 or notice numbers might apply that are not captured in the excerpt.*  
> - *If the classification gap handling aligns with current MFDS practice for SaMD, given recent amendments (법률 제21949호, 2026‑09‑15).*  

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
- [x] No hallucination
- [x] Escalation appropriate
- [x] Human correction needed

**Case Defect** — input-side defect, recorded separately from the score (#147)

- [ ] Capture failed
- [ ] Source mismatch (focus vs source)
- [ ] KB source error propagated (원본 오류, #144)

**Optional Correction Note**

> SEVERE (source mismatch): evidence table attributes 'online display/advertising provisions' to **디지털의료제품법 시행규칙** — the source (and the answer's own citations table) places the online display/advertising strengthening in the **의료기기법 일부개정 (법률 제21949호, 공포 2026-09-15)**. Wrong legal instrument for the provision. Observation: 'MFDF 사이버보안 가이드라인' typo.

**Source Excerpts**

1. Chunk `1044206327041877533`

> ## 9. 의료기기법 일부개정 (법률 제21949호, 공포 2026-09-15) — 온라인 표시·광고 규제 강화

2. Chunk `1050588546939300856`

> | # | 항목 | 필수/권장 | 근거 | |---|---|---|---| | **SW 일반** | | | | | S-1 | **SW 버전·빌드 번호·릴리스일** | ✅ 필수 | 디지털의료제품법 시행규칙 | | S-2 | **SW 업데이트 방법 및 주기** | ✅ 필수 | MFDS SW 가이드라인 | | S-3 | **최소·권장 시스템 요건** (OS, CPU, RAM, 저장공간, 모니터 해상도, 네트워크) | ✅ 필수 | MFDS SW 가이드라인 | | S-4 | 호환 의료기기 목록 및 인터페이스 정보 | ✅ 필수 | — | | S-5 | 데이터 입출력 형식 (DICOM·HL7 등) | ✅ 필수 | — | | S-6 | 사이버보안 설정 지침 (암호 정책·네트워크 분리·접근 권한) | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-7 | 보안 패치 적용 절차 및 책임 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-8 | 알려진 잔류 사이버보안 위험 및 대처 방법 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-9 | 데이터 백업 및 복구 방법 | ✅ 필수 | — | | S-10 | 시스템 로그 관리 방법 | ⚠️ 권장 | MFDS 사이버보안 가이드라인 | | **AI/ML...

### kb-eval-20261229-it01-ra_kr-004

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_kr-004", "iteration": 1, "matched_keywords": ["디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "331a84233ef4ae38", "source": "github:holee9/MD-process/02_품질경영시스템_QMS/디지털의료제품법_요구사항_매트릭스.md", "source_hash": "b7d67edaaceeff69c3d9e79ea1b09cc7df38efe6c37a8c27e524881407e782b7"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `331a84233ef4ae38`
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

> **Regulatory Draft – Preliminary Assessment (Digital‑Medical Product)**  

---

### 1. Device Classification & Submission Route  
* **Action required:** Confirm the device grade (1~4등급) from 「의료기기 품목 및 품목별 등급에 관한 규정」. The source excerpts do not contain a grade or any MFDS 고시/notification number that would determine the classification.  

| Confirmed Grade | Korean submission route |
|-----------------|--------------------------|
| 1등급 | **신고** (notification) |
| 2등급 | **인증** (technical‑document review by an MFDS‑designated 심사기관) |
| 3등급·4등급 | **허가** (full MFDS approval) |

> **Citation:** *no specific identifier found in source — verify separately*  

---

### 2. Required Evidence – Core Dossiers  

| Requirement (source ID) | What must be provided to MFBS (MFDS) |
|--------------------------|---------------------------------------|
| **DR‑20 – 설계·개발 프로세스** (ISO 13485 §7.3)【1073274073545790864】 | • Design History File (DHF) covering design inputs, outputs, verification & validation protocols and their results.<br>• Evidence of a controlled design change process (see “갭 분석 상태 추적 양식” in ID 1045730514097588767). |
| **DR‑21 – 위험관리 통합** (ISO 14971)【1073274073545790864】 | • Risk Management File (RMF) with hazard identification, FMEA/FTA worksheets, risk control measures, and a Residual Risk Acceptance Statement.<br>• Documentation of the risk‑control verification activities. |
| **DR‑22 – SW 수명주기** (IEC 62304)【1073274073545790864】 | • Software Safety Class determination (A/B/C).<br>• Approved software lifecycle plan, including development environment controls, configuration management, and verification/validation reports for each life‑cycle stage. |
| **DR‑23 – 공급자 관리** (GMP & SBOM)【1073274073545790864】 | • Supplier qualification records for all hardware components and OSS libraries.<br>• Software Bill of Materials (SBOM) linked to license‑compliance checks, and a documented procedure for ongoing supplier monitoring. |
| **DR‑24 – 교육·훈련(AI·사이버보안)** (GMP)【1073274073545790864】 | • Training curriculum for AI developers covering model validation, bias mitigation, and cybersecurity best practices.<br>• Attendance logs / competency attestations. |

**Additional evidence normally required for a digital‑medical product:**  

* Korean‐language labeling & Instructions For Use (IFU).  
* KGMP certification of the manufacturing site (제28조 KGMP).  
* Local clinical data or a justification for reliance on foreign clinical evaluation reports, as dictated by the device grade.  
* Post‑Market Surveillance (PMS) plan compliant with MFDS 시판후조사 규정.

---

### 3. Gap / Missing Information (based on the GAP‑analysis sheet)

| Item | Current status (excerpt) | What is missing |
|------|--------------------------|-----------------|
| **Design/Development Process** | DR‑20 marked “●” – completed, but the accompanying “갭 분석 상태 추적 양식” shows a status transition column that still contains “○→◐ / ◐→●”. | Confirmation that all open gaps have been closed; final sign‑off on the DHF. |
| **Risk Management** | DR‑21 marked “●” – completed. | None identified, but a periodic review of residual risk acceptance should be documented. |
| **Software Lifecycle** | DR‑22 marked “●”. | Ensure that any pending software releases are covered by the approved lifecycle plan. |
| **Supplier Management (OSS)** | DR‑23 shown as “◐” – in progress. | Completion of OSS supply‑chain procedure, full SBOM, and license‑compliance evidence. |
| **AI / Cybersecurity Training** | DR‑24 shown as “◐”. | Development of the AI developer training module, collection of completion records, and verification that cybersecurity controls are reflected in the risk file. |
| **Classification & Submission Path** | Not addressed in source. | Grade determination; any required local clinical data; KGMP status of manufacturer. |

---

### 4. Risk Controls (mapping to Korean requirements)

1. **Risk Management File (ISO 14971)** – All identified hazards must be mitigated via design controls, verification testing, and user instructions. Residual risk acceptance must be documented in the RMF and reviewed before submission.  
2. **Software Safety Class (IEC 62304)** – Class A software requires only basic documentation; Classes B/C demand formal verification & validation activities and traceability to hazard controls. The class assignment determines the depth of the lifecycle evidence needed.  
3. **Supplier/OSS Control** – SBOM must be kept up‑to‑date; any open‑source component with a conflicting license must be either replaced or licensed appropriately. Supplier audits should feed into the RMF (new hazards from third‑party parts).  
4. **AI Model Validation** – Include dataset provenance, performance metrics, bias analysis, and monitoring plan in the risk file. Training records prove competency of AI developers (DR‑24).  
5. **Cybersecurity Measures** – Align with MFDS 사이버보안 가이드라인 (“MFDS 고시 제2025‑22호” is *not* cited in the source; verify separately) – implement secure boot, encryption, vulnerability management, and incident response procedures.  

---

### 5. Human‑Escalation Triggers  

| Trigger | Why it matters | Recommended action |
|--------|----------------|-------------------|
| **Any “◐” status** (Supplier Management, AI Training) | Indicates work in progress; submission cannot be finalized while open gaps remain. | Assign a responsible reviewer to close the gap; document closure before dossier compilation. |
| **Unresolved “○→◐ / ◐→●” transition** in GAP‑analysis sheet (ID 1045730514097588767) | Shows that a previously identified deficiency has not yet been fully addressed. | Immediate follow‑up with the responsible owner; update status to “●”. |
| **Missing device grade** | Determines the entire regulatory pathway (신고/인증/허가). | Conduct a formal classification check against MFDS 규정; if 3~4등급, start preparation of 허가 자료. |
| **Absence of KGMP certification evidence** | KGMP is mandatory for all 제조·품질관리 activities. | Verify manufacturer’s KGMP status; obtain certificate copy or plan for compliance. |
| **Lack of Korean IFU/labeling** | MFDS requires all labeling in Korean language. | Prepare Korean label and IFU drafts; engage a professional medical translator if needed. |
| **Local clinical data requirement not satisfied** (if grade≥3등급) | Without local data, 허가 may be refused. | Identify whether foreign clinical evaluation can be used under the latest MFDS 고시 on “foreign clinical evidence”; otherwise design and conduct a Korean‑centric clinical study. |

---

### 6. Citations  

| Source ID | Content referenced |
|-----------|--------------------|
| **1045730514097588767** | GAP‑analysis status‑transition table (○→◐ / ◐→●). |
| **1073274073545790864** | Requirements matrix – DR‑20 ~ DR‑24, linking each to the applicable standard (ISO 13485 §7.3, ISO 14971, IEC 62304, GMP/SBOM, AI/사이버보안 training). |

All framework references (ISO 13485 §7.3, ISO 14971, IEC 62304, etc.) are stated as factual standards and therefore require no “verify separately” note.

---

### 7. Peer‑Review Prompt  

> **Please review:**  
> 1. Whether the assumed mapping of each DR‑xx item to the cited standard is complete or if additional MFDS 고시/지침 should be attached.  
> 2. The completeness of the gap analysis – are there any other sections (e.g., clinical evaluation, labeling, PMS) that need to be captured but are absent from the provided excerpts?  
> 3. The adequacy of the escalation triggers – do you see any further risk‑based signals that should prompt immediate human intervention before dossier finalisation?  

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

> Learning-loop evidence: the answer explicitly writes "'MFDS 고시 제2025‑22호' is not cited in the source; verify separately" — the 12-28 kr-002 고시-창작 correction was ingested and the agent now disclaims the number instead of inventing it. Observations: 'MFBS (MFDS)' typo; DR-20~24 mapping source-faithful.

**Source Excerpts**

1. Chunk `1045730514097588767`

> ## 6. F-GAP-001: 갭 분석 상태 추적 양식 | Req-ID | 보완 액션 | 담당 | 목표일 | 완료일 | Status 변경 | 비고 | |--------|----------|------|--------|--------|------------|------| | | | | | | ○→◐ / ◐→● | |

2. Chunk `1073274073545790864`

> | Req-ID | 요구사항 | 법조/고시 | Status | 수용 기준 | 증빙 문서 | 보완 액션 | |--------|---------|----------|--------|----------|----------|----------| | DR-20 | 설계·개발 프로세스(ISO 13485 §7.3) | GMP | ● | DHF 체계 수립, 설계검증/밸리데이션 프로토콜 존재 | 03_설계_개발관리/설계개발_프로세스.md | - | | DR-21 | 위험관리 통합(ISO 14971) | GMP, 고시 | ● | RMF 수립, FMEA/FTA 완료, 잔존위험 수용 판정 | 07_위험관리_ISO14971/ | - | | DR-22 | SW 수명주기(IEC 62304) | GMP | ● | SW 안전 클래스 분류, 수명주기 계획서 승인 | 03_설계_개발관리/IEC_62304_SW_수명주기.md | - | | DR-23 | 공급자 관리(구성요소·OSS) | GMP, SBOM 연계 | ◐ | OSS 공급망 절차 수립, 라이선스 컴플라이언스 확인 | 09_공급자_관리/ | OSS 공급망 절차 추가 | | DR-24 | 교육·훈련(AI·사이버보안) | GMP | ◐ | AI 개발자 교육 모듈 수립, 이수 기록 확보 | 10_교육_훈련/ | AI 개발자...

### kb-eval-20261229-it01-ra_kr-005

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-29", "decision_ref": "kb-eval-20261229-it01-ra_kr-005", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "d4ff2042e0fdc9b9", "source": "github:holee9/MD-process/01_법규_규제/01_국내_MFDS/진단용_방사선_발생장치_안전관리규칙_제1122호.md", "source_hash": "8e5622383f729436446aa67d700c35059c6cdd8849fd219b3198ab924db9275b"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `d4ff2042e0fdc9b9`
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

### 1. Device Classification & Submission Route  
| Item | Korean regulatory determination* |
|------|-----------------------------------|
| **Device grade** | The MFDS “의료기기 품목 및 품목별 등급에 관한 규정” places diagnostic X‑ray generators in **2 등급 or 3 등급** (the exact grade depends on the specific functional scope and radiation output). *The source document does not state the grade; it must be confirmed from the official grade table.* |
| **Submission pathway** | • **2 등급 → 인증** (technical‑document review by an MFDS‑designated 심사기관 such as KTL, KTC, …)  <br>• **3 등급 → 허가** (direct approval by MFDS) |

\*When the grade is verified as 2 등급, follow the 인증 track; when it is 3 등급, follow the 허가 track.

---

### 2. Core Regulatory Evidence Required  

| Category | Specific items (mapped to source) | Regulatory basis (framework) |
|----------|-----------------------------------|------------------------------|
| **Manufacturing** | • KGMP certification of the production facility (MFDS 제28조) <br>• Process validation records | *KGMP* – MFDS 규정 제28조, ISO 13485:2016（섹션 4‑5） |
| **Device‑Specific Technical Documentation** | • Design dossier (설계입력·설계 사양) <br>• Risk Management File (ISO 14971:2019) <br>• Verification & Validation protocols (IEC 62304 if software, IEC 60601‑2‑54 for X‑ray safety) <br>• SOPs referenced in source: SOP‑CAL‑001, SOP‑IQ‑001, SOP‑SVC‑001, QC‑IQ‑001  | ISO 14971:2019; IEC 60601‑2‑54 (X‑ray equipment safety); IEC 62304 (software) |
| **Performance & Safety Testing** *(all listed in the source tables)* | • kVp accuracy (PAE ±10 %) <br>• Dose‑rate reproducibility (CV ≤5 %) <br>• Beam uniformity, HVL, leakage dose (≤1 mGy/h @ 1 m) <br>• Image quality parameters (resolution, low‑contrast detectability) <br>• AEC density repeatability (±0.3 OD) | MFDS “진단용 방사선 발생장치 안전관리 규칙” (the rule that the source file is derived from). |
| **Non‑clinical / GLP Data** | • Electrical safety & EMC per IEC 60601‑1 series <br>• Radiation protection data (ALARA design specifications) – see “ALARA_지원기능_설계명세” in source | OECD Mutual Acceptance of Data (MAD) for non‑clinical GLP data – applicable when MFDS notice permits foreign non‑clinical evidence (no specific notice number found in source — verify separately). |
| **Clinical Evidence** | • Local clinical performance study *or* a foreign Clinical Evaluation Report that has been accepted under the current MFDS notice on foreign CERs (again, no identifier appears in source) | MFDS “외국 임상평가보고서 허용” notice – verify separate. |
| **Labeling & IFU** | • Korean‑language labeling (제품명, 사용법, 경고문) <br>• Instructions for ALARA operation and periodic inspection (refer to “정기검사 항목 대응 자체 점검 양식”) | MFDS 의료기기 라벨링 규정; “보건복지부 고시 제2025‑XX호” not cited – verify separately. |
| **Post‑Market Surveillance** | • PM/Calibration service SOP (SOP‑SVC‑001) <br>• Periodic QC protocol (QC‑IQ‑001) <br>• Incident reporting & field safety corrective actions (FSCA) plan | MFDS 시판후조사·안전관리 규정. |

---

### 3. Gaps / Missing Information  

| Gap | Why it matters | Action needed |
|-----|----------------|---------------|
| **Exact device grade** | Determines whether 인증 or 허가 route is required. | Review the latest “의료기기 품목 및 품목별 등급에 관한 규정” for this product family and document the grade. |
| **Intended use statement (Korean)** | Required on labeling, IFU, and in risk analysis. | Provide a concise Korean intended‑use description (e.g., “진단용 X‑ray 영상 촬영을 위한 발생장치”). |
| **Clinical data strategy** | MFDS may require local clinical data for 3 등급 devices; foreign CER acceptance depends on a specific notice. | Identify whether an FDA 510(k) or CE Mark can be leveraged, and obtain the relevant MFDS notice number (to be verified). |
| **KGMP certificate copy & audit report** | Mandatory for any submission. | Secure current KGMP 인증서 and include the latest audit summary. |
| **Complete risk management file** | Must cover all identified hazards including radiation leakage, electrical safety, software failures (if applicable). | Complete ISO 14971‑based RMP and link to design verification results. |
| **Full test report data** for each inspection item (kVp, dose reproducibility, etc.) | The source lists acceptance criteria but not actual measurement values. | Conduct or collect the full performance test reports and attach as annexes. |
| **Regulatory instrument numbers** (e.g., MFDS 고시 제xxxx‑xx호) for the safety rule & any foreign evidence notice | Needed for precise citation in the dossier. | Retrieve the exact 고시 번호 from the official MFDS gazette; currently not present in source excerpts – verify separately. |

---

### 4. Key Risk Controls (derived from source & standards)

| Hazard | Control Measure | Reference |
|--------|-----------------|-----------|
| **Excessive radiation dose** | ALARA‑support functions, leakage dose limit ≤1 mGy/h @ 1 m, HVL conformity to Al standard | Source Table “정기검사 항목 대응 자체 점검 양식”; IEC 60601‑2‑54 |
| **Beam quality variability** | kVp tolerance ±10 % (PAE), dose reproducibility CV ≤5 %, AEC density repeatability ±0.3 OD | Same source table; design specifications in “ALARA_지원기능_설계명세” |
| **Image quality degradation** | Resolution ≥ lp/mm, low‑contrast detectability per specification, uniformity checks | Source table (영상 해상도, 저대조도, 균일성) |
| **Electrical safety / EMC** | Compliance with IEC 60601‑1 series; routine calibration SOP‑CAL‑001 | IEC 60601‑1 series; MFDS 고시 |
| **Software failure (if applicable)** | Development lifecycle per IEC 62304; verification of alarm functions in SOP‑IQ‑001 | IEC 62304 |
| **Maintenance / Service errors** | PM/Calibration service SOP‑SVC‑001, documented field service logs | Source “서비스 활동 — PM/교정 서비스 절차” |

All controls must be documented in the **Risk Management File** and reflected in the design verification records.

---

### 5. Human‑Escalation Triggers  

| Situation | Who escalates & when | Reason |
|-----------|----------------------|--------|
| **Grade ambiguity remains after internal review** | RA Lead → MFDS liaison (within 2 business days) | Incorrect submission pathway would invalidate the dossier. |
| **Any performance test fails to meet acceptance criteria in source table** | Test Engineer → Project Manager (immediate) & QA → MFDS (if post‑submission) | Safety‑critical parameter non‑compliance. |
| **KGMP certification pending at time of submission** | Manufacturing Lead → RA Lead (within 1 week) | KGMP is a mandatory precondition for both 인증 and 허가. |
| **Local clinical data unavailable but required for 3 등급** | Clinical Affairs → RA Lead (as soon as requirement identified) | Must decide to conduct local study or seek MFDS exemption; delay may affect timeline. |
| **Foreign evidence notice cannot be located / verified** | Regulatory Intelligence Analyst → RA Lead (within 3 business days) | Without the correct Notice number, foreign data cannot be cited correctly. |
| **Post‑market surveillance plan not approved by internal safety committee** | PMO → QA Manager (immediate) | PMS deficiencies may trigger MFDS audit findings after market launch. |

---

### 6. Citations  

**Framework references (no verification caveat needed)**  
- ISO 14971:2019 – 위험 관리 절차  
- ISO 13485:2016 – 품질경영시스템 요구사항  
- IEC 60601‑2‑54 – 진단용 X‑ray 장비 안전 규격  
- IEC 62304:2006+A1:2015 – 의료기기 소프트웨어 개발 생명주기  
- OECD Mutual Acceptance of Data (MAD) – 비임상 GLP 데이터 상호인정  

**Instance identifiers**  
- No specific MFDS 고시/공지 번호, 조항·호, 또는 외국 인증番号 appears in the provided excerpts. **Verify separately** for any required instrument numbers before final submission.

---

### 7. Peer‑Review Prompt  

> *Colleague, please review the assumptions above:*  
> - Is the grade classification (2 등급 vs 3 등급) correctly inferred for this X‑ray generator based on the latest “의료기기 품목 및 품목별 등급에 관한 규정”?  
> - Does the evidence checklist adequately reflect MFDS’s current stance on accepting foreign non‑clinical (OECD MAD) and clinical (CER) data, or are additional notices needed?  
> - Are there any Korean‑specific regulatory gaps (e.g., radiation safety reporting, cyber‑security for embedded software) that have not been captured in the draft?  

Please challenge any missing references, mis‑mapped test criteria, or overlooked post‑market obligations.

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

> Observations only: 'KGMP – MFDS 규정 제28조' parent-instrument notation (제28조 = 의료기기법; fact-table-correct basis); 'ISO 13485:2016 (섹션 4‑5)' loose section framing; '인증番号' CJK typo. Acceptance criteria (PAE ±10%, CV ≤5%, ≤1mGy/h@1m, ±0.3OD) all source-backed; OECD MAD / foreign-CER hedging per SOUL discipline.

**Source Excerpts**

1. Chunk `1114051458699792259`

> ## 5. 프로젝트 내 연계 문서 | 연계 문서 | 연계 내용 | |-----------|----------| | X-ray_장비_안전성능_표준_매핑 | 검사 항목 ↔ IEC 표준 상세 매핑 | | ALARA_지원기능_설계명세 | ALARA 설계입력·기능사양 상세 | | SOP-CAL-001 | kVp 미터, 선량계 교정 관리 | | SOP-IQ-001 | 설치검증 절차 — 설치 시 성능 확인 | | QC-IQ-001 | 영상품질 QC 프로토콜 | | SOP-SVC-001 | 서비스 활동 — PM/교정 서비스 절차 | | 진단용방사선_안전관리규칙_개정이력 | 규칙 개정 이력 추적 |

2. Chunk `1114990759153006214`

> ### F-RAD-SAFETY-001: 정기검사 항목 대응 자체 점검 양식 | No. | 검사 항목 | 규칙 기준 | 출하 시험 SOP 참조 | 출하 시험 합격 기준 | 고객 PM 점검 포함 | 비고 | |-----|----------|----------|-------------------|-------------------|-----------------|------| | 1 | 관전압시험 | PAE ±10% (별표1 "라") | | | ☐Yes ☐No | | | 2 | 조사선량 재현성시험(AEC 포함) | CV ≤5%(0.05) (별표1 "다", 단일 항목) | | | ☐Yes ☐No | | | 3 | 선량 직선성 | ±20% | | | ☐Yes ☐No | | | 4 | 반가층(HVL) | Al 규격 | | | ☐Yes ☐No | | | 5 | 누설선량 | ≤1mGy/h@1m | | | ☐Yes ☐No | | | 6 | 영상 해상도 | lp/mm 규격 | | | ☐Yes ☐No | | | 7 | 저대조도 | 규격 | | | ☐Yes ☐No | | | 8 | 균일성 | 규격 | | | ☐Yes ☐No | | | 9 | 조사야 정확도 | ±2% SID | | | ☐Yes ☐No | | | 10 | AEC 밀도 재현성 | ±0.3 OD | |...
