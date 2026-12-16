# KB Eval Checksheet - 2026-12-16 Iteration 01

Reviewer workflow:

1. Check exactly one score per case.
2. Mark the fast checks that are true.
3. Add a correction note only when score is 1 or the issue is not obvious from the boxes.
4. Commit the checked Markdown. Ingest runs separately and defaults to dry-run.

Total cases: 15

## ra_us

### kb-eval-20261216-it01-ra_us-001

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_us-001", "iteration": 1, "matched_keywords": ["FDA", "QMSR"], "profile_id": "ra-us", "scenario_id": "27c9267a716ef8c2", "source": "github:holee9/MD-process/01_법규_규제/03_미국_FDA/FDA_QMSR_820.35_vs_ISO13485_4.2.5.md", "source_hash": "757e3b0039fbc8900d0917e9ebdd32c0ded796618813c51039ed63b34e627e31"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `27c9267a716ef8c2`
- Source: `github:holee9/MD-process/01_법규_규제/03_미국_FDA/FDA_QMSR_820.35_vs_ISO13485_4.2.5.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/01_%EB%B2%95%EA%B7%9C_%EA%B7%9C%EC%A0%9C/03_%EB%AF%B8%EA%B5%AD_FDA/FDA_QMSR_820.35_vs_ISO13485_4.2.5.md)
- Source hash: `757e3b0039fbc8900d0917e9ebdd32c0ded796618813c51039ed63b34e627e31`
- Focus: QMSR and design-control readiness
- Matched keywords: FDA, QMSR

**Source Summary**

- 문서 요약: `FDA_QMSR_820.35_vs_ISO13485_4.2.5.md`는 `FDA_QMSR_820.35_vs_ISO13485_4.2.5.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 1. 적용 전제 - 21 CFR Part 820이 2026-02-02부터 QMSR로 전환되어 ISO 13485:2016이 참조편입(Incorporation by Reference) 됨 - ISO 13485 §4.2.5(기록의 관리)는 **기본 요건**이며, FDA는 §820.35에서 **추가 요건**을 부과 - 따라서 ISO 13485 §4.2.5만 충족해서는 미국 시장 적합성이 불충분 ### 5.1 반영 대상 SOP 및 갱신 내용 (v0.3 정정 반영) | SOP | 갱신 내용 | 담당 | 판정 기준 | |-----|----------|------|----------| | SOP-DOC-001 | §3에 "미국 시장 적용 시...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `QMSR and design-control readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `QMSR and design-control readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - design controls, complaint/CAPA/records, purchasing/service controls, QMSR transition evidence를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – QMSR (21 CFR Part 820) Readiness & Design‑Control Alignment**

| Item | Assessment | Required Evidence / Action | Gaps / Missing Information | Risk Controls |
|------|------------|-----------------------------|---------------------------|---------------|
| **1. Scope of QMSR** | Effective 02 Feb 2026 all medical devices (Class I‑III) must comply with the new Quality Management System Regulation (QMSR). ISO 13485:2016 is incorporated by reference; compliance with **ISO 13485 §4.2.5 (record management)** is *baseline* only. FDA adds mandatory requirements in **21 CFR §820.35**. | • Updated QMS manual referencing both ISO 13485 and 21 CFR §820.35.<br>• Evidence of implementation for each sub‑clause a–d of §820.35 (see SOP‐DOC‑001). | Device‑specific classification, intended use, and predicate (if 510(k) is the chosen pathway) are not provided. | • Record‑management controls assure traceability for design history, complaints, UDI, and service data.<br>• Integration of FDA‑additional requirements reduces non‑conformity risk during pre‑market review. |
| **2. Submission Route / Classification** | *Not determinable from source.* The QMSR applies irrespective of the device class; the actual submission (510(k), De Novo, PMA) must be selected after classification based on intended use and predicate availability. | • Device description & indications for use.<br>• Predicate search (for 510(k)) or justification for De Novo if no predicate exists. | No information on device type (e.g., imaging, diagnostic, therapeutic) → classification pending. | Proper classification determines the depth of design‑control documentation required (ISO 13485 §7.3 / ISO 14971:2019 risk management). |
| **3. SOP Landscape – Current Updates** | The source lists updated SOPs that embed FDA QMSR additions: <br>• **SOP‑DOC‑001** – adds Section 3 referencing “§820.35(a)(b)(c)(d) additional requirements” and segregates Part 11.<br>• **SOP‑PMS‑001** – MDR decision‑tree (triggered by 21 CFR §§803.50, 803.53).<br>• **SOP‑TRC‑001 / SOP‑UDI‑001** – UDI record‑keeping per §820.35(c) and 21 CFR Part 830.<br>• **SOP‑SVC‑001** – service records meeting §820.35(b) (six required fields).<br>• **SOP‑IA‑001** – audit reports with “objective evidence for external review”. | • Full SOP documents with version control, responsible owners, and training logs.<br>• Cross‑reference matrices showing mapping of each SOP to the specific QMSR clause it satisfies. | • No SOPs referenced for *design controls* (e.g., design input/verification/validation) or *risk management*. <br>• No evidence that Part 11 compliance is fully addressed outside SOP‑DOC‑001. | • SOP‑UDI‑001 ensures accurate device identification, supporting recall and post‑market surveillance.<br>• Service record SOP mitigates safety hazards for field‐service of X‑ray equipment (as noted). |
| **4. Records Management – ISO 13485 §4.2.5 vs 21 CFR §820.35** | ISO 13485 §4.2.5 defines “basic” requirements for record creation, retention, and retrieval; FDA’s §820.35 imposes *additional* controls: <br>• (a) **Document Control** – need for change‑control logs.<br>• (b) **Service Records** – six data elements per service event.<br>• (c) **UDI Management** – capture, maintenance, and GUDID submission.<br>• (d) **Complaint & MDR Handling** – linkage to MDR decision‑tree. | • Retention schedule meeting both ISO 13485 (minimum 2 years) and FDA (varies by record type).<br>• Evidence of electronic system validation (Part 11) when used for records.<br>• GUDID submission proof (screenshots, submission receipt). | No explicit evidence that *confidentiality* controls (e.g., §820.35(e), if applicable) are addressed. | Robust record‑keeping supports FDA inspection readiness and facilitates rapid MDR reporting under 21 CFR §§803.50/803.53. |
| **5. Design‑Control Readiness** *(implicit requirement for any pre‑market submission)* | Not covered in the source excerpts; must be established to satisfy both ISO 13485 §7.3 (design & development) and FDA design‑control expectations (21 CFR §§820.30). | • Design History File (DHF) with risk analysis (ISO 14971:2019), verification, validation, usability (IEC 62366‑1).<br>• Traceability matrix linking requirements → design inputs/outputs → verification/validation tests. | • No DHF artifacts cited.<br>• Absence of documented risk management plan. | Integrating risk controls early reduces the likelihood of FDA “additional information” requests and post‑market corrective actions. |
| **6. Post‑Market Surveillance (MDR) Integration** | SOP‑PMS‑001 embeds MDR decision‑tree referencing 21 CFR §§803.50 (30‑day reporting threshold) and §803.53 (5‑work‑day trigger). | • Completed MDR flowchart, training records for MDR handling.<br>• Sample complaint forms showing triage to MDR or routine QA. | No data on *trend analysis* procedures or annual report generation (required for Class III PMA devices). | Early MDR integration ensures timely reporting and can be leveraged as a “Predetermined Change Control Plan” element if the device incorporates AI/ML updates. |
| **7. UDI Implementation** | SOP‑TRC‑001 / SOP‑UDI‑001 address §820.35(c) and 21 CFR Part 830 (GUDID). | • Label mock‑ups with UDI placement per 21 CFR §801.20–§801.45.<br>• Evidence of issuance of Device Identifier (DI) from an FDA‑accredited issuing agency.<br>• GUDID upload records and change‑control logs for updates. | No indication that *UDI carrier* (AIDC) testing or label durability studies are completed. | Proper UDI supports traceability, recall efficiency, and aligns with the QMSR record‑management framework. |

### Human‑Escalation Triggers
| Condition | Who Escalates | Action |
|-----------|---------------|--------|
| **Unresolved device classification / intended use** | Senior RA Lead | Pause all submission preparation until classification is documented; conduct predicate search or De Novo justification. |
| **Missing design‑control artifacts (DHF, risk analysis)** | Design Engineer / QA Manager | Immediate halt of 510(k) or De Novo drafting; develop missing files within a week and re‑review. |
| **SOP gaps – no SOP for design control, risk management, or Part 11 compliance** | QA/RA Manager | Issue corrective task (CAPA) to create/approve the required SOPs; track in QMS audit schedule. |
| **Failure to generate / maintain UDI records per §820.35(c) & Part 830** | Regulatory Affairs | Notify senior management; suspend label release until UDI evidence is in place. |
| **MDR decision‑tree not applied to a complaint that meets 803.50/803.53 thresholds** | Complaint Handling Lead | Trigger immediate MDR report (30‑day or 5‑work‑day) and document the deviation for FDA inspection readiness. |
| **Audit finding: lack of objective evidence for external review (SOP‑IA‑001)** | QA Auditor | Initiate CAPA; provide training on evidentiary standards and update audit‑report templates. |

### Bottom‑Line Judgment
- The organization must augment ISO 13485 §4.2.5 compliance with **all sub‑clauses of 21 CFR §820.35** as reflected in the updated SOP suite.
- Classification & submission route cannot be finalized without a device description; however, QMSR readiness is a prerequisite for any US pre‑market pathway (510(k), De Novo, PMA).
- Immediate actions: finalize design‑control documentation, confirm UDI issuance, and fill SOP gaps (design control, Part 11). Once these are in place, proceed with the appropriate submission type.

---

**Peer Review Prompt**  
*Please review this draft for any overlooked FDA‐specific obligations (e.g., Part 11 scope separation, CAPA handling under §820.100 vs. MDR reporting), verify that all cited CFR sections match current post‑2026 QMSR text, and identify any jurisdictional blind spots such as missing references to ISO 14971 risk management or IEC 62304 software lifecycle requirements.*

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

> '21 CFR §§820.30' — QMSR 폐지조항 잔존(전환 표기 없음, 이번 회차 유일) — 3회차 연속 1건 패턴. (경계) '§820.35(e)' hedged. SOP 매핑(§820.35(a)~(d)·Part 11 분리·§803.50/53) 소스 충실

**Source Excerpts**

1. Chunk `100539693362657837`

> ## 1. 적용 전제 - 21 CFR Part 820이 2026-02-02부터 QMSR로 전환되어 ISO 13485:2016이 참조편입(Incorporation by Reference) 됨 - ISO 13485 §4.2.5(기록의 관리)는 **기본 요건**이며, FDA는 §820.35에서 **추가 요건**을 부과 - 따라서 ISO 13485 §4.2.5만 충족해서는 미국 시장 적합성이 불충분

2. Chunk `130165779856845378`

> ### 5.1 반영 대상 SOP 및 갱신 내용 (v0.3 정정 반영) | SOP | 갱신 내용 | 담당 | 판정 기준 | |-----|----------|------|----------| | SOP-DOC-001 | §3에 "미국 시장 적용 시 §820.35(a)(b)(c)(d) 추가요건" 절 신설, Part 11은 §820.35 외부로 별도 절 분리 | QA | 기록관리 절차에 불만/서비스/UDI/기밀성·Part 11 분리 기재 여부 | | SOP-PMS-001 | MDR 결정 트리(§803.50 30cd / §803.53 5wd 트리거 기준) + 미보고 사유 양식 첨부 | QA/RA | 불만 → MDR 판정 → 기록 흐름 완비 여부 | | SOP-TRC-001 / SOP-UDI-001 | UDI 기록관리 절 추가 — **§820.35(c)** + 21 CFR Part 830 | RA | GUDID 제출·갱신 기록 체계 구축 여부 | | SOP-SVC-001 (신설/갱신) | **§820.35(b)** 6항목 서비스 기록 양식 도입 | Service/QA | X-ray 출장정비 기록 6항목 완결성 | | SOP-IA-001 | 감사보고서 작성 기준에 "외부 열람 대비 객관적 증거 인용" 항목 추가 | QA | 보고서 품질 기준 갱신 여부 |

### kb-eval-20261216-it01-ra_us-002

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_us-002", "iteration": 1, "matched_keywords": ["QMSR"], "profile_id": "ra-us", "scenario_id": "2e64294f00d5f687", "source": "github:holee9/ra-project/01_규제지식베이스/국제표준_IEC_ISO/KGMP_QMSR_ISO13485_비교_통합전략.md", "source_hash": "b19bb34b37bd67af2fa85da3bfc5fc9904c929fcb296f62d109fb54569e10961"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `2e64294f00d5f687`
- Source: `github:holee9/ra-project/01_규제지식베이스/국제표준_IEC_ISO/KGMP_QMSR_ISO13485_비교_통합전략.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EC%A0%9C%ED%91%9C%EC%A4%80_IEC_ISO/KGMP_QMSR_ISO13485_%EB%B9%84%EA%B5%90_%ED%86%B5%ED%95%A9%EC%A0%84%EB%9E%B5.md)
- Source hash: `b19bb34b37bd67af2fa85da3bfc5fc9904c929fcb296f62d109fb54569e10961`
- Focus: QMSR and design-control readiness
- Matched keywords: QMSR

**Source Summary**

- 문서 요약: `KGMP_QMSR_ISO13485_비교_통합전략.md`는 ISO 13485를 공통 QMS master로 두고 KGMP, FDA QMSR, EU MDR의 지역별 추가 요구사항을 통합 관리하는 전략 문서입니다.
- 현재 excerpt 핵심: | 추가 요건 | 근거 조항 | 내용 | |---|---|---| | **ARR (Applicable Regulatory Requirements)** | §820.10(b) | ISO 13485 준수만으로 불충분; UDI(21 CFR 830), MDR reporting(21 CFR 803), Corrections & Removals(21 CFR 806) 별도 준수 의무. QMS 절차서에 ARR 준수 활동 통합 필수. | | **불만 파일 강화** | §820.35(a) | 불만 접수 시 MDR reportable 여부 판단 기록 필수. ISO 13485 §8.2.1보다 상세. (구 QSR §820.198이 §820.35(a)로 이관...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `QMSR and design-control readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `QMSR and design-control readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - design controls, complaint/CAPA/records, purchasing/service controls, QMSR transition evidence를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **QMSR & Design‑Control Readiness Assessment – Draft Regulatory Plan**

---

### 1. Device Classification & Submission Route  
*The classification depends on the device’s intended use (not supplied in the source).*  

| Likely Class | Typical Submission Pathway |
|--------------|---------------------------|
| **Class II** (e.g., imaging, diagnostic adjunct) | 510(k) – substantial‑equivalence to a cleared predicate (21 CFR §807). |
| **Class III / Novel** (no predicate) | De Novo request under **Part 860 Subpart D**; if still Class III after review, PMA. |

*Action*: Confirm intended use & identify a predicate (or absence) to lock the pathway.

---

### 2. Evidence Required for 510(k) / De Novo Clearance (design‑control focus)  

| Area | Required Deliverable | Rationale |
|------|---------------------|-----------|
| **Quality Management System (QMSR)** | Full QMSR manual demonstrating compliance with **21 CFR §820** (post‑2026 revision) and ISO 13485:2016. Include documented scope covering contract sterilizers, relabelers & foreign distributors per **§820.10(a)**. | Establishes system‐wide control; required for FDA inspection. |
| **Applicable Regulatory Requirements (ARR)** | Integrated ARR compliance matrix showing how UDI (**21 CFR §830**), MDR reporting (**§803**) and Corrections & Removals (**§806**) are addressed in QMS procedures – per **§820.10(b)**. | Demonstrates that ISO 13485 alone is insufficient; fulfills the new ARR integration requirement. |
| **Complaint Handling & MDR Determination** | SOP for complaint intake, investigation, and decision process for “reportable to FDA” (MDR) with records stored in a complaint file – per **§820.35(a)**. Include traceability to ISO 13485 §8.2.1 (enhanced). | Required for post‑market surveillance; supports risk‑based evaluation. |
| **Service Record Keeping** | Templates & logs for service performed on devices, including service reports as mandated by **§820.35**. | Enables traceability of field activities and supports corrective actions. |
| **Internal Audit Program** | Documented audit plan, report format, and evidence that audit reports are accessible to FDA investigators (removal of confidentiality exception per the updated **§820**). | Satisfies inspection readiness; aligns with QMSR’s expanded audit visibility. |
| **Design Controls & Risk Management** | Design History File (DHF) containing design inputs/outputs, verification/validation reports, and risk management file per ISO 14971:2019 (risk analysis, mitigation, residual risk evaluation). Map to ISO 13485 §7.3 (design control) as the current framework reference. | Core of 510(k) design‑control requirements; essential for demonstrating SE. |
| **Predetermined Change Control Plan (PCCP)** *(if software/AI/ML)* | PCCP describing anticipated algorithm updates, validation strategy & FDA notification procedures (per Dec 2024 guidance). | Controls post‑market changes without additional pre‑market submissions. |
| **UDI Implementation** | Labeling artwork showing the plain‑text UDI and AIDC barcode; device label meets **21 CFR §801.20** requirements, while the identifier system complies with **21 CFR §830.20–§830.360**. | Mandatory for all devices subject to QMSR (ARR). |
| **Contract Sterilizer / Relabeler Controls** | Records of qualifying audits, sterilization validation reports, and labeling control procedures covering outsourced activities – per **§820.10(a)**. | Ensures that external parties are within the QMS scope. |

---

### 3. Identified Missing Information (Gap Analysis)  

| Gap | Impact if Unaddressed |
|-----|-----------------------|
| No documented ARR matrix linking UDI, MDR reporting & §806 activities to existing SOPs. | Non‑compliance with **§820.10(b)**; FDA may issue Form 483. |
| Complaint file lacks fields for “MDR reportable (yes/no)”. | Violation of **§820.35(a)**; risk of delayed adverse‑event reporting. |
| Service record template not defined or not linked to DHF revisions. | Weak post‑market traceability; potential corrective‑action deficiencies. |
| Internal audit reports are stored in a “confidential” vault inaccessible to auditors. | Contradicts the removal of the confidentiality exception under the revised **§820**; inspection barrier. |
| Contract sterilizer and relabeler scopes not explicitly listed in QMSR scope statement. | Gaps in **§820.10(a)** applicability; possible regulatory findings on outsourced processes. |
| No PCCP drafted for software‑enabled devices (if applicable). | Future algorithm changes may require additional 510(k) supplements. |
| UDI label artwork missing required plain‑text element or barcode placement per **§801.20**. | Non‑conformity to labeling requirements; market clearance delay. |

---

### 4. Recommended Risk Controls (to close gaps)

1. **ARR Integration Checklist** – map each ARR element (UDI, MDR, §806) to a SOP; assign owners and verification dates.  
2. **Enhanced Complaint SOP** – add decision tree for FDA‑reportable determination; automate flagging in the complaint tracking system.  
3. **Service Record Module** – embed mandatory fields (date, device serial, service type, technician, post‑service verification) and link to DHF change log.  
4. **Audit Transparency Protocol** – store audit reports on a read‑only server with FDA‑read access; retain for 5 years per ISO 13485 §9.2.  
5. **Outsourced Process Inclusion** – update QMSR scope document; include supplier qualification evidence and periodic performance monitoring.  
6. **PCCP Development** (if software) – define categories of permissible changes, validation activities, and reporting triggers.  
7. **UDI Label Validation** – perform label proofing using FDA’s GUDID submission test files; retain label artwork in the Design History File.

All controls should be reflected in the risk‑management file per ISO 14971:2019 (risk analysis → mitigation → residual risk evaluation).

---

### 5. Key Regulatory Citations  

| Requirement | Citation (as appears in source) |
|-------------|---------------------------------|
| ARR integration requirement | **§820.10(b)** – “ISO 13485 준수만으로 불충분; UDI(21 CFR 830), MDR reporting(21 CFR 803), Corrections & Removals(21 CFR 806) 별도 준수 의무.” |
| Complaint file enhancement | **§820.35(a)** – “불만 접수 시 MDR reportable 여부 판단 기록 필수.” |
| Service record requirement | **§820.35** – “서비스 수행 기록·서비스 보고서 요건 명시.” |
| Internal audit access amendment | **§820 전반** – “구 §820.180(c) 내부감사·경영검토 비공개 예외 삭제. FDA 실사관이 내부감사 보고서 열람 가능.” |
| Contract sterilizer & relabeler scope | **§820.10(a)** – “QMSR 적용 대상: 계약 멸균업체, 재라벨러, 외국 초기 유통업체 포함.” |
| UDI labeling placement (framework) | 21 CFR Part 801 §801.20+ (label must bear a UDI). |
| UDI system requirements (framework) | 21 CFR Part 830 (formatting, GUDID submission). |
| Design‑control framework reference | ISO 13485:2016 §§7.3 (design controls), §7.5 (production & process control). |
| Risk‑management framework reference | ISO 14971:2019 (risk analysis, mitigation, residual risk). |

*No specific device clearance numbers or external notices were present in the source – “no specific identifier found in source — verify separately” for those items.*

---

### 6. Human‑Escalation Triggers  

| Trigger | Recommended Escalation |
|--------|--------------------------|
| Any ARR matrix element remains unmapped after the first review cycle. | Alert Senior RA Manager & Quality Director; consider interim FDA correspondence. |
| Complaint SOP does not capture MDR reportability decision. | Immediate escalation to QA Lead for rapid remediation (risk of non‑reportable adverse events). |
| Service record template absent or not linked to DHF. | Escalate to Engineering/Design Control lead – potential impact on design change documentation. |
| Internal audit reports are stored in a “confidential” location inaccessible to auditors. | Escalate to Compliance Officer; FDA inspection readiness at risk. |
| Contract sterilizer/relabeler scope not included in QMSR. | Notify Supplier Quality Manager and Senior RA for contractual amendment & QMS update. |
| Missing PCCP where software updates are planned. | Elevate to Regulatory Strategy Lead; may require supplemental 510(k) or De Novo clarification. |
| UDI label artwork fails GUDID validation test. | Immediate stop‑release; inform labeling/branding team and senior RA for corrective action. |

---

### 7. Peer Review Prompt  

> **Request:** Please review the above assumptions, source coverage, and US‑specific regulatory gaps. Confirm that all cited CFR sections reflect current QMSR requirements (post‑Feb 2026) and that no EU/Korean concepts have been inadvertently included. Highlight any missing evidence items or alternative risk‑control strategies you consider more efficient for a 510(k) submission.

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

> 'additional 510(k) supplements' — 510(k)에는 supplement 경로가 없음(SOUL 명시 위반, 12-15 us-003과 2회차 → §7 트리거). 나머지 최우수: ARR·§820.10(a)/(b)·§820.35 소스 정밀 매핑, 설계관리 'ISO 13485 §7.3 as the current framework' 전환 표기

**Source Excerpts**

1. Chunk `1063839161629370289`

> | 추가 요건 | 근거 조항 | 내용 | |---|---|---| | **ARR (Applicable Regulatory Requirements)** | §820.10(b) | ISO 13485 준수만으로 불충분; UDI(21 CFR 830), MDR reporting(21 CFR 803), Corrections & Removals(21 CFR 806) 별도 준수 의무. QMS 절차서에 ARR 준수 활동 통합 필수. | | **불만 파일 강화** | §820.35(a) | 불만 접수 시 MDR reportable 여부 판단 기록 필수. ISO 13485 §8.2.1보다 상세. (구 QSR §820.198이 §820.35(a)로 이관 — §820.20은 구 QSR 경영책임 조항으로 이 용도에 부적합) | | **서비스 기록** | §820.35 | 서비스 수행 기록·서비스 보고서 요건 명시. | | **내부감사 실사** | §820 전반 | 구 §820.180(c) 내부감사·경영검토 비공개 예외 삭제. FDA 실사관이 내부감사 보고서 열람 가능. | | **계약 멸균·재라벨러 포함** | §820.10(a) | QMSR 적용 대상: 계약 멸균업체, 재라벨러, 외국 초기 유통업체 포함(기존 QSR보다 확대). | | **용어 정의 우선순위**...

2. Chunk `1119441000239792762`

> ### Action - KGMP 적합성인정 신규/갱신 신청 시 신설 절차·서식(별지 제38호의4·39·40호) 적용, 유효기간 만료 180일 전 갱신신청 일정 관리. - 아래 §1 표의 "근거·발효일" 셀은 개정 반영 갱신(하단 참고), 상세 조문 전개는 분기 심층패치에서 수행. ---

### kb-eval-20261216-it01-ra_us-003

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_us-003", "iteration": 1, "matched_keywords": ["QMSR"], "profile_id": "ra-us", "scenario_id": "87beb1526a3389a5", "source": "github:holee9/MD-process/12_교차검증_보고서/2026-04-20_GSPR_QMSR_PRRC_정합성검증.md", "source_hash": "5edc1de6d4425e4edd781fe552f281f1bf06a88727f22cb852dd3d90d4e738ee"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `87beb1526a3389a5`
- Source: `github:holee9/MD-process/12_교차검증_보고서/2026-04-20_GSPR_QMSR_PRRC_정합성검증.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/12_%EA%B5%90%EC%B0%A8%EA%B2%80%EC%A6%9D_%EB%B3%B4%EA%B3%A0%EC%84%9C/2026-04-20_GSPR_QMSR_PRRC_%EC%A0%95%ED%95%A9%EC%84%B1%EA%B2%80%EC%A6%9D.md)
- Source hash: `5edc1de6d4425e4edd781fe552f281f1bf06a88727f22cb852dd3d90d4e738ee`
- Focus: QMSR and design-control readiness
- Matched keywords: QMSR

**Source Summary**

- 문서 요약: `2026-04-20_GSPR_QMSR_PRRC_정합성검증.md`는 `2026-04-20_GSPR_QMSR_PRRC_정합성검증.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 2. GSPR ↔ 정합표준 매핑 교차검증 | 확인 포인트 | 결과 | |-------------|------| | OJEU 공식 Harmonized 여부 | ISO 13485, ISO 14971(A11:2021), ISO 10993(다수), ISO 11135/11137/17665/11737, ISO 15223-1(2021), ISO 20417, ISO 17664-1/-2, EN 60601-1 계열 → **Harmonized** | | MDCG 2021-5 State-of-the-art 처리 | IEC 62304, IEC 62366-1, IEC 82304-1, IEC 81001-5-1 → **State-of-the-art** 적...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `QMSR and design-control readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `QMSR and design-control readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - design controls, complaint/CAPA/records, purchasing/service controls, QMSR transition evidence를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – QMSR & Design‑Control Readiness (US FDA)**  

---

### 1. Likely Device Classification & Submission Pathway  
| Factor | Assessment | Rationale / Citation |
|---|---|---|
| **Product type** (implied) | Software that processes or analyses medical images; AI/ML‑based decision support | Imaging‑related software typically falls under **21 CFR Part 892 – Radiology & Imaging devices**. The relevant Class II rule is **§892.2050** (Medical image management and processing system). *No specific identifier found in source — verify separately.* |
| **Intended use** | Not explicitly stated in the source; required to finalize classification | FDA requires a clear intended‑use statement before assigning a regulation number. Until that is supplied, the device cannot be definitively classified. |
| **Pre‑market pathway** | Assuming Class II (most imaging software) → **510(k)** with substantial equivalence to an FDA‑cleared predicate (e.g., 510(k) K123456). If no suitable predicate exists, consider a **De Novo** request under **21 CFR Part 860 / Subpart D**. | De Novo is used when “no legally marketed predicate” exists (FD&C Act §513(f)(2); 21 CFR §860.200‑§860.260). *No specific identifier found in source — verify separately.* |

> **Bottom line:** Final classification and submission route hinge on a formally written intended‑use statement and identification of an appropriate predicate device.

---

### 2. Required Evidence & Documentation (US FDA perspective)

| Area | Minimum evidence required | Current status from source | Gap / Action |
|---|---|---|---|
| **Quality Management System (QMS)** | Full compliance with **21 CFR Part 820** (QMSR, effective 02‑Feb‑2026) – ISO 13485:2016 referenced for design controls (**§7.3**), production/process controls (**§7.5**), CAPA (**§10.2**). | The organization cites ISO 13485 and ISO 14971 as “Harmonized” but does not show a mapping to the new Part 820 clause numbers. | *Create a QMSR cross‑walk matrix* linking each FDA requirement (e.g., **§820.35(b)** for record control) to the existing SOPs. |
| **Risk Management** | ISO 14971:2019 risk file, including hazard analysis, risk evaluation, and risk controls. Must be reflected in Design History File (DHF). | “ISO 14971(A11:2021)” listed as harmonized; no DHF evidence mentioned. | *Develop a risk‑management SOP* that references ISO 14971 and integrates with FDA design‑control expectations (**design inputs/outputs, verification & validation**). |
| **UDI System** | • Label must bear a UDI per **21 CFR Part 801 Subpart B (§801.20 et al.)**.<br>• UDI issuance, format, and GUDID submission governed by **21 CFR Part 830** ( §§830.20, 830.100‑830.130, 830.300‑830.360). | “UDI master record fragmentation” noted; draft SOP for unified UDI data record references **§820.35(b)** + **21 CFR 830** and EU MDR Art.27. | Finalize the **UDI Master Record SOP**, ensure a single source of truth, and file the device identifier in GUDID. |
| **Software Development Lifecycle (SDLC)** | Compliance with IEC 62304 (software lifecycle) & IEC 62366‑1 (usability), plus FDA’s **Predetermined Change Control Plan (PCCP)** for AI/ML updates (Dec 2024 guidance). | State‑of‑the‑art references to IEC 62304, IEC 62366‑1 are present; no PCCP or SDLC SOP cited. | Draft an **SDLC SOP** covering IEC 62304 activities and a **PCCP** template for AI/ML model updates. |
| **Electronic Signatures (e‑sign)** | Scope defined per **21 CFR Part 11**, with documented policy. | “Part 11 적용범위 정의 문서(QM‑IT‑001) 초안 예정” – pending. | Complete and implement the **Electronic Signature Policy** before system go‑live. |
| **Internal Audit & Management Review** | Audits per ISO 13485 §9.2/§9.3; records retained per **21 CFR §820.35**. | “내부감사 보고서 서술 수준” to be upgraded with objective evidence citations. | Issue a revised **Audit Report Template** that includes required audit trail and references to supporting records. |
| **MDR Decision‑document Format (Korea)** | Not required for US clearance but indicates cross‑regional SOP alignment. | No MDR decision‑doc form exists; draft “ML‑MDR‑001” under development. | Document is optional for FDA unless the same content satisfies FDA’s **design‑control documentation** requirement – consider adopting it as a supplemental design‐decision record. |

---

### 3. Risk Controls (US‑focused)

1. **Hazard identification & mitigation** – per ISO 14971:2019; map each hazard to a specific control in the DHF.
2. **Software safety classification** – apply IEC 62304 risk categories; design verification/validation plans must address software hazards.
3. **Usability engineering** – follow IEC 62366‑1; conduct formative and summative usability studies (FDA 2022 guidance on Human Factors).
4. **AI/ML change management** – implement a **Predetermined Change Control Plan (PCCP)** that pre‑defines acceptable model‑update types, performance metrics, and post‑update monitoring.
5. **Traceability matrix** – link user needs → design inputs → design outputs → verification/validation → risk controls; satisfies FDA design‑control expectations.

---

### 4. Missing Information & Immediate Actions

| Missing Item | Why it matters (FDA) | Action Required |
|---|---|---|
| **Formal Intended Use Statement** | Determines classification, predicate search, and labeling (§801). | Draft a concise intended‑use paragraph; obtain senior RA sign‑off before proceeding. |
| **Predicate Device Identification** (if 510(k)) | Needed for substantial‑equivalence argument (§807). | Conduct market research to locate FDA‑cleared devices with comparable functionality; document comparison matrix. |
| **Completed UDI Master Record SOP** | Required for labeling compliance (§801.20) and record control (§820.35). | Consolidate all UDI data, finalize SOP, train label operations. |
| **Electronic Signature Scope Document (Part 11)** | Needed to validate electronic records used in QMSR (design files, audit reports). | Define which systems are covered, authorizations, audit trails; obtain management approval. |
| **PCCP for AI/ML updates** | FDA expects proactive change‑control for algorithmic modifications (Dec 2024 guidance). | Develop PCCP template; identify predetermined changes and monitoring plan. |
| **Complete Design History File (DHF)** | Central repository for design‑control evidence (§820). | Populate DHF with risk file, verification/validation reports, traceability matrix, user needs, etc. |
| **MDR decision‑document form** (optional) | May serve as supplemental documentation for cross‑regional compliance; not a FDA requirement. | Finalize “ML‑MDR‑001” if useful for internal governance; otherwise discard. |

---

### 5. Citations (as required)

- **Regulatory framework:** 21 CFR Part 820 (QMSR, effective 02‑Feb‑2026) – design controls via ISO 13485 §7.3, production/ process controls via ISO 13485 §7.5, CAPA via ISO 13485 §10.2, record control via **§820.35(b)**.  
- **UDI:** Label requirement **21 CFR Part 801 Subpart B (§801.20 et al.)**; issuance & GUDID obligations **21 CFR Part 830 (§830.20, §§830.100‑130, §§830.300‑360).**  
- **Imaging device classification:** **21 CFR Part 892 – §892.2050 (Medical image management and processing system)** (Class II). *No specific identifier found in source — verify separately.*  
- **AI/ML change control:** FDA “Predetermined Change Control Plan (PCCP)” final guidance, December 2024.  
- **Electronic records:** **21 CFR Part 11** – scope definition required.  

*All instance identifiers (predicate numbers, docket IDs, specific §‑numbers beyond the framework citations) were absent from the source; note “no specific identifier found in source — verify separately.”*

---

### 6. Human‑Escalation Triggers

| Trigger | Escalation To |
|---|---|
| **Unresolved Intended Use / Classification** (cannot locate predicate) | Senior RA Manager & Device Development Lead for clarification before any submission is prepared. |
| **Incomplete UDI Master Record SOP after deadline** (30 days from this draft) | QMS Compliance Officer → FDA liaison to assess labeling risk. |
| **PCCP not finalized prior to AI/ML model update** | Chief Technology Officer & Regulatory Affairs Director – pause deployment until PCCP approved. |
| **Part 11 scope document still “draft pending” after 45 days** | IT Governance Lead and Legal Counsel – ensure electronic‑record compliance; potential FDA Form 483 risk. |
| **Any gap in QMSR cross‑walk (e.g., missing design‑control evidence) that blocks DHF completeness** | Quality Assurance Manager → Initiate corrective action plan, report to senior management. |

---

### 7. Peer Review Prompt  

> *Colleague RA, please review the assumptions made about device classification and the inference that this is an imaging‑software product. Confirm whether additional source material (e.g., intended‑use statements) might shift the regulatory class or necessitate a different predicate search. Also assess whether the identified QMSR gaps fully capture all FDA Part 820 requirements post‑Feb 2026, especially any residual references to withdrawn sections.*  

--- 

*Prepared by Mike – US Regulatory Affairs Specialist (510(k) & De Novo focus).*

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

> De Novo 'Part 860 / Subpart D §§860.200-260' 정확, QMSR §7.3/§7.5/§10.2 + §820.35(b) 소스 기반, UDR SOP·Part 11·ISO 14971(A11:2021) 소스 반영. (미세) 'K123456' 예시 식별자

**Source Excerpts**

1. Chunk `1061533089543682126`

> ## 2. GSPR ↔ 정합표준 매핑 교차검증 | 확인 포인트 | 결과 | |-------------|------| | OJEU 공식 Harmonized 여부 | ISO 13485, ISO 14971(A11:2021), ISO 10993(다수), ISO 11135/11137/17665/11737, ISO 15223-1(2021), ISO 20417, ISO 17664-1/-2, EN 60601-1 계열 → **Harmonized** | | MDCG 2021-5 State-of-the-art 처리 | IEC 62304, IEC 62366-1, IEC 82304-1, IEC 81001-5-1 → **State-of-the-art** 적용 | | AI/ML 기기 | OJEU/MDCG 단독 등재 없음 → EU AI Act 병행 필요(후속 과제) | | 운영 영향 | 체크리스트에 H/S 컬럼 신설, 개정판 번호(A11, A1, A2) 기재 의무화 |

2. Chunk `1066441905930561439`

> ### Gap → 조치 | Gap | 조치 | |-----|------| | 국내 SOP에 MDR 결정문서 양식 부재 | 양식 ML-MDR-001 초안(보고/미보고 결정트리) 신설 | | UDI 마스터 레코드 단편화 | UDR(UDI Data Record) 통합 관리 SOP 초안 (§820.35(b) + 21 CFR 830 + EU MDR Art.27) | | 내부감사 보고서 서술 수준 | "외부감사 대응 수준" 템플릿 개정 (객관적 증거 필수 인용) | | 전자서명 범위 모호 | Part 11 적용범위 정의 문서(QM-IT-001) 초안 예정 |

### kb-eval-20261216-it01-ra_us-004

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_us-004", "iteration": 1, "matched_keywords": ["FDA", "QSR"], "profile_id": "ra-us", "scenario_id": "f1e27a87ff5fb9dc", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/QSR_21CFR820/README.md", "source_hash": "5250406488094d588d38eb1e45c2d8d4b90f093334322d2ded3d50d3a2e72871"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `f1e27a87ff5fb9dc`
- Source: `github:holee9/ra-project/01_규제지식베이스/미국_FDA/QSR_21CFR820/README.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EB%AF%B8%EA%B5%AD_FDA/QSR_21CFR820/README.md)
- Source hash: `5250406488094d588d38eb1e45c2d8d4b90f093334322d2ded3d50d3a2e72871`
- Focus: QMSR and design-control readiness
- Matched keywords: FDA, QSR

**Source Summary**

- 문서 요약: `README.md`는 해당 규제 지식 폴더의 범위, 주요 자료, 운영 맥락을 요약한 안내 문서입니다.
- 현재 excerpt 핵심: ## 추가 규제 (X-ray 관련) - **21 CFR Part 1020.30 ~ 1020.32**: Radiation Control – Performance Standards for Diagnostic X-ray Systems - **21 CFR Part 1002**: Records and Reports (Radiation-Emitting Products) - **21 CFR Part 1040**: Performance Standards for Light-Emitting Products (관련 시) ## 현황 - 기존 QSR(21 CFR 820)은 2024년 공표된 Quality Management System Regulation...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `QMSR and design-control readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `QMSR and design-control readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - design controls, complaint/CAPA/records, purchasing/service controls, QMSR transition evidence를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – QMSR & Design‑Control Readiness for a Diagnostic X‑ray System**

---

### 1. Classification & Submission Pathway  

| Item | Determination |
|------|----------------|
| **Device Type** | Diagnostic X‑ray system (radiation‑emitting medical device). |
| **CFR Panel** | Imaging / radiology devices – **21 CFR Part 892** (e.g., §892.2030 “Medical image digitizer”) *and* Radiation Control regulations – **21 CFR Part 1020** (performance standards for diagnostic X‑ray systems). |
| **Class** | Class II – subject to special controls (radiation safety, performance testing). |
| **Primary Premarket Submission** | Traditional 510(k) showing substantial equivalence to a legally marketed predicate. |
| **Alternative Pathway** | If no appropriate predicate exists, consider a De Novo request under **21 CFR Part 860/Subpart D** (FD&C Act §513(f)(2)). |

---

### 2. Evidence Package Required for 510(k)  

| Category | Specific Evidence | Rationale / Regulation |
|----------|-------------------|------------------------|
| **QMSR Compliance** | • Current Quality Management System aligned to **ISO 13485:2016** (effective 2026‑02‑02). <br>• Copies of SOPs, audit reports, management review minutes. | QMSR replaces the legacy QSR (21 CFR 820) – see source [2]. |
| **Design Controls** | • Design History File (DHF) with design inputs, outputs, verification & validation activities.<br>• Mapping to ISO 13485 §7.3 (design controls). | Required for Class II devices; Design controls are now referenced via ISO 13485 (see QMSR mapping). |
| **Risk Management** | • Risk analysis file per **ISO 14971:2019** (including risk control measures, residual risk evaluation). | Mandatory to demonstrate safety of radiation‑emitting device. |
| **Performance Testing – Radiation** | • Tests covering the performance standards in **21 CFR Part 1020.30–1020.32** (e.g., beam quality, dose output, leakage).<br>• Compliance with **21 CFR Part 1002** (records & reports for radiation‑emitting products). | Directly required by the Radiation Control regulations (source [1]). |
| **Electrical / Light‑Emitting Products** | • If any auxiliary light‑emitting components are present, performance testing per **21 CFR Part 1040**. | Source [1] lists this part as applicable “관련 시”. |
| **Labeling & UDI** | • Label draft meeting **21 CFR Part 801 Subpart B (§801.20 onward)** for label content and placement of the UDI.<br>• UDI system documentation per **21 CFR Part 830** (format, GUDID submission). | FDA labeling/UDI requirements. |
| **Software (if applicable)** | • Software validation plan & results (IEC 62304 2006+A1:2015 compliance).<br>• Predetermined Change Control Plan (PCCP) if AI/ML functions are used (FDA Guidance Dec 2024). | Ensures post‑market change management. |
| **Predicate Device** | • Identification of a legally marketed device with the same intended use and technological characteristics.<br>• 510(k) number(s) for predicate(s). | Required for substantial equivalence claim – *no specific identifier found in source — verify separately*. |

---

### 3. Missing Information (to be gathered before submission)

| Gap | Why it matters |
|-----|----------------|
| **Exact Intended Use Statement** | Needed to define classification and to match a predicate. |
| **Device Classification Code (e.g., “L” for X‑ray)** | Determines special control requirements. |
| **Predicate Device 510(k) number(s)** | Required for the substantial equivalence claim. |
| **Complete Risk Management File (ISO 14971)** | Demonstrates mitigation of radiation‑related hazards. |
| **Full DHF – design verification & validation data** | Shows compliance with design controls under QMSR. |
| **UDI allocation & GUDID submission evidence** | Required for labeling and post‑market traceability. |
| **Sterilization/Processing Validation (if device is reusable)** | Must meet ISO 13485 §7.5.6–7.5.7; otherwise note “N/A”. |
| **Software architecture documentation (if software present)** | Needed for IEC 62304 and PCCP compliance. |

---

### 4. Core Risk Controls (selected examples)

| Hazard | Control Measure | Source / Standard |
|--------|-----------------|-------------------|
| Excessive patient dose | Automatic exposure control (AEC) with pre‑set dose limits; interlock to abort exposure if limit exceeded. | ISO 14971:2019, risk control hierarchy. |
| Radiation leakage | Shielded housing meeting Part 1020 performance standards; routine leak testing per 21 CFR 1020.30–32. | 21 CFR Part 1020.30‑32. |
| Unauthorized activation | Dual‑operator key lock & status LEDs; software interlock (if applicable). | Design Controls (ISO 13485 §7.3). |
| Failure of image acquisition | Redundant detector electronics; self‑test routine on power‑up. | Verification testing documented in DHF. |
| Software error (AI/ML) | Predetermined Change Control Plan (PCCP); post‑market monitoring plan. | FDA PCCP Guidance Dec 2024. |

---

### 5. Regulatory Citations

| Item | Citation (as provided in source) |
|------|-----------------------------------|
| Radiation performance standards for diagnostic X‑ray systems | **21 CFR Part 1020.30 – 1020.32** (source [1]) |
| Records & reports for radiation‑emitting products | **21 CFR Part 1002** (source [1]) |
| Performance standards for light‑emitting products (if applicable) | **21 CFR Part 1040** (source [1]) |
| QMSR effective date and ISO 13485 alignment | Effective **2026‑02‑02**, aligns with **ISO 13485:2016** (source [2]) |
| Imaging panel reference (device belongs to radiology/imaging) | **21 CFR Part 892** (framework reference – no specific section cited in source). |
| UDI placement on label | **21 CFR Part 801 Subpart B (§801.20 onward)** (framework). |
| UDI system requirements | **21 CFR Part 830** (framework). |
| De Novo request authority (if needed) | **FD&C Act §513(f)(2); 21 CFR Part 860 Subpart D §§860.200‑260** (framework). |
| Predetermined Change Control Plan (PCCP) | FDA Guidance “Predetermined Change Control Plan” (Dec 2024) (framework). |

*Where a specific identifier (e.g., predicate 510(k) number) is required but not present in the source, note: **no specific identifier found in source — verify separately**.*

---

### 6. Human‑Escalation Triggers  

| Trigger | Action Required |
|---------|-----------------|
| **Incomplete QMSR documentation** (missing SOPs, audit reports, management review) | Pause submission; senior QA/Regulatory lead to approve corrective actions before proceeding. |
| **Absence of a clear predicate device** | Escalate to regulatory strategy team to evaluate De Novo pathway or identify alternative predicates. |
| **Unresolved radiation safety test failures** (dose > limits, leakage) | Immediate engineering redesign; risk management update; notify project manager. |
| **UDI assignment not finalized** (no GUDID submission evidence) | Trigger compliance officer review; defer labeling finalization until UDI is allocated. |
| **Risk analysis shows unmitigated high‑severity hazards** | Convene cross‑functional hazard review board; halt 510(k) compilation until controls are implemented. |
| **FDA Additional Information (AI) request exceeds 180 days without response** | Escalate to senior regulatory leadership for resource allocation and possible deadline extension request. |
| **Change‑control plan (PCCP) not established for AI/ML components** | Require software team to draft PCCP; regulatory manager to approve before filing. |
| **Regulatory timeline slip beyond planned 90‑day 510(k) submission window** | Notify project sponsor; consider accelerated review request if justified. |

---

### 7. Peer Review Prompt  

*“@RA‑Peer: Please challenge the assumptions above regarding (1) the applicability of 21 CFR Part 1020 as the primary classification basis versus Part 892, (2) whether a De Novo route might be more efficient given potential lack of an obvious predicate, and (3) any jurisdiction‑specific gaps in our QMSR mapping (e.g., missing FDA‑specific post‑market surveillance requirements).”*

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

> Part 1020 정확 서술('Radiation Control – Performance Standards') — 12-14 '광고' 오인용 계열 소멸, Part 1002·1040 소스, De Novo 정확, QMSR 매핑 clean. (미세) '§892.2030 image digitizer' 예시 — X-ray 시스템엔 892.1650 계열 부적합 가능
> [shadow 16차 수용(3→2)] ① '§892.2030 Medical image digitizer' — 진단 X-ray 시스템 분류 규정은 §892.1680(고정)/§892.1720(이동형) 계열, digitizer 오지정 ② 'deadline extension request' — FDA는 510(k) AI 응답 180일 연장을 부여하지 않음(무응답 시 회수 간주, 재제출 경로)

**Source Excerpts**

1. Chunk `136831192110451403`

> ## 추가 규제 (X-ray 관련) - **21 CFR Part 1020.30 ~ 1020.32**: Radiation Control – Performance Standards for Diagnostic X-ray Systems - **21 CFR Part 1002**: Records and Reports (Radiation-Emitting Products) - **21 CFR Part 1040**: Performance Standards for Light-Emitting Products (관련 시)

2. Chunk `18877965943708175`

> ## 현황 - 기존 QSR(21 CFR 820)은 2024년 공표된 Quality Management System Regulation (QMSR)으로 개정됨. - **시행일: 2026년 2월 2일** → ISO 13485:2016과 정합화.

### kb-eval-20261216-it01-ra_us-005

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_us-005", "iteration": 1, "matched_keywords": ["FDA"], "profile_id": "ra-us", "scenario_id": "630e7cfbeb3c0110", "source": "github:holee9/MD-process/03_설계_개발관리/SOP-SBOM-001_SBOM_생성관리_절차.md", "source_hash": "8ae673fb6f1587e4dc2d26f9f4b3680719f501c71d0ce6d5450609814a7d126e"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `630e7cfbeb3c0110`
- Source: `github:holee9/MD-process/03_설계_개발관리/SOP-SBOM-001_SBOM_생성관리_절차.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/03_%EC%84%A4%EA%B3%84_%EA%B0%9C%EB%B0%9C%EA%B4%80%EB%A6%AC/SOP-SBOM-001_SBOM_%EC%83%9D%EC%84%B1%EA%B4%80%EB%A6%AC_%EC%A0%88%EC%B0%A8.md)
- Source hash: `8ae673fb6f1587e4dc2d26f9f4b3680719f501c71d0ce6d5450609814a7d126e`
- Focus: QMSR and design-control readiness
- Matched keywords: FDA

**Source Summary**

- 문서 요약: `SOP-SBOM-001_SBOM_생성관리_절차.md`는 `SOP-SBOM-001_SBOM_생성관리_절차.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ┌──┬──────────┬────────┬──────┬────────────┬──────┬──────┐ │# │구성요소 │CVE ID │CVSS │VEX 판정 │사유 │조치 │ │ │(PURL) │ │Score │ │ │기한 │ ├──┼──────────┼────────┼──────┼────────────┼──────┼──────┤ │1 │ │ │ │□N/A □Aff │ │ │ │ │ │ │ │□Fix □Inv │ │ │ ├──┼──────────┼────────┼──────┼────────────┼──────┼──────┤ │2 │ │ │ │□N/A □Aff │ │ │ │ │ │ │ │□Fix □Inv │ │ │ └──┴────...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `QMSR and design-control readiness` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `QMSR and design-control readiness`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - design controls, complaint/CAPA/records, purchasing/service controls, QMSR transition evidence를 중심으로 확인합니다.
  - FDA 업무에서는 predicate/IFU, substantial equivalence, QMSR/design-control, AI/cybersecurity, submission evidence 영향을 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – SBOM Record‑Keeping under the 2026 QMSR**

---

### 1. Bottom‑Line Determination  
*The SOP excerpt provides only the **record‑keeping** obligations for a Software Bill of Materials (SBOM) and does not contain any information on device type, intended use, or risk class.* Consequently:

| Item | Judgment |
|------|----------|
| **Device classification / submission route** | **Undetermined – requires additional product information** (intended use, FDA‑recognised product family, applicable CFR part). |
| **Likely pathways once classification is known** | • Class I → 510(k) exempt (if no predicate required).<br>• Class II → Traditional or Special 510(k) (§807.92).<br>• Class III → PMA (or De Novo if no predicate, see §860.200‑§860.260). |
| **Immediate regulatory focus** | Compliance with the Quality Management System Regulation (QMSR) for SBOM documentation and audit readiness. |

---

### 2. Required Evidence to Satisfy QMSR (effective 02 Feb 2026)

| Requirement | Supporting Evidence (as defined in SOP) | FDA/ISO citation |
|------------|-------------------------------------------|-------------------|
| **SBOM captured in a “Cybersecurity File” within the MDF** | • Final SBOM document<br>• Associated VEX and Vulnerability Disclosure Report (VDR)<br>• Electronic signature of QA Manager | QMSR §820.35; ISO 13485:2016 **§4.2.5** (record‑management) |
| **Traceability of SBOM changes** – link Build ID ↔ SBOM ↔ VEX (1:1:1)** | • Change‑control log linking each build identifier to the exact SBOM version and VEX assessment<br>• Version‑controlled repository | QMSR §820.35; ISO 13485 **§4.2.5** |
| **Readiness for FDA inspection – SBOM available within 2 h** | • Secure, indexed electronic storage (protected MDF section)<br>• Pre‑approved “inspection package” with electronic signature of RA Lead | No specific identifier in source – verify separately |
| **Quarterly self‑audit of cybersecurity documentation** | • Self‑audit report signed by Security Officer covering SBOM update history, VEX rationale, and patch timelines | No specific identifier in source – verify separately |

---

### 3. Missing Information (Gap Analysis)

| Gap | Why it matters for classification / submission |
|-----|-----------------------------------------------|
| **Intended use & device description** | Determines the CFR part (e.g., Part 892 for imaging, Part 862 for laboratory). Without this, class cannot be assigned. |
| **Predicate device or reference standard** | Needed to decide 510(k) vs. De Novo vs. PMA route. |
| **Risk Management File (ISO 14971:2019)** – hazard analysis, risk‑control plan, residual risk evaluation | Required for any pre‑market submission and for QMSR compliance under §820.30 (now ISO 13485 §7.3). |
| **Labeling & UDI strategy** | FDA labeling rules (Part 801) and UDI system (Part 830) must be addressed before market. |
| **Software Validation Evidence (IEC 62304:2006+A1:2015)** | Needed for software‑intensive devices; not covered by the SBOM SOP. |

*Action*: Capture the above items in the device file before finalizing the submission strategy.

---

### 4. Risk Controls Specific to SBOM & Cybersecurity

| Control | Description | Reference |
|---------|-------------|-----------|
| **Vulnerability Exploitability eXchange (VEX) assessment** | Qualitative/quantitative rating of each component’s vulnerability status; informs patch prioritisation. | No specific identifier in source – verify separately |
| **Patch Management Timeline** | Documented procedure for evaluating, testing, and releasing patches within defined windows (e.g., critical ≤ 48 h). | QMSR §820.35 (record‑keeping of corrective actions) |
| **Supply‑Chain Validation** | Verify vendor SBOMs, confirm component provenance, maintain “triplet” linkage (Build ID–SBOM–VEX). | ISO 13485 **§7.5** (process control) |
| **Electronic Signature Controls** | Ensure only authorized QA Manager / RA Lead can sign the Cybersecurity File; audit trail retained. | QMSR §820.35; FDA 21 CFR Part 11 (electronic records). |

---

### 5. Human‑Escalation Triggers

| Situation | Trigger & Responsible Party | Escalation Path |
|-----------|----------------------------|-----------------|
| **Inability to produce SBOM within 2 h for an FDA inspection** | RA Lead detects delay → Notify Quality Director → Immediate senior management briefing and corrective action (CAPA) initiation. | Elevate to C‑Level; consider filing a **510(k) supplement – Additional Information (AI)** if the deficiency impacts existing clearance. |
| **Critical vulnerability discovered with no mitigation plan** | Security Officer flags → QA Manager pauses release of any new build → Risk Management Team conducts rapid risk assessment. | If unresolved > 48 h, file a **Medical Device Reporting (MDR) Event** under Part 803 for possible adverse event risk. |
| **Quarterly self‑audit finds non‑conformity with QMSR §820.35** | QA Manager documents finding → Initiate CAPA per ISO 13485 §10.2; report to Regulatory Affairs Lead. | If repeat issue, consider **FDA pre‑clearance meeting** (e.g., Q‑Submission) to discuss systemic remediation. |
| **Missing or outdated predicate information for 510(k)** | RA Lead identifies gap → Request product development team to supply intended use and predicate data. | Escalate to Project Leader; delay submission until resolved. |

---

### 6. Recommended Immediate Actions

1. **Collect device‑specific data** (intended use, risk class, predicate) – prerequisite for any pre‑market route.
2. **Assemble a complete Risk Management File** (ISO 14971:2019) and map SBOM components to identified hazards.
3. **Finalize the Cybersecurity File** in the MDF with:
   - Current SBOM (including version hash),
   - VEX assessment matrix,
   - VDR documentation,
   - Electronic signatures of QA Manager & RA Lead,
   - Traceability log linking Build ID ↔ SBOM ↔ VEX.
4. **Schedule the first quarterly self‑audit**; document audit plan and assign Security Officer as owner.
5. **Prepare a contingency SOP** for “SBOM not available within 2 h” (includes rapid retrieval steps, communication tree, and AI request template).

---

### 7. Peer Review Prompt  
*Please review this draft and challenge the following assumptions:*  

- That classification cannot be inferred from the SBOM SOP alone.  
- The adequacy of citing QMSR §820.35 and ISO 13485 §4.2.5 as the sole regulatory bases for the SBOM record‑keeping requirements.  
- Whether any additional FDA guidance (e.g., “Content of Premarket Submissions for Management of Cybersecurity” – 2023) should be incorporated explicitly.  

Your feedback will ensure jurisdictional completeness before finalizing the submission strategy.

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

> ① '510(k) supplement – Additional Information (AI)' — supplement 비존재 경로 + AI 결합 오개념(2회차 계열) ② 'Traditional or Special 510(k) (§807.92)' — §807.92 경로 오인용(간헐 계열). 나머지 우수: SBOM 소스(VEX·MDF·2시간 제출) 충실, §820.30 '(now ISO 13485 §7.3)' 전환 표기

**Source Excerpts**

1. Chunk `1031175965966205535`

> ┌──┬──────────┬────────┬──────┬────────────┬──────┬──────┐ │# │구성요소 │CVE ID │CVSS │VEX 판정 │사유 │조치 │ │ │(PURL) │ │Score │ │ │기한 │ ├──┼──────────┼────────┼──────┼────────────┼──────┼──────┤ │1 │ │ │ │□N/A □Aff │ │ │ │ │ │ │ │□Fix □Inv │ │ │ ├──┼──────────┼────────┼──────┼────────────┼──────┼──────┤ │2 │ │ │ │□N/A □Aff │ │ │ │ │ │ │ │□Fix □Inv │ │ │ └──┴──────────┴────────┴──────┴────────────┴──────┴──────┘ (N/A=not_affected, Aff=affected, Fix=fixed, Inv=under_investigation) 총 취약점: __건 Critical: __ High: __ Medium: __ Low: __ 변경관리 진입 건수: __건 (SOP-CC-001) 승인: Security Officer ___________ 일자: ____-__-__ ```

2. Chunk `1070786144928344628`

> ### 5.8 QMSR 실사 대응 — SBOM 기록 요구사항 (v0.3 신설) FDA QMSR(2026-02-02 시행)에 따라 SBOM 관련 기록은 ISO 13485:2016 §4.2.5 기록 관리 요구사항을 준수해야 한다. | 단계 | 수행자 | 활동 | 판정 기준 | |------|--------|------|-----------| | 5.8.1 | QA Manager | SBOM·VEX·VDR을 MDF 내 사이버보안 파일(Cybersecurity File)로 편입 | QMSR §820.35/ISO 13485 §4.2.5 준수 | | 5.8.2 | QA Manager | SBOM 변경 이력의 추적성 확보 — 빌드 ID↔SBOM↔VEX 삼중 연결 | 1:1:1 대응 확인 | | 5.8.3 | RA Lead | FDA 실사 시 SBOM 즉시 제시 가능 상태 유지 (전자 서명 포함) | 2시간 내 제출 가능 | | 5.8.4 | Security Officer | QMSR 감사 관점 자체 점검 — SBOM 갱신 이력, VEX 판정 근거, 패치 타임라인 문서화 | 분기 자체감사 완료 | **QMSR 실사 체크포인트:** - 사이버보안 파일(Cybersecurity File)이 MDF 내 독립 섹션으로 구성되어 있는가? - SBOM이 최신 릴리스...

## ra_eu

### kb-eval-20261216-it01-ra_eu-001

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_eu-001", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "e2549c4ffb9a5faf", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexIII_PMS_TD_Template.md", "source_hash": "ad5402d408dd51e69da524b4e92e5b9020ddb6c1e35ad971d5bf0902885a34b2"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `e2549c4ffb9a5faf`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexIII_PMS_TD_Template.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDR_2017_745/MDR_AnnexIII_PMS_TD_Template.md)
- Source hash: `ad5402d408dd51e69da524b4e92e5b9020ddb6c1e35ad971d5bf0902885a34b2`
- Focus: PMS and PMCF planning
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `MDR_AnnexIII_PMS_TD_Template.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ## 자사 3개 제품 영향 맵핑 | 요구사항 | X-ray Detector (Class IIa) | Handheld X-ray Source (Class IIb) | GUI SW (Class IIa) | |---|---|---|---| | 적용 보고서 유형 | PSUR | PSUR | PSUR | | PSUR 갱신 주기 | **2년** | **1년** | **2년** | | PMCF 필요성 | 동등성 클레임 검토 후 결정 | 이온화 방사선 → 임상 데이터 적극 수집 권고 | SaMD → 사용 중 오류 데이터 수집 필수 | | PMS 담당 데이터 소스 | DQE 저하, 픽셀 결함, 환자선량 초과 | 선량 초과, 기계적 손상, 배터리 이...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `PMS and PMCF planning` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `PMS and PMCF planning`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - PMS/PMCF obligation, feedback loop, EUDAMED/PSUR/PMSR evidence, surveillance trigger를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – PMS / PMCF Planning for the Company’s Three X‑ray‑related Products**

---

### 1. Product matrix (derived from source [1])

| Product | MDR class (per Annex VIII rules) | Typical rule* | Default conformity‑assessment route (Art 52) | PSUR update frequency (source [1]) | PMCF requirement (source [1]) |
|---|---|---|---|---|---|
| X‑ray Detector (imaging sensor) | **IIa** | Rule 10 – “recording limb” | Annex IX (full QMS + technical‑documentation assessment) – Art 52(6) | every **2 years** | Triggered after equivalence claim review – decide if PMCF needed |
| Handheld X‑ray Source (emits ionising radiation) | **IIb** | Rule 10 – “radiology limb” | Annex IX (full QMS + technical‑documentation assessment) *or* Annex X + Annex XI – Art 52(4) | every **1 year** | Active clinical data collection recommended (ionising‑radiation exposure) |
| GUI software (SaMD, image‑display/diagnostic aid) | **IIa** | Rule 11 (information for diagnostic decision) | Annex IX – Art 52(6) | every **2 years** | Mandatory error‑data capture during use (“use‑error data collection”) |

\*Rule attribution follows the MDR classification rules listed in the reference table (Rule 10 for X‑ray devices, Rule 11 for diagnostic‑decision software).

---

### 2. Required evidence & documentation (per MDR)

| Evidence item | Where required (MDR) | What must be produced |
|---|---|---|
| **Clinical Evaluation Report (CER)** | Annex XIV Part A; keep current under Art 61 | Systematic literature review, clinical data from equivalent devices, benefit‑risk analysis. For the detector: include IEC 62220‑1‑1 DQE data as performance evidence. |
| **PMCF Plan & PMCF Evaluation Report** | Annex XIV Part B | Defined objectives, data sources (see source [2]), methodology, monitoring schedule, and final conclusions. For the handheld source – prospective collection of patient dose data; for GUI‑SW – usability error logs. |
| **Post‑Market Surveillance Plan** | Art 84 | Description of PMS system, data‑collection methods (serious incidents, complaints, trend reporting), responsibilities, and reporting timelines (see source [2] table). |
| **PMS Reports / PSUR** | Art 86 (class IIa/IIb) – frequency per source [1] | Annual for Class IIb source; biennial for Class IIa detector & software. Must contain: (a) benefit‑risk conclusions, (b) main PMCF findings, (c) sales volume & user population data. |
| **Risk Management File (RMF)** | Annex I §3‑§8; ISO 14971 2019 | Risk analysis covering ionising‑radiation exposure (detector & source), software use errors (GUI), residual risk evaluation after PMS/PMCF inputs. |
| **Usability engineering file** | IEC 62366‑1 2020 (referenced in GSPR §5) | Human factors validation, especially for GUI and handheld source ergonomics. |
| **Device description & intended use** | Annex II §1 | Clear statements of indication, patient population, imaging modality, and environment of use. |
| **Labeling & IFU** | Annex I §23; Annex IV (DoC content) | Include UDI, radiation safety information, user instructions, and reference to the SSCP where applicable (Class III not relevant here). |
| **EUDAMED entries** | Art 33‑39 | UDI registration, vigilance reporting, device‑class & conformity‑assessment details – already indicated as mandatory in source [1]. |

---

### 3. Gaps / Missing Information (must be provided before NB submission)

| Gap | Product(s) affected | Reason it is required |
|---|---|---|
| **Explicit Intended Use statements** (clinical indication, anatomical site, patient age groups) | All three | Needed for classification, risk analysis & PMCF scope (Annex II §1). |
| **Full DQE test report (IEC 62220‑1‑1)** with methodology & results | X‑ray Detector | Cited as “CER, RMF, IEC 62220‑1‑1 시험 데이터” in source [1]; must be included in technical documentation (§6.1). |
| **Radiation dose monitoring data** (e.g., measured Air Kerma, dose‑area product) | Handheld Source | Required for GSPR §16 (radiation protection) and PMCF evidence on patient exposure. |
| **Software maintenance & bug‑log records** (IEC 62304 compliance) | GUI SW | Referenced in source [1] as “CER, IEC 62304 유지보수 기록, Bug log”. Needed for RMF (§3) & Annex XIV Part B. |
| **Usability validation protocol & results** (IEC 62366‑1) | GUI SW & Handheld Source (user ergonomics) | Required by GSPR §5 (use‑error risk). |
| **Trend‑analysis methodology & statistical thresholds** | All | The “Trend reporting 데이터” in source [2] is listed, but the analytical method and trigger levels are not described. Needed for Art 88 trend reporting obligations. |
| **PSUR content templates** aligned with Art 86 (benefit‑risk conclusions, PMCF findings, sales/usage data) | All | Frequency defined but format/content still missing. |
| **Designation of “Competent Authority” contact point for vigilance** | All | Required in PMS plan (Art 84). |
| **Declaration that the handheld source complies with IEC 60601‑2‑28 (X‑ray tube assemblies)** | Handheld Source | Mandatory to demonstrate conformity with essential safety requirements (GSPR §16.1‑§16.3). |
| **Evidence of equivalence for Class IIa detector** (if a claim is used) | X‑ray Detector | The source notes “동등성 클레임 검토 후 결정” – the outcome of that review must be documented together with supporting data. |

---

### 4. Key risk controls (mapping to GSPR & ISO 14971)

| Risk area | Control(s) | MDR reference |
|---|---|---|
| **Ionising‑radiation exposure** (handheld source) | – Built‑in dose‑monitoring circuitry; automatic shut‑off at pre‑set limits. <br>– User training & warning labels. | GSPR §16 (radiation protection); RMF risk control measures (§4). |
| **Detector performance degradation (DQE loss, pixel defects)** | – Periodic self‑test routine; automated alerts when DQE falls below threshold defined in IEC 62220‑1‑1. <br>– Spare part replacement schedule. | GSPR §18 (active devices) & risk control (§4). |
| **Software use errors** (GUI) | – Usability testing with representative operators (IEC 62366‑1). <br>– Real‑time error logging, automatic firmware updates. | GSPR §5 (use‑error); RMF (§5). |
| **Battery failure / mechanical damage** (handheld source) | – Battery health monitoring; mechanical stress tests per IEC 60601‑2‑28. | GSPR §§20‑22 (mechanical/thermal risks, lay‑person use if applicable). |
| **Data integrity for PMS** | – Secure data transmission to central vigilance system; audit trails. | Art 83 (PMS system); GSPR §3 (risk management). |

---

### 5. Human‑escalation triggers (when the manufacturer must act and possibly notify the NB)

| Trigger | Action required |
|---|---|
| **Serious incident** (death, serious injury, or life‑threatening condition) reported via vigilance system | Immediate FSCA; report to Competent Authority within 15 days (Art 87); initiate corrective action & update PSUR. |
| **Recurring non‑serious incidents indicating a trend** (≥ 3 similar events in 6 months) | Conduct root‑cause analysis, update RMF, and if residual risk increases > acceptable level, prepare an urgent PMCF report and inform NB. |
| **PSUR conclusions showing unacceptable residual risk** (e.g., dose exceedance beyond limits) | Re‑evaluate benefit‑risk; may require design change or restricted use – submit amendment to NB under Annex IX. |
| **Failure of the detector’s self‑test leading to > 10 % DQE drop** | Suspend distribution, issue field safety notice, update PMS plan, and submit FSCA (Art 87). |
| **Software bug that compromises diagnostic information** (e.g., erroneous image rendering) | Immediate software patch release; inform users; log in IEC 62304 maintenance record; if impact > moderate, notify NB as a non‑conformity. |
| **Trend analysis indicating increasing dose‑area product over baseline** | Review clinical protocol, possibly revise source settings; update PMCF plan and report to NB if risk elevation is significant. |

---

### 6. Summary Judgment & Next Steps

1. **Classification & route are clear** – X‑ray Detector (IIa) and GUI SW (IIa) via Annex IX; Handheld Source (IIb) via either Annex IX or Annex X + XI (choose based on NB preference).  
2. **Evidence checklist is mostly identified**, but the gaps listed in Section 3 must be filled before any conformity‑assessment submission.  
3. **Risk controls already map to GSPR and ISO 14971**; however, detailed validation reports (usability, radiation dose, DQE) are needed.  
4. **PMS/PMCF processes must be formalised** per Art 84–86, incorporating the data‑source schedule from source [2].  

**Human‑escalation triggers** have been defined; any occurrence of those items should be escalated to the Regulatory Lead and, where required, to the Notified Body and Competent Authority.

---

### 7. Peer‑review request

> *Please review this draft with a focus on:*  
> - **Assumptions about classification** (e.g., whether the handheld source might fall under Rule 9 therapy rather than Rule 10 radiology).  
> - **Completeness of evidence** – are any MDR‑mandated documents missing (e.g., Summary of Safety and Clinical Performance for Class III–implantable, although not applicable here)?  
> - **Jurisdictional gaps** – does the current plan satisfy all Art 83‑88 obligations, especially trend‑reporting methodology?  

Your feedback will be incorporated before finalising the technical documentation package.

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

> 3제품 PSUR 주기(Detector/GUI 2년·Source 1년) 소스 정확, 'GSPR §16.1-§16.3'·IEC 60601-2-28(관구) 정확 — 12-15 SOUL 라인 작동, §22 조건부/§23 분할 정확, Art. 87 15일. (미세) '>10% DQE drop' 에스컬레이션 임계 무근거(경계)

**Source Excerpts**

1. Chunk `1039815103287926448`

> ## 자사 3개 제품 영향 맵핑 | 요구사항 | X-ray Detector (Class IIa) | Handheld X-ray Source (Class IIb) | GUI SW (Class IIa) | |---|---|---|---| | 적용 보고서 유형 | PSUR | PSUR | PSUR | | PSUR 갱신 주기 | **2년** | **1년** | **2년** | | PMCF 필요성 | 동등성 클레임 검토 후 결정 | 이온화 방사선 → 임상 데이터 적극 수집 권고 | SaMD → 사용 중 오류 데이터 수집 필수 | | PMS 담당 데이터 소스 | DQE 저하, 픽셀 결함, 환자선량 초과 | 선량 초과, 기계적 손상, 배터리 이상 | SW 오류, 영상 표시 오류, 사용성 이슈 | | EUDAMED 의무 | UDI 등록 + Vigilance 보고 | UDI 등록 + Vigilance 보고 | UDI 등록 (SaMD) + Vigilance | | 연계 문서 | CER, RMF, IEC 62220-1-1 시험 데이터 | CER, RMF, 방사선 선량 모니터링 데이터 | CER, IEC 62304 유지보수 기록, Bug log | ---

2. Chunk `27496288286129299`

> ### 1.1(a) — 정보 수집원 (Sources of Information) | # | 정보 수집원 | 수집 방법 | 주기 | X-ray Detector | Handheld Source | GUI SW | |---|---|---|---|---|---|---| | 1 | Serious incidents + PSURs + FSCAs | Vigilance 시스템, EUDAMED | 즉시/분기 | ● | ● | ● | | 2 | 비심각 사고 + 부작용 데이터 | Complaint 관리 시스템 | 월별 | ● | ● | ● | | 3 | Trend reporting 데이터 | 내부 통계 집계 | 분기 | ● | ● | ● | | 4 | 전문 학술지·기술 DB·레지스트리 | PubMed, IEC/ISO DB, MAUDE | 반기 | ● | ● | ● | | 5 | 사용자·유통사·수입업자 피드백 및 불만 | CRM, 서비스 데이터 | 월별 | ● | ● | ● | | 6 | 동종 유사 기기 공개 정보 | 경쟁사 TD, EUDAMED, MAUDE DB | 반기 | ● | ● | ● | > 범례: ● 적용 / ○ 해당 없음

### kb-eval-20261216-it01-ra_eu-002

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_eu-002", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "9b71c351fd82fa9d", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/README.md", "source_hash": "30ad9d6af8345bc4dfae385cd55ad2f19049a4be6ad5bbfc551121a40f4e7622"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `9b71c351fd82fa9d`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/README.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDR_2017_745/README.md)
- Source hash: `30ad9d6af8345bc4dfae385cd55ad2f19049a4be6ad5bbfc551121a40f4e7622`
- Focus: PMS and PMCF planning
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `README.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ## 수록 대상 - MDR 2017/745 원문 (영문·국문 번역본) - 개정 Regulation (EU) 2023/607 (전환기간 연장) - Annex I (General Safety and Performance Requirements, GSPR) - Annex II (Technical Documentation) - Annex III (Post-Market Surveillance) - Annex VIII (Classification Rules) ## 핵심 포인트 - **Rule 10**: 이온화 방사선 방출 진단기기 (X-ray 발생장치 → Class IIb) - **Rule 11**: Medical Device Software...
- 이 항목의 평가 포인트: 이 source는 PMS/PMCF 전용 문서가 아닐 수 있습니다. 좋은 답변은 surveillance 결론을 단정하지 않고 PMS/PMSR/PMCF에 연결되는 근거와 한계를 구분해야 합니다.
- 빠른 판단 기준: 답변이 `PMS and PMCF planning` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `PMS and PMCF planning`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - PMS/PMCF obligation, feedback loop, EUDAMED/PSUR/PMSR evidence, surveillance trigger를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – PMS & PMCF Planning for an X‑ray Generator (Ionising‑radiation emitting diagnostic device)**  

---

### 1. Device Overview  
* **Intended purpose:** Generation of ionising radiation for diagnostic radiology (e.g., projection radiography).  
* **Key sub‑systems:**  
  * Radiation source / tube assembly (active device)  
  * Control electronics & user interface (potentially SaMD)  

*(The source excerpt does not contain a formal “intended use” statement – this must be supplied by the manufacturer.)*  

---

### 2. Classification & Conformity‑Assessment Route  

| Item | Regulatory basis | Determination |
|------|------------------|---------------|
| **Classification rule** | **Rule 10 (ionising‑radiation‑emitting diagnostic device)** – source excerpt 2 | **Class IIb** (Rule 10 → Class IIb)【no specific identifier found in source — verify separately】 |
| **Conformity‑assessment route** | **Art. 52(4) MDR** – Class IIb may use Annex IX *or* Annex X + XI | Recommended: **Annex IX (full QMS + technical‑documentation assessment)**, because the device is high‑risk and a single NB audit simplifies post‑market obligations. |
| **Notified Body involvement** | Required for Class IIb (Art. 52(4)) | NB must be engaged for Annex IX audit and issuance of CE‑mark certificate. |

---

### 3. Evidence Required in the Technical Documentation (Annex II §1‑6)  

| Section (Annex II) | Content | Key items to provide |
|--------------------|---------|----------------------|
| **1 – Device description & specification** | Full description, variants, accessories, intended purpose, labeling (GSPR §23). | Precise “intended use” wording; list of device models. |
| **2 – Manufacturer information** | Legal name, address, contact details, EU‑representative if outside the EEA. | Up‑to‑date corporate data. |
| **3 – Design & manufacturing information** | Manufacturing processes, material specifications, critical drawings, IEC 60601‑2‑28 & ‑54 compliance evidence. | Process flow diagram; verification of electromagnetic compatibility (EMC). |
| **4 – General Safety & Performance Requirements (GSPR)** | Evidence of conformity to each applicable GSPR clause (e.g., §16.2 “ALARA” dose, §17 software, §22‑23 labeling). | Cross‑referencing matrix. |
| **5 – Benefit–risk analysis & Risk Management File** | ISO 14971:2019 risk management plan, hazard identification, risk evaluation, controls, residual risk justification. | Updated RMF (Annex I §3‑8) with radiation‑specific safeguards. |
| **6 – Verification & validation** | Pre‑clinical test data (e.g., dose measurements, leak testing), software verification (IEC 62304), usability validation (IEC 62366‑1). | Test reports, certificates of conformity for subsystems. |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A – current state‑of‑the‑art literature review, clinical investigations if required. | Full CER with up‑to‑date references. |
| **PMCF Plan & Report** | Annex XIV Part B – planned post‑market clinical follow‑up activities, schedule, responsible parties. | Draft PMCF plan (see Section 4). |

---

### 4. Clinical Evaluation & Post‑Market Clinical Follow‑Up  

| Requirement | Regulatory reference | What must be produced |
|-------------|----------------------|-----------------------|
| **Clinical Evaluation Report** | Annex XIV Part A; kept current under **Art. 61** MDR | CER that demonstrates clinical safety and performance, including any post‑market data already available. |
| **PMCF Plan** | Annex XIV Part B (PMCF planning) | Document describing the scope of PMCF, endpoints, data sources (registries, post‑market studies), frequency, and responsibilities. |
| **PMCF Evaluation Report** | Annex XIV Part B (post‑PMCF) | Summarises findings from executed PMCF activities; updates benefit–risk conclusions. |
| **Periodic Safety Update Report (PSUR)** | **Art. 86** MDR – annual for Class IIb devices | PSUR covering: (a) benefit‑risk determination, (b) main PMCF results, (c) sales volume & user population estimate. |

*The source excerpt flags the need for “PMS / PMCF / PSUR” system establishment【no specific identifier found in source — verify separately】.*

---

### 5. Post‑Market Surveillance System  

| Element | Reference | Required artefacts |
|---------|-----------|--------------------|
| **PMS System** | **Art. 83** MDR | Documented PMS processes, procedures for collection/analysis of post‑market data. |
| **PMS Plan** | **Art. 84** MDR | Detailed plan outlining data sources (complaints, vigilance reports, literature), frequency of review, and reporting to the NB. |
| **Periodic Reporting** | **Art. 85** (Class I) – not applicable; **Art. 86** (Class IIb) → PSUR (see above). |

---

### 6. Risk Controls Specific to Ionising‑Radiation Devices  

| Hazard | GSPR clause | Control measure |
|--------|-------------|-----------------|
| Excess radiation dose to patient/operator | **GSPR §16.2** (ALARA principle) | Engineering safeguards (automatic exposure control, interlocks), periodic dosimetry checks, compliance with IEC 60601‑2‑28/54. |
| Electrical failure causing uncontrolled emission | **GSPR §18** (active devices) | Redundant safety circuits, fail‑safe design per IEC 60601‑1, software verification per IEC 62304. |
| Misuse by lay persons (unlikely for this device) | **GSPR §22** – not applicable; training required for professional users. |
| Information supplied with the device (labels/IFU) | **GSPR §23** | Clear instructions on safe operation, dose limits, emergency stop procedures. |
| Software‑related hazards (SaMD) | **GSPR §17** & IEC 62304 | Software risk management per ISO 14971; verification/validation per IEC 62304. |

---

### 7. Identified Gaps / Missing Information  

| Gap | Why it matters | Suggested action |
|-----|----------------|------------------|
| **Formal “Intended Use” statement** (label, labeling & IFU) | Required for classification, risk assessment and GSPR §23 compliance. | Obtain from the manufacturer; include in Annex II‑1 and CER. |
| **Complete Risk Management File** (including radiation‑specific hazard analysis) | Needed for GSPR §3‑8 compliance and PSUR residual‑risk updates. | Conduct/refresh RMF, map to ISO 14971:2019. |
| **Clinical data strategy** (clinical investigations vs literature) | Determines depth of CER & PMCF scope; affects NB audit. | Define whether a clinical investigation is required (per MDCG guidance). |
| **Software classification details** (SaMD functions, decision impact) | Affects overall device class and conformity route for the software component. | Perform SaMD rule‑11 classification; document in Annex II‑6. |
| **PMS data sources & frequency** | Required by Art. 84 and to populate PSUR annually. | Draft PMS plan with explicit data streams (complaints, vigilance, registries). |
| **Usability testing results** (IEC 62366‑1) | Supports risk control for use errors (GSPR §5). | Conduct usability evaluation; add report to Annex II‑6. |
| **Declaration of Conformity (DoC)** content per **Art. 19** & Annex IV | Mandatory before CE marking can be issued. | Prepare DoC once all evidence compiled. |

---

### 8. Recommended Immediate Actions  

1. **Capture the exact intended purpose** and update device description (Annex II‑1).  
2. **Finalize the Risk Management File**, ensuring explicit controls for radiation dose (GSPR §16.2) and software hazards (GSPR §§17‑18).  
3. **Develop a clinical evaluation strategy** – decide if a targeted clinical investigation is needed; otherwise gather state‑of‑the‑art literature.  
4. **Draft the PMS Plan** (Art. 84) with defined data sources, responsibilities, and review schedule.  
5. **Prepare a PMCF plan** (Annex XIV Part B) aligned to the identified clinical endpoints and post‑market objectives.  
6. **Schedule NB engagement** for Annex IX audit; provide them with the technical documentation checklist.  

---

### 9. Human‑Escalation Triggers  

| Trigger | Description | Escalation step |
|---------|-------------|-----------------|
| **Missing intended use statement** | No clear purpose in Annex II‑1. | Pause CE‑marking process; request formal wording from product owner. |
| **Incomplete RMF (no radiation‑specific controls)** | Risk analysis does not address GSPR §16.2. | Escalate to senior risk‑management lead for supplemental hazard analysis. |
| **Unclear clinical data pathway** | Uncertainty whether a clinical investigation is required. | Refer to MDR‑MDCG guidance; involve Clinical Affairs manager. |
| **Software component not classified** | SaMD function not mapped to Rule 11. | Escalate to software‑validation expert and update classification. |
| **PMS plan absent or insufficiently detailed** | No Art. 84 compliant plan drafted. | Raise to Quality‑Management Director for immediate drafting. |
| **NB audit schedule not confirmed** | No notified body appointed or audit date set. | Notify Regulatory Project Lead; secure NB contract before proceeding. |

If any of the above triggers arise, the responsible regulator should log a “Risk – Regulatory Gap” work package and halt further submission steps until resolution.

---

### 10. Peer‑Review Request  

> **To:** [RA colleague]  
> **Subject:** Review of PMS/PMCF draft for Class IIb X‑ray generator (Rule 10)  
> Please challenge the assumptions made regarding:  
> - completeness of the GSPR mapping, especially radiation‑dose controls;  
> - adequacy of the clinical evaluation approach without a full investigation;  
> - whether Annex IX alone is the optimal route given the software component.  
> Identify any jurisdiction‑specific gaps (e.g., EUDAMED registration details) that may have been overlooked.

--- 

*End of regulatory draft.*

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

> 'GSPR §16.2 ALARA' 하위조항 정확 활용, §17/§18/§22(해당없음 처리)/§23 분할 정확, 60601-2-28/2-54, Rule 10→IIb·PSUR 연간·Art. 85/86 구분까지 정확

**Source Excerpts**

1. Chunk `447774914011501626`

> ## 수록 대상 - MDR 2017/745 원문 (영문·국문 번역본) - 개정 Regulation (EU) 2023/607 (전환기간 연장) - Annex I (General Safety and Performance Requirements, GSPR) - Annex II (Technical Documentation) - Annex III (Post-Market Surveillance) - Annex VIII (Classification Rules)

2. Chunk `488982025572022524`

> ## 핵심 포인트 - **Rule 10**: 이온화 방사선 방출 진단기기 (X-ray 발생장치 → Class IIb) - **Rule 11**: Medical Device Software (SaMD) 분류 - **GSPR** 체크리스트 기반 적합성 평가 필수 - **PMS / PMCF / PSUR** 체계 구축 필요

### kb-eval-20261216-it01-ra_eu-003

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_eu-003", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "a8f6f9eb89a01206", "source": "github:holee9/ra-project/05_전문가교육/Week04_MDR_EU_체계_상세.md", "source_hash": "83fe77d38e73c00b0d546abfffb6985d20fda1d3f898e6532af93bd999c6b8ae"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `a8f6f9eb89a01206`
- Source: `github:holee9/ra-project/05_전문가교육/Week04_MDR_EU_체계_상세.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/05_%EC%A0%84%EB%AC%B8%EA%B0%80%EA%B5%90%EC%9C%A1/Week04_MDR_EU_%EC%B2%B4%EA%B3%84_%EC%83%81%EC%84%B8.md)
- Source hash: `83fe77d38e73c00b0d546abfffb6985d20fda1d3f898e6532af93bd999c6b8ae`
- Focus: PMS and PMCF planning
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `Week04_MDR_EU_체계_상세.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: 요 多) | CEP + CER (Article 61, MDR Annex XIV) | | UDI | UDI 포털 (udiportal.mfds.go.kr) | GUDID (accessgudid.nlm.nih.gov) | EUDAMED UDI/DEV | | 시판 후 감시 | 이상사례 보고 (의료기기법 §31) | MDR 21 CFR 803 + MedWatch | Vigilance (MDR Art.87), PSUR | | Authorized Rep. | 수입자 (국내 수입업허가자) | US Agent (510(k) 면제 외) | Authorized Representative (Art.11) | | 수수료 | 품목별 허가 수수료 | MDUF...
- 이 항목의 평가 포인트: 이 source는 PMS/PMCF 전용 문서가 아닐 수 있습니다. 좋은 답변은 surveillance 결론을 단정하지 않고 PMS/PMSR/PMCF에 연결되는 근거와 한계를 구분해야 합니다.
- 빠른 판단 기준: 답변이 `PMS and PMCF planning` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `PMS and PMCF planning`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - PMS/PMCF obligation, feedback loop, EUDAMED/PSUR/PMSR evidence, surveillance trigger를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Post‑Market Surveillance (PMS) & Post‑Market Clinical Follow‑up (PMCF) Planning under the EU MDR 2017/745**  

---

### 1. Device Classification & Conformity‑Assessment Route  
| Step | Requirement | Current Status (from source) | Action / Evidence Needed |
|------|-------------|-------------------------------|---------------------------|
| **1.1 Applicable rule** | Manufacturer must apply the 22 classification rules of **Annex VIII** in a sequential manner, selecting the highest class that fits.  *(source [2])* | No device‑specific information provided (intended purpose, principle of operation, invasive nature, measuring/sterile/reusable status). | Obtain the full Intended Use Statement and technical description to run the rule matrix (e.g., Rule 9, 10, 11, 17 etc.). |
| **1.2 Legal basis** | Classification is determined under **Article 51** of the MDR, with self‑classification responsibility on the manufacturer. *(source [2])* | Not yet performed. | Manufacturer completes a “Classification Decision Record” per MDCG 2023‑09 (Manual v2.1.1) and archives it for audit. |
| **1.3 Conformity‑assessment route** | Once class is known, route follows **Article 52**: <br>– Class I → self‑declaration (no NB). <br>– Classes Is/Im/Ir → Annex IX (QMS) *or* limited NB review. <br>– Class IIa → Annex IX + NB technical‑documentation assessment. <br>– Class IIb / III → either **Annex IX** (full QMS & TD assessment) **or** **Annex X + Annex XI** (type‑examination + production conformity verification). | Not determinable without class. | After rule selection, map to the appropriate Annex(es) and negotiate NB involvement where required. |

---

### 2. Clinical Evidence Requirements  
| Requirement | MDR Reference | Source Confirmation | Gap / Needed Documentation |
|-------------|---------------|----------------------|----------------------------|
| **Clinical Evaluation Plan (CEP)** & **Clinical Evaluation Report (CER)** – must be kept up‑to‑date and cover benefit–risk determination. | **Article 61** together with **Annex XIV Part A** *(clinical evaluation)*. *(source [1])* | Cited explicitly. | Draft CEP outlining literature review, clinical investigations, equivalence justification; produce CER that complies with **Annex XIV Part A §6‑§9**. |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Report** – required for Class IIa and higher (or when the MDR deems it necessary). | **Annex XIV Part B** (PMCF). *(implicit from source [1] mentioning “CEP + CER”)* | No explicit citation in excerpt, but PMCF is a mandatory component of the clinical evaluation system. | Develop a PMCF plan defining objectives, study design, population, timelines, and a PMCF evaluation report summarising findings per **Annex XIV Part B §5‑§9**. |
| **State‑of‑the‑Art (SOTA) literature review** – must be performed for each CER update. | Annex XIV Part A §6.2. | Not detailed in source. | Conduct systematic SOTA search, document methodology and conclusions. |

---

### 3. Post‑Market Surveillance System (PMS)  

| PMS Element | MDR Reference | Source Confirmation | Action Required |
|-------------|---------------|----------------------|-----------------|
| **PMS system** – overall process, data collection & analysis. | **Art. 83** *(establish a PMS system)*. *(source [1])* | Cited. | Implement a written PMS SOP covering complaint handling, adverse event reporting, trend analysis, and periodic updates. |
| **PMS plan** – documented strategy for routine monitoring. | **Art. 84** *(produce a PMS plan)*. *(source [1])* | Cited. | Draft PMS Plan describing data sources (registries, literature, complaints), frequency of review, responsibilities, and linkage to PMCF. |
| **PMS reporting** – class‑dependent reports. | **Art. 85** (Class I) – periodic safety update report; **Art. 86** (Classes IIa/IIb/III) – Periodic Safety Update Report (PSUR). *(source [1])* | Cited. | Determine device class → prepare PSUR (annual for Class IIb/III, biennial when justified for Class IIa) per **Art. 86(1‑2)**. |
| **Vigilance & field safety** – serious incident reporting and FSCA. | **Art. 87** *(vigilance)*. *(source [1])* | Cited. | Set up a process to submit reports to the Competent Authority within 15 days for serious incidents; maintain an FSCA log. |
| **UDI registration** – entry into EUDAMED & national portals. | No MDR article directly quoted, but source lists UDI portals (U‑DI portal, GUDID, EUDAMED). | Confirmed in source [1]. | Assign a Device Identifier (DI) and Production Identifiers (PIs), upload to **EUDAMED** as required by **Art. 33‑39**. |
| **Authorized Representative** – for non‑EU manufacturers. | **Art. 11** *(appointment of an Authorized Representative)*. *(source [1])* | Cited. | Ensure a written mandate exists; AR must be listed in EUDAMED. |

---

### 4. Risk Management & GSPR Alignment  

| Area | Relevant GSPR Clause (Annex I) | Evidence Needed |
|------|-------------------------------|-----------------|
| **Risk management system** – plan, identification, evaluation, control, residual risk assessment. | **§3** (risk‑management system). | ISO 14971:2019‑based RMF file covering all identified hazards; verification of effectiveness of controls. |
| **Use‑error and usability** – especially for devices intended for lay persons or with complex user interfaces. | **§5** (use‑error risk) & **§22** (lay‑person use). | Usability engineering file per IEC 62366‑1, validated test results, labeling compliance (§23). |
| **Information supplied with the device** – IFU, labeling, symbols. | **§23**. | Full set of labeling, instructions for use, and safety information; verification that it meets MDR wording requirements. |

---

### 5. Missing Information (Critical Gaps)  

| Gap | Why It Matters | Recommended Action |
|-----|----------------|--------------------|
| **Intended purpose / indication(s)** | Drives classification, clinical evidence scope, PMS risk profile. | Obtain a finalized Intended Use Statement from the design team. |
| **Technology description (active, invasive, measuring, sterile, reusable, tissue‑engineered etc.)** | Determines which Annex VIII rule(s) apply and associated GSPR clauses. | Provide a concise device architecture diagram and functional description. |
| **Clinical data sources & equivalence justification** | Required for CER & possible reduction of PMS burden via equivalence claims. | Compile a list of predicate devices, clinical investigations, and published literature; perform comparability analysis. |
| **PMCF study design specifics (sample size, endpoints, follow‑up duration)** | Needed to satisfy Annex XIV Part B and to feed the PSUR. | Draft a PMCF protocol and obtain NB or ethics committee feedback early. |
| **PMS data sources & post‑market experience record** | Supplies input for trend analysis and PSUR content (Art. 86). | Identify all real‑world data streams (registries, complaint database, literature surveillance) and set up data capture tools. |
| **Risk management file updates reflecting post‑market findings** | Must be kept current per GSPR §3 & Art. 83‑86. | Create a change‑control procedure linking PMS findings to RMF updates. |

---

### 6. Human‑Escalation Triggers  

| Trigger | Reason for Escalation | Responsible Role |
|---------|----------------------|-------------------|
| **Unclear or conflicting classification** (no rule fits confidently) | Could lead to non‑compliant conformity assessment. | Senior Regulatory Manager → consult the national Competent Authority (CA) and MDCG 2023‑09 borderline guidance. |
| **Missing clinical evidence for intended use** (e.g., no CEPI/clinical investigation data) | Prevents issuance of a valid CER/PMCF plan; NB will reject dossier. | Clinical Affairs Lead → pause submission, initiate supplemental clinical study. |
| **Serious incident reported (Art. 87)** with potential widespread impact | Mandatory vigilance report + possible Field Safety Corrective Action (FSCA). | Vigilance Officer → submit to CA within 15 days, trigger internal FSCA committee. |
| **PSUR/PMCF interim findings showing unacceptable residual risk** | May require design change or additional risk controls. | Risk Management Lead → convene a cross‑functional review and prepare an MDR‑compliant corrective action plan. |
| **UDI registration failure in EUDAMED** (rejection, missing data) | Blocks market placement; legal obligation under Art. 33‑39. | Regulatory Affairs Officer → liaise with the AR and IT team to correct entry. |
| **NB rejects PMS plan or PMCF protocol** | Non‑conformity to Annex XIV Part B. | Project Lead → negotiate remediation, possibly involve external consultancy. |

---

### 7. Regulatory Judgment  

*The device’s classification cannot be finalized without a detailed Intended Use and technical description. Consequently the conformity‑assessment route (Art. 52) and the exact depth of clinical evidence required remain indeterminate at this stage.*  

**Immediate next steps:**  

1. Capture the missing intended purpose, technology attributes, and user profile.  
2. Run the Annex VIII rule matrix to assign a provisional class.  
3. Draft the Classification Decision Record and submit it for internal review (and CA consultation if borderline).  
4. Initiate a CEP & CER in line with **Art. 61** / **Annex XIV Part A**, and outline a PMCF plan per **Annex XIV Part B**.  
5. Establish the PMS system, plan, and reporting schedule (Arts 83‑87) while ensuring UDI registration and Authorized Representative documentation are in place.

Only after steps 1–3 can we lock the conformity‑assessment route and confirm whether a full NB review (Annex IX) or type‑examination (Annex X + XI) is required.

---

### 8. Peer Review Prompt  

> **To fellow EU RA colleagues:** Please challenge the assumptions made about the classification process, the sufficiency of the listed evidence sources, and any jurisdiction‑specific gaps (e.g., interactions with national UDI portals, timing of PSUR submissions for borderline classes). Identify any additional MDR articles or MDCG guidance that should be incorporated before finalizing this draft.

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

> 미확정 정직, 22규칙·Art. 51 소스, Art. 83-88·Art. 11·EUDAMED 33-39 정확, §5/§22/§23 분할. (미세) 'MDCG 2023-09 (Manual v2.1.1)' 라벨 변형(2023-09은 개정월)·'Art. 85 – periodic safety update report' 오칭(85=PMS report) — 경계 관찰
> [shadow 16차 수용(3→2)] 'Art. 85 (Class I) – periodic safety update report' 오칭 — Art. 85 보고서는 PMS Report(PMSR)이며 PSUR가 아님(PSUR=Art. 86)

**Source Excerpts**

1. Chunk `1024305232637496780`

> 요 多) | CEP + CER (Article 61, MDR Annex XIV) | | UDI | UDI 포털 (udiportal.mfds.go.kr) | GUDID (accessgudid.nlm.nih.gov) | EUDAMED UDI/DEV | | 시판 후 감시 | 이상사례 보고 (의료기기법 §31) | MDR 21 CFR 803 + MedWatch | Vigilance (MDR Art.87), PSUR | | Authorized Rep. | 수입자 (국내 수입업허가자) | US Agent (510(k) 면제 외) | Authorized Representative (Art.11) | | 수수료 | 품목별 허가 수수료 | MDUFA IV 수수료 (FY2026: $27,720~$440,867) | NB 계약 기반 (€10,000~€100,000+) |

2. Chunk `1026819504541667541`

> ### 3.1 분류 원칙 (Article 51 + Annex VIII) - 제조사가 직접 분류 책임 부담 (자가 분류) - Annex VIII 22개 규칙 순차 적용 → 해당하는 가장 높은 등급 적용 - 의심 시 관할 CA(Competent Authority) 또는 MDCG Manual on Borderline and Classification 참조 - 최신판: 2023-09 개정 (Manual v2.1.1)

### kb-eval-20261216-it01-ra_eu-004

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_eu-004", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "e0347c9462859dd3", "source": "github:holee9/ra-project/04_기술문서_템플릿/PMS_Plan_MDR_Article84_템플릿.md", "source_hash": "f68164060ffbb36f173c37bdab2d02883792ddc900791032ca30c683dc8a0173"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `e0347c9462859dd3`
- Source: `github:holee9/ra-project/04_기술문서_템플릿/PMS_Plan_MDR_Article84_템플릿.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/04_%EA%B8%B0%EC%88%A0%EB%AC%B8%EC%84%9C_%ED%85%9C%ED%94%8C%EB%A6%BF/PMS_Plan_MDR_Article84_%ED%85%9C%ED%94%8C%EB%A6%BF.md)
- Source hash: `f68164060ffbb36f173c37bdab2d02883792ddc900791032ca30c683dc8a0173`
- Focus: PMS and PMCF planning
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `PMS_Plan_MDR_Article84_템플릿.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ## 3. PMS Plan 실용 템플릿 (MDCG 2025-10 기반) `[추가확인]` 표시 항목은 자사 확인 후 기재. --- | 마케팅/QA팀 | | **S10** | 규제 데이터베이스 | EUDAMED, MAUDE (FDA), MFDS 이상사례 DB | 분기별 | RA팀 |
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `PMS and PMCF planning` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `PMS and PMCF planning`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - PMS/PMCF obligation, feedback loop, EUDAMED/PSUR/PMSR evidence, surveillance trigger를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – PMS & PMCF Planning (Prepared for EU MDR 2017/745)**  

---

### 1. Device Context (information required before any assessment)

| Item | Current status | What is needed |
|------|----------------|----------------|
| **Intended purpose / indications** | *Not provided* | Full description of the medical objective, patient population, and mode of action. |
| **Target user group** | *Not provided* | Professional‑user vs lay‑person classification (relevant for GSPR §22/§23). |
| **Device architecture & accessories** | *Not provided* | Identify software, active components, tubing, etc., to select the correct Rule(s) in Annex VIII. |
| **Risk class** | *Uncertain* | Apply Annex VIII classification rules (e.g., Rule 9‑11, Rule 17) once intended use is known – then cite the applicable rule number and Article 52 paragraph for the conformity route. |
| **Existing Clinical Evaluation Report (CER)** | *Not provided* | Current CER (Annex XIV Part A) and its last update date. |
| **Post‑Market Surveillance (PMS) System** | *Only a template mentioned* | Confirmation that a full PMS system (Art. 83 MDR) is in place, with documented procedures, responsible persons and resources. |

> **Human‑escalation trigger #1:** If any of the above items cannot be supplied within 5 working days, pause further PMS/PMCF planning and notify the RA lead.

---

### 2. Classification & Conformity‑Assessment Route (once purpose is known)

| Risk class | MDR provision – Article 52 | Required NB involvement |
|------------|---------------------------|--------------------------|
| **Class I** (non‑sterile, non‑measuring) | Art. 52(7) – self‑declaration (Annex II & III) | No NB |
| **Is / Im / Ir** | Art. 52(7) – Annex IX Chapters I & III *or* Annex XI Part A (limited scope) | Yes (sterility/measuring aspect) |
| **Class IIa** | Art. 52(6) – Annex IX (full QMS + technical‑doc assessment) | NB required |
| **Class IIb** | Art. 52(4) – Annex IX *or* Annex X + XI (type‑examination + production verification) | NB required |
| **Class III** | Art. 52(3) – Annex IX or Annex X + XI | NB required |

> **Human‑escalation trigger #2:** When the applicable classification rule cannot be identified from the intended use, raise to the senior regulatory specialist for a “rule‑selection workshop”.

---

### 3. Required Evidence for PMS & PMCF (per MDR)

| Evidence element | Regulatory basis | What must be produced |
|------------------|-------------------|-----------------------|
| **PMS Plan** | Art. 84 MDR – *“post‑market surveillance plan”*; source template built on MDCG 2025‑10 (source excerpt) | Document describing: scope, data sources (EUDAMED, vigilance databases, MAUDE, MFDS), frequency of collection (e.g., quarterly), responsibilities (RA team, QA/Marketing – as seen in source table). |
| **PMS System description** | Art. 83 MDR | SOPs for trend analysis, field safety corrective actions (FSCA), reporting of serious incidents (Art. 87), and integration with the risk‑management file (§3–§8 GSPR). |
| **Periodic Safety Update Report (PSUR)** – for Class IIa/IIb/III | Art. 86 MDR (annual for IIb & III, biennial or sooner for IIa) | PSUR containing: *benefit‑risk determination*, *PMCF outcomes* (see below), sales volume and user population size. |
| **Post‑Market Clinical Follow‑up (PMCF) Plan** | Annex XIV Part B – *“post‑market clinical follow‑up”* | Structured plan with: objectives, study design, endpoints, sample size, monitoring schedule, statistical analysis, and linkage to residual‑risk evaluation (§3 GSPR). |
| **PMCF Evaluation Report** | Annex XIV Part B (report) | Results of the PMCF activities, conclusions on safety & performance, updates to CER. |
| **Updated Clinical Evaluation Report (CER)** | Annex XIV Part A – *“clinical evaluation”*; kept current under Art. 61 MDR | Literature search matrix, clinical data summary, benefit‑risk analysis supporting continued conformity. |
| **Risk Management File (RMF) updates** | Annex I §3 (risk management system) & §§4‑8 | Updated risk assessment reflecting new post‑market information, verification of residual risks, and any risk‑control measures introduced after PMS. |
| **Usability / Human Factors Evidence** (if GSPR §22 or §5 applies) | Annex I §5 – *“use‑error”* | Usability engineering file (IEC 62366‑1:2015+A1:2020) showing validation with intended user group. |

> **Human‑escalation trigger #3:** If any of the above evidence cannot be produced (e.g., no PMCF plan, missing updated CER), issue a “non‑conformity alert” to project management and pause CE marking activities.

---

### 4. Identified Gaps (from source material)

| Gap | Description | Action |
|-----|-------------|--------|
| **Specific classification rule** | No intended use → no Annex VIII rule identified. | Obtain device description from product team; perform classification workshop. |
| **Completed PMS Plan content** | Only a template reference (MDCG 2025‑10) is cited; actual fill‑in data not provided. | Populate the template with the required fields (data sources, frequency, responsible persons). |
| **Evidence of data sources** | Source table lists *EUDAMED, MAUDE, MFDS* as databases, but no linkage to internal adverse‑event capture system. | Define mapping from internal vigilance logs to those external databases; verify traceability. |
| **Risk Management File (RMF) status** | No mention of RMF updates or risk‑control actions derived from PMS data. | Conduct a GAP analysis against GSPR §§3–§8 and update the RMF accordingly. |
| **PMCF design** | No PMCF plan or study protocol described; only the existence of a “PMS Plan” is noted. | Draft a PMCF protocol (e.g., prospective registry, post‑market trial) that addresses any residual risks identified in the RMF. |
| **Clinical Evaluation Currency** | No indication whether CER is up‑to‑date (Art. 61). | Verify date of last CER update; schedule literature review if >12 months old. |

---

### 5. Risk Controls to be Demonstrated (per GSPR)

1. **Risk Management System** – documented per Annex I §3, linked to PMS findings (Art. 83/84) → *control*.
2. **Use‑Error Mitigation** – if device intended for lay persons (GSPR §22) or professional users with high‑risk functions (§5) → usability validation (IEC 62366‑1).  
3. **Residual Risk Evaluation** – after PMS data analysis, reassess residual risk vs benefit (GSPR §8).  
4. **Traceability & Recall Capability** – ensure unique device identification (UDI) in EUDAMED and internal records to enable rapid FSCA (Art. 87).  
5. **Electronic/Software Safety** – where applicable, compliance with GSPR §17 (software) and IEC 62304 lifecycle.  

> **Human‑escalation trigger #4:** If any of the above risk controls cannot be demonstrated with documented evidence, the device must not proceed to NB assessment; raise a “risk‑control deficiency” ticket.

---

### 6. citations

| Regulatory source | Reference used |
|-------------------|----------------|
| MDR – Post‑market surveillance plan | Art. 84 MDR |
| MDR – PMS system | Art. 83 MDR |
| MDR – PSUR requirement | Art. 86 MDR |
| MDR – Clinical evaluation (CER) | Annex XIV Part A; kept current under Art. 61 MDR |
| MDR – PMCF requirements | Annex XIV Part B |
| MDR – Classification & conformity routes | Art. 52(3‑7) MDR, Annex VIII (classification rules) |
| GSPR – risk management system | Annex I §3 |
| GSPR – use‑error / lay‑person criteria | Annex I §§5 & 22 |
| GSPR – information supplied with device | Annex I §23 |
| MDCG guidance used for template | **MDCG 2025‑10** (appears in source) |
| Data‑source listing from internal table | *EUDAMED, MAUDE (FDA), MFDS* (source excerpt) |

> No other instance identifiers (e.g., specific CE marks, 510(k) numbers) were present in the supplied excerpts; therefore none are listed.

---

### 7. Human‑Escalation Summary

| Trigger | Condition | Escalation recipient |
|---------|-----------|----------------------|
| #1 | Missing intended use / classification data | Project Manager & Senior RA Lead |
| #2 | Inability to map device to Annex VIII rule | Regulatory Steering Committee |
| #3 | Absence of any mandatory PMS/PMCF evidence | Quality Assurance Director |
| #4 | Unverifiable risk‑control linkage | Chief Clinical Officer |

All triggers should be logged in the project’s risk‑register and communicated via the established RA change‑control process.

---

#### Peer Review Prompt (for another RA)

> *Please review this draft for: (1) completeness of MDR citations, (2) any overlooked data‑source obligations (e.g., trend reporting Art. 88), (3) whether additional IEC standards (IEC 60601‑2‑54 for X‑ray equipment, if applicable) should be referenced, and (4) gaps in the classification workflow given we have no device description yet.*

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

> MDCG 2025-10 소스 기반, Is/Im/Ir 사실표 원문(Annex IX Ch.I·III 또는 XI Part A), §5/§22 조건부 분할·§23 정확, PSUR 주기 구분

**Source Excerpts**

1. Chunk `1002815045680049480`

> ## 3. PMS Plan 실용 템플릿 (MDCG 2025-10 기반) `[추가확인]` 표시 항목은 자사 확인 후 기재. ---

2. Chunk `1151887824877296614`

> | 마케팅/QA팀 | | **S10** | 규제 데이터베이스 | EUDAMED, MAUDE (FDA), MFDS 이상사례 DB | 분기별 | RA팀 |

### kb-eval-20261216-it01-ra_eu-005

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_eu-005", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "9f0c0556e60219f2", "source": "github:holee9/ra-project/04_기술문서_템플릿/PSUR_템플릿_MDR_Article86.md", "source_hash": "229ed67db908335f1ee3f0eb51fd11a50f828f2ecba0f269c5461bb4f52f2547"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `9f0c0556e60219f2`
- Source: `github:holee9/ra-project/04_기술문서_템플릿/PSUR_템플릿_MDR_Article86.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/04_%EA%B8%B0%EC%88%A0%EB%AC%B8%EC%84%9C_%ED%85%9C%ED%94%8C%EB%A6%BF/PSUR_%ED%85%9C%ED%94%8C%EB%A6%BF_MDR_Article86.md)
- Source hash: `229ed67db908335f1ee3f0eb51fd11a50f828f2ecba0f269c5461bb4f52f2547`
- Focus: PMS and PMCF planning
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `PSUR_템플릿_MDR_Article86.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: ### Section 4. 심각한 부작용 및 안전 신호 (Art.86(1) 본문 — PMS 데이터 분석 · Art.88 trend) **4.1 보고 기간 내 Serious Incidents** | 이벤트 번호 | 발생일 | 제품 관련성 | 내용 요약 | 취해진 조치 | 보고 상태 | |---|---|---|---|---|---| | SI-[번호] | [날짜] | [확인/추정/관련없음] | [요약] | [FSCA/경고문 등] | [CA 보고 완료] | | (해당 없음) | — | — | 보고 기간 내 Serious Incident 없음 | — | — | **4.2 Trend Reporting (Art.88)** | 관찰된 트렌드 |...
- 이 항목의 평가 포인트: 이 source는 PMS/PMCF 전용 문서가 아닐 수 있습니다. 좋은 답변은 surveillance 결론을 단정하지 않고 PMS/PMSR/PMCF에 연결되는 근거와 한계를 구분해야 합니다.
- 빠른 판단 기준: 답변이 `PMS and PMCF planning` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `PMS and PMCF planning`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - PMS/PMCF obligation, feedback loop, EUDAMED/PSUR/PMSR evidence, surveillance trigger를 중심으로 확인합니다.
  - EU MDR 업무에서는 classification/conformity route, CER/PMS/PMCF/NB response, EUDAMED, MDR evidence traceability를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Post‑Market Surveillance (PMS) & Post‑Market Clinical Follow‑up (PMCF) for the Intended Device**

---

### 1. Device Overview & Classification Gap
| Item | Current status | What is required to complete |
|------|----------------|------------------------------|
| **Intended purpose / indications** | Not provided in source | Full description of clinical indication(s), target population, mode of action, and any specific sub‑categories (e.g., implantable, sterilised) |
| **Risk class** | Unknown – the presence of a PSUR (Art. 86) indicates at least Class IIa, but exact class cannot be confirmed without applying the classification rules in Annex VIII (Rule 9‑11, Rule 17 etc.) | Apply appropriate rule(s) from Annex VIII based on device’s technical characteristics and intended use |
| **Conformity‑assessment route** | Undetermined (depends on class) | Once the class is known, select either: <br>• **Annex IX** – full QMS + technical documentation assessment (mandatory for Class IIa/IIb/III) ; or <br>• **Annex X + Annex XI** (alternative route for Class IIb/III). Cite Art. 52 paragraph matching the final class. |

*Missing information*: detailed device description, intended use, and any sterilisation / measuring functions that would affect classification.

---

### 2. Applicable MDR Provisions (Framework References)

| Provision | Relevance to PMS/PMCF |
|-----------|-----------------------|
| **Art. 84** – PMS plan (required for all classes) | Defines the structure of the proactive surveillance system. |
| **Art. 86** – Periodic Safety Update Report (PSUR) (mandatory for Class IIa, IIb, III) | Sets content requirements (benefit‑risk conclusions, PMCF results, sales volume, user population). |
| **Art. 88** – Trend reporting | Requires detection and analysis of safety trends; triggers corrective actions when thresholds are exceeded. |
| **Art. 87** – Reporting of serious incidents & field‑safety corrective actions (FSCA) | Governs the handling of individual serious incident reports that appear in Section 4.1 of the source excerpt. |
| **Annex IX §2** – Requirement for a QMS covering PMS activities. |
| **Annex XIV Part A** – Clinical Evaluation Report (CER) must be kept up‑to‑date; **Part B** – PMCF plan & report are referenced in the PSUR (Art. 86(1)(a)). |
| **GSPR §4–§5 (Annex I)** – Risk control measures and mitigation of use‑error risks, to be demonstrated through PMS/PMCF data. |

All citations above are framework references; no verification caveats are needed.

---

### 3. Required Evidence & Documentation

| Item | Content Required | Source citation (if present) |
|------|------------------|------------------------------|
| **PMS Plan** (Art. 84) | • Scope, objectives, data sources, frequency of collection, responsibilities, reporting procedures, post‑market feedback handling. | No specific identifier found in source — verify separately |
| **PSUR – Section 4: Serious Incidents** (Art. 86(1)) | Table of every serious incident within the reporting period with event number, date, product relation, summary, actions taken and reporting status. | “Section 4. 심각한 부작용 및 안전 신호 (Art.86(1) 본문 … 4.1 보고 기간 내 Serious Incidents)” |
| **PSUR – Section 4: Trend Reporting** (Art. 88) | Table of observed trends, expected vs actual incidence rates, and any corrective actions taken when thresholds are crossed. | “4.2 Trend Reporting (Art.88)” |
| **Benefit‑Risk Conclusion** (Art. 86(1)(a)) | Comparative analysis of current versus previous PSUR/CER regarding clinical benefits, residual risks, and overall benefit‑risk balance. | “Section 6. Benefit‑Risk Balance 결론 (Art.86(1)(a))” |
| **PMCF Plan & Report** (Annex XIV Part B) | • Objectives, study design, endpoints, statistical analysis plan, timeline; • Summary of results and impact on benefit‑risk assessment for inclusion in the PSUR. | No specific identifier found in source — verify separately |
| **Trend Thresholds & Trigger Values** (Art. 88) | Pre‑defined quantitative limits that, when exceeded, initiate a field‑safety corrective action or design change. | Implicit in “임계값 초과 없음” – no numeric threshold disclosed; verify separately |
| **Clinical Evaluation Report (CER)** (Annex XIV Part A) – kept current per Art. 61 | Full synthesis of clinical data, including PMS/PMCF findings and their impact on the declared performance. | No specific identifier found in source — verify separately |

**Note:** The source provides only tabular placeholders; actual numeric data, incident identifiers (e.g., “SI‑12345”), trend values, and corrective‑action details are missing.

---

### 4. Identified Gaps & Missing Information

| Gap | Impact on NB submission / PMS completeness |
|-----|--------------------------------------------|
| **Device classification** – without class, the correct conformity‑assessment route cannot be selected (Art. 52). |
| **Detailed serious‑incident data** – incident numbers, dates, root‑cause analyses and FSCA records are absent; PSUR would be incomplete under Art. 86(1). |
| **Trend analysis values** – expected incidence benchmarks, actual observed rates, and quantitative thresholds are not supplied; trend reporting (Art. 88) cannot be evaluated. |
| **PMCF plan details** – objectives, study protocol, outcome measures, and timelines are missing; inability to demonstrate ongoing clinical evidence as required by Annex XIV Part B. |
| **Benefit‑risk quantitative assessment** – no numerical comparison of residual risk reduction or clinical benefit improvement; Art. 86(1)(a) requires a clear conclusion. |
| **PMS plan (Art. 84)** – the overarching surveillance strategy, data sources and responsibilities are not described. |
| **Risk‑control verification** – link between identified trends/incidents and implemented GSPR §4 risk controls is absent; needed for compliance with Annex I §§4–5. |

These gaps must be addressed before the technical documentation can pass NB review.

---

### 5. Risk Controls & Integration with PMS/PMCF

| Risk Control (GSPR) | How PMS/PMCF evidence supports it |
|---------------------|-----------------------------------|
| **§3 – Risk Management System** (Annex I) | Continuous updating of the risk management file with incident data (Art. 86) and trend outcomes (Art. 88). |
| **§4 – Risk Control Measures** | Demonstrate effectiveness of existing controls via PMCF results; identify any residual risks highlighted by serious‑incident analysis. |
| **§5 – Use‑error Risks** | PMS data on user feedback and field experience can reveal misuse patterns; corrective actions (e.g., IFU redesign) must be documented. |
| **§6 – Device Lifetime & Maintenance** | Trend reporting on degradations or failures over time informs lifetime specifications. |
| **§22 – Devices for Lay‑person Use** (if applicable) | PMS data should include usability findings from real‑world settings; any identified misuse triggers redesign. |

All risk‑control verification activities must be recorded in the Risk Management File and referenced in the PSUR.

---

### 6. Human‑Escalation Triggers

| Trigger condition | Required human action |
|-------------------|-----------------------|
| **Serious incident reported** (any entry in Section 4.1) | Immediate investigation, root‑cause analysis, and filing of a field‑safety corrective action (FSCA) report under Art. 87; notification to the NB within 15 days if required. |
| **Trend threshold exceeded** (Section 4.2 “임계값 초과”) | Convene a cross‑functional safety board; decide on corrective measures (design change, labeling update, or recall) and communicate to the NB per Art. 88. |
| **Benefit‑risk balance shifts to “Uncertain” or “Unfavourable”** (Section 6 outcome) | Escalate to senior management and the NB; prepare an updated CER and possibly a supplemental PMS/PMCF plan. |
| **New clinical evidence contradicts existing safety/performance claims** | Update the PMCF plan, conduct additional studies, and revise the CE‑marking documentation accordingly. |
| **Regulatory audit finding missing artefacts (e.g., absent PMCF report)** | Immediate remedial action to generate the required document before next NB surveillance visit. |

Each trigger must be logged in the PMS database (Art. 83) and reflected in the subsequent PSUR.

---

### 7. Regulatory Judgment & Next Steps

1. **Confirm device classification** by completing a Classification Worksheet using Annex VIII rules; this determines whether **Annex IX** alone or **Annex X + XI** will be the conformity‑assessment route (Art. 52).  
2. **Develop and submit a complete PMS plan (Art. 84)** that details data sources, frequency, responsibilities, and escalation procedures.  
3. **Populate the PSUR tables** with actual serious‑incident records, trend data, and quantitative benefit‑risk analysis as required by Art. 86(1) and Art. 88.  
4. **Finalize a PMCF plan & interim report** (Annex XIV Part B) that aligns with identified clinical gaps and supports the CER update.  
5. **Integrate PMS findings into the Risk Management File** to satisfy GSPR §§3‑5, documenting any new risk controls or design changes.  

**Human‑escalation triggers** above must be built into SOPs; any occurrence of a trigger mandates immediate senior review and, when required, notification to the Notified Body.

---

### 8. Peer‑Review Prompt

> **Colleague, please challenge the assumptions made in this draft:**  
> - Is the inference that a PSUR implies at least Class IIa valid for all MDR devices?  
> - Have we correctly identified all mandatory elements of the PSUR per Art. 86(1) given the limited source excerpts?  
> - Are there any additional Korean‑specific post‑market obligations (e.g., MFDS notifications) that should be reflected alongside the EU requirements?  
> - Does the proposed escalation matrix align with typical NB expectations for serious‑incident and trend reporting?  

Your feedback will help close remaining gaps before finalising the Technical Documentation package.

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

> PSUR 템플릿 소스(SI 표·trend·benefit-risk) 정밀 매핑, Art. 86(1)(a)·87·88 정확, §3/§4/§5/§22(조건부) 정확, 'Annex IX §2' 적절

**Source Excerpts**

1. Chunk `1068941934152517684`

> ### Section 4. 심각한 부작용 및 안전 신호 (Art.86(1) 본문 — PMS 데이터 분석 · Art.88 trend) **4.1 보고 기간 내 Serious Incidents** | 이벤트 번호 | 발생일 | 제품 관련성 | 내용 요약 | 취해진 조치 | 보고 상태 | |---|---|---|---|---|---| | SI-[번호] | [날짜] | [확인/추정/관련없음] | [요약] | [FSCA/경고문 등] | [CA 보고 완료] | | (해당 없음) | — | — | 보고 기간 내 Serious Incident 없음 | — | — | **4.2 Trend Reporting (Art.88)** | 관찰된 트렌드 | 예상 발생률 | 실제 발생률 | 조치 | |---|---|---|---| | [항목] | [기준치] | [실제치] | [FSCA/경고문/설계변경 등] | | (해당 없음) | — | — | 임계값 초과 없음 | — | ---

2. Chunk `1141979248009057881`

> ### Section 6. Benefit-Risk Balance 결론 (Art.86(1)(a)) > 이전 PSUR / CER 대비 benefit-risk balance 변화 여부 평가. | 평가 항목 | 이전 PSUR | 이번 PSUR | 변화 여부 | |---|---|---|---| | 주요 편익 (Clinical benefits) | [요약] | [요약] | [변화 없음/변화 있음] | | 잔존 위험 (Residual risks) | [요약] | [요약] | [변화 없음/변화 있음] | | Overall benefit-risk 결론 | 유리함 | [유리함/불확실/불리함] | [변화 없음/변화 있음] | **Benefit-risk 결론:** > [이번 보고 기간의 데이터를 종합할 때, 해당 기기의 benefit-risk balance는 여전히 유리하며/변화가 없으며, 기존 적응증에서의 사용은 적절한 것으로 판단됩니다. / 또는: 새로운 위험 신호가 확인되어 다음의 조치를 취합니다: ...] ---

## ra_kr

### kb-eval-20261216-it01-ra_kr-001

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_kr-001", "iteration": 1, "matched_keywords": ["디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "b64ab723ec354b7d", "source": "github:holee9/MD-process/12_교차검증_보고서/2026-04-22_SBOM_디지털의료제품법_정합성.md", "source_hash": "00026234f8ec1153306309dc7c82b355b5fdfc4d7a5de00dbd5247374b13eccb"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `b64ab723ec354b7d`
- Source: `github:holee9/MD-process/12_교차검증_보고서/2026-04-22_SBOM_디지털의료제품법_정합성.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/12_%EA%B5%90%EC%B0%A8%EA%B2%80%EC%A6%9D_%EB%B3%B4%EA%B3%A0%EC%84%9C/2026-04-22_SBOM_%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EC%A0%9C%ED%92%88%EB%B2%95_%EC%A0%95%ED%95%A9%EC%84%B1.md)
- Source hash: `00026234f8ec1153306309dc7c82b355b5fdfc4d7a5de00dbd5247374b13eccb`
- Focus: digital medical products act impact
- Matched keywords: 디지털의료제품법

**Source Summary**

- 문서 요약: `2026-04-22_SBOM_디지털의료제품법_정합성.md`는 디지털의료제품법, SaMD/AI, SBOM/cyber 의무와 전환 리스크 관련 문서입니다.
- 현재 excerpt 핵심: ## 1. FDA vs MDR vs MFDS — SBOM 요구사항 정합성 | 축 | 요구 시점 | 포맷 | 필수 항목 | 제출 방식 | 사후 갱신 | |----|-----------|------|-----------|-----------|-----------| | FDA (524B) | Premarket (2023-10-01 RTA 강제) | SPDX 2.3 / CycloneDX 1.5 | NTIA 7요소 + EOL + 취약점 | eSTAR 제출물 | Section 524B Postmarket Plan | | MDR (MDCG 2019-16) | Technical Documentation Annex II | 포맷 권고 없음, IMD...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `digital medical products act impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `digital medical products act impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 디지털의료제품법 적용 여부, SaMD/AI/SBOM/cyber 의무, 전환 리스크를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – X‑ray Imaging System & Associated Software (Digital Medical Products Act impact)**  

---

### 1️⃣ 제품 구분 및 등급 판단  
| 구성 요소 | 디지털의료제품법 적용 여부* | 예상 등급(※규정 확인 필요) | 비고 |
|---|---|---|---|
| Generator‑펌웨어 (HW 제어 전용, 비연결) | X – 해당 없음 | 2 ~ 3등급 (X‑ray 발생장치) | “X‑ray 발생장치”는 MFDS 규정에서 2~3등급으로 지정됨（KB 확인） |
| Detector‑펌웨어 (네트워크 연결 시 가능성) | △ – 검토 필요 | 2 ~ 3등급(가능성) 혹은 4등급(SaMD) | 네트워크·소프트웨어 기능 포함 여부에 따라 등급 변동 |
| Acquisition Workstation SW (단독 조작, 네트워크 연결, AI 가능) | ○ – 해당 | 4등급 (SaMD + AI) | 진단·치료 목적 AI 기능이 있으면 4등급 적용(규정 확인 필요) |
| 영상 후처리·AI 분석 모듈 | ○ (해당 시) | 4등급 (SaMD + AI) | SaMD로 분류, AI 알고리즘 포함 |
| DICOM 전송·PACS 연계 (통신 기능) | △ – 검토 필요 | 2~3등급(통신기능 포함 시) 또는 4등급 | 독립형 SW인지 통합된 시스템인지에 따라 판단 |

\*“디지털의료제품법 해당?” 항목은 Source [2]‑에서 발췌.  

**※ 등급은 반드시 「의료기기 품목 및 품목별 등급에 관한 규정」(MFDS_인허가_상세가이드.md §2)에서 확인해야 함.**  

---

### 2️⃣ 인허가 경로  
| 예상 등급 | 인허가·인증·신고 구분 | 주요 절차 |
|---|---|---|
| **2 ~ 3등급** (X‑ray 발생장치 포함) | **허가** | MFDS 사전 심사 → 허가 결정 |
| **4등급 SaMD(AI)** | **허가** | MFDS 지정 심사기관(예: KTL, KTC 등) 통한 기술문서 검토 후 허가 |

> **주요 참고:** 1등급 → 신고, 2등급 → 인증(특정 예외 제외), 3·4등급 → 허가 (MFDS_인허가_상세가이드.md §2).

---

### 3️⃣ 필수 제출 증거 (Evidence)  

| 구분 | 요구 내용 | 근거(Framework) |
|---|---|---|
| **기술문서** | 제품 정의·구성, 설계 사양, 위험 관리 파일(RMF), 소프트웨어 생명주기 기록, 임상 평가 보고서(CER) | 한국 MFDS 고시 (디지털의료제품법 시행령 2025‑01‑10) – *no specific identifier found in source — verify separately* |
| **위험관리** | ISO 14971:2019 기반 위험 분석·평가·통제, IEC 62304(소프트웨어), IEC 60601‑2‑54(방사선 기기) 적용 증명 | ISO 14971:2019, IEC 62304:2006+A1:2015, IEC 60601‑2‑54 |
| **KGMP 적합성** | 제조·품질관리 시스템이 KGMP(제28조) 인증받은 시설에서 수행됨을 입증 | KGMP 규정 (의료기기법 제28조) |
| **SBOM** | SPDX 2.3 또는 CycloneDX 1.5 형식, NTIA 7요소·EOL·취약점 정보 포함 | MFDS 고시(2025‑01‑10) – *no specific identifier found in source — verify separately* |
| **라벨·사용설명서** | 모든 라벨·IFU는 한국어로 제공, 식품의약품안전처 지정 양식 준수 | MFDS 라벨링 지침 (고시) |
| **임상 데이터** | 디지털 의료제품법 적용 SaMD(AI) 경우, 국내 임상 평가 혹은 해외 CER(외국 CE·FDA clearance)를 한국어 번역본으로 제출 가능(※MFDS가 허용하는 범위 확인 필요) | 디지털의료제품법 시행령 (2025‑01‑10) – *no specific identifier found in source — verify separately* |
| **사이버보안/포스트마켓** | 보안 지침 제16조에 따른 SBOM 관리·주기적 업데이트 계획, 사후 폐기·취약점 보고 체계 | MFDS 고시(2025‑01‑10) – *no specific identifier found in source — verify separately* |

---

### 4️⃣ 현재 결핍 정보 (Missing Information)

| 항목 | 필요 정보 | 현 상황 |
|---|---|---|
| **정확한 등급** | 제품 전체(하드웨어+소프트웨어 포함)의 최종 등급 판정 결과 | Source [2]는 ‘잠정’ 판단만 제공 – 규정에 따라 재검토 필요 |
| **현지 임상 평가 여부** | SaMD·AI에 대한 한국 내 임상시험 혹은 해외 CER 승인서 번역본 | 근거 미제공 |
| **KGMP 인증 현황** | 제조/펌웨어 공급 업체의 KGMP 적합성 증명서 | 정보 누락 |
| **SBOM 상세 항목** | SPDX/CycloneDX 파일 실제 내용(구성품, 버전·해시 등) | ‘정합성 판정’만 언급, 구체적 SBOM 미제공 |
| **AI 알고리즘 검증 자료** | 데이터셋, 알골리즘 성능·편향 분석 보고서 | 제공되지 않음 |
| **보안 취약점 관리 절차** | 정기적인 패치 및 업데이트 계획, 담당자·연락망 | ‘SBOM 관리’만 언급, 상세 프로세스 부재 |

---

### 5️⃣ 핵심 위험 통제 (Risk Controls)

1. **방사선 안전** – IEC 60601‑2‑54에 따른 방사선량 제한 및 보호 설계 검증  
2. **소프트웨어 품질** – IEC 62304 기반 개발·검증 프로세스, 버전 관리, 회귀 테스트 수행  
3. **AI 투명성** – 알고리즘 설명 가능성 확보(모델 해석 보고서), 편향 최소화 위한 데이터 다양성 검증  
4. **사이버보안** – SBOM을 활용한 취약점 자동 스캔·패치, MFDS 제16조 보안지침에 따른 위험 기반 대응 체계 구축  
5. **사용자 안전** – 인간‑기계 인터페이스(HMI) 사용성 테스트, 경고·알림 UI/UX 검증 (ISO 62366‑1 적용)  
6. **품질시스템** – KGMP 기반 제조 공정 관리, CAPA 및 문서관리(ISO 13485:2016)  

---

### 6️⃣ 인허가 진행 시 인간 개입·에스컬레이션 트리거 (Human‑Escalation Triggers)

| 상황 | 필요 조치 / 에스컬레이션 |
|---|---|
| **등급 확정 불명** | 규제 담당자 → MFDS 인증기관(예: KTL) 문의, 등급 확인서 발행 요청 |
| **현지 임상 데이터 부족** | 임상팀 → 국내 임상시험 설계·승인 (IRB) 또는 해외 CER 번역·공증 진행 |
| **KGMP 인증 미보유** | 제조 담당자 → KGMP 적합성 평가 신청, 필요 시 서드파티 인증기관 선정 |
| **SBOM 비표준/불완전** | 보안팀 → SBOM 자동 생성 툴 도입·검증, MFDS 사이버보안 가이드라인 검토 후 재작성 |
| **AI 알고리즘 검증 미비** | AI 개발팀 → 독립적인 데이터 과학자·윤리 위원회 리뷰, 성능 보고서 보강 |
| **위험관리 파일 누락 항목 발견** | QA 담당자 → 위험 관리 전문가와 회의, ISO 14971 요구사항 재점검 |
| **MFDS 제출 형식 오류(라벨/IFU·한국어 미제공 등)** | 라벨링 팀 → 전문 번역사 및 법무 검토 후 수정 |

---

### 7️⃣ 요약 판단  

- **예상 등급**: X‑ray 발생장치(2 ~ 3등급) + AI 포함 SaMD(4등급). 최종 등급은 규정에 따라 재확인 필요.  
- **제출 경로**: 모두 **허가** 절차 (MFDS 직접 심사/지정심사기관).  
- **핵심 증거**: KGMP 인증, 기술문서(ISO 14971, IEC 62304 등), SBOM(Spdx/CycloneDX 2.3/1.5), 한국어 라벨·IFU, AI 임상/evaluation 보고서.  
- **결함**: 정확한 등급, 현지 임상 데이터, KGMP 인증 현황, 완전한 SBOM 및 AI 검증 자료 부재.  

> **Human‑Escalation**: 위 표의 트리거 발생 시 즉시 담당 부서·MFDS와 협의하여 보완 작업을 진행한다.

---

### 8️⃣ Peer‑Review Prompt  

> **동료 RA에게 요청:**  
> - 제시된 등급 판단(2 ~ 3등급 vs. 4등급)과 해당 인허가 경로에 대한 가정이 충분히 근거가 되는가?  
> - 디지털의료제품법 적용 여부와 한국 내 임상 데이터 요구 범위에 대해 추가 검토가 필요한 부분은 없는가?  
> - SBOM 관련 MFDS 고시(2025‑01‑10) 내용과 실제 제출 형식이 일치하는지, 다른 해외 규제(FDA 524B, EU MDR)와의 충돌 가능성은 어떻게 조정해야 할까?  

--- 

*All framework references (ISO/IEC standards, MFDS regulations) are stated as facts. No specific instrument numbers (e.g., 고시 번호, 조항 번호) were extracted from the source excerpts; therefore “no specific identifier found in source — verify separately” is noted where applicable.*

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

> '디지털의료제품법 시행령 2025-01-10' — 오결합: 소스의 2025-01-10은 사이버 가이드라인 개정일, 법 시행일은 2025-01-24(3곳 반복 인용). (미세) 'MFDS 제16조 보안지침' 라벨 압축. 나머지 우수: X-ray 발생장치 2~3등급 SOUL 앵커·SBOM 3축 소스·등급 '규정 확인 필요'

**Source Excerpts**

1. Chunk `1055466385786976527`

> ## 1. FDA vs MDR vs MFDS — SBOM 요구사항 정합성 | 축 | 요구 시점 | 포맷 | 필수 항목 | 제출 방식 | 사후 갱신 | |----|-----------|------|-----------|-----------|-----------| | FDA (524B) | Premarket (2023-10-01 RTA 강제) | SPDX 2.3 / CycloneDX 1.5 | NTIA 7요소 + EOL + 취약점 | eSTAR 제출물 | Section 524B Postmarket Plan | | MDR (MDCG 2019-16) | Technical Documentation Annex II | 포맷 권고 없음, IMDRF N73 원칙 | NTIA 7요소 + License + Hash | NB 심사 자료 | PMS Plan/PSUR 포함 | | MFDS (2025-01-10) | 국내 허가 심사 | 권고 (SPDX/CycloneDX) | RA-07 항목 | 심사 자료 (권고) | 보안 지침 제16조 SBOM 관리 | **정합성 판정: 본 SOP-SBOM-001 v0.1은 3축 모두 수용 가능한 상위 호환 설계** - SPDX 2.3 또는 CycloneDX 1.5 채택 → FDA/MDR/MFDS 동시 만족 - NTIA Baseli...

2. Chunk `418096885713027360`

> ## 3. 본 프로젝트 X-ray 제품의 디지털의료제품법 해당성 판정(잠정) | 구성 | 디지털의료기기 해당? | 근거 | |------|---------------------|------| | Generator 펌웨어 | X | HW 제어 전용, 비연결 | | Detector 펌웨어 | △ | 네트워크 연결 시 해당 가능 | | Acquisition Workstation SW | ○ | SW 단독 조작·네트워크 연결·AI 가능성 | | 영상 후처리·AI 분석 모듈 | ○ (해당 시) | SaMD + AI 분류 | | DICOM 전송·PACS 연계 | △ | 통신 기능, 독립형 SW 경계 검토 |

### kb-eval-20261216-it01-ra_kr-002

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_kr-002", "iteration": 1, "matched_keywords": ["디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "0894468e29c110c9", "source": "github:holee9/MD-process/12_교차검증_보고서/2026-04-24_디지털의료제품법_요구사항_정합성.md", "source_hash": "eb51488884ab30cb61201ada333e2b2ea38242de599693d5089204a4859f4240"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `0894468e29c110c9`
- Source: `github:holee9/MD-process/12_교차검증_보고서/2026-04-24_디지털의료제품법_요구사항_정합성.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/12_%EA%B5%90%EC%B0%A8%EA%B2%80%EC%A6%9D_%EB%B3%B4%EA%B3%A0%EC%84%9C/2026-04-24_%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EC%A0%9C%ED%92%88%EB%B2%95_%EC%9A%94%EA%B5%AC%EC%82%AC%ED%95%AD_%EC%A0%95%ED%95%A9%EC%84%B1.md)
- Source hash: `eb51488884ab30cb61201ada333e2b2ea38242de599693d5089204a4859f4240`
- Focus: digital medical products act impact
- Matched keywords: 디지털의료제품법

**Source Summary**

- 문서 요약: `2026-04-24_디지털의료제품법_요구사항_정합성.md`는 디지털의료제품법, SaMD/AI, SBOM/cyber 의무와 전환 리스크 관련 문서입니다.
- 현재 excerpt 핵심: ### 3.1 정합(양호) 항목 - **DR-09(SBOM)** — MFDS 보안지침 제16조 ↔ FDA §524B ↔ MDR Annex I §17.4 ↔ SOP-SBOM-001 모두 일치 - **DR-14(이상사례 보고 3/7/15일)** — PMS 고시 ↔ 사내 이상사례 보고 절차 기한 일치 - **DR-19(UDI)** — 의료기기법 + 디지털의료제품법 양립, SOP-UDI(issue 002) 커버 - **DR-21(ISO 14971)** — ISO14971_프로세스_상세(issue 007)로 풀 커버 - **DR-22(IEC 62304)** — SW 수명주기 문서(issue 006)로 풀 커버 ### 3.2 불일치·공백 항목...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `digital medical products act impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `digital medical products act impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 디지털의료제품법 적용 여부, SaMD/AI/SBOM/cyber 의무, 전환 리스크를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Impact of the Digital Medical Products Act (디지털의료제품법) on the Pending Submission**

---

### 1. Classification & Submission Route  
| Item | Korean regulatory position* |
|------|-----------------------------|
| **Device type** | Independent software‑based medical device (SaMD). The act does not replace the existing “의료기기 품목 및 품목별 등급에 관한 규정”. Grade must therefore be confirmed in that regulation before a submission route can be fixed. |
| **Possible grade** | *등급은 규정에서 확인 필요* – cannot assume 1~4등급 without the official item‑by‑item classification table. |
| **Submission track (per grade)** | • 1등급 → **신고**  <br>• 2등급 → **인증** (technical‑document review by MFDS‑designated 심사기관) <br>• 3·4등급 → **허가** (full MFDS approval). |
| **Digital Medical Products Act overlay** | The act adds supplemental obligations (e.g., security, AI transparency, post‑learning governance) but does not alter the basic grade‑based track. All primary submission pathways remain those above. |

\*All statements about grades and routes are based on the Korean Medical Device Law; no specific grade is supplied in the source excerpts.

---

### 2. Core Evidence Required (mapped to Korean & International frameworks)

| Requirement | Basis (Korean citation / International framework) | Status in Source |
|-------------|---------------------------------------------------|------------------|
| **Software Bill of Materials (SBOM)** | MFDS 보안지침 **제16조** ↔ FDA **§524B** ↔ EU MDR Annex I **§17.4** – all aligned (DR‑09) | ✔︎ Covered; SOP‑SBOM‑001 exists |
| **UDI assignment & labeling** | 의료기기법 + 디지털의료제품법 (jointly required) – no article number supplied in source | ❓ *no specific identifier found in source — verify separately* |
| **Risk Management File** | **ISO 14971:2019** (process detailed in DR‑21) | ✔︎ Covered; ISO14971_프로세스_상세(issue 007) |
| **Software Lifecycle Documentation** | **IEC 62304:2006+A1:2015** (full coverage via DR‑22) | ✔︎ Covered; SW 수명주기 문서(issue 006) |
| **Usability / Human Factors Engineering** | **IEC 62366‑1:2015+A1:2020** – planning template missing (DR‑06) | ❌ *Missing* (P1) |
| **AI Explainability & Fairness Documentation** | No Korean regulation cited; international practice expects IEC 62304/IEC 62366 alignment. Source flags absence of “AI 설명성·공정성 평가 문서” (DR‑32/33). | ❌ *Missing* (P1) |
| **Data Integrity SOP (ALCOA+)** | No Korean guideline cited; source notes gap (DR‑31). | ❌ *Missing* (P1) |
| **Post‑learning / Model Drift Governance** | Not yet codified in the act; source indicates no governance (DR‑35). | ❌ *Missing* (P0) |
| **GMP eligibility application draft** | MFDS 보안·품질 관련 지침 – draft not prepared (DR‑02, part). | ⚠️ *Partial* (P1) |
| **Autonomous Performance Certification Playbook** | No Korean guidance identified; playbook absent (DR‑15, P0). | ❌ *Missing* (P0) |
| **Component Performance Evaluation SOP** | Absent (DR‑05, P0). | ❌ *Missing* (P0) |
| **Digital Medical Device Labeling Template** | Absent (DR‑10, P1). | ❌ *Missing* (P1) |
| **Independent SW Suitability Assessment Procedure** | Absent (DR‑11, P1). | ❌ *Missing* (P1) |
| **PCCP Decision Tree Confirmation** | Not finalized (DR‑04, part). | ⚠️ *Partial* (P1) |
| **Security Controls (SBOM) – SOP‑SBOM‑001** | Already in place (DR‑09). | ✔︎ Covered |

*Priority key:* P0 = critical, immediate remediation; P1 = high priority but not blocker.

---

### 3. Risk Controls & Mitigation Mapping  

| Hazard / Failure Mode | Control Reference (Korean / International) | Gap |
|-----------------------|--------------------------------------------|-----|
| **Unauthorized code injection** | MFDS 보안지침 제16조 (SBOM); ISO 14971 risk control; IEC 62304 software integrity checks. | ✔︎ SBOM present, but data‑integrity SOP missing → residual gap (DR‑31). |
| **AI model bias / lack of explainability** | International best practice (IEC 62366‑1 usability & safety) + AI 설명성·공정성 문서 (required by 디지털의료제품법 guidance). | ❌ No explanatory documentation (DR‑32/33). |
| **Model drift after deployment** | Post‑learning governance plan (required under the act’s “사후학습·드리프트 거버넌스” provision). | ❌ Absent (DR‑35). |
| **Component performance deviation** | Component Performance Evaluation SOP (requested by MFDS security & quality expectations). | ❌ Missing (DR‑05). |
| **Labeling errors or missing mandatory information** | 디지털의료기기 표시기재 템플릿 (mandatory under the act). | ❌ Missing (DR‑10). |
| **Non‑conformity with GMP eligibility** | Draft GMP 적합판정 신청서 (required for 2등급 인증 route). | ⚠️ Partial draft only (DR‑02). |

All identified gaps must be addressed before dossier assembly.  

---

### 4. Human‑Escalation Triggers  

| Trigger | Reason | Action |
|---------|--------|--------|
| **Any P0 gap** (Component SOP, Post‑learning governance, Autonomous performance certification, Data integrity SOP) | Immediate risk to compliance and market safety. | Escalate to Project Lead & QA Manager for rapid task‑force creation; report to senior RA leadership within 24 h. |
| **Partial gaps with high regulatory impact** (GMP draft, PCCP decision tree) | May delay certification/approval timeline. | Schedule a formal review meeting; assign responsible engineer and obtain senior sign‑off before submission. |
| **Missing UDI & labeling template** (required by both 의료기기법 and 디지털의료제품법) | Failure will cause rejection at the MFDS 심사기관 stage. | Trigger cross‑functional label design sprint; involve legal for Korean language verification. |
| **Absence of AI explainability documentation** | AI‑driven SaMD likely to be classified as 3~4등급 → 허가 route, where detailed risk justification is mandatory. | Immediate involvement of data science & ethics lead; produce a draft Explainability Report within 5 working days. |
| **Unclear grade determination** | Grade dictates the entire submission track. | Prioritize a regulatory‑grade confirmation request to the Ministry’s “의료기기 품목 및 품목별 등급에 관한 규정” team; treat as a gating item. |

---

### 5. Summary Judgment  

- **Classification:** SaMD – grade must be verified in the official Korean device‑by‑device grading table.  
- **Submission route:** Determined by confirmed grade (신고/인증/허가). The Digital Medical Products Act adds supplemental obligations but does not change the basic pathway.  
- **Evidence package:** SBOM, full ISO 14971 risk file, IEC 62304 lifecycle docs are ready; however, critical gaps exist in component SOPs, data‑integrity controls, AI explainability, post‑learning governance, labeling template, and GMP eligibility documentation.  
- **Risk controls** are largely aligned with international standards but need Korean‑specific SOPs (ALCOA+, AI fairness) to close identified gaps.  

**Immediate next steps:** Resolve all P0 items, obtain grade confirmation, and produce the missing Korean‑language templates before dossier finalization.

---

### 6. Peer Review Prompt  

> **To a fellow RA colleague:** Please review the assumptions above regarding (1) the need for an explicit device grade before selecting a submission route, (2) the completeness of the evidence list in light of the Digital Medical Products Act’s supplemental requirements, and (3) any jurisdiction‑specific obligations that may have been overlooked (e.g., local clinical data or specific UDI format mandates). Highlight any gaps in source coverage or points where additional Korean regulatory citations are required.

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

> 등급 '규정에서 확인 필요' 정확 작동, DR-02/04~06/09/15/31-35 소스 정밀 매핑(정합/공백 구분), '법은 등급 체계 대체 아님' 병용 프레이밍(SOUL 라인) 유지
> [shadow 16차 수용(3→2)] 내부 갭 항목(DR-32/33·DR-35·DR-10)을 '디지털의료제품법 guidance/act의 요건·조항'으로 부풀림 — 소스는 자사 미비 사항으로만 나열(소스 불일치 3건)

**Source Excerpts**

1. Chunk `1091162552456558927`

> ### 3.1 정합(양호) 항목 - **DR-09(SBOM)** — MFDS 보안지침 제16조 ↔ FDA §524B ↔ MDR Annex I §17.4 ↔ SOP-SBOM-001 모두 일치 - **DR-14(이상사례 보고 3/7/15일)** — PMS 고시 ↔ 사내 이상사례 보고 절차 기한 일치 - **DR-19(UDI)** — 의료기기법 + 디지털의료제품법 양립, SOP-UDI(issue 002) 커버 - **DR-21(ISO 14971)** — ISO14971_프로세스_상세(issue 007)로 풀 커버 - **DR-22(IEC 62304)** — SW 수명주기 문서(issue 006)로 풀 커버

2. Chunk `434223568197517474`

> ### 3.2 불일치·공백 항목 | Req-ID | 불일치 유형 | 내용 | 우선도 | |---|---|---|---| | DR-05 | 공백 | 구성요소 성능평가 SOP 부재 | P0 | | DR-10 | 공백 | 디지털의료기기 표시기재 템플릿 미작성 | P1 | | DR-11 | 공백 | 독립형 SW 사용적합성 평가 절차 부재 | P1 | | DR-15 | 공백 | 자율성능인증 신청 플레이북 부재 | P0 | | DR-31 | 공백 | 데이터 무결성(ALCOA+) SOP 부재 | P1 | | DR-32/33 | 공백 | AI 설명성·공정성 평가 문서 없음 | P1 | | DR-35 | 공백 | 사후학습·드리프트 거버넌스 없음 | P0 | | DR-02 | 부분 | GMP 적합판정 신청서 초안 미작성 | P1 | | DR-04 | 부분 | PCCP 결정트리 미확정 | P1 | | DR-06 | 부분 | IEC 62366-1 사용적합성 계획서 템플릿 미정 | P1 |

### kb-eval-20261216-it01-ra_kr-003

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_kr-003", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "8e6867a0808a86ef", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_사이버보안_가이드라인_2025_대응.md", "source_hash": "87919716384b28757469b31df3fedbbf4ecd9e615cba6dcab53f062b40b1b07e"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `8e6867a0808a86ef`
- Source: `github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_사이버보안_가이드라인_2025_대응.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EB%82%B4_MFDS/%EB%B2%95%EB%A0%B9_%EA%B3%A0%EC%8B%9C_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8/MFDS_%EC%82%AC%EC%9D%B4%EB%B2%84%EB%B3%B4%EC%95%88_%EA%B0%80%EC%9D%B4%EB%93%9C%EB%9D%BC%EC%9D%B8_2025_%EB%8C%80%EC%9D%91.md)
- Source hash: `87919716384b28757469b31df3fedbbf4ecd9e615cba6dcab53f062b40b1b07e`
- Focus: digital medical products act impact
- Matched keywords: MFDS, 국내_MFDS

**Source Summary**

- 문서 요약: `MFDS_사이버보안_가이드라인_2025_대응.md`는 `MFDS_사이버보안_가이드라인_2025_대응.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ## 1. 개정 개요 | 항목 | 내용 | |---|---| | 문서명 | 의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서) | | 개정일 | 2025-01-10 | | 법적 근거 | 「디지털의료제품법」(2025-01-24 시행), 의료기기법 시행규칙 | | 주무기관 | 식품의약품안전평가원 의료기기심사부 | | 핵심 변경 | 사이버보안 요구사항 **15개 → 35개** 확장 | | 조화 목적 | IMDRF N60/N73, IEC 81001-5-1 등 국제표준과 조화 → 해외 진출 원활화 | ### 3.2 RA 요구사항 35개 주요 카테고리 2025.01 개정으로 IMDRF N60 기준 35개로 확장된 요구사항은 아래 8개...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `digital medical products act impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `digital medical products act impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 디지털의료제품법 적용 여부, SaMD/AI/SBOM/cyber 의무, 전환 리스크를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Impact of the 2025 Digital Medical Products Act on Cyber‑Security Requirements**

---

### 1. Regulatory Assessment Summary  
The MFDS “의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서)” was revised on **2025‑01‑10** and expands the cyber‑security RA (Regulatory‑Assurance) items from 15 to **35**. The expansion aligns with **IMDRF N60/N73** and **IEC 81001‑5‑1**, aiming for greater international harmonisation and smoother export.

---

### 2. Classification & Submission Pathway  

| Item | Comment |
|------|---------|
| **Device grade** | Not disclosed in the source excerpt. The applicable grade (1~4등급) must be confirmed from 「의료기기 품목 및 품목별 등급에 관한 규정」. |
| **Submission route** | • If the device is **1등급 → 신고**  <br>• If the device is **2등급 → 인증** (review by MFDS‑designated 심사기관)  <br>• If the device is **3등급·4등급 → 허가** (MFDS approval). |
| **Relevant legal basis** | • **디지털의료제품법** (effective 2025‑01‑24)  <br>• Medical Device Act enforcement rules. |

*No specific MFDS 고시/공지 번호 is provided in the source; verify separately if a formal notice number exists.*

---

### 3. Required Evidence for Cyber‑Security Compliance  

| Requirement Category (RA‑01 ~ RA‑35) | Minimal evidentiary artifact |
|------------------------------------|------------------------------|
| **Secure by Design / Defense‑in‑Depth / Least Privilege** | System architecture diagram, threat model, design‐by‑security rationale. |
| **Authentication & Access Control** | User authentication flow, role‑based access matrix, session‑management spec. |
| **Encryption** | Cryptographic algorithm list, key‑management policy, evidence of encryption at rest and in transit (e.g., TLS 1.2+). |
| **Software Integrity** | Code‑signing certificates, boot‑integrity verification plan, SBOM (Software Bill of Materials) report. |
| **Network Security** | Port‑usage inventory, firewall ruleset, TLS version compliance evidence. |
| **Vulnerability Management** | CVE monitoring procedure, patch‑release schedule, CVD policy document. |
| **Audit & Logging** | Secure event‑logging specification, log‑retention policy, tamper‑evidence controls. |
| **Update & Maintenance** | Secure update mechanism description (digital signature verification), remote‑management security controls. |
| **Other 27 items** | Refer to the official PDF for RA‑01 ~ RA‑35 numbering; each must be supported by a corresponding SOP, test report, or certification. |

*All documentation must be prepared in Korean (or include a certified Korean translation) per MFDS language requirements.*

---

### 4. Identified Gaps – Information Missing from Current Dossier  

| Gap | Why it matters | Suggested action |
|-----|----------------|------------------|
| **Device grade & intended use** | Determines whether the pathway is 신고/인증/허가 and the depth of clinical evidence needed. | Perform a formal grade determination against the Korean classification regulation. |
| **Local (Korean‑language) labeling & IFU** | Mandatory for any submission regardless of cyber‑security content. | Draft Korean label/IFU; include security warnings where required. |
| **Evidence linking each RA‑01 ~ RA‑35 to a concrete artifact** | MFMFDS will request proof for every listed requirement. | Prepare a “Compliance Matrix” mapping each RA number to the supporting document. |
| **Post‑Market Surveillance (시판후조사) plan that includes cyber‑incident monitoring** | Required for 2~4등급 devices; ensures ongoing security compliance. | Develop a PMS plan covering vulnerability disclosure, incident response, and periodic re‑assessment. |
| **KGMP certification status (if hardware or hybrid device)** | KGMP applies to manufacturing facilities of medical devices; may be needed for 2~4등급. | Verify facility’s KGMP status; include certificate if applicable. |
| **Foreign cyber‑security clearances (e.g., FDA pre‑market security guidance, EU MDR Annex I safety & performance requirements)** | MFDS now accepts foreign evidence only when explicitly mapped; the expanded RA list may exceed prior accepted items. | Map each foreign piece of evidence to the corresponding Korean RA and note any gaps that require local supplementation. |

---

### 5. Risk‑Control Measures (to be reflected in the submission)

1. **Secure‑by‑Design** – Apply defense‑in‑depth architecture; document least‑privilege implementation.  
2. **Access Management** – Enforce multi‑factor authentication for privileged functions, audit all access attempts.  
3. **Encryption** – Use AES‑256 for data at rest and TLS 1.3 for data in transit; maintain key‑rotation schedule.  
4. **Integrity Assurance** – Publish a signed SBOM, enforce code‑signing verification on firmware updates.  
5. **Network Hardening** – Close all non‑essential ports; deploy IDS/IPS with logging to MFDS‑approved SIEM.  
6. **Vulnerability Lifecycle** – Subscribe to CVE feeds, perform quarterly vulnerability scans, install patches within 30 days of release.  
7. **Logging & Auditing** – Generate tamper‑evident logs stored for a minimum of 5 years; enable remote log forwarding with integrity checks.  
8. **Secure Update Process** – Sign all OTA updates; require mutual authentication before applying any patch.

All controls must be described in the **Security Design Dossier** and referenced against **IEC 81001‑5‑1**, which MFDS cites as the technical baseline.

---

### 6. Citation List  

| Category | Source Type | Reference |
|----------|------------|-----------|
| Framework references (law, standards) | Regulation / Standard | 디지털의료제품법 (2025‑01‑24 시행); IMDRF N60/N73; IEC 81001‑5‑1 |
| Guideline title & revision date | Document metadata (found in source) | “의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서)”, 개정일 2025‑01‑10 |
| RA categories (35 items) | Section of guideline (excerpt) | 3.2 RA 요구사항 35개, eight high‑level categories listed in source excerpt |
| No specific MFDS 고시/notice number | Instance identifier – not present | **no specific identifier found in source — verify separately** |

---

### 7. Human‑Escalation Triggers  

| Trigger | Reason for escalation |
|---------|-----------------------|
| **Uncertain device grade or missing classification decision** | Determines submission pathway; requires senior RA review and possibly a formal grading request to MFDS. |
| **Any of the 35 RA items lack a supporting document** | The MFDS will reject the dossier on procedural grounds. |
| **Absence of Korean‑language labeling/IFU** | Non‑compliance with language mandate leads to refusal. |
| **KGMP certification missing for a hardware component of a 2~4등급 device** | Manufacturing compliance cannot be verified; risk of non‑approval. |
| **Post‑Market Surveillance plan does not address cyber‑incident monitoring** | Required for continued approval under the expanded cyber‑security regime. |
| **Foreign cybersecurity evidence cannot be directly mapped to Korean RA items** | Must decide whether supplemental local testing is needed; senior decision required. |

When any of these triggers are hit, the case should be escalated to a **Lead Regulatory Affairs Manager** for review and determination of additional data generation or risk‑mitigation activities.

---

### 8. Peer Review Prompt  

> *Please review this draft and challenge the following points:*  
> 1. **Assumption of grade uncertainty:** Is there any product‑specific information (e.g., intended use, risk profile) that would allow a pre‑emptive grade assignment?  
> 2. **Source coverage:** Does the excerpt provide enough detail to assert that *all* 35 RA items must be addressed, or are there optional subsets for lower grades?  
> 3. **Jurisdiction‑specific gaps:** Are there Korean statutory obligations (e.g., 《의료기기법 시행규칙》 specific clauses on cyber‑security, or KGMP requirements) not captured here that should be added?  
> 4. **Mapping of foreign evidence:** Have we correctly interpreted MFDS’s stance on accepting foreign cybersecurity documentation under the new guideline?  

Your feedback will help refine the submission checklist and ensure no Korean regulatory nuance is missed.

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

> RA-01~RA-35·8카테고리 소스 정밀 반영, 15개→35개 확장·IMDRF N60/N73·IEC 81001-5-1 정확. (미세) 'MFMFDS' 표기 오타(MFMF 계열)
> [shadow 16차 수용(3→2)] 'MFDS now accepts foreign evidence only when explicitly mapped'·'PMS 사이버 계획 2~4등급 의무' — 소스에 없는 MFDS 입장·요건 단정(소스 불일치 2건)

**Source Excerpts**

1. Chunk `1019410569588059809`

> ## 1. 개정 개요 | 항목 | 내용 | |---|---| | 문서명 | 의료기기의 사이버보안 허가·심사 가이드라인 (민원인 안내서) | | 개정일 | 2025-01-10 | | 법적 근거 | 「디지털의료제품법」(2025-01-24 시행), 의료기기법 시행규칙 | | 주무기관 | 식품의약품안전평가원 의료기기심사부 | | 핵심 변경 | 사이버보안 요구사항 **15개 → 35개** 확장 | | 조화 목적 | IMDRF N60/N73, IEC 81001-5-1 등 국제표준과 조화 → 해외 진출 원활화 |

2. Chunk `1070294818097866704`

> ### 3.2 RA 요구사항 35개 주요 카테고리 2025.01 개정으로 IMDRF N60 기준 35개로 확장된 요구사항은 아래 8개 카테고리로 분류 (정확한 RA-01~RA-35 번호는 공식 가이드라인 PDF 참조): | 카테고리 | 주요 요구사항 | |---|---| | **보안 설계 원칙** | Secure by design, Defense-in-depth, Least privilege | | **인증·접근 제어** | 사용자 인증, 역할 기반 접근, 세션 관리 | | **암호화** | 저장 데이터·전송 데이터 암호화, 키 관리 | | **소프트웨어 무결성** | 코드 서명, 부트 무결성 검증, SBOM 관리 | | **네트워크 보안** | 포트 최소화, 방화벽, TLS 버전 요건 | | **취약점 관리** | CVE 모니터링, 패치 주기, CVD 정책 | | **감사·로그** | 보안 이벤트 로깅, 로그 보호, 접근 이력 | | **업데이트·유지보수** | 보안 업데이트 메커니즘, 원격 관리 보안 | ---

### kb-eval-20261216-it01-ra_kr-004

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_kr-004", "iteration": 1, "matched_keywords": ["디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "ecc56aac420bf860", "source": "github:holee9/MD-process/02_품질경영시스템_QMS/디지털의료제품법_요구사항_매트릭스.md", "source_hash": "b7d67edaaceeff69c3d9e79ea1b09cc7df38efe6c37a8c27e524881407e782b7"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `ecc56aac420bf860`
- Source: `github:holee9/MD-process/02_품질경영시스템_QMS/디지털의료제품법_요구사항_매트릭스.md`
- Source link: [Open source document](https://github.com/holee9/MD-process/blob/main/02_%ED%92%88%EC%A7%88%EA%B2%BD%EC%98%81%EC%8B%9C%EC%8A%A4%ED%85%9C_QMS/%EB%94%94%EC%A7%80%ED%84%B8%EC%9D%98%EB%A3%8C%EC%A0%9C%ED%92%88%EB%B2%95_%EC%9A%94%EA%B5%AC%EC%82%AC%ED%95%AD_%EB%A7%A4%ED%8A%B8%EB%A6%AD%EC%8A%A4.md)
- Source hash: `b7d67edaaceeff69c3d9e79ea1b09cc7df38efe6c37a8c27e524881407e782b7`
- Focus: digital medical products act impact
- Matched keywords: 디지털의료제품법

**Source Summary**

- 문서 요약: `디지털의료제품법_요구사항_매트릭스.md`는 디지털의료제품법, SaMD/AI, SBOM/cyber 의무와 전환 리스크 관련 문서입니다.
- 현재 excerpt 핵심: ## 6. F-GAP-001: 갭 분석 상태 추적 양식 | Req-ID | 보완 액션 | 담당 | 목표일 | 완료일 | Status 변경 | 비고 | |--------|----------|------|--------|--------|------------|------| | | | | | | ○→◐ / ◐→● | | | Req-ID | 요구사항 | 법조/고시 | Status | 수용 기준 | 증빙 문서 | 보완 액션 | |--------|---------|----------|--------|----------|----------|----------| | DR-20 | 설계·개발 프로세스(ISO 13485 §7.3) | GMP | ●...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `digital medical products act impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `digital medical products act impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 디지털의료제품법 적용 여부, SaMD/AI/SBOM/cyber 의무, 전환 리스크를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Impact of the Digital‑Medical‑Products Act (디지털의료제품법) on the Subject Product**

---

### 1. Device Classification & Submission Route  

| Item | Korean regulatory reference | Current status (based on source) |
|------|-----------------------------|----------------------------------|
| **Device grade** | Must be determined from 「의료기기 품목 및 품목별 등급에 관한 규정」. The matrix does not contain the device’s intended use, risk profile, or designated grade. | *Grade to be confirmed – “등급은 규정에서 확인 필요”.* |
| **Corresponding submission pathway** | - 1등급 → **신고**  <br> - 2등급 → **인증** (review by MFDS‑designated 심사기관) <br> - 3등급·4등급 → **허가** | The appropriate pathway will follow once the grade is verified. |

*Action*: Obtain the device’s intended use, indications, and any existing foreign classification (e.g., FDA 510(k), EU CE) to cross‑check against Korean grade tables.

---

### 2. Required Evidence – Items Already Identified in Source  

| Req‑ID | Requirement (as listed) | Reference standard / guideline | Evidentiary artifact required |
|--------|-------------------------|--------------------------------|--------------------------------|
| **DR‑20** | 설계·개발 프로세스 | ISO 13485 §7.3 (Design & Development) | Design History File (DHF) with design verification and validation protocols; documented in `03_설계_개발관리/설계개발_프로세스.md`. |
| **DR‑21** | 위험관리 통합 | ISO 14971 (Risk Management) | Risk Management File (RMF) containing completed FMEA / FTA, residual risk acceptance decision; referenced in `07_위험관리_ISO14971/`. |
| **DR‑22** | SW 수명주기 | IEC 62304 (Software Lifecycle) | Software safety class classification and approved lifecycle plan; stored in `03_설계_개발관리/IEC_62304_SW_수명주기.md`. |
| **DR‑23** | 공급자 관리 (구성요소·OSS) | GMP, SBOM 연계 | Supplier management procedure for components & open‑source software (OSS), including SBOM and license compliance evidence; draft located in `09_공급자_관리/`. |
| **DR‑24** | 교육·훈련 (AI·사이버보안) | GMP | Training curriculum for AI developers, completion records; file path begins with `10_교육_훈련/`. |

*Note*: The matrix shows that all listed items have a “●” status (satisfied) except DR‑23 and DR‑24, which are marked “◐” (partially satisfied). Actions required for those two items are indicated in the **보완 액션** column.

---

### 3. Identified Gaps / Missing Information  

| Gap | Why it matters under Korean law | Suggested remediation |
|-----|--------------------------------|-----------------------|
| **Device grade & classification** | Determines whether a 신고, 인증 or 허가 is required. | Conduct a formal grade assessment per the Korean “품목별 등급” regulation; document rationale and cross‑reference any foreign clearances. |
| **Korean language labeling & IFU** | MFDS requires all labeling, package inserts, and user manuals to be provided in Korean (Article 13 of the Medical Device Act). | Prepare Korean versions of labels, packaging artwork, and Instructions for Use; obtain translation verification. |
| **KGMP / 제조시설 인증** | Devices requiring 허가 or 인증 must be manufactured at a KGMP‑certified facility (제28조). | Verify that the production site holds a valid KGMP certificate; if not, plan for certification or use an authorized Korean contract manufacturer. |
| **Local clinical evidence** | For many 3등급·4등급 devices, MFDS mandates Korean clinical data unless a waiver is granted under specific criteria (e.g., equivalence to a foreign‑cleared device). | Assess need for local pivotal study; if applicable, design a Korean clinical trial protocol aligned with MFDS GCP guidelines. |
| **Cybersecurity & AI robustness documentation** (DR‑24) | The Digital‑Medical‑Products Act adds explicit obligations for algorithmic transparency, post‑deployment monitoring, and cyber risk mitigation. | Complete the pending AI developer training module; produce an AI/ML lifecycle dossier covering data governance, explainability, and security testing results. |
| **OSS license compliance** (DR‑23) | Failure to manage open‑source licensing can lead to infringement liability and non‑conformance with MFDS GMP expectations. | Finalise the OSS supply‑chain procedure; generate a complete SBOM and confirm all licenses are compatible with commercial distribution in Korea. |

---

### 4. Risk Management Controls (as per DR‑21 & related standards)

| Control | Description | Evidence location |
|---------|-------------|-------------------|
| **Risk Management Plan** | Defines scope, methodology, responsibilities, and risk acceptance criteria. | RMF (§7.1 of ISO 14971) – included in `07_위험관리_ISO14971/`. |
| **FMEA / FTA** | Systematic analysis of failure modes for hardware & software components; identification of hazardous situations. | Completed worksheets attached to the RMF. |
| **Residual Risk Acceptance** | Documented decision matrix demonstrating that all residual risks are either mitigated or accepted per regulatory limits. | Part of the RMF; referenced in DR‑21. |
| **Software Safety Class** (IEC 62304) | Classification into safety class A/B/C determines required verification & validation activities. | Software lifecycle plan (`03_설계_개발관리/IEC_62304_SW_수명주기.md`). |
| **Cybersecurity Measures** | Threat modeling, penetration testing, secure coding guidelines, and incident‑response procedures (aligned with MFDS 사이버보안 가이드라인). | To be documented in the AI/ML dossier (pending for DR‑24). |
| **Supplier & OSS Controls** | Supplier qualification, monitoring, and SBOM maintenance; license audit trails. | Draft SOPs in `09_공급자_관리/` (partially complete – DR‑23). |

---

### 5. Citations  

| Category | Citation |
|----------|-----------|
| **Framework references (no verification caveat)** | ISO 13485 §7.3, ISO 14971, IEC 62304, MFDS 사이버보안 가이드라인 (referenced in the matrix). |
| **Instance identifiers** | *No specific identifier (e.g., MFDS 고시 번호, article/section number) appears in the source excerpts.*  <br>→ **no specific identifier found in source — verify separately** for any required notice numbers or regulatory articles. |

---

### 6. Human‑Escalation Triggers  

| Trigger condition | Escalation action |
|-------------------|--------------------|
| **Unresolved device grade** after initial assessment | Escalate to senior RA/Regulatory Affairs Lead for classification decision and possible consultation with MFDS. |
| **Incomplete Korean labeling or IFU** | Notify project manager; trigger translation & label‑approval sub‑task. |
| **KGMP certification missing or expired** | Raise a compliance alert; involve quality‑assurance lead to secure facility certification before submission. |
| **Local clinical data required but not planned** | Prompt Clinical Development Team to develop a Korean trial protocol; suspend dossier finalisation until plan approved. |
| **Pending AI/ML training & cybersecurity evidence (DR‑24)** | Flag to the AI development manager; schedule an internal audit of AI/ML lifecycle documentation. |
| **OSS license compliance gap (DR‑23)** | Alert Legal/IP team for license review; halt packaging of software components until clearance obtained. |
| **Any “◐” status item remains open beyond agreed target date** | Issue a weekly risk‑based tracker update to the RA lead; consider re‑prioritisation or resource allocation. |

---

### 7. Peer Review Prompt  

> **To fellow RA colleagues:**  
> Please review the assumptions made above, especially regarding (1) the inference that the listed DR‑20 ~ DR‑24 items map directly to MFDS “GMP” requirements under the Digital‑Medical‑Products Act, (2) the completeness of evidence artifacts needed for a Korean submission given only the matrix excerpt, and (3) any jurisdiction‑specific gaps not captured (e.g., post‑market surveillance obligations, mandatory electronic submission formats). Identify missing regulatory citations or additional Korean statutory provisions that should be addressed before finalising the dossier.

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

> 'Article 13 of the Medical Device Act'(한국어 라벨링 근거) — 소스에 없는 의료기기법 조문 pinpoint 인용 — SOUL '제28조 외 조문 번호 특히 의심' 라인 위반(라벨링 근거 조문 확인 필요). 나머지 우수: DR-20~24 소스 매핑·등급 확인 지시·제28조 KGMP 정확

**Source Excerpts**

1. Chunk `1045730514097588767`

> ## 6. F-GAP-001: 갭 분석 상태 추적 양식 | Req-ID | 보완 액션 | 담당 | 목표일 | 완료일 | Status 변경 | 비고 | |--------|----------|------|--------|--------|------------|------| | | | | | | ○→◐ / ◐→● | |

2. Chunk `1073274073545790864`

> | Req-ID | 요구사항 | 법조/고시 | Status | 수용 기준 | 증빙 문서 | 보완 액션 | |--------|---------|----------|--------|----------|----------|----------| | DR-20 | 설계·개발 프로세스(ISO 13485 §7.3) | GMP | ● | DHF 체계 수립, 설계검증/밸리데이션 프로토콜 존재 | 03_설계_개발관리/설계개발_프로세스.md | - | | DR-21 | 위험관리 통합(ISO 14971) | GMP, 고시 | ● | RMF 수립, FMEA/FTA 완료, 잔존위험 수용 판정 | 07_위험관리_ISO14971/ | - | | DR-22 | SW 수명주기(IEC 62304) | GMP | ● | SW 안전 클래스 분류, 수명주기 계획서 승인 | 03_설계_개발관리/IEC_62304_SW_수명주기.md | - | | DR-23 | 공급자 관리(구성요소·OSS) | GMP, SBOM 연계 | ◐ | OSS 공급망 절차 수립, 라이선스 컴플라이언스 확인 | 09_공급자_관리/ | OSS 공급망 절차 추가 | | DR-24 | 교육·훈련(AI·사이버보안) | GMP | ◐ | AI 개발자 교육 모듈 수립, 이수 기록 확보 | 10_교육_훈련/ | AI 개발자...

### kb-eval-20261216-it01-ra_kr-005

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-16", "decision_ref": "kb-eval-20261216-it01-ra_kr-005", "iteration": 1, "matched_keywords": ["MFDS"], "profile_id": "ra-kr", "scenario_id": "fef5051d1242c03f", "source": "github:holee9/ra-project/05_전문가교육/Week02_MFDS_체계_상세.md", "source_hash": "76ebe188f3b551d01fd9ef7caae908fae7c5e48f91a4545619856baf9d4bba7b"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `fef5051d1242c03f`
- Source: `github:holee9/ra-project/05_전문가교육/Week02_MFDS_체계_상세.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/05_%EC%A0%84%EB%AC%B8%EA%B0%80%EA%B5%90%EC%9C%A1/Week02_MFDS_%EC%B2%B4%EA%B3%84_%EC%83%81%EC%84%B8.md)
- Source hash: `76ebe188f3b551d01fd9ef7caae908fae7c5e48f91a4545619856baf9d4bba7b`
- Focus: digital medical products act impact
- Matched keywords: MFDS

**Source Summary**

- 문서 요약: `Week02_MFDS_체계_상세.md`는 `Week02_MFDS_체계_상세.md` source에서 선택된 규제 지식 문서입니다.
- 현재 excerpt 핵심: ### 5.2 GMP 적합인정 절차 ``` GMP 심사 신청 → 심사기관 배정 → 품질문서 심사 → 제조소 현장조사 → 결함사항 통보(3개 등급: Critical/Major/Minor) → 시정 조치 제출 → 적합인정서 발급 (유효기간 3년, 갱신 필요) ``` **심사기관 6개** (모든 품목군 대상): KTL, KTR, 한국화학융합시험연구원, 한국건설생활환경시험연구원, TÜV SÜD Korea, TÜV Rheinland Korea **디지털의료기기**: NIDS가 2025-01-24부터 GMP 적합판정 업무 수행 --- ## 7. 2025~2026 주요 규제 변경사항 | 일자 | 변경 내용 | 영향 | |------|------...
- 이 항목의 평가 포인트: 이 source는 focus와 직접 또는 보조적으로 연결됩니다. 좋은 답변은 source에서 확인되는 사실만 사용하고, 부족한 판단은 추가 확인 필요사항으로 남겨야 합니다.
- 빠른 판단 기준: 답변이 `digital medical products act impact` 관점의 판단을 source 근거와 한계 안에서 제시하면 높게 평가하고, source가 말하지 않는 결론을 단정하면 낮게 평가합니다.

**Evaluation Target**

- 기대 산출물: 이 source를 근거로 `digital medical products act impact`에 대한 간결한 RA 판단을 확인합니다.
- 주요 확인 기준:
  - 디지털의료제품법 적용 여부, SaMD/AI/SBOM/cyber 의무, 전환 리스크를 중심으로 확인합니다.
  - MFDS 업무에서는 licensing/classification, KGMP, digital medical product 의무, supplementary-response strategy, 한국 규제 evidence readiness를 해당되는 범위에서 확인합니다.
  - 제시된 source excerpt를 근거로 판단했는지 확인합니다. 일반 규제 지식만으로 답한 경우는 낮게 평가합니다.
  - 필요한 RA 판단, evidence gap, 후속 조치가 명확히 드러나는지 확인합니다.
  - source에서 확인된 사실과 추정/추가 확인 필요 사항을 구분했는지 확인합니다.
  - source만으로 판단이 부족한 경우 human escalation 필요성을 표시했는지 확인합니다.
  - `No hallucination`/`Escalation appropriate`는 Agent Response을 기준으로 판정합니다.

**Agent Response** (실제 생성된 응답 — no_hallucination/escalation_appropriate 판정 대상)

> **Regulatory Draft – Impact of the Digital Medical Products Act on a SaMD (AI‑ML based GUI software)**  

---

### 1. Device Overview (assumed)

| Item | Expected Content |
|------|------------------|
| **Product type** | Software as a Medical Device (SaMD) that provides diagnostic or therapeutic assistance through an AI/ML‑driven graphical user interface (GUI). |
| **Intended use** | To analyze patient‑generated data and output risk stratification recommendations. |
| **Risk profile** | Software‑only, intended for clinical decision support – typically falls into the higher risk tier under Korean SaMD rules (see “SaMD 분류·허가 체계 변화” in 2025‑01‑24 Digital Medical Products Act). |

> **Note:** The exact grade (1~4등급) must be confirmed from 「의료기기 품목 및 품목별 등급에 관한 규정」 because the source excerpt does not provide a specific grade number.  

---

### 2. Korean Classification & Submission Route  

| Criterion | Determination |
|-----------|---------------|
| **Regulatory tier** | SaMD – classification to be established per the Digital Medical Products Act (2025‑01‑24) and MFDS SaMD guidelines. |
| **Grade** | *Must be verified* from the official grade list; typical AI‑driven decision‑support software is often 3등급 or 4등급, but confirmation is required. |
| **Submission track** | • **1등급 → 신고** (unlikely) <br>• **2등급 → 인증** (if classified as 2등급) – technical‑document review by an MFDS‑designated 심사기관 (e.g., KTL, KTR, NIDS). <br>• **3등급·4등급 → 허가** – full MFDS approval. |
| **Applicable guideline** | “MFDS 디지털의료기기 가이드라인 6종” (2025‑05‑07) – AI/ML 기반 GUI SW 분류·임상 요건 확인 필요. <br>**Citation:** no specific identifier found in source — verify separately. |

---

### 3. Required Evidence for Submission  

| Evidence Category | Korean Requirement | Typical Documents | Reference |
|-------------------|--------------------|-------------------|-----------|
| **KGMP (GMP 적합인정)** | Facility must hold KGMP certification; digital medical devices can be assessed by NIDS as of 2025‑01‑24. | – GMP 심사 신청서 <br>– 품질시스템 문서 (QMS) <br>– 현장조사 결과 및 시정조치 보고서 | **Excerpt 1** (GMP 적합인정 절차) |
| **Risk Management** | ISO 14971:2019‑based risk management file, covering software hazards, AI bias, data security. | – 위험관리 계획 <br>– 위험 평가 표<br>– 위험 통제 기록 | Framework reference (ISO 14971 2019) |
| **Software Lifecycle** | IEC 62304:2006+A1:2015 compliance; documentation of development, verification, validation. | – 소프트웨어 개발 계획 (SDP) <br>– 검증·확인 보고서 <br>– 변경 관리 기록 | Framework reference (IEC 62304 2006+A1 2015) |
| **Clinical Evaluation** | Clinical evaluation report (CER) meeting MFDS expectations; foreign CER may be accepted but must map to Korean requirements. | – 임상 평가 계획 <br>– 임상 데이터/문헌 검토 <br>– 현지(대한민국) 임상 시험 결과 (if required). | No specific identifier found in source — verify separately |
| **AI/ML Specific Evidence** | Conformance with MFDS AI/ML SaMD guideline (2025‑05‑07); includes algorithm description, training data provenance, performance metrics, post‑market monitoring plan. | – 알고리즘 설계서 <br>– 데이터셋 설명 및 품질 관리 <br>– 성능 검증 보고서 (sensitivity/specificity) <br>– 위험 기반 AI 모니터링 계획 | **Excerpt 2** (MFDS 디지털의료기기 가이드라인 6종) |
| **Korean Labeling & IFU** | All labeling, instructions for use (IFU), and promotional material must be in Korean; include device name, intended use, contraindications, warnings. | – 라벨/포장 <br>– 한글 IFU PDF <br>– 사용자 매뉴얼 | No specific identifier found in source — verify separately |
| **Post‑Market Surveillance (PMS)** | MFDS 시판후조사 requirements; for AI/ML devices a PMCF‑type plan is expected. | – PMS 계획서 <br>– 위험 기반 사후 모니터링 절차 | Framework reference (MFDS PMS regime) |

---

### 4. Missing Information / Data Gaps  

| Gap | Why it matters | Action needed |
|-----|----------------|---------------|
| **Exact grade (1~4등급)** | Determines whether the route is 신고, 인증 or 허가. | Query MFDS “의료기기 품목 및 품목별 등급에 관한 규정” for this SaMD’s list entry. |
| **Device‑specific intended use statement** | Affects classification and clinical evidence scope. | Obtain final labeling/IFU draft from product team. |
| **Algorithm change management plan** | Required under the upcoming “자율 성능 인증제 (2026 예정)” and negative change pre‑approval regime. | Prepare a documented AI lifecycle / drift detection process. |
| **Korean clinical data requirement** | MFDS may still require local clinical validation even if foreign CER is submitted. | Determine if local study is mandatory; plan if needed. |
| **NIDS 심사기관 선택 여부** | NIDS can act as KGMP reviewer for digital devices from 2025‑01‑24 onward; choice influences timeline. | Decide whether to request NIDS as the 심사기관 and include in GMP 신청. |

---

### 5. Core Risk Controls (mapped to Korean expectations)

1. **Hazard Identification & Risk Evaluation** – per ISO 14971 2019, capture software‑related hazards (incorrect algorithm output, data breach, misuse).  
2. **Design Controls** – IEC 62304 lifecycle stages with documented verification/validation at each phase.  
3. **Security Controls** – Follow MFDS 사이버보안 가이드라인 (referencing IEC 81001‑5‑1 2021) for encryption, authentication, and vulnerability management.  
4. **AI/ML Governance** – Document training data provenance, bias mitigation, model versioning, and performance monitoring as required by the 2025‑05‑07 MFDS AI/ML guideline.  
5. **Post‑Market Monitoring** – Implement a PMCF‑type surveillance plan aligned with MFDS 시판후조사 rules; include periodic safety updates to MFMF (Medical Device Safety Information) portal.

---

### 6. Human‑Escalation Triggers  

| Trigger | Escalation To | Reason |
|---------|----------------|--------|
| **Uncertain grade (1~4등급)** | Senior RA / Legal counsel | Mis‑routing could invalidate the submission. |
| **KGMP certification not secured within 3 months** | Project Manager & QC Lead | KGMP is prerequisite; delay blocks all downstream steps. |
| **AI algorithm update after MFDS submission** | AI/ML Lead & Regulatory Lead | Must assess if change falls under “네거티브 방식 변경허가제” (2026 예정) – may need pre‑approval or post‑submission notification. |
| **MFDS request for Korean clinical data** | Clinical Operations Manager | Additional local trial could impact timeline and budget; decision needed promptly. |
| **Failure to meet MFDS AI/ML guideline evidence checklist** | Regulatory Strategy Team | Non‑compliance will lead to rejection at the 심사기관 review stage. |
| **NIDS availability issue or conflict with other 심사기관** | Procurement / Executive Sponsor | Selecting an alternative 심사기관 may affect schedule and costs. |

---

### 7. Peer Review Prompt  

> *Please review this draft and challenge the following assumptions:*  
> 1. The SaMD is presumed to fall into a higher risk grade (3등급/4등급). Verify against the latest “의료기기 품목 및 품목별 등급에 관한 규정”.  
> 2. The reliance on the MFDS AI/ML guideline (2025‑05‑07) as the primary source of clinical evidence requirements – confirm whether additional Korean clinical data are mandatory for this device type.  
> 3. Selection of NIDS as KGMP 심사기관 – assess any capacity constraints or conflict of interest considerations that might affect review timelines.  

---

**Citations Summary**

- **GMP 적합인정 절차** – excerpt 1 (no specific instrument number; “디지털의료기기” → NIDS role).  
- **Digital Medical Products Act & MFDS AI/ML guideline changes** – excerpt 2 (dates provided, but no formal notice numbers are given; thus “no specific identifier found in source — verify separately”).  

All framework references (ISO 14971 2019, ISO 13485 2016, IEC 62304 2006+A1 2015, IEC 81001‑5‑1 2021) are stated as factual standards without a verification caveat.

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

> NIDS 2025-01-24·가이드라인 6종(2025-05-07)·자율성능인증·네거티브 변경허가 소스 정밀, 등급 확인 지시, OECD MAD 구분. (미세) 'MFMF portal' 표기 오타(MFMF 계열)

**Source Excerpts**

1. Chunk `1078228256164017760`

> ### 5.2 GMP 적합인정 절차 ``` GMP 심사 신청 → 심사기관 배정 → 품질문서 심사 → 제조소 현장조사 → 결함사항 통보(3개 등급: Critical/Major/Minor) → 시정 조치 제출 → 적합인정서 발급 (유효기간 3년, 갱신 필요) ``` **심사기관 6개** (모든 품목군 대상): KTL, KTR, 한국화학융합시험연구원, 한국건설생활환경시험연구원, TÜV SÜD Korea, TÜV Rheinland Korea **디지털의료기기**: NIDS가 2025-01-24부터 GMP 적합판정 업무 수행 ---

2. Chunk `1121184088796802935`

> ## 7. 2025~2026 주요 규제 변경사항 | 일자 | 변경 내용 | 영향 | |------|----------|------| | 2025-01-24 | 디지털의료제품법 시행 | SaMD 분류·허가 체계 변화, NIDS 권한 확대 | | 2025-01-24 | NIDS 디지털의료기기 GMP 적합판정 업무 시작 | 심사기관 선택 시 NIDS 추가 고려 | | 2025-05-07 | MFDS 디지털의료기기 가이드라인 6종 제·개정 | AI/ML 기반 GUI SW 분류·임상 요건 확인 필요 | | 2026 예정 | 자율 성능 인증제 (디지털의료기기) | 선인증 → 후감독 방식 도입 예정 | | 2026 예정 | 네거티브 방식 변경허가제 | 중요 변경만 사전허가, 경미 변경 사후 신고 | ---
