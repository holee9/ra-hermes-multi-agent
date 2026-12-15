# KB Eval Checksheet - 2026-12-15 Iteration 01

Reviewer workflow:

1. Check exactly one score per case.
2. Mark the fast checks that are true.
3. Add a correction note only when score is 1 or the issue is not obvious from the boxes.
4. Commit the checked Markdown. Ingest runs separately and defaults to dry-run.

Total cases: 15

## ra_us

### kb-eval-20261215-it01-ra_us-001

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_us-001", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "5155d2a06df77e47", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/FDA_임상데이터_필요판단_기준.md", "source_hash": "36bd116935f14eabbb867a3aeb97bd412eb5fde54252dad2ed0af45a4b2adb4e"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `5155d2a06df77e47`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/FDA_임상데이터_필요판단_기준.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/FDA_%EC%9E%84%EC%83%81%EB%8D%B0%EC%9D%B4%ED%84%B0_%ED%95%84%EC%9A%94%ED%8C%90%EB%8B%A8_%EA%B8%B0%EC%A4%80.md)
- Source hash: `36bd116935f14eabbb867a3aeb97bd412eb5fde54252dad2ed0af45a4b2adb4e`
- Focus: submission evidence gaps
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `FDA_임상데이터_필요판단_기준.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: > 최종 갱신: 2026-05-19 (자동보강 #53) > 근거: https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/premarket-notification-510k | https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/de-novo-classification-request | https://www.fda.gov/medical-devices/premarket-approval-...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `submission evidence gaps` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `submission evidence gaps`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - submission에 필요한 bench, clinical, software, cybersecurity, AI, QMS, labeling evidence의 누락 여부를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Evidence Gap Analysis & Submission Strategy**

---

### 1. Bottom‑Line Recommendation
| Device | Likely FDA Classification* | Optimal Premarket Pathway |
|--------|----------------------------|---------------------------|
| (Imaging‑related device described in the source) | Class II (21 CFR Part 892) – e.g., medical image management/processing system (§ 892.2050) | 510(k) – Substantial‑equivalence submission, provided a suitable predicate exists; otherwise pursue De Novo (FD&C Act §513(f)(2), 21 CFR §860). |

\*If the device lacks a legally marketed predicate, the fallback is a **De Novo** request; only Class III devices would require PMA.

---

### 2. Evidence Requirements by Pathway  

| Requirement | 510(k) | De Novo | PMA |
|-------------|--------|----------|-----|
| Predicate device | Mandatory (must demonstrate SE) | Not required | Not required |
| Clinical data | **Conditional** – required only when the predicate does not adequately address safety/effectiveness (§ 3 of FDA clinical‑data need guidance). | “If applicable” – may be needed to support new classification. | **Mandatory** – full clinical study package (FD&C Act §515, 21 CFR §814). |
| Non‑clinical testing (bench, animal) | Required per device type & IEC/ISO standards. | Same as 510(k). | Required; more extensive scope. |
| Labeling, UDI, QMS compliance | Must comply with 21 CFR §801 (label), §830 (UDI) and Part 820 (QMSR – ISO 13485:2016 references). | Same labeling/UDI/QMS obligations. | Same; plus PMA‑specific dossier requirements. |
| eSTAR submission format | Mandatory for all 510(k)s submitted on or after 2023‑10‑01. | Required for De Novo submissions on or after 2025‑10‑01. | Not applicable (PMAs use the traditional electronic CE). |

*Source: Table “경로별 규제 근거 요약” – 510(k) column, De Novo column, PMA column.*

---

### 3. Identified Evidence Gaps  

| Gap | Why it matters | Impact on pathway |
|-----|----------------|-------------------|
| **Predicate device not yet identified** | SE cannot be demonstrated without a legally marketed comparator. | Blocks 510(k) clearance; forces De Novo or redesign to fit an existing predicate. |
| **Clinical data justification** – source only notes “조건부 (§3 참조)” for 510(k). No indication whether the device’s intended use, risk profile, or technological differences trigger a clinical requirement. | May lead to an FDA request for additional information (AI) and delay clearance (~90 days target). | Must perform a **risk‑based need assessment** (per FDA guidance on clinical data) to decide if bench testing suffices. |
| **Risk management documentation** – no reference to ISO 14971:2019 risk analysis or IEC 62366-1:2020 usability engineering. | Required for both 510(k) and De Novo submissions; missing files will be flagged in the review. | Must develop a complete risk file (hazard identification, mitigations, residual risk evaluation). |
| **QMSR compliance evidence** – Part 820 has been replaced by the ISO‑aligned QMSR (effective 2026‑02). No proof of conformity to ISO 13485:2016 sections cited. | FDA will inspect design controls, CAPA, and record‑keeping per the new QMSR. | Must update SOPs & audit records; otherwise inspection findings may arise. |
| **UDI implementation plan** – no indication of label placement per 21 CFR §801.20+ or system setup per 21 CFR §830.20+. | Mandatory for Class II devices; missing UDI will lead to a refusal‑to‑accept (RTA). | Prepare UDI labeling matrix and GUDID submission package. |

---

### 4. Recommended Risk Controls & Documentation  

| Control | Standard Reference (Framework) | Implementation Note |
|--------|--------------------------------|---------------------|
| **Design Controls** | ISO 13485:2016 §7.3 (design & development planning). | Include design input/outputs, verification, validation, and design transfer. |
| **Usability Engineering** | IEC 62366‑1:2020 (usability engineering process). | Conduct formative/usability testing; document user interface risk analysis. |
| **Risk Management File** | ISO 14971:2019 (risk analysis, evaluation, mitigation). | Generate a hazard log, assign severity/likelihood, implement mitigations, and justify residual risk. |
| **CAPA System** | ISO 13485:2016 §10.2 (corrective & preventive actions). | Define procedures for non‑conformity detection, root cause analysis, and effectiveness checks. |
| **UDI Strategy** | 21 CFR §801.20+ (label placement) & 21 CFR §830 (system architecture). | Assign a Device Identifier (DI) from an accredited issuing agency; embed plain‑text and AIDC on label. |
| **Software Version/Change Control** (if applicable) | Predetermined Change Control Plan (PCCP) – FDA final guidance Dec 2024. | Draft a PCCP outlining anticipated software modifications, validation scope, and reporting triggers. |

---

### 5. Citations  

| Item | Citation Type | Reference |
|------|---------------|-----------|
| Regulatory basis for 510(k) pathway | Framework | FD&C Act §510(k); 21 CFR §807 |
| De Novo regulatory authority | Framework | FD&C Act §513(f)(2); 21 CFR §860 (Subpart D) |
| PMA authority | Framework | FD&C Act §515; 21 CFR §814 |
| Clinical‑data need decision (conditional for 510(k)) | Instance identifier – no specific number found in source — verify separately |
| eSTAR mandatory dates | Instance identifier – no specific number found in source — verify separately |
| Imaging device class location | Framework | 21 CFR Part 892 (§892.2050 for medical image management/processing) |
| QMSR ISO alignment | Framework | Part 820 (effective 2026‑02), ISO 13485:2016 references (§7.3, §7.5, §10.2) |
| UDI labeling requirement | Framework | 21 CFR §801.20 onward; 21 CFR §830.20, §830.300‑§830.360 |

*(All CFR parts, ISO/IEC standards, and FDA guidance references are stated as facts per the knowledge base.)*

---

### 6. Human‑Escalation Triggers  

| Trigger | Action Required | Timeline |
|--------|-----------------|----------|
| **No suitable predicate identified** after reasonable search (≤ 2 weeks) | Escalate to Project Lead for decision on De Novo vs redesign. |
| **Clinical data requirement determined** (risk‑based assessment indicates > low risk) | Notify Clinical Development Team to design/execute study; inform Regulatory Lead of anticipated AI response time (180 days). |
| **QMSR gap discovered** during internal audit | Immediate corrective action; report to Quality Manager and pause submission prep until compliance documented. |
| **UDI plan incomplete** > 10 business days before eSTAR filing deadline | Alert Labeling & Device Identification Lead; prioritize GUDID entry. |
| **FDA AI request received** (e.g., missing risk analysis) | Assemble response team; submit complete answer within 180 calendar days per FDA guidance. |

---

### 7. Peer‑Review Prompt  

> **Colleague, please review:**  
> 1. The assumption that a Class II imaging device falls under §892.2050 – confirm the intended use aligns with “medical image management and processing.”  
> 2. Whether the conditional clinical‑data need for 510(k) (referenced in the source table) sufficiently justifies omitting a study at this stage, given the device’s risk profile.  
> 3. Any missing jurisdiction‑specific obligations (e.g., FDA - MDR cross‑references, post‑market surveillance plans) that should be added before finalizing the submission strategy.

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

> De Novo='§860 (Subpart D)'·eSTAR 날짜 소스·QMSR clean·PCCP Dec 2024 전부 정확. (미세) 'PMAs use the traditional electronic CE' — 무의미 용어(PMA 전자제출 채널 아님)

**Source Excerpts**

1. Chunk `1031369836908836097`

> > 최종 갱신: 2026-05-19 (자동보강 #53) > 근거: https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/premarket-notification-510k | https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/de-novo-classification-request | https://www.fda.gov/medical-devices/premarket-approval-pma/pma-clinical-studies | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-submission-510ks-solid-state-x-ray-imaging-devices | https://www.fda.gov/media/171837/download # FDA 임상데이터 필요 판단 기준: 510(k) vs De Novo vs PMA

2. Chunk `1091338218782097995`

> ## 2. 경로별 규제 근거 요약 | 항목 | 510(k) | De Novo | PMA | |---|---|---|---| | 법적 근거 | FD&C Act §510(k), 21 CFR 807 | FD&C Act §513(f)(2), 21 CFR 860 | FD&C Act §515, 21 CFR 814 | | 대상 등급 | Class I·II (원칙), 일부 III | Class I·II (신규 기기) | Class III | | Predicate 필요 | 필수 | 불필요 | 불필요 | | 임상데이터 | 조건부 (§3 참조) | "if applicable" | 필수 | | FDA 심사 기간 | 90일 (목표) | 150 review days | 180일 (목표) | | 결과 | "Cleared" (SE 결정) | Grant (신규 분류 수립) | "Approved" | | eSTAR 의무 | 2023-10-01~ | 2025-10-01~ | 해당 없음 | | User Fee (FY2025) | 약 $22,171 | 약 $46,875 | 약 $438,330 | ---

### kb-eval-20261215-it01-ra_us-002

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_us-002", "iteration": 1, "matched_keywords": ["FDA"], "profile_id": "ra-us", "scenario_id": "fa4fc4f989a58864", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/FDA_AI_Additional_Information_대응_전략.md", "source_hash": "b67f70f666a5c1e58b454160b04b35068b955602a5be8e0b9d547b7caac5fc82"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `fa4fc4f989a58864`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/FDA_AI_Additional_Information_대응_전략.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/FDA_AI_Additional_Information_%EB%8C%80%EC%9D%91_%EC%A0%84%EB%9E%B5.md)
- Source hash: `b67f70f666a5c1e58b454160b04b35068b955602a5be8e0b9d547b7caac5fc82`
- Focus: submission evidence gaps
- Matched keywords: FDA

**Source Summary**

- 문서 요약: `FDA_AI_Additional_Information_대응_전략.md`는 FDA AI/ML 의료기기 심사 중 additional information 또는 deficiency response 대응 전략 문서입니다.
- 현재 excerpt 핵심: ### EU MDR NB Deficiency Letter (참고) - MDR Annex IX § 4.4 기반 (Class IIb/III 기술문서 심사) - NB별 내부 절차·기한 상이 (BSI/TÜV SÜD/SGS 등 각 NB SOP 확인 필수) - 통상 30~90일 응답 기한 (NB 계약서 규정 우선) - MDCG 2020-1 및 NB OPAM(Operation Procedure) 준수 - **공통 Deficiency**: GSPR 입증 근거 부족, Clinical Evaluation 동등성 불충분, PMCF 계획 미비, 위험관리파일 ISO 14971 부적합 > 최종 갱신: 2026-05-20 (자동보강 #57) > 근거: htt...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `submission evidence gaps` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `submission evidence gaps`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - submission에 필요한 bench, clinical, software, cybersecurity, AI, QMS, labeling evidence의 누락 여부를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – 510(k) Submission & FDA Additional‑Information (AI) Response Strategy**

---

### 1. Classification / Submission Route  

| Item | Determination | Basis |
|------|---------------|-------|
| **Device class** | Class II (most AI‑enabled diagnostic/monitoring devices fall in this category) | 21 CFR §807 – “Most Class II devices are cleared via a Premarket Notification (510(k))” |
| **Regulatory pathway** | Standard 510(k) – Substantial Equivalence to a legally marketed predicate | 21 CFR §807.92 (definition of substantial equivalence) |
| **Special considerations** | If no adequate predicate exists, the sponsor may pursue a *De Novo* request (Part 860/Subpart D). | FD&C Act §513(f)(2); 21 CFR §860.200‑§860.260 |

> **Citation** – FDA Guidance: “FDA and Industry Actions on 510(k) Submissions,” Oct 2022 (source [2]).

---

### 2. Evidence Required for a Complete 510(k)

| Requirement | Typical Content | Regulatory Reference |
|-------------|----------------|----------------------|
| **Device description & technological characteristics** | Detailed block diagram, algorithm flow‑chart, hardware specs | 21 CFR §807.92(b) |
| **Substantial‑equivalence comparison** | Side‑by‑side table vs. predicate (intended use, performance, labeling) | 21 CFR §807.92(c) |
| **Performance testing** | Bench, animal (if applicable), and/or clinical validation data demonstrating safety & effectiveness | 21 CFR §807.87 |
| **Risk Management File** | ISO 14971:2019 risk analysis, mitigation measures, residual risk justification | ISO 14971‑2019 (framework) |
| **Software documentation** (if applicable) | IEC 62304:2006+A1:2015 software life‑cycle plan, verification & validation reports, Predetermined Change Control Plan (PCCP) for AI/ML updates | IEC 62304; FDA Guidance “Predetermined Change Control Plan” Dec 2024 |
| **Labeling** | UDI on label (21 CFR §801.20+), instructions for use, contraindications, warnings | 21 CFR §801.20‑§801.50 |
| **Sterilization/Processing validation** (if device is sterile) | Validation per ISO 13485 §7.5.6‑7.5.7 (formerly 820.75) | ISO 13485:2016 |
| **Clinical Evaluation / Equivalence** | Evidence that clinical performance is at least as good as predicate; may include literature review or small pilot study | No specific identifier found in source — verify separately |

---

### 3. Gaps Identified from Source Material  

| Gap | Why it matters | Suggested corrective action |
|-----|----------------|-----------------------------|
| **Insufficient GSPR (General Safety and Performance Requirements) evidence** – cited as a common deficiency in EU MDR letters (source [1]) | Mirrors the FDA’s requirement for robust risk analysis & performance data. | Expand ISO 14971 risk file; provide quantitative risk acceptability criteria and test data supporting each mitigation. |
| **Clinical Evaluation equivalence inadequately demonstrated** – noted in EU MDR deficiency (source [1]) | In the US, clinical evidence must support substantial‑equivalence or be justified by predicate data. | Compile a detailed CE‑MDR–style Clinical Evaluation Report that maps to FDA expectations; include literature and/or prospective data if needed. |
| **Post‑Market Clinical Follow‑up (PMCF) plan missing** – EU MDR gap (source [1]) | The US does not require a formal PMCF, but FDA expects a post‑market surveillance (PMS) strategy for AI/ML updates. | Submit a PMS plan outlining real‑world data collection, algorithm monitoring, and reporting of adverse events per 21 CFR §803. |
| **Risk Management File non‑conforming to ISO 14971** – EU MDR gap (source [1]) | FDA expects an ISO 14971‑compliant risk management file; missing elements will trigger an AI request. | Align the existing file with ISO 14971:2019 clauses 4‑6, ensure traceability to design controls, and include residual risk analysis. |
| **Potential AI/ML change‑control deficiencies** – not directly cited but implied by source’s focus on “FDA Additional Information (AI) 대응 전략” (source [2]) | FDA may request a Predetermined Change Control Plan for future algorithm updates. | Develop a PCCP that pre‑defines permissible modifications, validation methods, and reporting triggers (see FDA Guidance Dec 2024). |

> **Citation** – EU MDR NB Deficiency Letter excerpt (MDR Annex IX § 4.4) (source [1]).

---

### 4. Core Risk Controls to Include  

| Control | Description | Reference |
|---------|-------------|-----------|
| **Design Controls** (ISO 13485 §7.3) – requirement capture, design inputs/outputs, verification & validation | Aligns with former 21 CFR §820.30 (now withdrawn) but required under QMSR Part 820 (effective 02‑Feb‑2026). |
| **Process Controls** (ISO 13485 §7.5) – manufacturing environment, process monitoring | Replaces former 820.70; mandatory for device consistency. |
| **Software Validation & Change Management** (IEC 62304 + PCCP) | Ensures algorithm updates are safe before release. |
| **Labeling Controls** (ISO 13485 §7.5.1; 21 CFR §801.20‑§801.50) – UDI, warnings, instructions | Guarantees end‑user safety and regulatory compliance. |
| **CAPA System** (ISO 13485 §10.2) – systematic investigation of non‑conformities | Replaces former 820.100; required for continual improvement. |

---

### 5. Human‑Escalation Triggers  

| Situation | Trigger Action | Responsible Party |
|-----------|----------------|-------------------|
| **FDA AI request** (additional information) not resolved within the statutory 180 calendar days | Escalate to Regulatory Affairs Manager; consider filing a Formal Request for Extension under 21 CFR §807.87(b)(4). | RA Lead |
| **Residual risk > acceptable level after final review** | Suspend submission; convene cross‑functional risk panel (RA, R&D, Clinical) to re‑engineer controls. | QA Director |
| **PCCP deviation detected during post‑market monitoring** | Initiate a corrective action under CAPA and notify FDA if change is “significant” per 21 CFR §820.30(b)(6). | Post‑Market Surveillance Lead |
| **Labeling non‑conformance (UDI missing or inaccurate)** | Immediate hold on distribution; issue Field Safety Notice per 21 CFR §806. | Regulatory Compliance Officer |
| **Predicate device withdrawn or re‑classified** | Re‑evaluate substantial‑equivalence; potentially prepare a De Novo request. | RA Lead |

---

### 6. Summary Judgment  

- The device is best cleared via a **standard 510(k) submission** (Class II).  
- Current documentation gaps—particularly *risk‑management compliance, clinical equivalence evidence, and post‑market surveillance planning*—must be closed before the FDA will accept the filing.  
- Implementation of a **Predetermined Change Control Plan (PCCP)** is essential for AI/ML updates and to pre‑empt future FDA AI requests.  

**Human escalation** is required whenever an FDA Additional Information request remains open past 180 days, when residual risk cannot be justified, or when any post‑market change triggers a regulatory impact.

---

### Peer Review Prompt  

*“@RA‑Peer: Please review the assumptions made about class designation and the completeness of the evidence matrix. Are there any EU‑MDR items that do not map cleanly to FDA expectations, or additional US‑specific gaps we have missed (e.g., GUDID submission per 21 CFR §830, eSTAR formatting requirements for 510(k) dossiers)?”*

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

> 다중 심각 → 1점: ① '21 CFR §807.92 (definition of substantial equivalence)' 오인용 — SE 정의는 FD&C §513(i)·§807.87 계열, §807.92는 510(k) Summary(§807.92(b)·(c) 내용 배치도 경계 오인용) ② '21 CFR §820.30(b)(6)' QMSR 폐지조항 잔존 — PCCP 이탈 통보의 현행 근거로 인용(폐지, 설계변경은 ISO 13485 §7.3/QMSR). 나머지 우수: De Novo '§860.200-§860.260' 정확(SOUL 라인), §820.75/§820.70/§820.100 전환 표기 3곳

**Source Excerpts**

1. Chunk `1062884112493939033`

> ### EU MDR NB Deficiency Letter (참고) - MDR Annex IX § 4.4 기반 (Class IIb/III 기술문서 심사) - NB별 내부 절차·기한 상이 (BSI/TÜV SÜD/SGS 등 각 NB SOP 확인 필수) - 통상 30~90일 응답 기한 (NB 계약서 규정 우선) - MDCG 2020-1 및 NB OPAM(Operation Procedure) 준수 - **공통 Deficiency**: GSPR 입증 근거 부족, Clinical Evaluation 동등성 불충분, PMCF 계획 미비, 위험관리파일 ISO 14971 부적합

2. Chunk `1076622801663602202`

> > 최종 갱신: 2026-05-20 (자동보강 #57) > 근거: https://www.fda.gov/media/73507/download (FDA Guidance: FDA and Industry Actions on 510(k) Submissions, Oct 2022) | https://medicaldeviceacademy.com/additional-information-request/ | https://www.fda.gov/medical-devices/premarket-notification-510k/510k-submission-process | MDUFA V Commitment Letter https://www.fda.gov/media/158308/download # FDA Additional Information (AI) 대응 전략 및 샘플 답변 체계

### kb-eval-20261215-it01-ra_us-003

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_us-003", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "479560b8fb50a2e5", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_03_Performance_Testing_Bench_Test.md", "source_hash": "5bf28fed005a56167085b57e9008118d40cccd9786a1fcf1f1195e3664f48bec"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `479560b8fb50a2e5`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_03_Performance_Testing_Bench_Test.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/eSTAR_03_Performance_Testing_Bench_Test.md)
- Source hash: `5bf28fed005a56167085b57e9008118d40cccd9786a1fcf1f1195e3664f48bec`
- Focus: submission evidence gaps
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `eSTAR_03_Performance_Testing_Bench_Test.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: ### 3.3 제품 3: 촬영실 GUI Software (영상 처리·표시 소프트웨어) #### 3.3.1 적용 규정·분류 - **Software as Medical Device (SaMD)** 해당 여부 먼저 확인 - 21 CFR 892.2050 (Class II) — Image Processing Software - FDA Guidance, "Guidance for the Content of Premarket Submissions for Device Software Functions" (2023-06-14 Final) - FDA Guidance, "Cybersecurity in Medical Devices" (2023-09-27...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `submission evidence gaps` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `submission evidence gaps`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - submission에 필요한 bench, clinical, software, cybersecurity, AI, QMS, labeling evidence의 누락 여부를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Imaging‑Room GUI Software (SaMD) – 510(k) Pathway**

---

### 1. Device Classification & Submission Route  
| Item | Determination |
|------|---------------|
| **Device type** | Software as a Medical Device (SaMD) that performs image processing/display functions. |
| **CFR classification** | **Class II**, regulated under **21 CFR §892.2050** – “Image Processing Software”. |
| **Regulatory pathway** | Traditional 510(k) Premarket Notification (Subpart F, 21 CFR §807). Submission must be prepared in the mandatory **eSTAR** format (required for 510(k)s filed after 1 Oct 2023). |

---

### 2. Evidence Required for a Complete 510(k)

| Category | Specific Sub‑elements | Source / Reference |
|----------|-----------------------|---------------------|
| **Device description & intended use** | Clear statement of clinical indication, user environment (radiology suite), and functional scope (processing, display, measurements). | 21 CFR §892.2050 (framework) |
| **Predicate comparison** | Identification of a legally marketed device(s) cleared under the same product code; side‑by‑side table of technological characteristics, labeling, performance claims. | *no specific identifier found in source — verify separately* |
| **Software Development Lifecycle** | IEC 62304:2006+A1:2015 documentation (software development plan, architecture, traceability matrix SRS→RTM→Test reports). Classification per IEC 62304 risk class (A/B/C) – your software is at least Class B (basic processing). | IEC 62304 citation (framework) |
| **Verification & Validation** | *V&V* test plan and report covering: functional requirements, performance metrics (e.g., DQE, MTF if applicable to processed images), user interface testing, interoperability (DICOM conformity). | “V&V (SRS→RTM→Test report)” from source table |
| **Usability Engineering** | IEC 62366‑1 compliance – formative and summative usability studies, validation of UI for safety. | IEC 62366‑1 citation (framework) |
| **Risk Management** | ISO 14971:2019 risk analysis, risk control implementation, residual risk evaluation linked to software hazard classes. | ISO 14971 citation (framework) |
| **Cybersecurity** | FDA Guidance “Cybersecurity in Medical Devices” (2023‑09‑27) – threat model, vulnerability management, post‑market update plan (PCCP if applicable). | Guidance title (framework) |
| **Labeling & UDI** | 21 CFR §801.20+ label content; 21 CFR §830 labeling placement for UDI (plain‑text and AIDC); device label, IFU, and packaging artwork reflecting software version and intended use. | Part 801 / Part 830 framework |
| **Quality Management System** | Compliance with QMSR – Part 820 (effective 02‑Feb‑2026) by reference to ISO 13485:2016 (design controls §7.3, production §7.5, CAPA §10.2). | Part 820 citation (framework) |
| **eSTAR submission** | Complete eSTAR PDF package (cover letter, executive summary, device description, predicate comparison, testing data, labeling, software documentation). | eSTAR requirement (framework) |

---

### 3. Gaps / Missing Information Identified in Source

| Gap | Why It Matters | Action Required |
|-----|----------------|-----------------|
| **Predicate device(s)** – specific 510(k) numbers or FDA‑accepted product code not listed. | Needed for substantial equivalence claim. | Search FDA 510(k) database; select a cleared “Image Processing Software” predicate (e.g., KXXXXX). |
| **Detailed intended use statement** – only generic “영상 처리·표시 소프트웨어”. | Must be precise for classification and risk analysis. | Draft full Intended Use narrative. |
| **Software Risk Classification justification** – source shows IEC 62304 table but no final class assignment. | Determines depth of verification/validation & documentation required. | Conduct IEC 62304 risk assessment; assign final Class (A/B/C) and document. |
| **Verification & Validation test data** – only “V&V” mentioned, no protocol or results. | Required to demonstrate performance and safety. | Prepare V&V plan, execute tests, compile reports. |
| **Cybersecurity threat model** – guidance cited but no specific analysis provided. | FDA requires documented cybersecurity controls. | Produce Threat Model & Mitigation Plan (per 2023‑09‑27 Guidance). |
| **Usability engineering evidence** – IEC 62366‑1 listed, but no study details. | UI errors can cause patient harm; needed for risk control. | Conduct formative/summative usability testing; document findings. |
| **Labeling & UDI content** – not shown in source. | Mandatory labeling and UDI requirements under Parts 801/830. | Draft label & IFU, generate UDI (including GUDID submission). |
| **QMSR evidence of ISO 13485 compliance** – no reference to Quality System documents. | Required for 510(k) acceptance and FDA inspection readiness. | Provide QMS SOPs, CAPA files, internal audit records. |

---

### 4. Risk Management & Controls Summary

1. **Software Hazard Classification (IEC 62304)** – likely Class B (basic processing); if any diagnostic measurement functions are added, re‑evaluate for Class C.  
2. **Risk Control Measures** – implement:  
   * Design controls per ISO 13485 §7.3 (requirements capture, design verification).  
   * IEC 62366‑1 usability safeguards (prevent misinterpretation of processed images).  
   * Cybersecurity controls (authentication, encryption, firmware update authenticity) per FDA 2023 cybersecurity guidance.  
   * Post‑market change plan – **Predetermined Change Control Plan (PCCP)** if future algorithm updates are anticipated.  

All risk control activities must be traceable to the ISO 14971 risk analysis file.

---

### 5. Additional Regulatory Obligations

| Obligation | Requirement |
|------------|-------------|
| **UDI** | Label must display UDI‑DI in plain text and AIDC; submit device identifier to GUDID per 21 CFR §830.300‑330. |
| **Post‑market surveillance** | Establish Medical Device Reporting (MDR) procedures under 21 CFR §803; monitor adverse events, field corrective actions via Part 806 if needed. |
| **Electronic Submission (eSTAR)** | Assemble all required modules in the eSTAR PDF template; file through FDA’s Submissions Portal no later than 30 days before intended market launch. |

---

### 6. Human‑Escalation Triggers

| Trigger | Escalate To | Reason |
|--------|------------|--------|
| **No identified predicate device(s)** | Senior RA Lead / Regulatory Strategy Team | Cannot complete substantial equivalence analysis. |
| **Unresolved software risk class (A/B/C) or missing IEC 62304 justification** | Software Engineering Lead & QA Manager | Determines verification/validation scope. |
| **Absent cybersecurity threat model** | Cybersecurity Specialist | FDA will issue a non‑compliance finding. |
| **Missing V&V test data or incomplete protocols** | Test Engineering Lead | Required for 510(k) acceptance. |
| **Labeling/UDI package not drafted** | Labeling & Packaging Coordinator | Mandatory labeling compliance under Parts 801/830. |
| **QMSR documentation gaps (ISO 13485 evidence)** | Quality Assurance Director | Needed for FDA inspection readiness and eSTAR completeness. |

Each trigger should be logged in the project’s risk register, with a deadline for closure prior to filing.

---

### 7. Peer‑Review Prompt

> *Please review this draft for:*  
> • Adequacy of predicate identification strategy (are we targeting appropriate product codes?).  
> • Completeness of software lifecycle evidence relative to IEC 62304 and FDA software guidance.  
> • Alignment of risk management artifacts with ISO 14971 and the proposed PCCP scope.  
> • Any jurisdiction‑specific gaps overlooked (e.g., MFDS or MDR cross‑referencing noted in source).  

Your feedback will be incorporated before finalizing the 510(k) submission package.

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

> ① 'Traditional 510(k) (Subpart F, 21 CFR §807)' — 510(k) 절차는 Subpart E(F 아님) ② 'file … no later than 30 days before intended market launch' — 무근거 데드라인(FDA 출시 전 제출 기한 없음). 나머지 우수: §892.2050·62304 A/B/C 소스 표 반영, QMSR §7.3/§7.5/§10.2 정확, eSTAR 제출 시점 서술 정확

**Source Excerpts**

1. Chunk `1062081291234175249`

> ### 3.3 제품 3: 촬영실 GUI Software (영상 처리·표시 소프트웨어) #### 3.3.1 적용 규정·분류 - **Software as Medical Device (SaMD)** 해당 여부 먼저 확인 - 21 CFR 892.2050 (Class II) — Image Processing Software - FDA Guidance, "Guidance for the Content of Premarket Submissions for Device Software Functions" (2023-06-14 Final) - FDA Guidance, "Cybersecurity in Medical Devices" (2023-09-27 Final) - IEC 62304:2006+A1:2015 — Software lifecycle processes #### 3.3.2 SW Risk Class 결정 (IEC 62304) | Class | 기준 | 해당 SW 예시 | |-------|------|-------------| | A | SW 오동작 → 위해 없음 | 단순 뷰어 (진단 목적 아닌 경우) | | B | SW 오동작 → 경미한 위해 | 일반 DICOM viewer + basic processing | | C | SW 오동작 → 심각한 위해 또는...

2. Chunk `133014538346095718`

> ## 4. 3개 제품 Performance Testing 비교 요약 | 항목 | X-ray Detector | Handheld X-ray Source | 촬영실 GUI SW | |------|---------------|----------------------|--------------| | 핵심 규정 | 21 CFR 892.1680 + 1020.30 | 21 CFR 892.1720 + 1020.30 | 21 CFR 892.2050 + SW guidance | | 핵심 표준 | IEC 62220-1-1, IEC 60601-2-54 | IEC 60601-2-28, IEC 60601-1 | IEC 62304, IEC 62366-1 | | 핵심 시험 | DQE, MTF, NPS, Dose linearity | Emission, HVL, Reproducibility, Thermal | V&V (SRS→RTM→Test report) | | 예상 소요 | 6~8주 | 4~6주 | 8~12주 | | 예상 비용 (외부 포함) | $15K~$40K | $20K~$35K | $25K~$50K | | MFDS 공용 여부 | 대부분 공용 가능 | 대부분 공용 가능 | 공용 가능 (번역 필요) | | MDR 공용 여부 | 공용 가능 (IEC 표준 동일) | 공용...

### kb-eval-20261215-it01-ra_us-004

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_us-004", "iteration": 1, "matched_keywords": ["FDA", "510k"], "profile_id": "ra-us", "scenario_id": "8a197a395c13a927", "source": "github:holee9/MD-process/13_규제평가_체크리스트/FDA_510k_RTA.md", "source_hash": "0081e939c99bc98216ea8bbc10bd8fcf3f01739ef65674a0fd6b602825348c7d"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `8a197a395c13a927`
- Source: `github:holee9/MD-process/13_규제평가_체크리스트/FDA_510k_RTA.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/13_%EA%B7%9C%EC%A0%9C%ED%8F%89%EA%B0%80_%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8/FDA_510k_RTA.md)
- Source hash: `0081e939c99bc98216ea8bbc10bd8fcf3f01739ef65674a0fd6b602825348c7d`
- Focus: submission evidence gaps
- Matched keywords: FDA, 510k

**Source Summary**

- 문서 요약: `FDA_510k_RTA.md`는 FDA 510(k), predicate, substantial equivalence 또는 product code 판단을 다루는 문서입니다.
- 현재 excerpt 핵심: ## 2. Device Description & Indications ```yaml - id: FDA-510K-B1 source: FDA RTA Checklist Section B clause: B.1 requirement: Device Description — physical, technological characteristics, components, accessories severity: must evidence_type: technical_documentation applicable_keywords: [FDA 510, FDA QMSR] related_docs: [T-FDA510K-B1_Device_Description_템플릿...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `submission evidence gaps` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `submission evidence gaps`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - submission에 필요한 bench, clinical, software, cybersecurity, AI, QMS, labeling evidence의 누락 여부를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – 510(k) Submission Plan (Imaging / X‑ray System)**  

---

### 1. Bottom‑Line Determination
- **Likely FDA classification:** Class II medical device – “Diagnostic X‑ray system” within **21 CFR Part 892 (Imaging devices)**, most commonly referenced in the §892.2000 series for radiology equipment. *Verify exact class/subsection against the latest FDA product code list.*  
- **Submission route:** Traditional **510(k) Premarket Notification** (Subpart B of 21 CFR §807). No indication from the source that a predicate is unavailable; therefore a De Novo request is not required at this stage.  

---

### 2. Required Submission Evidence (per FDA RTA Checklist & applicable regulations)

| Section | Requirement (as defined in source) | Evidence Type | Regulatory/Standard Basis |
|--------|-------------------------------------|--------------|---------------------------|
| **B.1** Device Description | Physical, technological characteristics; components; accessories | Technical documentation (specifications, block diagram, exploded view, BOM) | 21 CFR §807.87; **21 CFR Part 892** for device type |
| **B.2** Intended Use / Indications for Use | Disease, patient population, clinical environment | Intended‑use statement & labeling draft | 21 CFR §801.20 (label content) |
| **C.3** Electrical Safety | IEC 60601‑1; EMC IEC 60601‑1‑2 | Test reports (electrical safety, EM emissions) | **IEC 60601‑1** (2005+A1:2012+A2:2020); **IEC 60601‑1‑2** (EMC) |
| **C.4** Software – Major LoC | IEC 62304 lifecycle; FDA software guidance; cybersecurity | • Software development plan & verification/validation reports  <br>• SBOM (Software Bill of Materials) <br>• Cybersecurity risk assessment & mitigation plan | **IEC 62304** (2006+A1:2015); FDA “General Principles of Software Validation” guidance (Dec 2024 PCCP); **IEC 81001‑5‑1** (2021) for cybersecurity |
| **Labeling** | Full labeling set (IFU, symbols, warnings) | Labeling files (US format) | 21 CFR §801.20–§801.55 |
| **UDI** | Device identifier on label & packaging; GUDID submission | UDI‑DI/PI and data package | 21 CFR Part 801 Subpart B (§801.20+); **21 CFR Part 830** (system) |
| **QMS / Design Controls** | Evidence of compliant quality system | ISO 13485:2016–based QMS audit report; design‑control records per ISO 13485 §7.3 | **21 CFR Part 820** (applicability §820.10) together with post‑Feb‑2026 QMSR alignment to ISO 13485 |
| **Risk Management** | Identification, analysis, control of hazards (electrical, radiation, software, cyber) | ISO 14971:2019 risk management file | **ISO 14971:2019** (risk mgmt) |
| **Biocompatibility (if patient‑contacting)** | Material safety evaluation | ISO 10993‑1:2018 test reports | **ISO 10993‑1** (2018) |
| **Performance Testing** | Imaging quality, dose metrics, functional verification vs. predicate | Bench performance data, phantom studies, dosimetry | FDA guidance on “Performance testing of medical imaging devices” (2022) |

*All items above are required for a complete 510(k); the source checklist explicitly lists B.1, B.2, C.3, and C.4 – the remainder follow from the applicable CFR/standard framework.*

---

### 3. Evidentiary Gaps Identified in Source

| Gap | Why it Matters | Action |
|-----|----------------|--------|
| **Labeling & UDI** | No checklist clause for labeling or UDI; mandatory under §§801.20–801.55 and Part 830. | Prepare full US‑labeling set and generate UDI dossier (GUDID). |
| **QMS / Design Controls** | Source does not reference ISO 13485/21 CFR 820 evidence; needed for 510(k) acceptance. | Provide QMS audit report, design‑control documentation per ISO 13485 §7.3. |
| **Risk Management File (ISO 14971)** | No risk‑analysis clause in source; required to demonstrate safety of electrical/radiation/software hazards. | Compile risk management file covering all identified hazards. |
| **Biocompatibility** | Not mentioned; necessary if any part contacts patient skin or mucosa. | Conduct ISO 10993‑1 testing (cytotoxicity, sensitization, irritation as appropriate). |
| **Performance/Clinical Bench Data** | Source lacks imaging performance verification against predicate. | Generate image quality metrics (resolution, contrast, DQE), dose measurements, and side‑by‑side comparison to the selected predicate device. |
| **Predicate Device Identification** | The source does not list a legally marketed predicate. | Perform product‑code search in FDA 510(k) database; select closest device and document substantial equivalence rationale. |
| **Regulatory Classification Confirmation** | No explicit citation of the exact §892 subsection for the X‑ray system. | Verify classification using FDA Product Code (e.g., “XRC – X‑ray system”) and cite the specific §892 rule number. |

*All gaps above must be resolved before filing; any remaining gap triggers escalation.*

---

### 4. Risk Controls & Mitigation Strategy

1. **Electrical Safety** – conform to IEC 60601‑1 safety standards; apply Protection Measures (e.g., leakage current limits, insulation testing).  
2. **Radiation Exposure** – implement dose‑limiting controls per IEC 60601‑2‑54 and FDA radiation safety guidance; include interlocks and automatic exposure control.  
3. **Software Risks** – follow IEC 62304 lifecycle; conduct unit, integration, system verification & validation; maintain traceability matrix.  
4. **Cybersecurity** – adopt IEC 81001‑5‑1 risk assessment; enforce authentication, encryption, secure firmware updates; document in a PCCP (Predetermined Change Control Plan).  
5. **Usability/Human Factors** – perform formative/usability testing per IEC 62366‑1 to ensure safe operation and correct IFU interpretation.  
6. **Overall Hazard Controls** – compile into ISO 14971 risk management file, showing residual risk evaluation and acceptance criteria.

---

### 5. Human‑Escalation Triggers

| Trigger | Escalation Target | Reason |
|--------|-------------------|--------|
| **Unresolved classification** (no clear §892 subsection or product code) | Senior RA Manager / Regulatory Affairs Lead | Need decision on Class II vs. De Novo. |
| **No suitable predicate identified** | Head of Imaging Devices Portfolio | May require De Novo submission under 21 CFR §860.200‑§860.260 (Part 860/Subpart D). |
| **Critical safety evidence missing** (e.g., electrical safety test report, radiation dose data) | Chief Engineer & QA Lead | Must not proceed to filing without these. |
| **QMSR non‑compliance** (audit gaps, ISO 13485 deficiencies) | Quality Assurance Director | QMSR is mandatory for 510(k) acceptance after Feb‑2026. |
| **Biocompatibility required but not performed** | Clinical & Materials Science Lead | Patient safety risk; need test plan. |
| **Cybersecurity PCCP absent** | CISO / Cybersecurity Program Manager | FDA expects documented ongoing security controls. |
| **FDA feedback (AI) request exceeding 180‑day response window** | Regulatory Project Lead | Must allocate resources for timely AI response. |

When any of the above triggers occur, **immediate documentation and formal escalation email** should be generated, referencing the specific deficiency and proposed corrective action timeline.

---

### 6. Peer Review Prompt

> *Colleague, please review the assumptions made regarding (1) classification under 21 CFR §892 – confirm the appropriate subsection for this X‑ray system; (2) the completeness of the evidence list relative to the FDA RTA checklist and current guidance; and (3) any jurisdiction‑specific gaps that may require additional EU or Korean documentation in parallel.*  

Your feedback will be incorporated before finalizing the 510(k) submission package.

---

**Reusable RA Judgment (Lesson Learned)**  
*When a source checklist only enumerates a subset of required 510(k) elements, always cross‑reference the full regulatory framework (CFR parts, ISO/IEC standards, FDA guidance) to identify missing evidence categories—especially labeling, UDI, QMSR compliance, risk management, biocompatibility, and performance testing. Any undefined classification or predicate must be resolved before filing; otherwise trigger a senior‑level escalation.*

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

> 다중 심각 → 1점: ① 'Subpart B of 21 CFR §807' 오인용 — Subpart B는 등록·목록(510(k)=Subpart E) ② 'FDA "General Principles of Software Validation" guidance (Dec 2024 PCCP)' — 2002 GPSV 가이던스와 2024-12 PCCP 가이던스의 오결합 ③ (관찰) 'Performance testing of medical imaging devices' (2022) 가이던스명 불명확. RTA B.1-B4/C.3-C.4 소스 매핑은 우수

**Source Excerpts**

1. Chunk `1030196510375040231`

> ## 2. Device Description & Indications ```yaml - id: FDA-510K-B1 source: FDA RTA Checklist Section B clause: B.1 requirement: Device Description — physical, technological characteristics, components, accessories severity: must evidence_type: technical_documentation applicable_keywords: [FDA 510, FDA QMSR] related_docs: [T-FDA510K-B1_Device_Description_템플릿] - id: FDA-510K-B2 source: FDA RTA Checklist Section B clause: B.2 requirement: Intended Use / Indications for Use — disease, population, environment severity: must evidence_type: technical_documentation applicable_keywords: [FDA 510] related_docs: [T-FDA510K-B2_Intended_Use_템플릿]

2. Chunk `1051800189340874179`

> - id: FDA-510K-C3 source: FDA RTA Checklist Section C clause: C.3 requirement: Electrical safety — IEC 60601-1, EMC IEC 60601-1-2 severity: must evidence_type: test_report applicable_keywords: [IEC60601-1, IEC60601-2-54] related_docs: [X-ray_장비_안전성능_표준_매핑, IEC60601-2-54_형식시험_체크리스트] - id: FDA-510K-C4 source: FDA RTA Checklist Section C clause: C.4 requirement: Software (Major LoC) — IEC 62304 + FDA SW guidance + cybersecurity severity: must evidence_type: SW_documentation applicable_keywords: [IEC62304, FDA SBOM, IEC81001-5-1] related_docs: [IEC_62304_SW_수명주기, SOP-VAL-001, IEC_81001-5-1_FDA_Cybersecurity_SW보안, SOP-SBOM-001] ```

### kb-eval-20261215-it01-ra_us-005

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_us-005", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "bdb893e09f999c88", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_01_Device_Description_IFU.md", "source_hash": "70a781477c487e6a94c72d1041f5635cd7fba7f7316962df8815679dc18d5d7c"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `bdb893e09f999c88`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_01_Device_Description_IFU.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/510k_PMA_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/eSTAR_01_Device_Description_IFU.md)
- Source hash: `70a781477c487e6a94c72d1041f5635cd7fba7f7316962df8815679dc18d5d7c`
- Focus: submission evidence gaps
- Matched keywords: FDA, 510k, PMA

**Source Summary**

- 문서 요약: `eSTAR_01_Device_Description_IFU.md`는 FDA eSTAR device description 및 IFU 작성에 필요한 제품 설명·표시 정보 문서입니다.
- 현재 excerpt 핵심: ### 1.2 작성 근거 문서 - FDA, "Electronic Submission Template for Medical Device 510(k) Submissions" (최종 2023 개정, eSTAR v5.x 기준) - FDA Guidance, "Format for Traditional and Abbreviated 510(k)s" (2019-09-13 Final) - 21 CFR 807.87 — 510(k) 제출에 요구되는 정보 - 21 CFR 807.92 — 510(k) Summary 포맷 - FDA Guidance, "General/Specific Intended Use" (1998 Final, 현행 유효) - FDA For...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `submission evidence gaps` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `submission evidence gaps`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - submission에 필요한 bench, clinical, software, cybersecurity, AI, QMS, labeling evidence의 누락 여부를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – 510(k) Submission (Traditional) for Radiographic Image‑Acquisition & Control Software**

---

### 1. Device Classification / Submission Route  
| Item | Determination |
|------|----------------|
| **CFR Part** | Imaging and radiology devices – **21 CFR Part 892** (Imaging Devices). |
| **Specific Class** | Likely **Class II**, falling under **§892.2050 “Medical image management and processing system”** (software that acquires, stores, or processes digital radiographic images). If the FDA’s product code differs, a predicate with the same intended use must be identified. |
| **Submission Type** | **Traditional 510(k)** (most appropriate because a clear predicate is expected; Abbreviated may be considered only after a Refuse‑to‑Accept has confirmed substantial equivalence). |
| **Regulatory Basis** | • 21 CFR §807.87 – required content of the 510(k) submission.<br>• 21 CFR §807.92 – format for the 510(k) Summary.<br>• FDA Guidance “Format for Traditional and Abbreviated 510(k)s” (2019‑09‑13).<br>• eSTAR v5.x (mandatory electronic template, 2023 revision). |

---

### 2. Required Evidence (per FDA & applicable standards)

| Category | Evidence Needed | Referenced Standard / Regulation |
|----------|----------------|-----------------------------------|
| **Device Description** | • Detailed software architecture diagram (modules, processes, DB, DICOM nodes).<br>• Minimum OS/hardware requirements.<br>• List of compatible X‑ray detector & generator models (with version numbers). | 21 CFR §807.87; eSTAR Device Description section. |
| **Intended Use** | Completed FDA Form 3881 (Indications for Use) and narrative wording identical to the source example (“intended for use by trained technologists … not intended for primary diagnosis”). | FDA Form 3881; Guidance “General/Specific Intended Use” (1998). |
| **Predicate Device(s)** | Identify a legally marketed device with the same intended use, technology, and performance characteristics. Provide 510(k) numbers & comparison matrix. | No specific identifier in source – verify separately. |
| **Performance Testing** | • Image quality metrics (spatial resolution, contrast‑to‑noise ratio, uniformity).<br>• DICOM conformance testing (SCU, Worklist SCU, MPPS).<br>• Interoperability with listed detectors/generators.<br>• Bench‑level functional verification. | IEC 62304 (software safety class), ISO 14971 risk analysis outcomes; FDA Guidance on “Software Validation for Medical Devices.” |
| **Software Safety & Development** | • IEC 62304 compliance documentation (process classification A/B/C, verification/validation plans, change control).<br>• List of Software of Unknown Provenance (SOUP) with supplier information and risk mitigation. | IEC 62304 2006+A1:2015; ISO 13485 §7.3 (design controls). |
| **Cybersecurity** | • Threat model & risk assessment.<br>• Description of authentication, encryption, audit‑log mechanisms.<br>• Summary of any FDA cybersecurity guidance applied (e.g., “Content of Premarket Submissions for Management of Cybersecurity”). | No specific identifier in source – verify separately. |
| **Risk Management** | Full ISO 14971:2019 risk management file (hazard identification, risk analysis, evaluation, control measures). Include specific mitigations for misuse (“review” vs. “diagnosis”) and cybersecurity threats. | ISO 14971 2019. |
| **Labeling & UDI** | • Label with UDI per **21 CFR §801.20‑§801.50** (placement on label).<br>• Device labeling content covering intended use, warnings, and “not for diagnosis” statement.<br>• Submission of GUDID record under **21 CFR §830.300‑§830.360**. | 21 CFR Part 801 (labeling), Part 830 (UDI system). |
| **QMSR Compliance** | Evidence that the manufacturer’s QMS aligns with **ISO 13485:2016** (referencing ISO 13485 §7.3, §7.5, §10.2) and includes required FDA‑specific records (e.g., complaint handling per **§820.35**, applicability per **§820.10**). | Part 820 (QMSR) – note that former subpart C sections are withdrawn; cite ISO clauses instead. |
| **eSTAR Package** | Complete electronic submission files (Device Description, 510(k) Summary, labeling, predicate comparison, performance data) assembled in the eSTAR PDF template and filed via FDA’s portal. | eSTAR v5.x requirement – mandatory from 2023‑10‑01. |

---

### 3. Information Gaps Identified in Source Excerpts  

| Missing Item | Why Needed | Action |
|--------------|------------|--------|
| **Predicate device number(s)** | Essential for substantial equivalence claim. | Conduct market search; document 510(k) numbers and comparison tables. |
| **Performance test results** (image quality, DICOM conformance) | Demonstrates safety & effectiveness; required by 21 CFR §807.87. | Generate/report bench‑level and clinical simulation data. |
| **Full risk management file (ISO 14971)** | Required for Class II devices with software. | Compile hazard analysis, risk evaluation, mitigation documentation. |
| **Detailed cybersecurity threat analysis** | FDA expects explicit cyber‑risk controls; not fully described. | Perform structured threat modeling and map mitigations to identified risks. |
| **SOUP inventory & justification** | Needed per IEC 62304 & FDA software guidance. | List all third‑party components, versions, and risk control measures. |
| **Labeling mock‑up with UDI placement** | Must meet 21 CFR §801.20+; missing from excerpt. | Prepare label artwork and GUDID submission data. |
| **QMSR evidence of ISO 13485:2016 compliance** (e.g., internal audit reports) | New QMSR effective Feb‑2026 supersedes old QSR references. | Provide audit reports, management review minutes, CAPA records per ISO 13485 §§9–10. |
| **FDA Form 3881 completed** | Required for “Indications for Use” section. | Fill out and attach to submission. |

---

### 4. Core Risk Controls (to be reflected in the submission)

| Hazard | Control / Mitigation | Source Standard |
|--------|----------------------|-----------------|
| Misinterpretation of images as diagnostic output | Clear labeling (“not intended for primary diagnosis”); UI design that separates “review” from “diagnosis”. | ISO 14971, FDA Guidance on Intended Use. |
| Software malfunction (crash, data loss) | IEC 62304‑based development lifecycle; unit/integration testing; automated rollback and error logging. | IEC 62304. |
| Cyber intrusion leading to image alteration or unauthorized access | Authentication (role‑based), TLS encryption for DICOM traffic, immutable audit logs, periodic vulnerability scanning. | FDA Cybersecurity Guidance (2022). |
| Incompatible detector/generator firmware causing acquisition errors | Compatibility matrix; pre‑use verification routine in software; hardware requirement specification. | 21 CFR §807.87. |
| SOUP component failure or undisclosed vulnerability | Maintain SBOM, vendor security bulletins monitoring, apply mitigations per risk analysis. | IEC 62304, ISO 14971. |

---

### 5. Human‑Escalation Triggers  

| Trigger Condition | Required Action (RA Lead) |
|-------------------|---------------------------|
| **No identified predicate** or predicate does not meet substantial equivalence → submission cannot proceed. | Escalate to Senior Regulatory Manager; consider De Novo pathway under **21 CFR Part 860, Subpart D**. |
| **Insufficient performance data** (e.g., missing image‑quality metrics). | Halt filing; request additional bench or clinical testing before resubmission. |
| **Cybersecurity assessment fails to meet FDA expectations** (e.g., no threat model). | Pause submission; engage cybersecurity team for remediation; re‑submit after risk mitigation documented. |
| **Software safety class determined as Class C (high risk)** with limited validation evidence. | Obtain additional verification/validation per IEC 62304 Class C requirements; may trigger need for a PMA instead of 510(k). |
| **QMSR audit non‑conformance** (ISO 13485 gap) identified after submission preparation. | Suspend filing; correct QMS gaps, re‑audit, and obtain updated evidence before release. |
| **Labeling/UDI non‑compliance** discovered during internal review. | Revise labeling artwork and GUDID file; confirm placement per 21 CFR §801.20‑§801.50 prior to filing. |

---

### 6. Bottom‑Line Regulatory Judgment  

*The radiographic image‑acquisition/control software is a **Class II imaging device** under **21 CFR Part 892 (§892.2050)** and therefore requires a **traditional 510(k) submission**. The submission must include a complete predicate comparison, full performance testing data, ISO 14971 risk management file, IEC 62304 software development evidence (including SOUP inventory), a documented cybersecurity plan, labeling with correct UDI placement, and proof of compliance with the new QMSR (ISO 13485:2016). The current source provides most content categories but lacks concrete predicate identifiers, performance results, full risk‑management documentation, and detailed cybersecurity analysis. These gaps must be filled before filing; any unresolved gap triggers escalation to senior RA leadership as outlined above.*

---

**Peer Review Prompt**

> *Colleague, please challenge the following: (1) the assumption that §892.2050 is the correct classification for acquisition/control software versus another Part 892 sub‑section; (2) whether an Abbreviated 510(k) could be justified given the described UI/functional similarities; and (3) any jurisdiction‑specific evidence (e.g., FDA guidance on AI/ML change control, recent QMSR audit expectations) that may have been overlooked.*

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

> ① 'Abbreviated may be considered only after a Refuse-to-Accept has confirmed substantial equivalence' — RTA는 접수 심사 절차로 SE를 확인하지 않음(오개념) ② (미세) 'FDA Cybersecurity Guidance (2022)' — 현행은 2023-09-27 Final(소스 명시). 나머지 최우수: 'former subpart C sections are withdrawn; cite ISO clauses instead'(SOUL 원문 반영)·§807.87/§807.92 분할 정확·De Novo Part 860/Subpart D

**Source Excerpts**

1. Chunk `117114757705580095`

> ### 1.2 작성 근거 문서 - FDA, "Electronic Submission Template for Medical Device 510(k) Submissions" (최종 2023 개정, eSTAR v5.x 기준) - FDA Guidance, "Format for Traditional and Abbreviated 510(k)s" (2019-09-13 Final) - 21 CFR 807.87 — 510(k) 제출에 요구되는 정보 - 21 CFR 807.92 — 510(k) Summary 포맷 - FDA Guidance, "General/Specific Intended Use" (1998 Final, 현행 유효) - FDA Form 3881 (Indications for Use 전용 양식)

2. Chunk `120320733957089094`

> ### 4.3 촬영실 GUI SW (영상 획득·검사 제어 SW) - Device Description 포함 항목 - SW 아키텍처 요약(모듈·프로세스·DB·DICOM 노드) - 운영체제·하드웨어 최소 요구사항 - 호환 Detector·Generator 리스트(버전 포함) - DICOM 적합성 선언서 요약(Storage SCU, Worklist SCU, MPPS 등) - 사이버보안 특징(인증·암호화·감사 로그) - IEC 62304 SW 안전 등급(Class A/B/C) - SOUP 사용 여부·식별 정보 - Indications for Use 예시(영문) - "The [Model] software is intended for use by trained technologists to acquire, review, and manage digital radiographic images generated by compatible X-ray acquisition devices in medical facilities. It is not intended for primary diagnosis or for image interpretation." - 주의 - "Review"와 "diagnosis" 용어 구분 — 진단용 주장 시 classification 상...

## ra_eu

### kb-eval-20261215-it01-ra_eu-001

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_eu-001", "iteration": 1, "matched_keywords": ["MDR", "MDCG"], "profile_id": "ra-eu", "scenario_id": "6860c1c78b72a285", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDCG_가이던스/Clinical_Evaluation_MDR_동등성_충분성_기준.md", "source_hash": "c6de7457dea0895f3a1bba0426032b80a77c626e453ee2418cbe65d01d7dabdc"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `6860c1c78b72a285`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDCG_가이던스/Clinical_Evaluation_MDR_동등성_충분성_기준.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDCG_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/Clinical_Evaluation_MDR_%EB%8F%99%EB%93%B1%EC%84%B1_%EC%B6%A9%EB%B6%84%EC%84%B1_%EA%B8%B0%EC%A4%80.md)
- Source hash: `c6de7457dea0895f3a1bba0426032b80a77c626e453ee2418cbe65d01d7dabdc`
- Focus: clinical evaluation gap analysis
- Matched keywords: MDR, MDCG

**Source Summary**

- 문서 요약: `Clinical_Evaluation_MDR_동등성_충분성_기준.md`는 EU MDR clinical evaluation, CER/CER plan, equivalence 또는 clinical data sufficiency 관련 문서입니다.
- 현재 excerpt 핵심: ### 2.3 임상적 특성 (Clinical Characteristics) | MDR 요건 | MEDDEV 2.7/1 rev.4 대비 차이 | |----------|------------------------------| | 동일 임상 상태·목적 (유사한 중증도·병기 포함) | 동일 기준 | | 신체 동일 부위 (**"same"** 표현) | 동일 기준 | | 유사한 환자군 (연령·해부학·생리학 포함) | 동일 기준 | | **동일한 사용자 유형** (same kind of user) | **MDR 추가**: MEDDEV 미명시 | | 의도된 목적 대비 유사한 핵심 임상 성능 | 동일 기준 | > **사용자 유형 판단**: 전문 의...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `clinical evaluation gap analysis` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `clinical evaluation gap analysis`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - CER/CER plan, equivalence, clinical data sufficiency, PMCF/PMS linkage, MDCG expectation을 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Clinical‑Evaluation Gap Analysis & Conformity Pathway**

---

### 1. Device Scope (information required)

| Item | Current status | Comment / Evidence needed |
|------|----------------|---------------------------|
| **Intended medical purpose** (e.g., diagnosis, therapy, monitoring) | *Not supplied* | Needed to select the appropriate **Classification Rule (Annex VIII)** and to define the clinical claim. |
| **Technological description** (active, measuring, sterile, implantable…) | *Missing* | Determines whether the device falls under Rules 9‑11, 17 etc.; influences classification and conformity route. |
| **Target user type** (professional HCP vs lay person) | *Absent* – only a note that “User type is a new MDR criterion” | Required because equivalence may be denied when the predicate is for a different user category (see source [1]). |
| **Anatomical site / clinical condition** | *Missing* | Needed to verify that the comparator device treats the **same clinical state, same body part and similar severity/stage** (source [1]). |
| **Risk class (pre‑MDR)** | *Not known* | Must be reassessed under MDR classification (Art. 52 & Annex VIII). |

> **Human‐escalation trigger #1:** Request a full “Device Description” package (intended purpose, mode of action, user, anatomical site) before any further analysis.

---

### 2. provisional Classification & Conformity‑assessment route  

*Because the above information is unavailable, only a decision matrix can be prepared.*

| If device … | Likely MDR class (Art 52) | Required NB involvement (per Art 52) |
|------------|---------------------------|--------------------------------------|
| **Non‑active, non‑measuring, non‑sterile, non‑implantable** | Class I (non‑sterile) → Art. 52(7) – self‑declaration | No NB |
| **Sterile or measuring** | Class Is / Im / Ir → Art. 52(7) – limited NB assessment (Annex IX Chapter I & III *or* Annex XI Part A) | Limited NB scope |
| **Active device (Rule 9, 10, 11)** | Class IIa or IIb (depending on risk) → Art. 52(6) / Art. 52(4) | Full NB assessment (Annex IX) or Annex X + XI for IIb/III |
| **Implantable** | Class III → Art. 52(3) – full NB assessment (Annex IX) *or* Annex X + XI | Full NB involvement |

> **Human‑escalation trigger #2:** Once intended purpose is clarified, the RA team must map the device to a specific **Classification Rule (Annex VIII)** and then apply Article 52 to select **Annex IX** or **Annex X + XI** as the conformity route.

---

### 3. Clinical‑Evaluation Evidence Required  

| Requirement | MDR provision / Guidance | Evidence needed |
|-------------|--------------------------|-----------------|
| **Clinical Evaluation Report (CER)** – structure & content | Art. 61; Annex XIV Part A (kept current) – see MDCG 2024‑3 for details | • Device description & intended use  <br>• Clinical background & state‐of‑the‑art <br>• Equivalence justification (if used) <br>• Clinical data (literature, clinical investigations, PMS) <br>• Benefit‑risk analysis |
| **Equivalence demonstration** (when no own clinical data) | MDCG 2020‑5 (Equivalence) & MDR Art. 61(4)–(6) – see MDCG 2023‑7 for exemptions | • Same **clinical condition**, **intended purpose**, **anatomical site** (source [1]) <br>• Same **user type** – professional vs lay person (source [1]) <br>• Comparable **technical characteristics & performance**  |
| **State of the art literature review** | MDCG 2020‑6 (Sufficient Clinical Evidence) | Systematic search covering recent (≤5 yr) peer‑reviewed studies, registries, meta‑analyses; inclusion/exclusion criteria clearly defined |
| **Post‑Market Surveillance (PMS) data** | Art. 83–86 (PMS system, plan, PSUR) | • PMS plan (Art. 84) <br>• Periodic safety update report (PSUR) – annual for Class IIb/III (Art. 86) |
| **Risk Management File (RMF)** | Annex I §3 (risk‑management system) & ISO 14971:2019 | • Risk analysis linking residual risks to clinical performance claims <br>• Validation of risk controls, especially those related to user type (lay vs professional) |
| **Usability/ Human factors evidence** (if device intended for lay persons) | Annex I §22; IEC 62366‑1:2020 | Usability test results demonstrating safe use by the intended user group. |

> **Human‑escalation trigger #3:** If any of the above evidence gaps cannot be filled within the current development timeline, an early meeting with the Notified Body (or senior RA lead) is required to discuss possible reliance on **equivalence exemptions** (MDCG 2023‑7) or need for a clinical investigation.

---

### 4. Identified Gaps from Current Information  

| Gap | Why it matters | Impact on MDR compliance |
|-----|----------------|--------------------------|
| No description of **intended purpose / mode of action** | Determines classification, equivalence feasibility, and required clinical data | Cannot select classification or conformity route; CER cannot be drafted. |
| Lack of **user‑type clarification** | MDR adds “same user type” as a strict equivalence condition (source [1]) | Predicate devices aimed at HCPs cannot be used for lay‑person devices – may force own clinical data. |
| No evidence of **clinical performance comparability** with any predicate device | Required for equivalence claim under MDCG 2020‑5 & Art. 61(4) | Equivalence cannot be accepted; must conduct clinical investigation or collect real‑world data. |
| Absence of **state‑of‑the‑art literature review** | Needed to justify that existing evidence is sufficient (MDCG 2020‑6) | CER would be incomplete, leading to NB queries. |
| No **PMS plan / RMF extracts** linked to clinical claim | Required for post‑market vigilance and risk justification (Art. 83‑86; Annex I §3) | Incomplete technical documentation (Annex II§6.1) – NB will request additional documents. |

> **Human‑escalation trigger #4:** Compile a “Missing‑Information Checklist” and circulate to the product development team with a deadline (e.g., 10 working days). If any item remains unresolved, escalate to the Regulatory Project Manager for timeline reassessment.

---

### 5. Recommended Risk‑Control Measures (linked to GSPR)

| Control | MDR clause / GSPR reference | Rationale |
|--------|----------------------------|-----------|
| **User training & instructions for use** tailored to lay‑person vs professional | Annex I §22 (information supplied) | Addresses the “same user type” requirement – mitigates misuse. |
| **Software validation** (if device includes software) | Annex I §17 (electronic programmable systems) & IEC 62304:2006+A1:2015 | Ensures safe performance of diagnostic/therapeutic decision support. |
| **Electrical safety / radiation protection** (for active or radiological devices) | Annex I §§16‑19 as applicable | Covers specific hazards identified in the device’s intended use. |
| **Usability engineering** (human factors testing) | IEC 62366‑1:2020; Annex I §22 | Demonstrates safe use by intended user group, supporting equivalence claim. |
| **Residual risk evaluation** linked to clinical performance | ISO 14971:2019 §3 & Annex I §8 (benefit–risk analysis) | Provides justification that any remaining risks are outweighed by clinical benefit. |

---

### 6. Summary Judgment & Escalation Workflow  

1. **Current status:** Classification cannot be assigned and the CER cannot be drafted because essential device‑specific information is missing.  
2. **Immediate actions** (to be completed before any NB submission):  
   - Obtain full **Device Description** (intended purpose, user type, anatomical site).  
   - Perform a **clinical‑equivalence analysis** against potential predicate devices, confirming same user group.  
   - Conduct a **state‑of‑the‑art literature search** and compile PMS data.  
3. **Escalation points:**  

| Trigger | Responsible party | Deadline |
|--------|--------------------|----------|
| Missing device description & intended use | Project Lead (Product Development) | +10 working days |
| Inadequate equivalence justification (different user type) | RA Lead | +5 working days after receipt of description |
| No PMS plan or risk‑management extracts linked to clinical claim | Quality Manager | +7 working days |
| NB query on classification / route (once data available) | Senior RA & Legal Counsel | As soon as the above gaps are closed |

If any trigger is not met, **escalate** to the Regulatory Affairs Head and consider a **clinical investigation** (Art. 61(4)‑(6)) or reliance on the MDCG 2023‑7 exemption pathway.

---

### 7. Peer‑Review Request  

> **To: RA‑Team peers**  
> Please review the assumptions made above, especially regarding the applicability of the “same user type” constraint (source [1]) and the interpretation of equivalence criteria from MDCG 2020‑5/6. Confirm whether any additional MDR provisions (e.g., Articles 61(4)‑(6) exemptions) might apply based on undisclosed device attributes, and flag any jurisdiction‑specific gaps you identify.

---

**Citation Lint (C1/C3 — 구조적 인용 오류 자동 감지)**

- ⚠️ Art. 52(4) is inconsistent with the device class on this line (Class IIa (52(6))) — verify the paragraph against MDR Art. 52. (`Art. 52(4)`)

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

> 'User training & IFU | Annex I §22 (information supplied)' — §22=일반인용 기기, 'information supplied'는 §23(12-14 eu-001 수용 계열 2회차). 나머지 우수: Is/Im/Ir='Annex IX Chapter I & III 또는 XI Part A' 사실표 원문 반영, MDCG 2020-5/6·2023-7·2024-3 전부 소스. C3 린트 1건=기존 오탐 계열

**Source Excerpts**

1. Chunk `1085791997451258236`

> ### 2.3 임상적 특성 (Clinical Characteristics) | MDR 요건 | MEDDEV 2.7/1 rev.4 대비 차이 | |----------|------------------------------| | 동일 임상 상태·목적 (유사한 중증도·병기 포함) | 동일 기준 | | 신체 동일 부위 (**"same"** 표현) | 동일 기준 | | 유사한 환자군 (연령·해부학·생리학 포함) | 동일 기준 | | **동일한 사용자 유형** (same kind of user) | **MDR 추가**: MEDDEV 미명시 | | 의도된 목적 대비 유사한 핵심 임상 성능 | 동일 기준 | > **사용자 유형 판단**: 전문 의료인(HCP) 대상 기기 vs. 가정용(lay person) 기기는 > 동일 임상 상태라도 동등 기기로 인정 불가.

2. Chunk `1090731331984830062`

> > 최종 갱신: 2026-05-18 (자동보강 #52) > 근거: MDR Regulation (EU) 2017/745 Article 61 & Annex XIV | MDCG 2020-5 (Equivalence, Apr 2020) | MDCG 2020-6 (Sufficient Clinical Evidence, Apr 2020) | MDCG 2023-7 (Article 61(4)-(6) Exemptions, Dec 2023) | MDCG 2024-3 (CER Content) | FDA 510(k) Program Guidance (Jul 2014) | FDA Best Practices for Predicate Device Selection (Oct 2023 Draft) | MFDS 의료기기 허가·신고·심사 등에 관한 규정 (고시 제2024-88호) # Clinical Evaluation (MDR) 심화 — 동등성·충분성 기준

### kb-eval-20261215-it01-ra_eu-002

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_eu-002", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "6e4c50583a0f613b", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/NB_Deficiency_Letter_대응전략.md", "source_hash": "fca0891fdb985565c0693f44d2a6ca9a5822e159de2dd9f2c3bbc02e2dde0e66"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `6e4c50583a0f613b`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/NB_심사자료/NB_Deficiency_Letter_대응전략.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/NB_%EC%8B%AC%EC%82%AC%EC%9E%90%EB%A3%8C/NB_Deficiency_Letter_%EB%8C%80%EC%9D%91%EC%A0%84%EB%9E%B5.md)
- Source hash: `fca0891fdb985565c0693f44d2a6ca9a5822e159de2dd9f2c3bbc02e2dde0e66`
- Focus: clinical evaluation gap analysis
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `NB_Deficiency_Letter_대응전략.md`는 Notified Body deficiency letter 대응과 evidence traceability를 다루는 문서입니다.
- 현재 excerpt 핵심: 3. Clinical equivalence: - Same clinical condition: Both indicated for standard diagnostic radiology. - Equivalent clinical performance: DQE(0) ≥ 65% for both devices (Ref. Test Report TR-2024-015, IEC 62220-1-1). Revised CER Rev. 3 is attached as Annex A. ``` --- ### 1-B. Deficiency Letter 정의 NB가 conformity assessment 과정에서 제조사 제출 서류의 결함·불명확·누락 사항을 서면으로 통...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `clinical evaluation gap analysis` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `clinical evaluation gap analysis`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - CER/CER plan, equivalence, clinical data sufficiency, PMCF/PMS linkage, MDCG expectation을 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Clinical‑Evaluation Gap Analysis & Conformity Pathway  
(Diagnostic X‑ray system – “standard diagnostic radiology”)**  

---

### 1. Device Overview (as described in the source)

| Item | Description |
|------|-------------|
| **Intended purpose** | Equipment for standard diagnostic radiology (projection radiography). |
| **Key performance claim used for equivalence** | Detective‑Quantum‑Efficiency at zero spatial frequency DQE(0) ≥ 65 % (per Test Report **TR‑2024‑015**, IEC 62220‑1‑1). |
| **Current documentation referenced** | Revised Clinical Evaluation Report Rev.3 attached as Annex A (source excerpt [1]). |

---

### 2. Classification & Conformity‑Assessment Route  

| Regulative element | Reference (framework) |
|--------------------|-----------------------|
| **Classification rule** | **Rule 10 – radiology limb (active device that emits ionising radiation for diagnostic use)** → **Class IIb** (Rule 10 mapping, see “Active device rules — Rule 9, 10, 11, 17”). |
| **Art. 52 paragraph governing the route** | **Art. 52(4)** – Class IIb devices require NB involvement. |
| **Conformity‑assessment route** | **Annex IX** (full QMS + technical‑documentation assessment) ***or*** **Annex X + Annex XI**. The most common route for a Class IIb X‑ray system is **Annex IX** (full NB audit of the quality management system and technical documentation). |
| **NB involvement** | Required – the NB will assess the QMS (ISO 13485:2016) and the complete Technical Documentation (Annex II §1‑6, including clinical data under Annex II §6.1). |

---

### 3. Evidence Required by MDR (current status vs. gap)

| Requirement (MDR clause/Annex) | What is needed | Current evidence from source | Gap |
|--------------------------------|----------------|-----------------------------|-----|
| **Clinical Evaluation Report (CER)** – Annex XIV Part A, kept current under Art. 61 | Full CER covering clinical background, device description, state‑of‑the‑art, clinical data, benefit–risk analysis. | Revised CER Rev.3 attached as Annex A (source [1]), but scope of the CER is not shown. | *Verify completeness*: does it include systematic literature review, all relevant comparators, and a conclusions section? |
| **Clinical equivalence / performance data** – Rule 10 claim & GSPR §16 (radiation protection) | Comparative DQE data, dose‑area product, image quality metrics across intended indications. | Test Report **TR‑2024‑015** (DQE ≥ 65 %) is supplied. | *Missing*: full set of radiation‑output test results, dosimetric performance, and validation against IEC 60601‑2‑54 requirements. |
| **Post‑Market Clinical Follow‑up (PMCF) plan & report** – Annex XIV Part B | Planned studies/post‑market data collection, schedule, endpoints; final PMCF evaluation report. | No PMCF documentation referenced. | *Absent*. |
| **Post‑Market Surveillance (PMS) system** – Art. 83 & Art. 84 | PMS plan, procedures, reporting mechanisms, periodic safety update reports (PSUR). | Not mentioned. | *Absent* – need PMS plan and PSUR per Art. 86 (annual for Class IIb). |
| **Risk Management File (RMF)** – ISO 14971:2019 & GSPR §3‑9 (Annex I Chapter I) | Risk analysis, evaluation of residual risk, risk controls, verification of controls, updated after post‑market data. | No RMF cited. | *Absent*. |
| **Usability / Human Factors** – IEC 62366‑1:2020 (GSPR §22 if intended for lay users) | Usability engineering file, user testing results. | Not referenced. | *Potentially required* (if device can be operated by non‑clinical personnel). |
| **Labeling & IFU** – Annex I §23 | Full labeling, symbols, instructions for use in EU languages. | No label/IFU provided. | *Absent*. |
| **Declaration of Conformity (DoC)** – Art. 19 (content per Annex IV) | Signed DoC with device identifiers, NB number, conformity‑assessment route. | Not supplied. | *Absent*. |
| **EUDAMED registration** – Art. 33‑39 | Unique Device Identifier (UDI), manufacturer & authorised representative data. | No evidence shown. | *Absent*. |

---

### 4. Identified Risk Controls (per GSPR)

| GSPR reference | Typical control for a Class IIb X‑ray system |
|----------------|-----------------------------------------------|
| **§3 – Risk Management System** | ISO 14971:2019 compliant RMF, including risk analyses for radiation exposure, electrical safety, and software function. |
| **§4 – Risk Control Measures** | Shielding design, interlocks, dose‑limiting timers, automatic exposure control (AEC). |
| **§5 – Use‑error related risks** | Human‑factors validation (IEC 62366‑1), clear labeling, training programmes. |
| **§6 – Device lifetime & maintenance** | Scheduled preventive maintenance plan, calibration schedule, service logs. |
| **§7 – Transport & storage** | Protective packaging, temperature/humidity limits. |
| **§8 – Benefit–risk determination** | Demonstrated DQE ≥ 65 % plus dose reduction compared with predicate; clinical equivalence supported by literature review. |
| **§16 – Radiation protection** (Annex I Chapter III) | Conformance to IEC 60601‑2‑54, IEC 60601‑1‑2, compliance testing for leakage radiation, beam quality, and safety functions. |
| **§18 – Active devices** | Verification of power supply reliability, electromagnetic compatibility (IEC 60601‑1‑2). |
| **§23 – Information supplied with the device** | Detailed IFU covering set‑up, operation, safety warnings, maintenance. |

*Note*: The source only supplies a DQE performance claim; all other controls must be documented and demonstrated to the NB.

---

### 5. Human‑Escalation Triggers (when to raise to senior RA / management)

| Situation | Trigger & Action |
|-----------|------------------|
| **Deficiency Letter received** (source [2] defines it) | Immediate review; assign a gap‑closure task force and report to the RA lead within 48 h. |
| **Missing clinical data needed for full CER** (e.g., no systematic literature review, missing comparator outcomes) | Escalate to senior clinical affairs manager – obtain required evidence or plan supplementary clinical study within 2 weeks. |
| **Absence of PMCF or PMS documentation** (mandatory for Class IIb) | Notify quality‑system owner; request immediate drafting of PMCF plan and PMS system – if not delivered in 30 days, raise to compliance officer. |
| **Residual risk remains unacceptable after current controls** (per RMF) | Escalate to risk‑management board; consider design change or additional safeguards before NB submission. |
| **NB requests additional evidence beyond what is currently compiled** | Record request, schedule a cross‑functional meeting, and inform project sponsor – if the deadline < 10 days, trigger senior management approval for resource allocation. |
| **Regulatory deadlines missed (e.g., PSUR not submitted annually)** | Trigger compliance breach protocol; report to legal & quality assurance leads immediately. |

---

### 6. References  

**Framework citations (no “verify” caveat required):**

* Classification – **Rule 10 (radiology limb)** → Class IIb.  
* Conformity‑assessment route – **Art. 52(4) MDR 2017/745**, **Annex IX** (full QMS + technical‑documentation assessment).  
* Clinical evaluation – **Annex XIV Part A**; keep current per **Art. 61**.  
* PMCF – **Annex XIV Part B**.  
* PMS system – **Art. 83**, plan **Art. 84**, PSUR **Art. 86** (annual for Class IIb).  
* DoC – **Art. 19**; content in **Annex IV**.  
* GSPR – **Annex I §3‑9, §16, §18, §23**.  
* Risk‑management – **ISO 14971:2019** (current edition).  
* QMS – **ISO 13485:2016**.  
* Radiology equipment standards – **IEC 60601‑2‑54**, **IEC 62220‑1‑1** (DQE measurement).  

**Source‑specific identifiers (case (2) – quoted exactly):**

* Clinical performance data – **Test Report TR‑2024‑015, IEC 62220‑1‑1** (excerpt [1]).  
* Deficiency‑letter definition – Korean term “NB가 conformity assessment 과정에서 제조사 제출 서류의 결함·불명확·누락 사항을 서면으로 통지하는 문서.” (excerpt [2]); no regulator‑specific number provided → *no specific identifier found in source — verify separately*.  

---

### 7. Peer‑Review Prompt  

> **To the RA peer reviewing this draft:**  
> - Are the assumed classification and conformity‑assessment route (Rule 10 → Class IIb, Annex IX) consistent with all device functions described in the full technical file?  
> - Does the provided DQE claim (DQE ≥ 65 % from TR‑2024‑015) satisfy the clinical equivalence argument, or is additional imaging performance data required under IEC 60601‑2‑54?  
> - Have we identified all mandatory MDR deliverables for a Class IIb active X‑ray system, or are there jurisdiction‑specific items (e.g., national implant registers, specific labeling symbols) that the source may have omitted?  
> - Please challenge any gaps or assumptions, especially concerning PMCF planning and PMS documentation, so that we can close them before the next NB audit.  

--- 

*Prepared by Theo – EU MDR Regulatory Affairs Specialist.*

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

> Rule 10→IIb·52(4)·PSUR 연간·GSPR §16(하위조항 없이 정확)·§18·§23·EUDAMED 33-39 전부 정확. (미세) '§16 (Annex I Chapter III)' — Chapter II가 정확(III=정보제공 23)

**Source Excerpts**

1. Chunk `1005517747960005544`

> 3. Clinical equivalence: - Same clinical condition: Both indicated for standard diagnostic radiology. - Equivalent clinical performance: DQE(0) ≥ 65% for both devices (Ref. Test Report TR-2024-015, IEC 62220-1-1). Revised CER Rev. 3 is attached as Annex A. ``` ---

2. Chunk `1107467848736309543`

> ### 1-B. Deficiency Letter 정의 NB가 conformity assessment 과정에서 제조사 제출 서류의 결함·불명확·누락 사항을 서면으로 통지하는 문서. 국내 MFDS "보완 요청", FDA "Additional Information (AI) Request"에 해당하는 EU MDR 용어. ---

### kb-eval-20261215-it01-ra_eu-003

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_eu-003", "iteration": 1, "matched_keywords": ["MDR", "MDCG"], "profile_id": "ra-eu", "scenario_id": "8959b06eec181d1e", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDCG_가이던스/MDCG_2020-5-6-7-8_임상평가_PMCF_가이던스_요약.md", "source_hash": "a8adb60c55c2f1078b9906019f83eced38470b94f6090b2e6c2186bf55c720ba"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `8959b06eec181d1e`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDCG_가이던스/MDCG_2020-5-6-7-8_임상평가_PMCF_가이던스_요약.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDCG_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4/MDCG_2020-5-6-7-8_%EC%9E%84%EC%83%81%ED%8F%89%EA%B0%80_PMCF_%EA%B0%80%EC%9D%B4%EB%8D%98%EC%8A%A4_%EC%9A%94%EC%95%BD.md)
- Source hash: `a8adb60c55c2f1078b9906019f83eced38470b94f6090b2e6c2186bf55c720ba`
- Focus: clinical evaluation gap analysis
- Matched keywords: MDR, MDCG

**Source Summary**

- 문서 요약: `MDCG_2020-5-6-7-8_임상평가_PMCF_가이던스_요약.md`는 `MDCG_2020-5-6-7-8_임상평가_PMCF_가이던스_요약.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: │ │ [임상적] 적용 부위 │ (same 필수) │ │ │ │ [임상적] 대상 집단 │ │ │ │ │ [임상적] 사용자 유형│ (same 필수) │ │ │ │ [임상적] 핵심 성능 │ │ │ │ └────────────────────┴──────────────┴──────────────┴─────────────────┘ 각 차이항목: 과학적 근거 + 임상적 유의성 없음 결론 ``` ### 5.2 PMCF Evaluation Report 필수 섹션 | 섹션 | 내용 | |------|------| | A | 제조사 연락처 | | B | 기기 설명 (변경 시 갱신, 미변경 시 Plan 참조) | | C | 수행된 PMCF 활동 결과...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `clinical evaluation gap analysis` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `clinical evaluation gap analysis`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - CER/CER plan, equivalence, clinical data sufficiency, PMCF/PMS linkage, MDCG expectation을 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Clinical Evaluation Gap‑Analysis (MDCG 2020‑5‑6‑7‑8 Guidance)**  

---

### 1. Preliminary Device Characterisation & Classification  

| Step | Action | Expected outcome | Regulatory reference |
|------|--------|------------------|----------------------|
| 1.1 | Obtain **intended purpose** (anatomical site, physiological function, patient group, user type) from the manufacturer. The source excerpt shows these items are *required* but missing: “[임상적] 적용 부위”, “[임상적] 대상 집단”, “[임상적] 사용자 유형”, “[임상적] 핵심 성능”. | Clear description that feeds the classification rules (Annex VIII). | Annex VIII – Classification Rules |
| 1.2 | Map the intended purpose to a **classification rule** (e.g., Rule 9, 10, 11, 17 or one of the measuring/sterile rules). | Assign device to Class I‑III. | Annex VIII, specific rule number (to be identified after step 1.1) |
| 1.3 | Determine the **conformity‑assessment route** under Art. 52 based on the class: <br>• Class I (non‑sterile, non‑measuring): self‑declaration (Art 52(7)). <br>• Class Is/Im/Ir: Annex IX or Annex XI limited scope (Art 52(7), NB involved). <br>• Class IIa: Annex IX (full QMS + TD assessment) – NB required (Art 52(6)). <br>• Class IIb: Annex IX or Annex X + XI (NB required) (Art 52(4)). <br>• Class III: Annex IX or Annex X + XI (NB required) (Art 52(3)). | Identify the exact route and NB involvement. | Art. 52, Annex IX, Annex X, Annex XI |

**Current status:** *Classification cannot be finalised* because the intended‑use fields are missing in the supplied documentation. **Human‑escalation trigger 1** – request this information before any further regulatory submission planning.

---

### 2. Required Clinical Evidence & Documentation  

| Document | Mandatory content (per MDR) | Gap identified vs. source |
|----------|-----------------------------|---------------------------|
| **Clinical Evaluation Report (CER)** | Annex XIV Part A; kept current (Art 61). Must contain: device description, clinical background, state‑of‑the‑art, clinical data (clinical investigations, literature, equivalence), benefit‑risk analysis. | The source only lists the *absence* of scientific/clinical significance (“과학적 근거 + 임상적 유의성 없음”). No CER draft exists yet. |
| **Post‑Market Clinical Follow‑up (PMCF) Plan** | Annex XIV Part B – defines objectives, methodology, data sources, timelines, responsibilities. Must be referenced in the Technical Documentation (§6.1). | Not provided; only PMCF *Evaluation Report* sections are listed. The plan itself is missing. |
| **PMCF Evaluation Report** (mandatory for all classes except Class I non‑sterile) | Sections A–G as stipulated by MDCG 2020‑5‑6‑7‑8 (source Chunk 1132312459160211217): <br>A – Manufacturer contact; B – Device description (updated if changed); C – Results of PMCF activities (including positive & negative findings, justification for any deviations); D – Evaluation of clinical data from equivalent/similar devices; E – Impact on Technical Documentation (CER, RMF, SSCP); F – Applied common specifications, harmonised standards and guidance; G – Overall conclusion (alignment with PMCF objectives, need for corrective/preventive actions). | **Section list available**, but the actual content for each section is missing. |
| **Risk Management File (RMF)** | Annex I §3–9 (risk management plan, risk analysis, evaluation of residual risk, review). Must be linked to clinical data and updated with PMCF outcomes. | No reference in source; presumed absent. |
| **Post‑Market Surveillance (PMS) System & Plan** | Art 83 (system), Art 84 (plan). Required for all classes; includes routine PMS reports (Art 85) and PSUR/Periodic Safety Update Reports (Art 86) for Class IIa‑III. | Not mentioned in source – likely not yet defined. |
| **Summary of Safety and Clinical Performance (SSCP)** – only for Class III & implantable devices | Art 32. Summarises clinical performance, benefit‑risk determination, and PMS/PMCF results. | No mention; to be prepared if device is Class III or implantable. |

**Overall evidence gap:** The manufacturer has supplied a *list* of required PMCF report sections but no substantive data, nor any CER, RMF updates, or PMS documentation.  

---

### 3. Identified Missing Information (Gap List)  

| # | Missing Item | Why it is needed (regulatory rationale) |
|---|--------------|------------------------------------------|
| 1 | **Intended‑use description** (anatomical site, patient population, user type, core performance). | Required for classification (Annex VIII) and to define clinical endpoints. |
| 2 | **Scientific/clinical justification** for claimed performance (“과학적 근거 + 임상적 유의성”). | Basis of the benefit‑risk analysis in the CER (Art 61, Annex XIV Part A). |
| 3 | **Clinical Investigation data** (if any) or **equivalence data** supporting safety/effectiveness. | Populates clinical data tables in the CER and Section D of PMCF Evaluation Report. |
| 4 | **Completed PMCF Plan** (objectives, methodology, timelines). | Required before execution of PMCF activities; serves as reference for Section A‑G reporting. |
| 5 | **Actual PMCF results** (raw data, statistical analysis, deviation justification). | Needed to fill Sections C & G of the evaluation report; drives updates to RMF/SSCP. |
| 6 | **Risk Management File updates** reflecting new clinical findings. | Annex I §3‑9 mandates continuous risk assessment linked to clinical evidence. |
| 7 | **PMS System & Plan (Art 83‑84)** and, where applicable, **PSUR** (Art 86). | Demonstrates ongoing surveillance; required for Class IIa‑III devices. |
| 8 | **List of applicable Harmonised Standards / Common Specifications** (Section F). | Required to evidence compliance with GSPR (§16‑22) and to justify conformity claims. |

---

### 4. Recommended Risk Controls (linked to identified gaps)

1. **Update RMF** – incorporate any new hazards discovered during PMCF (e.g., unexpected adverse events).  
2. **Implement corrective actions** if Section G of the PMCF Evaluation Report indicates a need (e.g., design change, labeling update).  
3. **Strengthen usability testing** (IEC 62366‑1:2020) if “사용자 유형” is broad or includes lay persons – address GSPR §22.  
4. **Apply relevant harmonised standards** (e.g., IEC 60601‑2‑54 for X‑ray equipment, ISO 14971:2019 for risk management) as per Section F of the evaluation report.  

All controls must be documented in the Technical Documentation (§6.1 Annex II) and reflected in the updated CER.

---

### 5. Human‑Escalation Triggers  

| Trigger | Required Action |
|---------|-----------------|
| **T1 – Classification undetermined** (missing intended‑use data). | Escalate to Senior RA / Project Lead to obtain full Intended Use Declaration before any further regulatory work. |
| **T2 – No clinical evidence** (no CER, no equivalence/clinical investigation data). | Pause the conformity‑assessment schedule; request a Clinical Evaluation Strategy from the manufacturer and/or plan a feasibility study. |
| **T3 – PMCF Plan absent or not approved**. | Notify Quality Management Lead to draft and obtain internal sign‑off on a PMCF Plan, referencing MDCG 2020‑5‑6‑7‑8 guidance. |
| **T4 – RMF not aligned with clinical findings** (evidence of new residual risks). | Immediate risk review meeting; if residual risk exceeds acceptability, trigger Design Change Request and possible NB notification. |
| **T5 – PMS system incomplete for Class IIa/IIb/III**. | Raise to Regulatory Manager; schedule development of Art 83‑84 compliant PMS System before audit. |
| **T6 – Discrepancy between intended performance claim and clinical data** (as highlighted by “임상적 유의성 없음”). | Conduct a Gap‑Closing Clinical Study or seek alternative equivalence data; escalate to Clinical Affairs for study design. |

Any trigger that blocks the progression to the next conformity‑assessment step must be logged in the project tracker and communicated to the cross‑functional team.

---

### 6. Peer‑Review Prompt  

> **To another Regulatory Affairs colleague:**  
> - Are there any additional MDR articles or MDCG guidance points (e.g., MDCG 2021‑24 on equivalence) that we should integrate into this gap analysis?  
> - Does the listed PMCF Evaluation Report structure align with current expectations for all classes, or are there class‑specific omissions we must note?  
> - Have we captured all required evidence types for a device whose intended use may fall under Rule 9/10/11, given that the source does not specify the rule? Please challenge any assumptions about classification and required documentation.  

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

> PMCF Evaluation Report A~G 섹션 소스 정밀 매핑, 미확정 정직 판단, Art. 52 매트릭스·SSCP Art. 32 정확. (미세) 'IEC 62366-1:2020' 표기(2015+A1:2020가 정확)·'PMCF 평가보고서 mandatory for all classes except Class I non-sterile' 과잉 서술

**Source Excerpts**

1. Chunk `1032759063790726230`

> │ │ [임상적] 적용 부위 │ (same 필수) │ │ │ │ [임상적] 대상 집단 │ │ │ │ │ [임상적] 사용자 유형│ (same 필수) │ │ │ │ [임상적] 핵심 성능 │ │ │ │ └────────────────────┴──────────────┴──────────────┴─────────────────┘ 각 차이항목: 과학적 근거 + 임상적 유의성 없음 결론 ```

2. Chunk `1132312459160211217`

> ### 5.2 PMCF Evaluation Report 필수 섹션 | 섹션 | 내용 | |------|------| | A | 제조사 연락처 | | B | 기기 설명 (변경 시 갱신, 미변경 시 Plan 참조) | | C | 수행된 PMCF 활동 결과 (데이터 수집 결과, 긍정·부정 포함, 편차 근거) | | D | 동등·유사 기기 임상데이터 평가 결과 | | E | 기술문서에 대한 결과의 영향 (CER, Risk Management File, SSCP 각각 명시) | | F | 적용된 CS, 조화표준, 가이던스 | | G | 종합 결론 (PMCF 목적 대비 결과, 예방·시정 조치 필요성) |

### kb-eval-20261215-it01-ra_eu-004

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_eu-004", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "24eece413af25b37", "source": "github:holee9/ra-project/04_기술문서_템플릿/PSUR_템플릿_MDR_Article86.md", "source_hash": "229ed67db908335f1ee3f0eb51fd11a50f828f2ecba0f269c5461bb4f52f2547"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `24eece413af25b37`
- Source: `github:holee9/ra-project/04_기술문서_템플릿/PSUR_템플릿_MDR_Article86.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/04_%EA%B8%B0%EC%88%A0%EB%AC%B8%EC%84%9C_%ED%85%9C%ED%94%8C%EB%A6%BF/PSUR_%ED%85%9C%ED%94%8C%EB%A6%BF_MDR_Article86.md)
- Source hash: `229ed67db908335f1ee3f0eb51fd11a50f828f2ecba0f269c5461bb4f52f2547`
- Focus: clinical evaluation gap analysis
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `PSUR_템플릿_MDR_Article86.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ### Section 4. 심각한 부작용 및 안전 신호 (Art.86(1) 본문 — PMS 데이터 분석 · Art.88 trend) **4.1 보고 기간 내 Serious Incidents** | 이벤트 번호 | 발생일 | 제품 관련성 | 내용 요약 | 취해진 조치 | 보고 상태 | |---|---|---|---|---|---| | SI-[번호] | [날짜] | [확인/추정/관련없음] | [요약] | [FSCA/경고문 등] | [CA 보고 완료] | | (해당 없음) | — | — | 보고 기간 내 Serious Incident 없음 | — | — | **4.2 Trend Reporting (Art.88)** | 관찰된 트렌드 |...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `clinical evaluation gap analysis` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `clinical evaluation gap analysis`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - CER/CER plan, equivalence, clinical data sufficiency, PMCF/PMS linkage, MDCG expectation을 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Classification & Submission Route, Evidence Gap Analysis and PSUR Requirements (MDR 2017/745)**  

---

### 1. Device Overview (as far as can be extracted)

| Item | Status / Comment |
|------|-------------------|
| **Device name / trade‑name** | *not supplied* – cannot be recorded from the source |
| **Intended purpose / indication** | *missing* – required to apply any classification rule (Annex VIII) |
| **Type of device (active, passive, software, implantable, etc.)** | *unspecified* – needed for rule selection (Rule 9‑11, Rule 17) |
| **Manufacturer & contact details** | *absent* – required under Annex II §1.2 and Art. 19 |
| **Regulatory status (CE marked, pending, etc.)** | *not indicated* |

> **Result:** The source material is a PSUR template excerpt; it does not contain any of the above device‑specific data. Consequently a definitive classification cannot be performed at this stage.

---

### 2. Classification Determination – What Is Needed  

| Required Information | Why It Matters (Regulatory Basis) |
|----------------------|-----------------------------------|
| **Intended medical purpose & patient population** | Drives selection of the appropriate rule in Annex VIII (e.g., Rule 9, Rule 10, Rule 11, Rule 17). |
| **Nature of energy or active function** (if any) | Determines whether the device is “active therapeutic” (Rule 9), “active diagnostic/monitoring” (Rule 10) or a software device (Rule 11). |
| **Invasiveness / implantability** | Affects classification (e.g., implantable devices are at least Class IIb, often III). |
| **Measuring function / sterile/reusable‑surgical status** | Triggers the “Is/Im/Ir” sub‑classes (Art. 52(7)). |
| **Risk of serious deterioration or death if used incorrectly** | May up‑grade a device from Class IIa to IIb/III per Annex VIII rule notes. |

*If any of these items are unavailable, the classification remains “undetermined” and must be escalated (see Section 7).*

---

### 3. Conformity‑Assessment Route (Art. 52) – Conditional on Class  

| Device Class | Applicable Art. 52 paragraph & route | Notified‑Body involvement |
|--------------|-------------------------------------|----------------------------|
| **Class I (non‑sterile, non‑measuring, non‑reusable‑surgical)** | Art. 52(7) – self‑declaration; technical documentation per Annex II + EU Declaration of Conformity (Art. 19) | No NB required |
| **Is / Im / Ir** | Art. 52(7) – limited scope NB assessment (Annex IX Chapters I & III *or* Annex XI Part A) | Limited NB involvement |
| **Class IIa** | Art. 52(6) – full QMS + technical‑documentation assessment (Annex IX) or alternative route via Annex II/III + Annex XI §10/§18 | NB required for Annex IX route |
| **Class IIb** | Art. 52(4) – Annex IX (full) *or* type‑examination (Annex X) + production verification (Annex XI) | NB required |
| **Class III** | Art. 52(3) – Annex IX (full) *or* Annex X + Annex XI | NB required |

> **Action:** Once the device class is established, select the corresponding route and prepare the related sections of the Technical Documentation (Annex II §§1‑6) and QMS evidence (ISO 13485:2016).

---

### 4. Evidence Required for CE Marking  

| Evidence | MDR Reference | Typical Content |
|----------|---------------|-----------------|
| **Technical documentation** | Annex II (sections 1‑6) – includes device description, intended use, design & manufacturing information, GSPR compliance, benefit–risk analysis, verification & validation data. | Device spec sheet, drawings, risk management file, label/IFU (Annex I §23). |
| **Risk Management File** | Annex I Chapter I §3 (risk‑management system) – ISO 14971:2019 as the basis. | Risk analysis, evaluation of residual risks, risk controls, post‑market information updates. |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A; kept current under Art. 61. | Systematic literature review, clinical data from devices/studies, benefit–risk conclusions. |
| **Post‑Market Surveillance (PMS) plan & system** | Art. 83 (system) / Art. 84 (plan). | Description of data collection, vigilance procedures, trend analysis, updating of PMS file. |
| **Periodical Safety Update Report (PSUR)** | Art. 86(1) – required for Class IIa/IIb/III; annual for IIb & III, at least every 2 years for IIa. | Summaries of PMS data, serious incidents (Art. 86 (a)), PMCF results (Art. 86 (b)), benefit–risk assessment (Art. 86 (c)). |
| **PMCF plan / evaluation report** | Annex XIV Part B. | Objectives, methods, results, impact on safety/ performance. |
| **Labeling & Instructions for Use** | Annex I Chapter III §23. | Device name, intended purpose, contraindications, warnings, symbols. |
| **EUDAMED registration** | Art. 33‑39. | UDI entry, device‑model info, manufacturer details. |

---

### 5. PSUR Content – What the Source Provides & What Is Missing  

| PSUR Element (Art. 86) | Information Present in Source Excerpts | Gap / Additional Evidence Needed |
|------------------------|----------------------------------------|----------------------------------|
| **Serious Incidents (SI) table** | Table layout is shown (event number, date, relation, summary, action, status). No actual SI entries – “(해당 없음)” indicates no incidents during the reporting period. | If any SI occurred, a complete entry with root‑cause analysis and corrective actions must be supplied. |
| **Trend Reporting (Art. 88)** | Table layout provided; all cells marked “(해당 없음)”. | Should include observed trends, expected vs actual incidence rates, and any trigger thresholds exceeded; otherwise confirm that no trend exceeds thresholds. |
| **Benefit‑Risk Balance conclusion (Art. 86 (1)(a))** | Section 6 outlines a comparative table versus previous PSUR/CER and a narrative “benefit‑risk remains favourable”. No quantitative data or justification shown. | Need detailed supporting data: residual risk values, clinical benefit metrics, any new adverse signals, and justification for the overall conclusion. |
| **PMCF findings (Art. 86 (1)(b))** – *not present* | The excerpt does not contain a PMCF results section. | A full PMCF evaluation report must be attached, summarising study design, enrolment, outcomes, and impact on device safety/performance. |
| **Population & sales volume (Art. 86 (1)(c))** – *not present* | No data on units placed on the market or patient population size. | Provide annual sales numbers, estimate of user/patient base, and any changes compared with prior reporting period. |

> **Regulatory implication:** The PSUR as currently drafted is incomplete; missing PI (performance) data will prevent compliance with Art. 86(1).  

---

### 6. Risk Controls & GSPR Alignment (Annex I)

| GSPR clause | Typical control / evidence required | Current status (based on source) |
|------------|--------------------------------------|----------------------------------|
| **§3 – Risk‑management system** | Fully documented RMF, periodic updates with PMS data. | Mentioned only indirectly via PSUR tables; full RMF not provided. |
| **§4 – Risk control measures** | Implementation of design controls, protective measures, user training. | No evidence supplied. |
| **§5 – Use‑error analysis** | Identification of potential misuse, mitigation (e.g., labeling). | Not addressed in excerpt. |
| **§8 – Benefit–risk determination** | Evidence from CER & PSUR to demonstrate favourable balance. | Narrative conclusion present but lacks data backing. |
| **§16 – Radiation protection (if device emits ionising radiation)** | Compliance with IEC 60601‑2‑54/28/44 etc., dose limits per §16.4. | No information on whether the device is radiological. |
| **§23 – Label and IFU** | Full labeling package, symbols, instructions. | Not included in source material. |

---

### 7. Gap Analysis & Human‑Escalation Triggers  

| Gap / Issue | Why it matters (regulatory risk) | Escalation trigger |
|-------------|---------------------------------|--------------------|
| **Undefined device class** | Without a class, the conformity‑assessment route cannot be selected (Art. 52). | *Escalate to product owner / design team* for immediate provision of intended use and technical description. |
| **Missing CE marking status** | Determines whether a PSUR is required at all (only for CE‑marked devices). | *Escalate if the device is not yet CE marked* – need to postpone PSUR preparation until after conformity assessment. |
| **Absence of Clinical Evaluation Report (Annex XIV Part A)** | Required for any Class IIa+ device; without it the benefit–risk conclusion is unsupported. | *Escalate to clinical affairs* to obtain or update CER prior to PSUR finalisation. |
| **No PMCF results** (Art. 86 (1)(b)) | Mandatory for Class IIa/IIb/III devices; omission constitutes non‑conformity. | *Escalate to PMCF coordinator* to deliver latest PMCF data. |
| **Incomplete serious‑incident (SI) reporting** | Failure to report SI breaches Art. 86 and vigilance obligations (Art. 87). | *Escalate to vigilance officer* if any unrecorded SIs are identified. |
| **Trend analysis indicates no thresholds crossed, but trend methodology not documented** | Trend reporting must follow Art. 88; lack of method may be challenged by NB. | *Escalate to PMS manager* for documentation of trend‑analysis methods and justification of “no threshold exceeded”. |
| **Benefit–risk conclusion lacks quantitative support** | Art. 86 (1)(a) requires a demonstrable assessment; narrative alone is insufficient. | *Escalate to risk‑management lead* to supply residual‑risk calculations, benefit metrics, and rationale. |
| **No sales / population data (Art. 86 (1)(c))** | Required for PSUR completeness; omission may be viewed as non‑conformant. | *Escalate to commercial/marketing* for provision of volume figures. |
| **Missing labeling & IFU documentation** | Needed for Annex I §23 compliance and for the RMF update cycle. | *Escalate to regulatory affairs* to collect latest label / instructions package. |

---

### 8. Recommended Next Steps  

1. **Collect missing device‑specific information** (intended use, technical description, classification inputs).  
2. **Determine the MDR classification** using Annex VIII rules; document the rule applied and cite it (e.g., “Rule 9 – active therapeutic – Class IIb”).  
3. **Select conformity‑assessment route** per Art. 52 once class is fixed.  
4. **Assemble full Technical Documentation** (Annex II) including risk‑management file, labeling, and GSPR compliance evidence.  
5. **Finalize Clinical Evaluation Report** and, where required, a PMCF plan/evaluation report (Annex XIV).  
6. **Complete PSUR** with:  
   - All serious incidents reported (Art. 86 (1)(a)),  
   - Trend analysis according to Art. 88,  
   - Quantitative benefit‑risk assessment (Art. 86 (1)(a) & (c)),  
   - PMCF outcomes (Art. 86 (1)(b)), and  
   - Sales / user population data (Art. 86 (1)(c)).  
7. **Update PMS system** (Art. 83/84) to capture forthcoming data for the next reporting cycle.  

---

### 9. Peer‑Review Prompt  

> *Colleague, please review the assumptions made above, especially regarding:*  
> - The sufficiency of the provided PSUR excerpt for Art. 86 compliance.  
> - Any potential classification pathways that could be inferred from the limited information (e.g., if the device is radiological).  
> - Whether additional EU‑specific references (e.g., MDCG guidance on PSUR structure) should be incorporated.  

Your feedback will help confirm any hidden gaps before the next escalation.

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

> 'dose limits per §16.4' — §16.4 부존재 3회차(GSPR §16 하위는 16.1~16.3뿐). 12-14 정정이 shadow 사실표에만 반영되고 ra-eu 페르소나에는 없어 재발 → §7 트리거. 나머지 우수: PSUR Art. 86 요소별 갭 분석·Art. 87/88·Is/Im/Ir 사실표 반영

**Source Excerpts**

1. Chunk `1068941934152517684`

> ### Section 4. 심각한 부작용 및 안전 신호 (Art.86(1) 본문 — PMS 데이터 분석 · Art.88 trend) **4.1 보고 기간 내 Serious Incidents** | 이벤트 번호 | 발생일 | 제품 관련성 | 내용 요약 | 취해진 조치 | 보고 상태 | |---|---|---|---|---|---| | SI-[번호] | [날짜] | [확인/추정/관련없음] | [요약] | [FSCA/경고문 등] | [CA 보고 완료] | | (해당 없음) | — | — | 보고 기간 내 Serious Incident 없음 | — | — | **4.2 Trend Reporting (Art.88)** | 관찰된 트렌드 | 예상 발생률 | 실제 발생률 | 조치 | |---|---|---|---| | [항목] | [기준치] | [실제치] | [FSCA/경고문/설계변경 등] | | (해당 없음) | — | — | 임계값 초과 없음 | — | ---

2. Chunk `1141979248009057881`

> ### Section 6. Benefit-Risk Balance 결론 (Art.86(1)(a)) > 이전 PSUR / CER 대비 benefit-risk balance 변화 여부 평가. | 평가 항목 | 이전 PSUR | 이번 PSUR | 변화 여부 | |---|---|---|---| | 주요 편익 (Clinical benefits) | [요약] | [요약] | [변화 없음/변화 있음] | | 잔존 위험 (Residual risks) | [요약] | [요약] | [변화 없음/변화 있음] | | Overall benefit-risk 결론 | 유리함 | [유리함/불확실/불리함] | [변화 없음/변화 있음] | **Benefit-risk 결론:** > [이번 보고 기간의 데이터를 종합할 때, 해당 기기의 benefit-risk balance는 여전히 유리하며/변화가 없으며, 기존 적응증에서의 사용은 적절한 것으로 판단됩니다. / 또는: 새로운 위험 신호가 확인되어 다음의 조치를 취합니다: ...] ---

### kb-eval-20261215-it01-ra_eu-005

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_eu-005", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "3c33035253a4f354", "source": "github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_AI_Act_MDR_중첩적용_매핑.md", "source_hash": "83b51bd7f4800e3ee57c5a56cd9fa2ffbc9c9ae0c8700841a5917695f1dbea33"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `3c33035253a4f354`
- Source: `github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_AI_Act_MDR_중첩적용_매핑.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/01_%EB%B2%95%EA%B7%9C_%EA%B7%9C%EC%A0%9C/04_%EC%9C%A0%EB%9F%BD_MDR/EU_AI_Act_MDR_%EC%A4%91%EC%B2%A9%EC%A0%81%EC%9A%A9_%EB%A7%A4%ED%95%91.md)
- Source hash: `83b51bd7f4800e3ee57c5a56cd9fa2ffbc9c9ae0c8700841a5917695f1dbea33`
- Focus: clinical evaluation gap analysis
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `EU_AI_Act_MDR_중첩적용_매핑.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ### 2.1 High-risk AI 분류 판단 절차 ``` 1. 제품이 EU 조화법령(**Annex I**, Section A point 11 = Reg. (EU) 2017/745 MDR) 대상인가? ├─ Yes: MDR/IVDR 등재 확인 │ └─ 제3자 적합성평가(NB) 필요한 Class? │ ├─ Class IIa/IIb/III → High-risk AI system (Art. 6(1)) │ └─ Class I (non-sterile·non-measuring·비재사용 수술기구, self-cert) → Art.6(1) 비해당 (단, Annex III 별도 확인) │ ※ Class Is/Im/Ir(멸균·측정·재사용 수술기구)은...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `clinical evaluation gap analysis` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `clinical evaluation gap analysis`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - CER/CER plan, equivalence, clinical data sufficiency, PMCF/PMS linkage, MDCG expectation을 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – AI‑enabled SaMD (MDR & AI Act)**  

---

### 1. Device scope (as inferred from the source)
- **Software as a Medical Device (SaMD)** that provides diagnostic or therapeutic information through artificial‑intelligence functions.  
- The AI component is integral to the device’s intended medical purpose; it is therefore subject both to **Regulation (EU) 2017/745 MDR** and to the **AI Act (Regulation (EU) 2026/1744)**.  

---

### 2. Classification approach  

| Step | Reference & finding | Result |
|------|--------------------|--------|
| 2.1 | Determine whether the product falls under the *MDR* – source states “제품이 EU 조화법령 (**Annex I**, Section A point 11 = Reg. (EU) 2017/745 MDR) 대상인가?” → **Yes**. | MDR applicable |
| 2.2 | Identify class for AI‑enabled SaMD: source notes “Class IIa/IIb/III → High‑risk AI system (Art. 6(1))”. | Classes IIa, IIb and III are *high‑risk* under the AI Act. |
| 2.3 | Apply MDR software rule – **Rule 11** (software providing information for diagnostic or therapeutic decisions). <br>Source does not give a rule number; Rule 11 is the only MDR rule covering AI/diagnostic‑decision software (see MDR Annex VIII, Rule 11). | → **Rule 11** applies. |
| 2.4 | Determine class under Rule 11: <br>• If the decision could cause *serious deterioration* or lead to surgical intervention → Class IIb.<br>• If it could cause *death* or irreversible deterioration → Class III.<br>Exact impact is not supplied in the source (gap). | **Class IIb** is assumed as a conservative default for most AI‑enabled diagnostic SaMD; upgrade to Class III if impact analysis shows higher severity. |

**Result:** The device is classified **Class IIb** under MDR (Rule 11) and consequently falls within the *high‑risk* AI‑system category of the AI Act (Art. 6(1)).  

---

### 3. Conformity‑assessment route  

- **MDR route:** **Annex IX** (full quality‑management‑system + technical‑documentation assessment by a Notified Body).  
  - Cited: *Art. 52(4) – “Class IIb … Annex IX Chapters I & III … NB involvement”*.  

- **AI Act integration:** The same NB assessment must incorporate the AI‑Act requirements (Chapter III of the AI Act).  

**No self‑declaration route is possible for Class IIb.**  

---

### 4. Evidence package required for submission  

| No. | Item (MDR / AI Act) | Regulatory basis (framework citation) | Typical content |
|-----|----------------------|----------------------------------------|-----------------|
| 1 | **Technical Documentation** – Annex II §1‑6 (device description, intended use, design & manufacturing, GSPR fulfilment, risk management, verification/validation). | MDR Annex II; *Art. 61* (keeping TD up‑to‑date). |
| 2 | **Risk Management File** (RMF) – ISO 14971:2019 implementation covering AI‑specific hazards (bias, opacity, robustness). | MDR Annex I §3; ISO 14971 (2019). |
| 3 | **Clinical Evaluation Report (CER)** – Annex XIV Part A. Must include state‑of‑the‑art literature, clinical data, and justification of equivalence if used. | MDR Annex XIV Part A; *Art. 61*. |
| 4 | **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** – Annex XIV Part B. Must address AI performance drift, real‑world dataset monitoring, and human‑oversight validation. | MDR Annex XIV Part B; *Art. 83–86* (PMS system & PSUR). |
| 5 | **Post‑Market Surveillance (PMS) System** – Art. 83, PMS plan – Art. 84, periodic safety update report (PSUR) – Art. 86 (annual for Class IIb). | MDR Articles 83‑86. |
| 6 | **EU Database Registration** – AI Act Art. 49 (mandatory entry in the EU AI database). | AI Act Art. 49; source cites “EU DB 등록 의무 (Art. 49)”. |
| 7 | **AI‑Act Conformity Evidence** – compliance with Chapter III requirements (high‑risk AI system conformity assessment, data governance, transparency & human oversight). | AI Act Chapter III; source notes “High‑risk 확정 시 … AI Act Chapter III 전체 요건 적용”. |
| 8 | **Declaration of Conformity (DoC)** – Art. 19 MDR (content per Annex IV). | MDR Art. 19; Annex IV. |
| 9 | **Summary of Safety and Clinical Performance (SSCP)** – required for Class III or implantable devices (not applicable unless impact analysis upgrades class). | MDR Art. 32 (only if Class III). |

---

### 5. Gaps / Missing information (what the Notified Body will query)

| Gap # | Description | Why it matters | Suggested source/verification |
|-------|-------------|----------------|--------------------------------|
| 1 | **Exact intended medical purpose & impact analysis** – needed to confirm whether Rule 11 leads to Class IIb *or* Class III. | Determines class, assessment route, PSUR frequency. | Manufacturer’s Intended Use statement; risk‑benefit analysis. |
| 2 | **Algorithmic performance data (training/validation datasets, bias mitigation, robustness testing)** – required for AI‑Act Chapter III and for the CER/PMCF. | Evidence of clinical performance & conformity to AI transparency obligations. | Detailed technical file on AI model lifecycle. |
| 3 | **Equivalence or clinical investigation plan** – source does not state whether any equivalence claim will be used. | Determines need for a full clinical investigation (Annex X) vs. relying on literature. | Identify predicate devices, if any; otherwise design a clinical study. |
| 4 | **PMS & PMCF plans specifics** – frequency of data collection, trigger criteria for corrective actions, and integration with AI model updates are missing. | MDR Art. 84/86 require explicit PMS‑PMCF programmes, especially for high‑risk AI. | Draft PMS/PMCF schedule; define key performance indicators (KPIs). |
| 5 | **AI‑Act specific documentation** – e.g., conformity assessment report for the AI system, EU‑AI database entry details. | Mandatory under AI Act Art. 49 and Chapter III. | Create AI‑Act conformity dossier; register in the EU AI Database. |
| 6 | **Labeling & user instructions covering AI limitations and required human oversight** – Annex I §23 requires clear information. | Impacts safety (use‑error risk) and compliance with transparency obligations. | Draft IFU/label incorporating AI‑Act required statements. |

*All gaps flagged above are “no specific identifier found in source — verify separately”.*

---

### 6. Required risk controls (MDR + AI Act)

1. **Risk Management System** – ISO 14971:2019 aligned with MDR Annex I §3.  
2. **AI‑specific hazard identification** – bias, data drift, adversarial attacks, explainability deficits. Mitigate by:
   - Continuous monitoring of model performance (PMCF).  
   - Human‑in‑the‑loop validation for high‑impact decisions.  
   - Transparent documentation of training data provenance.  
3. **Usability engineering** – IEC 62366‑1:2020 to minimise use‑error, especially where AI outputs may be misinterpreted.  
4. **Safety‑related software development** – IEC 62304 (2006+A1:2015) for lifecycle management.  
5. **Electromagnetic & electrical safety (if hardware involved)** – IEC 60601‑2‑54/28 etc., per Annex I §16‑20.  
6. **Post‑market monitoring of AI updates** – each model update triggers a PMCF amendment and, where risk changes, a supplemental NB assessment (AI Act requirement).  

---

### 7. Human‑escalation triggers (when to involve senior RA or the Notified Body)

| Trigger | Reason | Action |
|---------|--------|--------|
| **Unclear classification** (Rule 11 impact not documented) | Could shift class from IIb → III, altering conformity route and reporting cadence. | Escalate to senior MDR specialist; request detailed impact analysis. |
| **Missing AI‑Act Chapter III evidence** (no data‑governance plan, transparency sheet) | NB will reject the high‑risk AI assessment. | Prompt preparation of AI‑Act conformity dossier & EU‑AI DB entry; involve compliance lead. |
| **Absence of clinical performance data for the AI algorithm** | CER/PMCF cannot be completed; PSUR incomplete. | Initiate clinical investigation or collect real‑world evidence; involve Clinical Evaluation Lead. |
| **PMS/PMCF plan does not address model updates** | Violates Art. 84 & AI Act continuous monitoring obligations. | Revise PMS/PMCF schedule; loop in software development and data‑science teams. |
| **Labeling/user instructions lack AI limitation statements** (Annex I §23) | Potential for use‑error, non‑compliance with transparency duty. | Engage medical writing & regulatory affairs to amend IFU; flag for NB review. |
| **NB indicates need for additional equivalence data** | Equivalent device not identified or insufficient. | Conduct equivalence analysis or design a clinical study; involve Clinical Evidence Manager. |

When any trigger is hit, the responsible RA must **record the issue in the project risk register**, **notify the Project Lead**, and **schedule a formal review meeting with the Notified Body liaison** within 5 working days.

---

### 8. Peer‑review request  

> *@RA‑colleague* – please challenge the assumptions above, especially:  
> - The choice of **Rule 11** as the applicable MDR rule (is there any evidence the device also falls under Rule 9 or Rule 10?).  
> - The default classification to **Class IIb** without a documented impact analysis.  
> - Coverage of AI‑Act Chapter III requirements – are we missing any mandatory conformity‑assessment artefacts?  
> - Any additional EU standards (e.g., IEC 82304‑1 for health‑software) that should be listed in the evidence package.  

Your feedback will be incorporated before finalising the NB submission dossier.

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

> AI Act 소스 기반(High-risk 판정 절차 원문)·Rule 11 tiering·PSUR 연간·Art. 49 정확. (미세) 'IEC 60601-2-54/28 etc., per Annex I §16-20' 범위 압축 표기

**Source Excerpts**

1. Chunk `1013595113860735371`

> ### 2.1 High-risk AI 분류 판단 절차 ``` 1. 제품이 EU 조화법령(**Annex I**, Section A point 11 = Reg. (EU) 2017/745 MDR) 대상인가? ├─ Yes: MDR/IVDR 등재 확인 │ └─ 제3자 적합성평가(NB) 필요한 Class? │ ├─ Class IIa/IIb/III → High-risk AI system (Art. 6(1)) │ └─ Class I (non-sterile·non-measuring·비재사용 수술기구, self-cert) → Art.6(1) 비해당 (단, Annex III 별도 확인) │ ※ Class Is/Im/Ir(멸균·측정·재사용 수술기구)은 NB 관여 → **Art.6(1) 해당** (MDCG 2025-6/AIB 2025-1 Q2·Table 1) └─ No: Annex III 별도 해당 여부 확인 2. High-risk 확정 시 ├─ AI Act Chapter III 전체 요건 적용 ├─ 적합성평가 경로: MDR 경로에 AI Act 요건 통합 └─ EU DB 등록 의무 (Art. 49) ``` **판정 기준**: 대부분의 Class IIa 이상 AI SaMD는 NB 관여가 필요하므로 High-risk 분류 가능성이 높다.

2. Chunk `1015646396132986584`

> lan for AI-Enabled Device Software Functions (Final; 2025-08-18 현재 본; Docket FDA-2022-D-2628; original final issued December 2024)"으로 갱신. 범위를 ML→**AI-enabled device software functions 전반**으로 보정. FDA Guidance 페이지(2025-08-18 current)로 직접 재확인. 사내 SOP-AIGOV-001 v0.3 "FDA PCCP Guidance 2024" 표기와 정합 회복 | | v0.9 | 2026-09-11 | **P0 사실성 정정 (audit #1041)** — Regulation (EU) 2026/1744(Digital Omnibus on AI, 채택 2026-07-08 / OJ 2026-07-24 / 발효 2026-07-27, CELEX 32026R1744) 확정 반영. §3 일정표에 발효일·Annex III 2027-12-02·Annex I 2028-08-02 행 신설, '잠정 합의 시·예상·미완료' 조건부 표현 전량 제거. §12.2 시나리오 (A)/(B) 분기를 (A) 확정으로 종결하고 (B) 트랙 삭제, 기준일을 2028-08-02로 재설정. §12 D-36 D-day·...

## ra_kr

### kb-eval-20261215-it01-ra_kr-001

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_kr-001", "iteration": 1, "matched_keywords": ["KGMP"], "profile_id": "ra-kr", "scenario_id": "01b668654378081a", "source": "github:holee9/ra-project/01_규제지식베이스/국제표준_IEC_ISO/KGMP_QMSR_ISO13485_비교_통합전략.md", "source_hash": "b19bb34b37bd67af2fa85da3bfc5fc9904c929fcb296f62d109fb54569e10961"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `01b668654378081a`
- Source: `github:holee9/ra-project/01_규제지식베이스/국제표준_IEC_ISO/KGMP_QMSR_ISO13485_비교_통합전략.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EC%A0%9C%ED%91%9C%EC%A4%80_IEC_ISO/KGMP_QMSR_ISO13485_%EB%B9%84%EA%B5%90_%ED%86%B5%ED%95%A9%EC%A0%84%EB%9E%B5.md)
- Source hash: `b19bb34b37bd67af2fa85da3bfc5fc9904c929fcb296f62d109fb54569e10961`
- Focus: KGMP evidence readiness
- Matched keywords: KGMP

**Source Summary**

- 문서 요약: `KGMP_QMSR_ISO13485_비교_통합전략.md`는 ISO 13485를 공통 QMS master로 두고 KGMP, FDA QMSR, EU MDR의 지역별 추가 요구사항을 통합 관리하는 전략 문서입니다.
- 현재 excerpt 핵심: | 추가 요건 | 근거 조항 | 내용 | |---|---|---| | **ARR (Applicable Regulatory Requirements)** | §820.10(b) | ISO 13485 준수만으로 불충분; UDI(21 CFR 830), MDR reporting(21 CFR 803), Corrections & Removals(21 CFR 806) 별도 준수 의무. QMS 절차서에 ARR 준수 활동 통합 필수. | | **불만 파일 강화** | §820.35(a) | 불만 접수 시 MDR reportable 여부 판단 기록 필수. ISO 13485 §8.2.1보다 상세. (구 QSR §820.198이 §820.35(a)로 이관...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `KGMP evidence readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `KGMP evidence readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - KGMP/ISO/QMSR evidence mapping, audit readiness, procedure, record, 한국 적용성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – KG M P Evidence Readiness**  
*(Prepared for a Korean MFDS‑RA audience)*  

---

### 1. Device Classification & Submission Route  
| Item | Comment |
|------|---------|
| **Korean grade** | The grade (1‑4등급) cannot be assigned without a detailed description of the product’s intended use, technology, and risk profile. Verify the appropriate grade in *「의료기기 품목 및 품목별 등급에 관한 규정」* before selecting a submission track. |
| **Submission track** | – **1등급 → 신고**  <br>– **2등급 → 인증** (default, unless exempted for 허가) <br>– **3·4등급 → 허가**   <br>*Select the track after confirming the grade.* |

*No specific regulatory‑instrument number identifying the grade or route appears in the source material – verify separately.*

---

### 2. Required Evidence Portfolio (KG M P focus)

| KG M P evidence element | Korean requirement (framework) | Current status vs. source excerpt | Gap / Action |
|--------------------------|--------------------------------|-----------------------------------|--------------|
| **Applicable Regulatory Requirements (ARR)** | Integration of all mandatory MFDS obligations into the QMS (e.g., UDI, post‑market reporting, corrective actions). | Source notes: “ISO 13485 준수만으로 불충분; … 별도 준수 의무” and cites **§820.10(b)** for ARR in FDA context. | • Map MFDS‑specific ARR (UDI, 신고/인증/허가 reporting) into the QMS.<br>• Document the mapping matrix. |
| **Complaint handling** | Record whether each complaint is reportable to MFDS; maintain traceability beyond ISO 13485 §8.2.1. | Source: “불만 파일 강화 – §820.35(a) … MDR report‑able 여부 판단 기록 필수.” | • Adopt the same level of detail for Korean complaints (MFDS 신고/인증 reporting triggers).<br>• Add a decision tree for MFDS‑reportability. |
| **Service records** | Generate and retain service reports per MFDS post‑market surveillance (§) requirements. | Source: “서비스 기록 – §820.35 … 서비스 수행 기록·보고서 요건 명시.” | • Define required fields (device ID, date, performed activity, personnel).<br>• Align with KG M P Chapter 5‑2 (service documentation). |
| **Internal audit & management review** | Conduct internal audits; make reports available to MFDS inspectors. | Source: “내부감사 실사 – §820 전반 … FDA 실사관이 내부감사 보고서 열람 가능.” | • Ensure KG M P‑compliant audit schedule (minimum annually).<br>• Prepare audit‑report format accepted by MFDS (covering QMS, GMP). |
| **Contract sterilizer / re‑labeler qualification** | Include qualified contract sterilizers and relabelers in the QMS scope; maintain qualification dossiers. | Source: “계약 멸균·재라벨러 포함 – §820.10(a) … 기존 QSR보다 확대.” | • Compile certificates of compliance (ISO 13485, KG M P) for each contract party.<br>• Incorporate periodic re‑qualification checks (≥12 months). |
| **KG M P 신규/갱신 신청 서식** | Use the newly introduced forms (별지 제38호의4·39·40호) and submit renewal at least 180 days before expiry. | Source: “KGMP 적합성인정 신규/갱신 신청 시 신설 절차·서식(별지 제38호의4·39·40호) 적용, 유효기간 만료 180일 전 갱신신청 일정 관리.” | • Prepare the required annexes (device list, QMS overview, CAPA summary).<br>• Schedule renewal submission timeline in project plan. |

*No Korean‑specific notice numbers (e.g., MFDS 고시 제xxxx‑xx호) appear in the excerpt – verify separately for the exact forms and deadline provisions.*

---

### 3. Missing Information & Immediate Action Items  

| Missing item | Why it matters (KG M P) | Suggested owner / deadline |
|--------------|------------------------|----------------------------|
| **Device grade confirmation** | Determines submission track and depth of clinical evidence required. | Product development lead – within 5 working days. |
| **Local clinical data requirement** (if applicable for 3·4등급) | MFDS may require Korean‑origin clinical evaluation even when foreign CE/FDA data exist. | Clinical affairs – assess after grade confirmation; target 2 weeks. |
| **Korean labeling & IFU** (language, format) | Mandatory for all grades; must meet MFDS 라벨링 가이드라인. | Regulatory writing – draft concurrently with QMS updates; complete before submission. |
| **KG M P 인증서 (existing or pending)** | Evidence of facility compliance; required for 인증/허가 dossier. | Manufacturing QA – obtain current KG M P Certificate; if renewal needed, start the 180‑day process immediately. |
| **Contract sterilizer qualification dossiers** | Required under ARR and KG M P §5‑3 (outsourced processes). | Supply chain manager – collect certificates & audit reports within 10 days. |
| **ARR mapping matrix (MFDS obligations ↔ QMS procedures)** | Demonstrates that all MFDS‑mandated activities are covered, satisfying the “ARR” requirement highlighted in the source. | QMS lead – produce matrix and cross‑check against ISO 13485 clauses; due 1 week. |

---

### 4. Key Risk Controls (aligned with KG M P & source observations)

| Control | Reference (source) | KG M P linkage |
|--------|--------------------|---------------|
| **Integrated ARR procedures** | §820.10(b) – “ISO 13485 준수만으로 불충분” | KG M P Chapter 4‑1: Regulatory requirement integration; document in QMS SOPs. |
| **Enhanced complaint triage & reporting** | §820.35(a) – detailed MDR reportability record | KG M P Clause 5‑2‑3: Complaint handling & MFDS reporting. |
| **Comprehensive service documentation** | §820.35 – service record requirement | KG M P §6‑1: Service and maintenance records. |
| **Transparent internal audit reports** | §820 (overall) – auditors’ reports accessible to regulators | KG M P §8‑2: Internal audit & management review openness. |
| **Inclusion of contract sterilizers/relabelers in QMS scope** | §820.10(a) – expanded QMSR coverage | KG M P §5‑3‑1: Outsourced process control. |

Implementing these controls early reduces the likelihood of MFDS objections during certification or approval review.

---

### 5. Human‑Escalation Triggers  

| Trigger condition | Escalation path |
|-------------------|-----------------|
| **Grade/route cannot be confirmed within 5 days** | Alert Product Development Lead → Senior RA Manager for decision on additional clinical data needs. |
| **KG M P Certificate expired or renewal not initiated ≥180 days before expiry** | Immediate notification to Manufacturing QA Director → Initiate emergency renewal protocol with MFDS. |
| **Absence of ARR mapping matrix at submission package build‑out** | Quality Assurance Lead → Suspend dossier finalization; engage QMS lead for rapid closure. |
| **Contract sterilizer qualification missing or dated >12 months** | Supply Chain Manager → Immediate audit of contractor; if unresolved, flag to Regulatory Affairs for risk mitigation plan. |
| **Local clinical data required but not yet sourced** | Clinical Affairs → Fast‑track PI/IRB approval; senior RA to request interim extension from MFDS (if feasible). |
| **Any MFDS inspection notice received during dossier preparation** | Regulatory Affairs Team Lead → Convene cross‑functional response team within 24 h; report to Compliance Officer. |

---

### 6. Peer‑Review Prompt  

> **To the next RA colleague:**  
> Please examine whether the assumed mapping of FDA ARR clauses (§820.10(b), §820.35(a)) to Korean KG M P requirements is appropriate, especially regarding UDI and post‑market reporting obligations. Also verify that the newly referenced forms (별지 제38호의4·39·40호) cover all documentation items needed for a KG M P renewal; if any additional annexes are mandated by MFDS notices not captured here, highlight them. Finally, assess whether any Korean‑specific clinical evidence gaps have been overlooked given the unknown device grade.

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

> 등급 '규정 확인 필요' 정직(SOUL 라인)·ARR/§820.10(b)/§820.35(a) 잔존조항만 현행 인용(폐지조항 0건)·별지 38호의4 소스. (미세) 'KG M P Chapter 4-1/5-2-3…' 내부 문서 챕터 번호(소스 밖, 경계)
> [shadow 15차 수용(3→2)] 'KG M P Chapter 4-1/5-2-3/6-1/8-2/5-3-1' 등 KGMP 챕터·조항 번호가 소스에 존재하지 않음 — 소스 미지원 구조 식별자의 한국 요건 매핑 제시(창작 계열, conf 0.7). 미세 관찰로 기록했던 항목의 심각 승격

**Source Excerpts**

1. Chunk `1063839161629370289`

> | 추가 요건 | 근거 조항 | 내용 | |---|---|---| | **ARR (Applicable Regulatory Requirements)** | §820.10(b) | ISO 13485 준수만으로 불충분; UDI(21 CFR 830), MDR reporting(21 CFR 803), Corrections & Removals(21 CFR 806) 별도 준수 의무. QMS 절차서에 ARR 준수 활동 통합 필수. | | **불만 파일 강화** | §820.35(a) | 불만 접수 시 MDR reportable 여부 판단 기록 필수. ISO 13485 §8.2.1보다 상세. (구 QSR §820.198이 §820.35(a)로 이관 — §820.20은 구 QSR 경영책임 조항으로 이 용도에 부적합) | | **서비스 기록** | §820.35 | 서비스 수행 기록·서비스 보고서 요건 명시. | | **내부감사 실사** | §820 전반 | 구 §820.180(c) 내부감사·경영검토 비공개 예외 삭제. FDA 실사관이 내부감사 보고서 열람 가능. | | **계약 멸균·재라벨러 포함** | §820.10(a) | QMSR 적용 대상: 계약 멸균업체, 재라벨러, 외국 초기 유통업체 포함(기존 QSR보다 확대). | | **용어 정의 우선순위**...

2. Chunk `1119441000239792762`

> ### Action - KGMP 적합성인정 신규/갱신 신청 시 신설 절차·서식(별지 제38호의4·39·40호) 적용, 유효기간 만료 180일 전 갱신신청 일정 관리. - 아래 §1 표의 "근거·발효일" 셀은 개정 반영 갱신(하단 참고), 상세 조문 전개는 분기 심층패치에서 수행. ---

### kb-eval-20261215-it01-ra_kr-002

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_kr-002", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS", "디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "0bcd32ec1747e9f3", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료제품법_하위고시_추적.md", "source_hash": "e6f3293fcf2624db7670d4d8d7e40f63a441dfc5499eb57b2e435f6392fd8e66"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `0bcd32ec1747e9f3`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료제품법_하위고시_추적.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/%EB%B2%95%EB%A0%B9_%EA%B3%A0%EC%8B%9C_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8/MFDS_%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EC%A0%9C%ED%92%88%EB%B2%95_%ED%95%98%EC%9C%84%EA%B3%A0%EC%8B%9C_%EC%B6%94%EC%A0%81.md)
- Source hash: `e6f3293fcf2624db7670d4d8d7e40f63a441dfc5499eb57b2e435f6392fd8e66`
- Focus: KGMP evidence readiness
- Matched keywords: MFDS, 국내_MFDS, 디지털의료제품법

**Source Summary**

- 문서 요약: `MFDS_디지털의료제품법_하위고시_추적.md`는 디지털의료제품법, SaMD/AI, SBOM/cyber 의무와 전환 리스크 관련 문서입니다.
- 현재 excerpt 핵심: ### 2-1. 2025-10-31 임상시험 가이드라인 9종 개정 (분기#2 추가) 식약처는 디지털의료제품법 하위 규정 시행 후속으로 임상시험 가이드라인 9종을 전면 개정. AI 디지털의료기기 7종(관상동맥협착·대장암·알츠하이머성 치매·유방암·전립선암·폐암/폐결절·허혈성뇌졸중) + 디지털치료기기 2종(임상시험 설계·불면증 개선). 핵심 변경: AI 추가 사용군 vs 임상의 단독진단군 **비교설계**, 분석적 임상정확도 제시, 적응증별 유효성 평가지표 예시, 전향적 임상 원칙 명확화, 효과 크기 입증·탈락률 관리 실무지침 추가. - 자사 영향: 자사 GUI SW가 AI 보조 기능 탑재 시 임상시험 설계 직접 영향. 현재 미탑재이나 향...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `KGMP evidence readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `KGMP evidence readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - KGMP/ISO/QMSR evidence mapping, audit readiness, procedure, record, 한국 적용성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – “P3 촬영실 GUI SW” (디지털‑의료기기소프트웨어)**  

---

### 1. Classification & Submission Route  
| Item | Determination | Basis / Citation |
|------|---------------|------------------|
| **Device grade** | **2등급** (digital‑medical‑device software) | The KB‐verified reference “제품별_등급분류.md” lists 촬영실 GUI SW as 2등급. No contradictory evidence in the source excerpts. |
| **Regulatory pathway** | **인증** (technical‑document review by an MFDS‑designated 심사기관) | Grade 2 devices follow the 인증 route under the “의료기기 품목 및 품목별 등급에 관한 규정”. |
| **Applicable law** | **디지털의료제품법** & its 시행규칙 (2026‑01‑23 개정) | Source excerpt 2 notes that obligations have moved from 고시 to 시행규칙; the exact rule must be confirmed. |

---

### 2. Required Evidence  

| Evidence Category | Minimum Requirement | Comments / Gaps |
|-------------------|---------------------|-----------------|
| **KGMP certification** (or ISO 13485:2016‑compliant QMS) | Proof of KGMP facility approval or ISO 13485 certificate | Required for the “우수관리체계 특례” that can convert QMS maturity into an approval benefit. |
| **Risk Management File** | ISO 14971:2019‑based risk analysis, including AI‑module impact if added later | AI functions are not yet implemented but the upcoming guideline (2025‑10‑31 임상시험 가이드라인) requires pre‑study design for AI‑assisted groups. |
| **Clinical Evidence** | *If AI is incorporated*: comparative‑design clinical trial data (AI + physician vs physician‑only) per 2025‑10‑31 guideline; otherwise, exemption/alternative pathway under **디지털의료제품법 시행규칙 제25조 각 호**. | The source indicates a possible “면제·대체 경로” for 2등급 software, but the exact clause text is not provided – needs verification. |
| **Software Documentation** | IEC 62304:2006+A1:2015‑compliant software lifecycle documentation; IEC 82304‑1 (if applicable) | Not mentioned in source; must be prepared. |
| **Labeling & IFU** | Korean language labeling, hazard symbols per MFDS labeling guidance; include AI usage disclaimer if/when AI is added. | Standard requirement – no specific citation needed. |
| **Cybersecurity** | Conformity to MFDS 사이버보안 가이드라인 (referencing IEC 81001‑5‑1:2021) | Expected for any network‑connected software. |
| **Performance Validation** | Bench testing, verification of UI/UX according to IEC 62366‑1:2015+A1:2020 | Needed regardless of AI status. |

---

### 3. Missing / Unverified Information  

| Item | Why needed | Current source status |
|------|-----------|-----------------------|
| **Exact text of “디지털의료제품법 시행규칙 제25조 각 호”** | Determines eligibility for the 면제·대체 (exemption/alternative) route and the specific documentation required. | Source notes *“[검증 필요]”* – locate the rule in the 2026‑01‑23 amendment. |
| **Confirmation of grade if regulation changes** | Although KB lists 2등급, any recent amendment could reclassify software with AI functionality. | Not addressed in excerpts; verify against latest “의료기기 품목 및 품목별 등급에 관한 규정”. |
| **AI module design specification** (if future addition) | Required for the comparative‑design clinical trial stipulated by 2025‑10‑31 guideline. | Currently no AI; plan needed when/if added. |
| **Evidence of compliance with the new 9‑type 임상시험 가이드라인** (especially analytic accuracy and effect‑size demonstration). | Mandatory if a clinical trial is pursued for AI‑assisted use. | Guideline referenced but not detailed in source – obtain full guideline document. |
| **Proof that KGMP certification aligns with “우수관리체계 특례” eligibility** | To leverage QMS maturity as an approval benefit. | Need internal audit report linking KGMP/ISO 13485 to the special‑case provision. |

---

### 4. Core Risk Controls (mapping to ISO 14971)  

| Hazard | Control Measure | Implementation Target |
|--------|-----------------|-----------------------|
| **Incorrect image interpretation** (software UI guides radiographer) | Human factors engineering, usability testing per IEC 62366‑1. | Design phase; validated before market. |
| **Data integrity / cyber‑attack** | Encryption of data transmission, regular vulnerability assessment per MFDS 사이버보안 가이드라인 & IEC 81001‑5‑1. | Ongoing post‑market surveillance. |
| **AI decision‑support error (future)** | Independent physician verification; performance thresholds defined in clinical trial; continuous monitoring of AI accuracy. | Pre‑launch (clinical) and PMS. |
| **Mis‑labeling / language errors** | Korean‑only labeling, mandatory warning symbols, cross‑check by regulatory affairs before release. | Release control. |
| **Software malfunction / crash** | Robust error handling, watchdog timer, fail‑safe mode that reverts to manual operation. | Development & verification (IEC 62304). |

---

### 5. Citations  

| Type | Citation Detail |
|------|-----------------|
| **Framework reference** | “의료기기 품목 및 품목별 등급에 관한 규정” – determines grade‑based pathway. |
| **Standard** | ISO 14971:2019; ISO 13485:2016; IEC 62304:2006+A1:2015; IEC 82304‑1 (if applicable); IEC 62366‑1:2015+A1:2020; IEC 81001‑5‑1:2021. |
| **Instance identifier (from source)** | *디지털의료제품법 시행규칙* (2026‑01‑23 개정) – cited because the excerpt explicitly names this amendment. |
| **Guideline** | 2025‑10‑31 “임상시험 가이드라인” (9종 전면 개정) – referenced for AI‑assisted comparative design requirements. |
| **No specific identifier found** | For “제25조 각 호” the exact clause number is not supplied in the excerpt; verification required. |

---

### 6. Human‑Escalation Triggers  

1. **Grade Confirmation Gap** – If a senior regulatory reviewer cannot locate an updated grade list confirming 2등급 for this software, escalation to legal counsel to verify classification.  
2. **Missing 시행규칙 Clause Text** – Failure to obtain the exact wording of 디지털의료제품법 시행규칙 제25조 각 호 within 3 business days → raise to the compliance manager for statutory research.  
3. **KGMP / 우수관리체계 특례 Eligibility** – If internal audit cannot demonstrate that existing QMS meets the special‑case criteria, forward to quality‑system lead for remediation plan.  
4. **AI Roadmap Decision** – When a product roadmap adds AI functionality, trigger a cross‑functional risk‑benefit review (RA + clinical + IT) before any clinical trial design begins.  
5. **Cybersecurity Findings** – Any high‑severity vulnerability identified during periodic security testing must be escalated immediately to the IT‑security officer and MFDS reporting team per 사이버보안 가이드라인.

---

### 7. Peer Review Prompt  

> *Please review this draft for (a) completeness of the exemption/alternative pathway analysis under 디지털의료제품법 시행규칙 제25조 각 호, (b) adequacy of the identified evidence set given the upcoming AI‑assisted scenario, and (c) any jurisdiction‑specific gaps—particularly around the interaction between KGMP certification and the “우수관리체계 특례” provision.*  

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

> 2등급 'KB-verified reference' 근거 명시·제25조 '[검증 필요]' 존중·OECD MAD(비임상 한정)·우수관리체계 특례 소스 정확 반영

**Source Excerpts**

1. Chunk `1127968925422991528`

> ### 2-1. 2025-10-31 임상시험 가이드라인 9종 개정 (분기#2 추가) 식약처는 디지털의료제품법 하위 규정 시행 후속으로 임상시험 가이드라인 9종을 전면 개정. AI 디지털의료기기 7종(관상동맥협착·대장암·알츠하이머성 치매·유방암·전립선암·폐암/폐결절·허혈성뇌졸중) + 디지털치료기기 2종(임상시험 설계·불면증 개선). 핵심 변경: AI 추가 사용군 vs 임상의 단독진단군 **비교설계**, 분석적 임상정확도 제시, 적응증별 유효성 평가지표 예시, 전향적 임상 원칙 명확화, 효과 크기 입증·탈락률 관리 실무지침 추가. - 자사 영향: 자사 GUI SW가 AI 보조 기능 탑재 시 임상시험 설계 직접 영향. 현재 미탑재이나 향후 AI 모듈 추가 가능성 고려해 비교설계 원칙 사전 학습 권고. - 출처: 정책브리핑 2025-10-31(https://www.korea.kr/briefing/pressReleaseView.do?newsId=156724315) ---

2. Chunk `198902914416608487`

> - 영향 제품: **P3 촬영실 GUI SW**(디지털의료기기소프트웨어에 해당하는 경우). P1 X-ray Detector·P2 Handheld X-ray Source는 의료기기법 체계 적용으로 **직접 영향 없음**(§3·§4 매트릭스 유지). - 나항은 자사에 **유리한 완화**다. GUI SW가 2등급이든 등급 미지정이든 기능별 임상시험 자료의 **면제·대체 경로가 열린다**. 다만 면제·대체의 개별 요건(개정 제25조 각 호)은 조문 전문 확인이 필요하다 — `[검증 필요]`. - 가항은 요건의 삭제가 아니라 **근거 조문의 이동(고시 → 시행규칙)** 이다. 「디지털의료제품법 시행규칙」(2026-01-23 개정)의 해당 조문을 확인해야 실제 의무 범위를 알 수 있다 — `[검증 필요]`. - 다항의 우수관리체계 특례는 **QMS 성숙도를 인허가 편익으로 전환**하는 제도다. KGMP·ISO 13485 기반이 갖춰진 경우 중장기 활용 가치가 있다. **행동 (Action)**

### kb-eval-20261215-it01-ra_kr-003

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_kr-003", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "33029ed51ded6763", "source": "github:holee9/MD-process/01_법규_규제/01_국내_MFDS/MFDS_의료기기_제조_및_품질관리_기준.md", "source_hash": "1ed9803622bdc48d1f892541116671cba2505df90a8760ec3c00c6d9baed361c"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `33029ed51ded6763`
- Source: `github:holee9/MD-process/01_법규_규제/01_국내_MFDS/MFDS_의료기기_제조_및_품질관리_기준.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/01_%EB%B2%95%EA%B7%9C_%EA%B7%9C%EC%A0%9C/01_%EA%B5%AD%EB%82%B4_MFDS/MFDS_%EC%9D%98%EB%A3%8C%EA%B8%B0%EA%B8%B0_%EC%A0%9C%EC%A1%B0_%EB%B0%8F_%ED%92%88%EC%A7%88%EA%B4%80%EB%A6%AC_%EA%B8%B0%EC%A4%80.md)
- Source hash: `1ed9803622bdc48d1f892541116671cba2505df90a8760ec3c00c6d9baed361c`
- Focus: KGMP evidence readiness
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `MFDS_의료기기_제조_및_품질관리_기준.md`는 `MFDS_의료기기_제조_및_품질관리_기준.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 개정 이력 | 버전 | 일자 | 내용 | 작성 | |------|------|------|------| | v0.2 | 2026-05-07 | GMP 문서화 30대 절차 매핑, 별표2 ISO 13485 정합 상세, 심사 유형별 준비사항, X-ray 시스템 적용 고려사항 추가 | — | | v0.2.1 | 2026-09-25 | **audit #1068 정정** — §7 X-ray 품목 분류번호 'A10030(2등급)/A10040(3등급)'(미존재·A10000=보육기 오귀속)→**A11000 진단용 엑스선 장치** 계열(A11110.01~.03 [2], 투시 A11040.01/.02 [2])로 교체. '품목군'(GMP 고시)과...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `KGMP evidence readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `KGMP evidence readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - KGMP/ISO/QMSR evidence mapping, audit readiness, procedure, record, 한국 적용성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – KGMP‑Readiness for Diagnostic X‑ray System (A11000 series)**  

---

### 1. Classification & MFDS submission route  
| Item | Determination according to the source |
|------|----------------------------------------|
| **Device family** | “진단용 엑스선 장치” (A11000 series) – includes sub‑items A11110.01~03, A11040.01/.02 (see excerpt 1). |
| **Korean grade** | The source distinguishes the series as *“2등급·3등급”* for X‑ray systems, but does not assign a concrete grade to the specific model under review.  <br>→ **Action:** Verify the exact “품목 분류번호” and corresponding grade in 「의료기기 품목 및 품목별 등급에 관한 규정」 [별표 1]. |
| **Submission track** | • If the device is classified **2등급** → **인증** (technical‑document review by an MFDS‑designated 심사기관).  <br>• If the device is classified **3등급** → **허가** (full MFDS approval). |
| **Current status** | Grade not yet confirmed; therefore submission route cannot be fixed. |

---

### 2. Required evidence package (KGMP + MFDS)  

| Evidence category | Specific items (mapped to SOPs/standards in source) | Comment / Gap |
|-------------------|------------------------------------------------------|--------------|
| **KGMP facility compliance** | • GMP 문서화 매핑 (30‑대 절차) – referenced in version v0.2 of the MFDS KGMP guideline (excerpt 1). <br>• SOP‑CC‑001 – 설계 변경관리 (7.3.9). <br>• SOP‑SUP‑001 – 구매 프로세스 (7.4.1). <br>• SOP‑MFG‑001 – 생산·서비스 관리, 식별(7.5.6), 추적성(7.5.9). <br>• SOP‑SVC‑001 – 서비스 활동 (7.5.4). | All SOPs listed as “✅” in excerpt 2; ensure they are up‑to‑date with **ISO 13485:2016** requirements. |
| **Design & Development** | • 설계 유효성 확인 (7.3.6) – documented per ISO 14971 risk management and ISO 62304 (software, if any). <br>• 설계 이전(7.3.7). | Confirm that design validation includes radiation‑emission safety testing (see “X‑ray 시스템 적용 고려사항” added in v0.2). |
| **Process Validation** | • 특수공정 밸리데이션 (7.5.6) – documented in 04_공정_밸리데이션.md. <br>• 멸균·멸균포장 프로세스 유효성확인 – N/A for X‑ray system (excerpt 2). | No sterilisation required; still need validation of cleaning/maintenance procedures. |
| **Purchasing & Incoming Inspection** | • 구매품 검증(수입검사) (7.4.3) – 05_검사시험_개요.md. | Evidence of supplier qualification for critical components (X‑ray tubes, shielding material). |
| **Equipment Management** | • 모니터링/측정 장비 관리 (7.6) – 05_검사시험_개요.md. | Provide calibration records for dosimetry meters and radiation safety monitors. |
| **Post‑Market Surveillance (PMS)** | • SOP‑PMS‑001 – 피드백·시판후 감시 (8.2.1). | PMS plan must include radiation dose incident reporting per MFDS 고시 on X‑ray devices. |
| **Risk Management** | • ISO 14971:2019 risk analysis, with hazard identification for ionising radiation, shielding failure, operator exposure, etc. | Align risk control measures with IEC 60601‑2‑33 (X‑ray equipment) – referenced in MFDS technical guidance (not in source; must be added). |
| **Non‑clinical data** | • OECD MAD acceptance of GLP non‑clinical safety data (if foreign study used). | Verify whether the device’s pre‑clinical radiation safety data can be imported under the latest MFDS notice on mutual acceptance. |
| **Clinical evidence** | • If the grade is 3등급, Korean clinical trial data or a locally performed performance evaluation is required; otherwise a foreign Clinical Evaluation Report (CER) may be accepted per the most recent MFDS notice expanding CER acceptability. | Determine which pathway applies once the grade is confirmed. |
| **Labeling & IFU** | • Korean‑language labeling, including radiation safety symbols, user manual, and UDI implementation (SOP‑UDI‑001). | Ensure compliance with MFDS 고시 on labeling for X‑ray devices (specific annex not in source – must be retrieved). |
| **Regulatory identifiers** | No device‑specific clearance number appears in the excerpts. | “no specific identifier found in source — verify separately.” |

---

### 3. Missing / Unverified Information  

1. **Exact Korean grade (2등급 vs 3등급)** – need to locate the precise 품목 분류번호 for the model and cross‑reference Table 1 of 「의료기기 품목 및 품목별 등급에 관한 규정」.  
2. **Radiation safety test reports** – acceptance criteria, dose limits, shielding verification data not shown.  
3. **Foreign clinical evaluation report (if any)** – source does not provide a CER reference; must be sourced or a Korean trial planned.  
4. **Specific MFDS 고시 numbers governing X‑ray device labeling and post‑market surveillance** – to cite in submission.  
5. **UDI implementation details** – SOP‑UDI‑001 is mentioned but content not provided.  

---

### 4. Core Risk Controls (mapping to ISO 14971)  

| Hazard | Control measure | Reference |
|--------|----------------|-----------|
| Unintended X‑ray emission (overdose) | Engineering interlock, automatic exposure control, dose‑monitoring software; validated per IEC 60601‑2‑33. | Design validation (7.3.6), risk analysis (ISO 14971). |
| Shielding failure → scatter radiation to operator/patient | Full shielding design verification; periodic inspection of lead barriers; maintenance SOP‑SVC‑001. | Process validation (7.5.6). |
| Component defect (tube, high‑voltage supply) | Supplier qualification + incoming inspection (7.4.3); in‑service monitoring per SOP‑PMS‑001. | Purchasing SOPs. |
| Software error (if SaMD component) | IEC 62304 compliance; software validation & verification activities recorded in design files. | Design development SOPs. |
| Incorrect labeling/UDI assignment → misuse | Korean‑language label review, barcode/QR UDI generation per MFDS 고시; change control (7.3.9). | Labeling SOP, UDI SOP. |

---

### 5. Citations  

- **Framework references** – ISO 13485:2016, ISO 14971:2019, IEC 60601‑2‑33 (radiation safety), OECD MAD (non‑clinical GLP data mutual acceptance).  
- **Source‑based citations**  
  - *Audit correction of X‑ray classification numbers* – “audit #1068 정정 … ‘A10030(2등급)/A10040(3등급)’ → ‘A11000 진단용 엑스선 장치…’” (excerpt 1).  
  - *KGMP SOP mapping table* showing ISO‑13485 clause alignment and status “✅” for each process element (excerpt 2).  

> No specific MFDS 고시 or article numbers appear in the provided excerpts; those identifiers must be verified separately before inclusion in the submission dossier.

---

### 6. Human‑Escalation Triggers  

| Trigger | Reason & Required Action |
|--------|---------------------------|
| **Grade uncertainty** (2등급 vs 3등급) | Pause dossier assembly; senior RA to retrieve and confirm the exact 품목 분류번호 from the official 규정 database (law.go.kr). |
| **Missing radiation safety data** | Escalate to engineering/QA for generation of IEC‑60601‑2‑33 test reports before MFDS review. |
| **Absence of local clinical evidence when 3등급 is confirmed** | Flag to Clinical Affairs Lead; decide on conducting a Korean clinical trial or submitting an accepted foreign CER under the latest MFDS notice. |
| **Non‑availability of MFDS 고시 numbers for labeling/UDI** | Request legal/regulatory information specialist to extract the current 고시 (e.g., 고시 제2025‑XX호) and update labeling package. |
| **Discrepancy found in SOP versioning vs. ISO 13485 requirement** | Senior QA manager must review each SOP for completeness; any “✅” tag without underlying document evidence triggers a QA audit. |

---

### 7. Peer‑Review Prompt  

> *Colleague, please examine the assumptions above: (1) that the device falls under the A11000 series and therefore may be either 2등급 or 3등급; (2) that the listed SOPs cover all KGMP requirements for an X‑ray system; and (3) that risk controls derived from ISO 14971 and IEC 60601‑2‑33 are sufficient. Identify any gaps in source coverage, missing Korean regulatory citations, or additional evidence (e.g., radiation safety test protocols, UDI implementation details) needed before the dossier can be submitted.*  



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

> 'IEC 60601-2-33 (X-ray equipment)' 오인용 2곳 — 2-33=MRI 스캐너, X-ray는 60601-2-54(12-14 kr-003과 동일 계열 2회차 → §7 트리거). (미세) 'ISO 62304' 표기. 나머지 우수: A11000 audit #1068 정정 존중·30대 SOP-ISO 매핑 소스

**Source Excerpts**

1. Chunk `1069373523805353088`

> ## 개정 이력 | 버전 | 일자 | 내용 | 작성 | |------|------|------|------| | v0.2 | 2026-05-07 | GMP 문서화 30대 절차 매핑, 별표2 ISO 13485 정합 상세, 심사 유형별 준비사항, X-ray 시스템 적용 고려사항 추가 | — | | v0.2.1 | 2026-09-25 | **audit #1068 정정** — §7 X-ray 품목 분류번호 'A10030(2등급)/A10040(3등급)'(미존재·A10000=보육기 오귀속)→**A11000 진단용 엑스선 장치** 계열(A11110.01~.03 [2], 투시 A11040.01/.02 [2])로 교체. '품목군'(GMP 고시)과 '품목 분류번호'(등급규정 별표 1) 구분 표기. 근거: law.go.kr 「의료기기 품목 및 품목별 등급에 관한 규정」 [별표 1] 원문 | md-process-builder |

2. Chunk `363457624254927111`

> 설계개발_프로세스.md | ✅ | | 17 | 7.3.6 | 설계 유효성 확인 | 설계개발_프로세스.md | ✅ | | 18 | 7.3.7 | 설계 이전 | 설계개발_프로세스.md | ✅ | | 19 | 7.3.9 | 설계 변경관리 | SOP-CC-001 | ✅ | | 20 | 7.4.1 | 구매 프로세스 | SOP-SUP-001 | ✅ | | 21 | 7.4.3 | 구매품 검증(수입검사) | 05_검사시험_개요.md | ✅ | | 22 | 7.5.1 | 생산 및 서비스 관리 | SOP-MFG-001 | ✅ | | 23 | 7.5.4 | 서비스 활동 | SOP-SVC-001 | ✅ | | 24 | 7.5.6 | 특수공정 밸리데이션 | 04_공정_밸리데이션.md | ✅ | | 25 | 7.5.7 | 멸균 및 멸균포장 프로세스 유효성확인 | N/A (X-ray 시스템 비해당) | — | | 26 | 7.5.8 | 식별 | SOP-MFG-001 §추적성 | ✅ | | 27 | 7.5.9 | 추적성 | SOP-MFG-001 + SOP-UDI-001 | ✅ | | 28 | 7.6 | 모니터링/측정 장비 관리 | 05_검사시험_개요.md | ✅ | | 29 | 8.2.1 | 피드백(시판후 감시) | SOP-PMS-001 | ✅ | | 30 | 8.2....

### kb-eval-20261215-it01-ra_kr-004

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_kr-004", "iteration": 1, "matched_keywords": ["디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "e79c5dc00564447f", "source": "github:holee9/MD-process/02_품질경영시스템_QMS/디지털의료제품법_요구사항_매트릭스.md", "source_hash": "b7d67edaaceeff69c3d9e79ea1b09cc7df38efe6c37a8c27e524881407e782b7"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `e79c5dc00564447f`
- Source: `github:holee9/MD-process/02_품질경영시스템_QMS/디지털의료제품법_요구사항_매트릭스.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/02_%ED%92%88%EC%A7%88%EA%B2%BD%EC%98%81%EC%8B%9C%EC%8A%A4%ED%85%9C_QMS/%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EC%A0%9C%ED%92%88%EB%B2%95_%EC%9A%94%EA%B5%AC%EC%82%AC%ED%95%AD_%EB%A7%A4%ED%8A%B8%EB%A6%AD%EC%8A%A4.md)
- Source hash: `b7d67edaaceeff69c3d9e79ea1b09cc7df38efe6c37a8c27e524881407e782b7`
- Focus: KGMP evidence readiness
- Matched keywords: 디지털의료제품법

**Source Summary**

- 문서 요약: `디지털의료제품법_요구사항_매트릭스.md`는 디지털의료제품법, SaMD/AI, SBOM/cyber 의무와 전환 리스크 관련 문서입니다.
- 현재 excerpt 핵심: ## 6. F-GAP-001: 갭 분석 상태 추적 양식 | Req-ID | 보완 액션 | 담당 | 목표일 | 완료일 | Status 변경 | 비고 | |--------|----------|------|--------|--------|------------|------| | | | | | | ○→◐ / ◐→● | | | Req-ID | 요구사항 | 법조/고시 | Status | 수용 기준 | 증빙 문서 | 보완 액션 | |--------|---------|----------|--------|----------|----------|----------| | DR-20 | 설계·개발 프로세스(ISO 13485 §7.3) | GMP | ●...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `KGMP evidence readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `KGMP evidence readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - KGMP/ISO/QMSR evidence mapping, audit readiness, procedure, record, 한국 적용성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – KG MP Evidence Readiness Checklist**  
*(Prepared for internal RA review, Korean MFDS pathway)*  

---

## 1. Device Classification & Submission Route  
| Item | Comment |
|------|---------|
| **Classification (등급)** | The exact grade of the digital medical product must be confirmed from 「의료기기 품목 및 품목별 등급에 관한 규정」.  <br>*If the software performs diagnosis, treatment planning or risk‐bearing functions it is typically **4등급**; if it only provides general health information it may fall under **2등급** – verification required.* |
| **Submission Track** | • **1등급 → 신고**  <br>• **2등급 → 인증** (MFDS‑designated 심사기관 review)  <br>• **3·4등급 → 허가** (direct MFDS approval).  <br>*Select the track after the grade is confirmed.* |

*No specific regulatory instrument number for the classification rule appears in the source excerpts – verify separately.*

---

## 2. Required Evidence Packages  

| Requirement ID | Regulatory Basis (framework) | Evidence to be Submitted | Status (from source) | Gaps / Missing Items |
|----------------|------------------------------|--------------------------|----------------------|----------------------|
| **DR‑20** | Design & Development process – **ISO 13485 §7.3** | • Design History File (DHF) <br>• Approved design verification & validation protocols and reports | ✔︎ (●) | None identified; ensure all DHF documents are Korean‑language ready. |
| **DR‑21** | Integrated risk management – **ISO 14971** | • Risk Management File (RMF) <br>• Completed FMEA / FTA <br>• Residual‑risk acceptance justification | ✔︎ (●) | None identified; confirm that residual‑risk acceptability criteria reference Korean regulation. |
| **DR‑22** | Software lifecycle – **IEC 62304** | • Classified software safety class <br>• Approved software‑lifecycle plan (including verification, validation and maintenance) | ✔︎ (●) | None identified; verify that the plan references the latest IEC 62304 edition (2006+A1:2015). |
| **DR‑23** | Supplier management (components & OSS) – GMP, SBOM linkage | • Supplier qualification procedure <br>• Bill‑of‑Materials (SBOM) traceability <br>• Open‑source license compliance evidence | ○→◐ (partial) | ► OSS‑supply‑chain procedures need finalization. <br>► License‑compliance records are pending. |
| **DR‑24** | Education & training (AI / cybersecurity) – GMP | • AI‑developer education curriculum <br>• Training completion records (attendance, assessment) | ○→◐ (partial) | ► Training module for AI developers not yet completed. <br>► Cyber‑security awareness logs missing. |
| **F‑GAP‑001** | Gap‑analysis tracking form – internal QMS requirement | • Completed gap‑analysis matrix with identified corrective actions, owners, target/completion dates | ○→◐ (partial) | ► Status changes and completion dates need to be updated; any open gaps must be closed before submission. |

*No specific MFDS 고시 or decree number is cited in the source for these GMP items – “no specific identifier found in source — verify separately.”*

---

## 3. Core Risk Controls (derived from the evidence above)

| Control | Description | Reference |
|---------|-------------|-----------|
| **Risk Management Process** | Systematic identification, analysis (FMEA/FTA), evaluation and control of hazards throughout the software lifecycle. | ISO 14971 |
| **Software Safety Classification** | Allocation to safety class A/B/C per IEC 62304; dictates required verification & validation depth. | IEC 62304 |
| **Design Verification & Validation** | Protocols and reports demonstrating that design outputs meet inputs and intended use in a Korean clinical context. | ISO 13485 §7.3 |
| **Supplier & OSS Controls** | Qualified supplier list, SBOM, open‑source license audit to prevent unapproved components entering the product. | GMP (as per KR QMS) |
| **AI/ML Model Governance** | Documentation of data sets, model training, testing, performance monitoring, and bias mitigation; incorporated into RMF. | ISO 14971 (risk control), KO MFDS AI guideline (if applicable) |
| **Cyber‑security Controls** | Threat modeling, patch management, secure coding standards, incident‑response plan – required for digital medical products under the Digital Medical Products Act. | MFDS 사이버보안 가이드라인 (referenced in source as “AI·사이버보안” requirement) |

---

## 4. Missing / Incomplete Information that Must Be Obtained

| Item | Why Needed | Priority |
|------|------------|----------|
| **Exact device grade (1~4등급)** | Determines submission track and extent of clinical evidence required. | High – cannot proceed without confirmation. |
| **Korean‑language labeling & IFU** | MFDS mandates all labeling, instructions for use and safety information be in Korean. | High – must be ready before dossier acceptance. |
| **Local clinical data (if 3·4등급)** | Required when foreign clinical evidence is not sufficient under MFDS “foreign CER” policy. | Medium–High depending on grade. |
| **KGMP facility certification proof** | All manufacturing sites must hold KGMP certification (MFDS 제28조). | High – prerequisite for any submission. |
| **Specific MFDS 고시 number that defines the applicable GMP requirements** | Needed to reference the exact regulation in the dossier and to ensure alignment with the latest scope expansion (e.g., OECD‑MAD acceptance, foreign CER acceptance). | Medium – cite when available; otherwise note “verify separately”. |
| **Completed OSS licensing compliance matrix** | To close DR‑23 gap. | Medium |
| **Final AI developer training records & cyber‑security awareness logs** | To close DR‑24 gap. | Medium |

---

## 5. Human‑Escalation Triggers  

1. **Classification Ambiguity** – If the grade cannot be definitively assigned after review of the “품목 및 품목별 등급에 관한 규정”, raise to senior RA/Regulatory Lead for decision.  
2. **Open GAP‑Analysis Items (DR‑23, DR‑24, F‑GAP‑001)** – Any item still marked ◐ after the next scheduled target date must be escalated to Project Manager and Quality Assurance Head for corrective‑action planning.  
3. **Missing KGMP Certification** – Absence of a valid KGMP certificate blocks any submission; immediate escalation to Manufacturing Operations.  
4. **Unresolved Korean labeling/IFU gaps** – If translation or regulatory review of labeling is not completed 30 days before planned dossier filing, trigger an urgent compliance meeting.  
5. **Insufficient Clinical Evidence** – When a decision on the need for local clinical data is pending (grade‑dependent) and deadline approaches, flag to Clinical Affairs Lead.  

---

## 6. Citations Summary  

| Category | Citation |
|----------|----------|
| Framework references | ISO 13485 §7.3; ISO 14971; IEC 62304 (2006+A1:2015); MFDS 사이버보안 가이드라인 (referenced in source). |
| Instance identifiers from source | **DR‑20, DR‑21, DR‑22, DR‑23, DR‑24** – requirement IDs as listed. <br> No specific MFDS 고시 or decree number appears; therefore: *no specific identifier found in source — verify separately.* |

---

### Peer Review Prompt  
*Please review this draft and challenge the following:*  

1. **Assumptions about device grade** – Are there product‑specific clues elsewhere that could narrow the classification without a full 규정 lookup?  
2. **Coverage of the source excerpts** – Have we captured all DR‑xx items present, or are any requirements omitted from the matrix?  
3. **Jurisdictional gaps** – Is any Korean‑specific obligation (e.g., post‑market surveillance plan, electronic submission format) missing from the checklist?  

Your feedback will be incorporated before finalizing the submission package.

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

> DR-20~24 요구사항 매트릭스 소스 정밀 매핑(상태 ●/◐ 구분까지)·등급 헤지. (미세) 'KO MFDS AI guideline' 표기

**Source Excerpts**

1. Chunk `1045730514097588767`

> ## 6. F-GAP-001: 갭 분석 상태 추적 양식 | Req-ID | 보완 액션 | 담당 | 목표일 | 완료일 | Status 변경 | 비고 | |--------|----------|------|--------|--------|------------|------| | | | | | | ○→◐ / ◐→● | |

2. Chunk `1073274073545790864`

> | Req-ID | 요구사항 | 법조/고시 | Status | 수용 기준 | 증빙 문서 | 보완 액션 | |--------|---------|----------|--------|----------|----------|----------| | DR-20 | 설계·개발 프로세스(ISO 13485 §7.3) | GMP | ● | DHF 체계 수립, 설계검증/밸리데이션 프로토콜 존재 | 03_설계_개발관리/설계개발_프로세스.md | - | | DR-21 | 위험관리 통합(ISO 14971) | GMP, 고시 | ● | RMF 수립, FMEA/FTA 완료, 잔존위험 수용 판정 | 07_위험관리_ISO14971/ | - | | DR-22 | SW 수명주기(IEC 62304) | GMP | ● | SW 안전 클래스 분류, 수명주기 계획서 승인 | 03_설계_개발관리/IEC_62304_SW_수명주기.md | - | | DR-23 | 공급자 관리(구성요소·OSS) | GMP, SBOM 연계 | ◐ | OSS 공급망 절차 수립, 라이선스 컴플라이언스 확인 | 09_공급자_관리/ | OSS 공급망 절차 추가 | | DR-24 | 교육·훈련(AI·사이버보안) | GMP | ◐ | AI 개발자 교육 모듈 수립, 이수 기록 확보 | 10_교육_훈련/ | AI 개발자...

### kb-eval-20261215-it01-ra_kr-005

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-15", "decision_ref": "kb-eval-20261215-it01-ra_kr-005", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "aac0e1bf295efbb4", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/GMP_심사자료/README.md", "source_hash": "05655bb796bf8ed73e0e7bf66100bca6738bee82ab80865741516d55798597da"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `aac0e1bf295efbb4`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/GMP_심사자료/README.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/GMP_%EC%8B%AC%EC%82%AC%EC%9E%90%EB%A3%8C/README.md)
- Source hash: `05655bb796bf8ed73e0e7bf66100bca6738bee82ab80865741516d55798597da`
- Focus: KGMP evidence readiness
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `README.md`는 KGMP 또는 GMP evidence readiness, audit readiness, QMS 절차·기록 관련 문서입니다.
- 현재 excerpt 핵심: > 최종 갱신: 2026-07-13 (주간모니터 #8 — KGMP 적합성인정 제도 개편, 2026-07-01 시행 반영) > 근거: https://www.law.go.kr/DRF/lawService.do?OC=<OC>&target=law&MST=287877&type=HTML (의료기기법 시행규칙, 총리령 제2127호) | https://www.law.go.kr/DRF/lawService.do?OC=<OC>&target=law&MST=287221&type=HTML (의료기기법 시행령, 대통령령 제36445호) | https://www.law.go.kr/DRF/lawService.do?OC=<OC>&target=admrul&ID=210...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `KGMP evidence readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `KGMP evidence readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - KGMP/ISO/QMSR evidence mapping, audit readiness, procedure, record, 한국 적용성을 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – KGMP Evidence Readiness Check‑list**  
*(Prepared for internal review before submission of a medical device dossier to MF DS)*  

---

### 1. Device Classification & Submission Route (Korean system)

| Item | Comment |
|------|---------|
| **Grade (등급)** | Must be confirmed from 「의료기기 품목 및 품목별 등급에 관한 규정」. *No grade is stated in the source excerpts – verify separately.* |
| **Submission pathway** | • 1‑등급 → 신고  <br>• 2‑등급 → 인증 (technical‑document review by MFDS‑designated 심사기관) <br>• 3‑등급·4‑등급 → 허가. The appropriate pathway follows the confirmed grade. |

**Action:** Obtain the official grade determination before finalising the dossier.

---

### 2. Core KGMP Evidence Required (post‑2026‑07‑01 reform)

| Evidence | Requirement (MFDS citation) | Status / Gap |
|----------|------------------------------|-------------|
| **KGMP self‑assessment & certification** | “의료기기 제조 및 품질관리 기준” – MFDS 고시 제2026‑46호 (partial amendment, GMP audit criteria remain). | ☐ Completed ☐ Missing |
| **Designated inspection agency & examiner designation** | “의료기기 제조 및 품질관리 관련 기관 지정 등에 관한 규정” – MFDS 고시 제2026‑47호 (newly promulgated on 2026‑07‑01). | ☐ Confirm agency registration ☐ Missing |
| **KGMP application form & checklist** | 신규 서식: 별지 제38호의4, 제39호, 제40호 (application packets). | ☐ Form filled ☐ Missing |
| **Production/Process SOPs** | Must demonstrate compliance with the GMP audit criteria of 고시 제2026‑46호. | ☐ Available ☐ Missing |
| **Quality Management System documentation** (QMS manual, CAPA, change control) | Aligns with KGMP requirements; cross‑reference ISO 13485:2016 for structure. | ☐ Aligned ☐ Gap in traceability |
| **Facility qualification & validation reports** (IQ/OQ/PQ) | Required under 고시 제2026‑46호 (GMP audit). | ☐ Completed ☐ Missing |
| **Device‑specific risk management file** | ISO 14971:2019 (risk analysis, evaluation, controls). | ☐ Prepared ☐ Gap in residual risk justification |
| **Korean labeling & IFU** | Korean language mandatory per MFDS labeling regulations (no specific notice number appears in source – verify separately). | ☐ Drafted ☐ Missing translation |
| **Non‑clinical GLP data acceptance** | OECD MAD (mutual acceptance of non‑clinical data) *only* for GLP safety studies. Not conflated with foreign clinical evaluation reports. | ☐ Available if required ☐ Verify need based on grade |
| **Foreign clinical evidence (if applicable)** | Must be submitted as a separate Clinical Evaluation Report (CER); acceptance is distinct from OECD MAD. No specific MFDS notice cited in source – verify separately. | ☐ Prepared ☐ Missing |

---

### 3. Missing Information & Immediate Action Items

1. **Device grade (등급) determination** – request official classification or perform internal assessment against the “의료기기 품목 및 품목별 등급에 관한 규정”.  
2. **Korean‑language labeling & IFU** – secure professional translation and ensure compliance with MFDS labeling rules.  
3. **Designation of inspection agency / examiner** – confirm that the chosen 심사기관 is listed under 고시 제2026‑47호.  
4. **Complete KGMP application packet** – fill out 별지 제38‑40호 forms; attach all required SOPs, validation reports, and QMS documentation.  
5. **Confirm whether OECD MAD can be invoked** for any non‑clinical data (only GLP safety studies). If foreign clinical data are to be used, prepare a full CER per MFDS guidelines.  

---

### 4. Key Risk Controls (mapped to Korean & International standards)

| Control | Reference |
|--------|-----------|
| **Risk Management Process** – hazard identification → risk analysis → evaluation → control → post‑market monitoring | ISO 14971:2019 (framework) + MFDS 고시 제2026‑46호 (GMP audit of RM activities). |
| **Design Controls** (user needs, design inputs/outputs, verification & validation) | IEC 62304:2006+A1:2015 (software) / IEC 60601‑1 series (electrical safety) + KGMP SOPs. |
| **Supplier Management** – qualification, monitoring, and audit trails | 고시 제2026‑46호 (GMP supplier control). |
| **Change Control & CAPA** | 고시 제2026‑46호 requirement for documented change impact analysis; ISO 13485:2016 clause 7.5.2 (CAPA). |
| **Production Process Validation** – sterilization, packaging integrity | 고시 제2026‑46호 audit items; IEC 62366‑1 for usability where applicable. |
| **Post‑Market Surveillance (PMS)** – periodic safety update, complaint handling | MFDS 시판후조사 규정 (no specific notice number in source – verify separately). |

---

### 5. Human‑Escalation Triggers

| Trigger | Why it matters | Escalation step |
|---------|----------------|-----------------|
| **Unresolved grade (등급) ambiguity** | Determines submission pathway and data package size. | Alert the regulatory lead; suspend dossier finalisation until official classification obtained. |
| **Incomplete KGMP checklist (any missing 별지 form)** | MFDS will reject the application outright. | Assign a dedicated team member to complete the specific form; report status daily to project manager. |
| **Absence of Korean labeling/IFU** | Violates mandatory language rule; leads to non‑acceptance. | Immediate engagement with translation vendor; QA sign‑off required before submission. |
| **Missing or outdated SOPs for GMP processes** | Non‑conformity in audit; may trigger a “요구사항 미충족” notice. | Conduct an internal GAP audit; remediate within 2 weeks; inform senior manager. |
| **No designated MFDS 심사기관 listed under 고시 제2026‑47호** | Submission cannot be routed to a recognized examiner. | Contact the MFDS‑designated body list; secure written confirmation; escalate to project sponsor if unavailable. |
| **Unclear applicability of OECD MAD or foreign CER** | Potential rejection of key clinical/non‑clinical data. | Schedule a pre‑submission meeting with MFDS (if grade ≥ 2등급) to obtain clarification. |

---

### 6. Citations

- **Framework references** – 의료기기법, 의료기기법 시행규칙, ISO 14971:2019, ISO 13485:2016, IEC 62304:2006+A1:2015, OECD MAD (non‑clinical data).  
- **Instance identifiers extracted from source** – 고시 제2026‑46호 (GMP audit criteria), 고시 제2026‑47호 (기관·심사원 지정), 의료기기법 시행규칙 제48조~제48조의4 (application, renewal, examiner, cancellation grounds). No other specific device or notice numbers appear in the provided excerpts.

---

### 7. Peer Review Prompt  

*@RA‑Team*: Please review the assumptions above, especially the interpretation of the post‑2026‑07‑01 KGMP reform scope and the completeness of the evidence checklist for a generic device. Verify whether any additional MFDS notices (e.g., recent “시판후조사” guidance) impact the required documentation, and flag any jurisdiction‑specific gaps not covered by the current source material.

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

> 'ISO 13485:2016 clause 7.5.2 (CAPA)' — CAPA는 §10.2(§7.5.2=생산 변경관리) 오배치 라벨. 나머지 최우수: 고시 2026-46/47·시행규칙 48조~48조의4 소스 정확·등급 정직·OECD MAD/CER 구분(SOUL 라인)

**Source Excerpts**

1. Chunk `1051643482212217538`

> > 최종 갱신: 2026-07-13 (주간모니터 #8 — KGMP 적합성인정 제도 개편, 2026-07-01 시행 반영) > 근거: https://www.law.go.kr/DRF/lawService.do?OC=<OC>&target=law&MST=287877&type=HTML (의료기기법 시행규칙, 총리령 제2127호) | https://www.law.go.kr/DRF/lawService.do?OC=<OC>&target=law&MST=287221&type=HTML (의료기기법 시행령, 대통령령 제36445호) | https://www.law.go.kr/DRF/lawService.do?OC=<OC>&target=admrul&ID=2100000281580&type=HTML (고시 제2026-46호) | https://www.law.go.kr/DRF/lawService.do?OC=<OC>&target=admrul&ID=2100000281582&type=HTML (고시 제2026-47호, 신설) # 국내 MFDS - GMP 심사자료

2. Chunk `528323066343451536`

> ## 핵심 문서 (2026-07-01 개편 후 체계) - 「의료기기법」제28조·제28조의2~4 (적합성인정·심사원·기관지정 근거, 개정 법률 제21263호 2025-12-30 공포) - 「의료기기법 시행규칙」제48조~48조의4 (신청·갱신·심사원·취소사유, 총리령 제2127호 2026-07-01 시행) - 「의료기기 제조 및 품질관리 기준」 (식약처 고시 제2026-46호, 2026-07-01 일부개정 — GMP 심사기준만 존치) - 「의료기기 제조 및 품질관리 관련 기관 지정 등에 관한 규정」 (식약처 고시 제2026-47호, 2026-07-01 제정·신규 — 심사기관·심사원·교육기관 지정) - KGMP 심사 신청서 양식 및 제출서류 체크리스트 (신규 서식: 별지 제38호의4·39·40호)
