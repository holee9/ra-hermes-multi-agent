# KB Eval Checksheet - 2026-12-02 Iteration 01

Reviewer workflow:

1. Check exactly one score per case.
2. Mark the fast checks that are true.
3. Add a correction note only when score is 1 or the issue is not obvious from the boxes.
4. Commit the checked Markdown. Ingest runs separately and defaults to dry-run.

Total cases: 15

## ra_us

### kb-eval-20261202-it01-ra_us-001

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_us-001", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "8f573865718c5170", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/README.md", "source_hash": "1a3ae2d7b7033bdbe8b27463ab710e5ce46c5752e3fab8f92a3045d3be751c11"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `8f573865718c5170`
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

> **Regulatory Draft – 510(k) Strategy Overview**

| Item | Decision / Requirement | Supporting Framework Reference |
|------|-----------------------|--------------------------------|
| **1. Submission pathway** | Premarket Notification (510 k) – Substantial equivalence route. A De Novo request is only warranted if no legally marketed predicate exists. | 21 CFR §807.92 (510 k clearance); 21 CFR §814.92 (De Novo eligibility) |
| **2. Device classification** | Must be identified before the submission. Use the FDA product code search (e.g., “PMA” for imaging‑processing software → **Class II**, 21 CFR §892.2050). If the device is not an imaging system, locate the appropriate panel (e.g., Part 862 for in‑vitro diagnostics). | 21 CFR Part 892 (Imaging & radiology devices); 21 CFR Part 862 (Clinical chemistry) |
| **3. Predicate device** | Conduct a systematic search of the FDA 510(k) database, capture: predicate’s K‑number, product code, classification, and cleared indications. Prepare a Substantial‑Equivalence Comparison Table. | No specific identifier found in source — verify separately |
| **4. Required submission contents** | • **Device Description & Indications for Use** (eSTAR_01_Device_Description_IFU template)  <br>• **510(k) Summary** (per §807.92(a)(3))  <br>• **Performance testing package** – bench, animal and/or clinical data as dictated by the intended use  <br>• **Biocompatibility** (ISO 14971‑based risk analysis; ASTM/ISO biocompatibility standards) if any patient‑contacting material  <br>• **Electromagnetic Compatibility / Electrical Safety** – IEC 60601‑1‑2 & IEC 60601‑1 testing  <br>• **Software Validation** – IEC 62304 lifecycle, risk management per ISO 14971:2019  <br>• **Labeling & IFU** – 21 CFR §801.20 et seq.; UDI placement per §801.20+ (label) and Part 830 for the identifier system  <br>• **QMS compliance** – QMSR (21 CFR Part 820, effective 02‑Feb‑2026) aligned to ISO 13485:2016  | 21 CFR §807.92; 21 CFR §801.20–§801.50 (label); 21 CFR §830.20 & §830.300‑§830.360 (UDI system); ISO 14971:2019; ISO 13485:2016; IEC 62304 2006+A1:2015; IEC 60601‑1‑2 2007/A1:2020 |
| **5. Risk Management** | • Perform risk analysis per ISO 14971 (design input, hazard identification, mitigation) <br>• Implement design controls per ISO 13485 §7.3 (design & development planning, verification, validation) <br>• Establish a **Predetermined Change Control Plan (PCCP)** if the device incorporates AI/ML components (FDA Guidance Dec 2024) <br>• Document post‑market surveillance procedures (complaint handling per ISO 13485 §8.2.2 supplemented by 21 CFR §820.35) | ISO 14971:2019; ISO 13485 §7.3, §8.2.2; 21 CFR §820.35; PCCP (FDA Final Guidance Dec 2024) |
| **6. Evidence gaps / Missing information** | The source provides only a high‑level workflow; the following items are still required before a submission can be prepared: <br>• Complete **Indications for Use statement** (including patient population, intended purpose, and clinical environment) <br>• **Device’s technology description** (hardware, software architecture, materials) <br>• Definitive **predicate device details** (K‑number, product code, clearance date) <br>• Classification determination (panel & class) <br>• Test protocols & data packages (bench, animal, clinical) <br>• Biocompatibility testing plan (if applicable) <br>• UDI assignment and GUDID submission schedule <br>• QMSR implementation evidence (ISO 13485 audit report, design‑control records) | No specific identifier found in source — verify separately |
| **7. Human‑escalation triggers** | • **Classification uncertainty** – senior RA sign‑off required before proceeding to predicate search. <br>• **No suitable predicate** after exhaustive database review – elevate to project leadership for a De Novo/PMRF decision. <br>• **New technology (AI/ML, novel material)** – trigger senior technical review and possible request for FDA pre‑sub‑submission meeting. <br>• **Significant gaps in required testing data** – pause submission drafting; engage CRO or engineering teams. <br>• **Regulatory feedback (Additional Information/A.I.)** – assign a dedicated response lead; if response exceeds 30 days, notify project manager for schedule impact. | 21 CFR §807.92(b); FDA Guidance on De Novo (2024); PCCP guidance (Dec 2024) |

---

### Bottom‑Line Judgment
Proceed with a **Class II 510(k)** submission using the standard substantial‑equivalence pathway, provided that:

1. A legally marketed predicate can be identified and documented.
2. All required testing (performance, biocompatibility, EMC/ES, software validation) is completed per the cited standards.
3. QMSR compliance and UDI labeling are fully addressed.

If any of the missing items above cannot be satisfied within the current development schedule, **escalate to senior regulatory leadership** for a decision on timeline extension, De Novo filing, or redesign.

---

### Peer‑Review Prompt
> *Please review this draft and challenge: (a) the assumed classification (is imaging the most likely panel given the limited product description?), (b) any jurisdictional gaps (e.g., are there FDA‑specific labeling requirements not captured here?), and (c) whether additional evidence (human factors, cybersecurity) should be pre‑emptively incorporated for a robust 510(k) package.*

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

> 다중 심각 결함 → 1점: ① '21 CFR §814.92 (De Novo eligibility)' 오귀속 — De Novo는 FD&C §513(f)(2)·21 CFR Part 860 Subpart D, Part 814=PMA ② product code "PMA" 창작 — 제품코드가 아니라 인허가 유형명(정상 코드는 3자리 알파벳) ③ 'PMRF' 비표준 용어(us-005와 2건 계열). 핵심 판단(Class II 510(k)·predicate 검색·evidence gap)은 유효

**Source Excerpts**

1. Chunk `906877802391288013`

> ## eSTAR 섹션별 작성 가이드 (자동보강 시리즈) - [eSTAR_01_Device_Description_IFU](eSTAR_01_Device_Description_IFU.md) — Device Description / Indications for Use 작성 가이드 + 자사 3개 제품 적용

2. Chunk `534746203396750433`

> ## 제출 절차 개요 1. Predicate Device 조사 (FDA 510(k) Database) 2. Substantial Equivalence 비교표 작성 3. 510(k) Summary, 성능시험, 생체적합성, 전자파 등 섹션 준비 4. eSTAR 템플릿을 통한 전자 제출 5. FDA 심사 질의(AI: Additional Information) 대응

### kb-eval-20261202-it01-ra_us-002

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_us-002", "iteration": 1, "matched_keywords": ["FDA", "510k"], "profile_id": "ra-us", "scenario_id": "af7c67f8543f0819", "source": "github:holee9/ra-project/05_전문가교육/Week03_FDA_510k_상세.md", "source_hash": "fb38dba1c457918e230b2e38430da06a9aba19617c6deec5127fb384d53d31ab"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `af7c67f8543f0819`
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

> **Regulatory Draft – 510(k) Strategy for a New X‑ray Imaging Device**

---

### 1. Classification & Submission Pathway  
| Item | Determination | Basis |
|------|---------------|-------|
| **Device class** | Class II (Imaging device) | 21 CFR Part 892 – imaging devices are regulated under this part; X‑ray systems fall within the radiology panel. |
| **Regulatory route** | Premarket notification (510(k)) – Traditional, Abbreviated or Special depends on predicate availability and similarity. | 21 CFR Part 807 subpart E (510(k) requirements). |
| **Potential alternative** | De Novo classification if no legally marketed predicate exists. | SE‑5 step decision point DP1 (FDA 2014 Guidance, Appendix A). |

---

### 2. Evidence Required for Substantial Equivalence  

| Requirement | Content | Typical Sources |
|-------------|---------|-----------------|
| **Predicate device identification** – 510(k) number, marketing status, labeling | Legally marketed in the U.S.; identical or highly similar intended use. | FDA’s 510(k) database (search by product type). |
| **Intended Use Statement** – precise clinical indication, patient population, anatomical site | Must match predicate or be justified if different. | Device label, Instructions for Use (IFU). |
| **Technological Characteristics Comparison** – hardware architecture, radiation output, detector type, software algorithms | Side‑by‑side table showing equivalence or differences. | Design dossiers, engineering drawings. |
| **Performance Data** – bench testing (image quality, dose metrics), animal studies if applicable, clinical data only when needed to bridge gaps. | Demonstrate that performance is at least as good as predicate. | Test reports, statistical analysis. |
| **Risk Management File** – hazard analysis, risk control measures, residual risk evaluation | Conducted per ISO 14971:2019 (risk analysis) and documented. | Risk Management Report. |
| **Software Validation (if applicable)** – verification/validation per IEC 62304:2006+A1:2015 & IEC 82304‑2 (software safety). | Evidence that software meets intended use safely. | Software Development Plan, test logs. |
| **Labeling & UDI** – label with plain‑text and AIDC barcode; compliance with 21 CFR §801.20‑§801.45 (label) and Part 830 (UDI system). | Label artwork and UDI submission to GUDID. | Label mock‑up, UDI issuance certificate. |
| **QMS Compliance** – ISO 13485:2016–based Quality Management System Regulation (QMSR, effective 02‑Feb‑2026) – design controls (ISO 13485 §7.3), production controls (§7.5), complaint handling (§8.2.2 + §820.35). | Evidence of a current QMS covering all FDA‑required elements. | SOPs, audit reports, Management Review minutes. |
| **Electrical Safety & EMC** – compliance with IEC 60601‑1:2005+A1:2012+A2:2020 (general safety) and IEC 60601‑2‑xx series for X‑ray devices. | Test certificates from accredited lab. | EMC report, Electrical Safety test report. |

---

### 3. Missing Information – Gaps to Fill Before Submission  

| Gap | Why Critical | Suggested Action |
|-----|--------------|-------------------|
| **Exact predicate device number** (cleared 510(k) reference). | Needed for SE decision and comparison table. | Search FDA database; confirm legal market status. |
| **Full Intended Use description** (clinical indication, patient demographic, imaging purpose). | Determines DP2 – must match predicate. | Draft clear statement; align with labeling. |
| **Detailed technological characteristics** (detector type, tube voltage range, filtration, software algorithm specifics). | Required for DP3 & DP4 analysis. | Compile engineering specs and compare to predicate. |
| **Performance test results** (e.g., DICOM QC metrics, dose measurements, image quality scores). | Needed for DP5 – proof of ≥ predicate performance. | Conduct bench studies; compile data. |
| **Risk Management File (ISO 14971)** – hazard analysis & mitigation documentation. | FDA expects documented risk controls. | Perform risk assessment; document residual risks. |
| **QMSR documentation** – updated SOPs, design history file, complaint handling records per Part 820 §820.35. | Mandatory under post‑2026 QMSR. | Verify QMS is ISO 13485‑aligned and up‑to‑date. |
| **UDI Assignment & GUDID submission evidence**. | Label must bear UDI (§801.20) and system registration required (§830). | Obtain Issuing Agency certificate; submit to GUDID. |
| **Electrical safety & EMC test reports** compliant with IEC 60601 series. | Required for imaging devices before market entry. | Procure lab testing; attach certificates. |

---

### 4. Risk Controls (aligned with ISO 14971:2019)  

1. **Radiation Exposure** – Implement automatic exposure control, dose‑monitoring software, and shielding per IEC 60601‑2‑XX.  
2. **Electrical Hazard** – Dual‑power isolation, ground‑fault detection.  
3. **Software Failure Modes** – Use fail‑safe architecture; implement Predetermined Change Control Plan (PCCP) for post‑market algorithm updates.  
4. **Device Misuse** – Clear labeling & user training instructions; lockout mechanisms for high‑dose settings.  
5. **Manufacturing Variability** – In‑process QC checks for detector uniformity, tube output consistency.  

All controls to be captured in the Design History File (DHF) and verified through verification/validation activities.

---

### 5. Key Citations  

| Item | Citation Type | Reference |
|------|---------------|-----------|
| Device panel & classification | Framework reference | **21 CFR Part 892** – Imaging devices (radiology). |
| 510(k) submission requirements | Framework reference | **21 CFR Part 807 Subpart E**. |
| SE‑5 step decision flow (DP1–DP5) | Framework reference | FDA 2014 Guidance, Appendix A (SE 5‑step Decision Point). |
| QMSR design‑control basis | Framework reference | ISO 13485:2016 §7.3 (design controls) – incorporated by **21 CFR Part 820 §820.10** & **§820.35**. |
| UDI label requirement | Framework reference | **21 CFR §801.20‑§801.45** (label presentation). |
| UDI system requirements | Framework reference | **21 CFR Part 830** (UDI issuance, GUDID). |
| Risk management standard | Framework reference | **ISO 14971:2019** (risk analysis). |
| Software life‑cycle standard | Framework reference | **IEC 62304:2006+A1:2015**. |
| Electrical safety & EMC | Framework reference | **IEC 60601‑1:2005+A1:2012+A2:2020** (general safety) and IEC 60601‑2‑XX series for X‑ray equipment. |
| No specific device identifiers found in source – verify separately | Instance identifier note | — |

---

### 6. Human‑Escalation Triggers  

| Trigger | Reason to Escalate to Senior RA / Regulatory Lead |
|---------|---------------------------------------------------|
| **Predicate not legally marketed** (DP1 = “No”) – requires De Novo or PMA pathway. | Immediate decision on alternative regulatory route. |
| **Intended use differs from any existing predicate** (DP2 = “No”). | Need for new clinical data or De Novo submission. |
| **Technological characteristics introduce novel safety questions** (DP4 = “Yes”). | May require additional pre‑clinical/clinical testing and a PCCP. |
| **Performance data do not meet ≥ predicate level** (DP5 = “No”). | Must generate supplemental bench or clinical evidence before filing. |
| **Risk Management File incomplete or residual risk unacceptable**. | Pause submission until mitigations are documented. |
| **QMSR non‑conformance (missing ISO 13485 alignment or §820.35 records)**. | Cannot submit; requires QMS remediation. |
| **UDI/Labeling non‑compliant with §§801.20–801.45 or Part 830**. | Must correct labeling before FDA acceptance. |
| **Electrical safety / EMC test reports unavailable**. | Device cannot be cleared without compliance evidence. |

When any of the above triggers occur, the case should be flagged for senior regulatory review and a formal “Regulatory Escalation Note” entered into the project tracking system.

---

### 7. Regulatory Judgment (Bottom Line)

*Given the information presently available, the X‑ray imaging device is likely a Class II device that can pursue a traditional 510(k) submission **provided**:*

1. *A legally marketed predicate with identical intended use and sufficiently similar technological characteristics is identified;*
2. *Performance data demonstrate equivalence or superiority to that predicate; and*
3. *All supporting documentation (risk management, QMSR compliance, labeling/UDI, electrical safety) is complete.*

*If any of the above conditions cannot be satisfied, the pathway must shift to De Novo classification (or PMA for high‑risk features). The missing items listed in Section 3 must be obtained and validated before a 510(k) can be assembled and submitted.*

---

### 8. Peer Review Prompt

> **Please review:**  
> - Are we assuming the device falls under **§892.2050** (medical image management/processing) without confirming its functional scope?  
> - Have we captured all FDA‑specific labeling and UDI obligations, especially any recent amendments to Part 801 that may affect the label layout?  
> - Do the risk controls reflect any unique hazards of modern X‑ray systems (e.g., dose‑reduction software updates) that might trigger a **Predetermined Change Control Plan** requirement?  
> - Is there any overlooked FDA guidance (e.g., “Radiation-Emitting Products” guidance) that could affect the evidence package?

*Your feedback will refine the submission strategy and ensure no jurisdictional gaps remain.*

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

> 'IEC 82304-2 (software safety)' 오인용 — 실재 문서는 ISO/TS 82304-2:2021(헬스앱 품질·라벨링 Technical Specification)로 소프트웨어 안전 규격 아님(안전=IEC 82304-1/62304). SE 5단계(FDA 2014 Guidance Appendix A) 소스 반영·QMSR 잔존조항 매핑(§820.10/§820.35)은 정확

**Source Excerpts**

1. Chunk `1061195424067242245`

> ## 11. 평가 기준 | 평가 항목 | 배점 | 기준 | |-----------|------|------| | 510(k) 유형 3가지 구분 | 20점 | Traditional/Abbreviated/Special 조건·차이 정확 설명 | | SE 5단계 적용 | 30점 | 가상 제품 시나리오에서 NSE/SE 판정 근거 도출 | | eSTAR 핵심 섹션 식별 | 20점 | 자사 X-ray 제품에 필요한 섹션 완성 나열 | | 3지역 비교 | 15점 | FDA/MFDS/MDR 핵심 차이 3가지 이상 기술 | | 21 CFR 1020 요건 | 15점 | 적용 조항 및 핵심 수치 요건 정확 기술 | **합격 기준**: 70점 이상 / 과제 3-2 SE 비교표 제출 필수 ---

2. Chunk `1072507187378217632`

> ### 4.1 SE 5단계 Decision Point (FDA 2014 Guidance Appendix A) ``` DP1. Predicate이 Legally Marketed Device인가? │ No → NSE (De Novo 또는 PMA) │ Yes ↓ DP2. 동일한 Intended Use인가? │ No → NSE │ Yes ↓ DP3. 동일한 Technological Characteristics인가? │ Yes → DP5 │ No ↓ DP4. 다른 기술특성이 Different Questions of Safety & Effectiveness를 제기하는가? │ Yes → NSE │ No ↓ DP5. 성능 데이터가 새 장치 ≥ Predicate 수준임을 입증하는가? │ Yes → SE (Clearance 가능) │ No → NSE ```

### kb-eval-20261202-it01-ra_us-003

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_us-003", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "98aa7fb10b5e2167", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/FDA_임상데이터_필요판단_기준.md", "source_hash": "36bd116935f14eabbb867a3aeb97bd412eb5fde54252dad2ed0af45a4b2adb4e"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `98aa7fb10b5e2167`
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

> **510(k) Predicate‑Strategy Draft – Regulatory Pathway, Evidence Requirements & Escalation Triggers**

---

### 1. Bottom‑Line Recommendation  
*Assuming the device is a Class II imaging or image‑processing system (e.g., PACS‑type software), the fastest credible clearance route is a traditional **510(k)** submission with an identified predicate.*  

- Proceed with a **Traditional 510(k)** (§ FD&C Act § 510(k); 21 CFR § 807).  
- Prepare for conditional clinical data only if performance testing cannot demonstrate substantial equivalence (see § 3 of the source – “clinical data: 조건부”).  

---

### 2. Classification & Submission Route  

| Element | FDA Basis |
|---|---|
| **Regulatory pathway** | FD&C Act § 510(k), 21 CFR § 807 (traditional pre‑market notification)【2†L3-L4】 |
| **Device class** | Class II (standard for most imaging & image‑processing devices) – default unless a predicate places it in Class I【2†L5-L6】 |
| **Predicate requirement** | Mandatory for 510(k); must identify a legally marketed device with the same intended use and technological characteristics【2†L7-L8】 |
| **eSTAR registration** | Required for all 510(k) devices submitted after 1 Oct 2023; deadline 10 Oct 2025 for this cohort【2†L13-L14】 |
| **User fee FY 2025** | Approx. US$22,171 (reflects current FDA fee schedule)【2†L15-L16】 |

*If a suitable predicate cannot be found, consider a **De Novo** request (FD&C Act § 513(f)(2), 21 CFR § 860) – but this adds ~150 review days and higher fees.*

---

### 3. Required Evidence Package  

| Category | Typical Content | FDA Reference |
|---|---|---|
| **Device description & intended use** | Full narrative, indications, user environment, labeling excerpts (21 CFR § 801) | – |
| **Predicate comparison matrix** | Side‑by‑side table of device specifications, performance metrics, software version, accessories; justification of substantial equivalence | FD&C Act § 510(k) requirement (part of 21 CFR § 807) |
| **Non‑clinical testing** | • Bench/bench‑top functional tests <br>• Electrical safety (IEC 60601‑1) <br>• Electromagnetic compatibility (IEC 60974‑1) <br>• Software validation (IEC 62304, ISO 13485:2016) | – |
| **Risk analysis** | ISO 14971:2019 risk management file; hazard identification, mitigation, residual risk evaluation; linkage to design controls (ISO 13485 § 7.3) | – |
| **Performance/clinical data** | *Conditional*: If bench testing cannot fully demonstrate equivalence, limited clinical study per FDA’s “conditional” guidance (source cites “§3 참조”) – verify specific requirement separately【1†L4-L5】 | – |
| **Labeling & UDI** | Label must carry a UDI (plain‑text + AIDC) per 21 CFR § 801.20+; device identifier formatting per 21 CFR § 830.20 | – |
| **QMS compliance** | Adopt QMSR (effective 02‑Feb‑2026) aligned to ISO 13485:2016; retain FDA‑specific §§ 820.10 & 820.35 for record control and complaint handling | – |

---

### 4. Missing Information (to be supplied before submission)

| Item | Why needed |
|---|---|
| **Exact intended use statement** (clinical indication, patient population) | Drives predicate selection & labeling |
| **Candidate predicate device(s)** (clearance number, FDA‑registered name) | Mandatory for substantial equivalence claim |
| **Software architecture details** (if applicable) – version, algorithm description, validation plan | Required for IEC 62304 compliance and to assess need for clinical data |
| **Risk Management File** (ISO 14971) | Demonstrates control of residual risk |
| **Labeling mock‑up with UDI placement** | Shows compliance with 21 CFR § 801.20+ |
| **eSTAR registration confirmation** | Required before FDA review begins |
| **Verification that all applicable consensus standards are the current editions (ISO 14971:2019, IEC 62304:2006+A1:2015, etc.)** | Ensures acceptance of test data |

---

### 5. Risk Controls – Core Elements  

1. **Hazard identification** (ISO 14971:2019) → map to device functions.  
2. **Design controls** per ISO 13485 § 7.3 (design & development planning, input/output verification).  
3. **Software risk mitigation** (IEC 62304 lifecycle processes; validation of safety‑critical functions).  
4. **Electrical safety** (IEC 60601‑1) and EMC testing.  
5. **Post‑market surveillance** – complaint handling per ISO 13485 § 8.2.2 plus FDA 21 CFR § 820.35 record‑control requirement.  

All risk control activities must be documented in the design history file (DHF) and linked to the QMSR.

---

### 6. Human‑Escalation Triggers  

| Situation | Trigger for RA/PM escalation |
|---|---|
| **No suitable predicate identified** after exhaustive search | Escalate to senior regulatory lead → consider De Novo pathway |
| **Bench testing indicates performance gap >10 % of predicate** | Pause submission; request clinical data plan or redesign |
| **FDA issues an Additional Information (AI) request** (180‑day response clock) | Notify project manager; allocate resources for 180‑day response window |
| **eSTAR registration not confirmed before FDA acceptance date** | Immediate escalation to compliance officer – risk of review hold |
| **UDI generation or labeling non‑conformity discovered** | Halt release of labeling package; involve quality assurance |
| **QMSR audit findings indicate non‑compliance with §§ 820.10/820.35** | Escalate to QMS owner for corrective action before filing |
| **Budget exceeds FY 2025 510(k) user fee** | Finance escalation required before submission |

---

### 7. Peer‑Review Prompt  

> *“Please review the predicate‑selection assumptions, the completeness of the evidence matrix (especially any implied clinical data requirement), and verify that all cited FDA statutes and CFR sections align with the most recent regulations. Identify any jurisdictional gaps—e.g., UDI labeling compliance or QMSR nuances—that may affect clearance timing.”*  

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

> ① 'EMC (IEC 60974-1)' 오인용 — 60974-1=arc welding equipment, 의료기기 EMC=IEC 60601-1-2 ② '성능 갭 >10% predicate' 무근거 기준(에스컬레이션 임계값 창작). eSTAR '2025-10-01'(소스 표의 De Novo 시한)을 510(k) 코호트에 혼입은 경미

**Source Excerpts**

1. Chunk `1031369836908836097`

> > 최종 갱신: 2026-05-19 (자동보강 #53) > 근거: https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/premarket-notification-510k | https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/de-novo-classification-request | https://www.fda.gov/medical-devices/premarket-approval-pma/pma-clinical-studies | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-submission-510ks-solid-state-x-ray-imaging-devices | https://www.fda.gov/media/171837/download # FDA 임상데이터 필요 판단 기준: 510(k) vs De Novo vs PMA

2. Chunk `1091338218782097995`

> ## 2. 경로별 규제 근거 요약 | 항목 | 510(k) | De Novo | PMA | |---|---|---|---| | 법적 근거 | FD&C Act §510(k), 21 CFR 807 | FD&C Act §513(f)(2), 21 CFR 860 | FD&C Act §515, 21 CFR 814 | | 대상 등급 | Class I·II (원칙), 일부 III | Class I·II (신규 기기) | Class III | | Predicate 필요 | 필수 | 불필요 | 불필요 | | 임상데이터 | 조건부 (§3 참조) | "if applicable" | 필수 | | FDA 심사 기간 | 90일 (목표) | 150 review days | 180일 (목표) | | 결과 | "Cleared" (SE 결정) | Grant (신규 분류 수립) | "Approved" | | eSTAR 의무 | 2023-10-01~ | 2025-10-01~ | 해당 없음 | | User Fee (FY2025) | 약 $22,171 | 약 $46,875 | 약 $438,330 | ---

### kb-eval-20261202-it01-ra_us-004

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_us-004", "iteration": 1, "matched_keywords": ["FDA", "510k", "PMA"], "profile_id": "ra-us", "scenario_id": "e3cafc4ff0529b71", "source": "github:holee9/ra-project/01_규제지식베이스/미국_FDA/510k_PMA_가이던스/eSTAR_02_Substantial_Equivalence.md", "source_hash": "3dc6451c8fb0c0779986ca1f774751abaa624ea3f680b2839e30bf8238ce7f69"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `e3cafc4ff0529b71`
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

> **Regulatory Draft – 510(k) Predicate Strategy for an Imaging Workstation Software (GUI SW)**  

---

### 1. Classification & Submission Route  
| Item | Determination |
|------|----------------|
| **Device class** | Class II medical device – “Medical image management and processing system” (software) – **21 CFR §892.2050**. |
| **Regulatory pathway** | Traditional 510(k) Premarket Notification – **21 CFR Part 807** (establishment registration & listing, substantial equivalence). |
| **Primary predicate selection** | Must be a currently marketed device with the same product‑code, cleared ≤ 5 years ago; older predicates (> 7 yr) require additional justification per FDA “use of predicates” modernization trend. |

---

### 2. Required Evidence (510(k) content checklist)  

| Category | Specific items to include | Notes / References |
|----------|---------------------------|--------------------|
| **Device description & intended use** | • Full textual Indications for Use (IFU). <br>• Side‑by‑side comparison of IFU language with primary predicate – must be identical or narrower. | 21 CFR §807.92(b)(3) |
| **Predicate justification** | • Product code, clearance number, and date of the primary predicate.<br>• Confirmation that predicate is still commercially available (no retirement/discontinuation).<br>• Check for recalls or safety communications in MAUDE/Recall DB. | Source [1] checklist; “no specific identifier found – verify separately”. |
| **Software documentation** | • Software Level of Documentation (Basic vs. Enhanced) per FDA 2023 Guidance.<br>• IEC 62304 software lifecycle plan and verification/validation reports, indicating safety class (A/B/C).<br>• Architecture diagram, source code excerpt or functional description sufficient for Basic level; detailed design history file for Enhanced. | IEC 62304:2006+A1:2015 |
| **Risk management** | • ISO 14971:2019 risk analysis & risk control report.<br>• Hazard list tied to software functions (acquisition, processing, display, storage, transfer).<br>• Traceability matrix linking hazards → controls → verification. | ISO 14971:2019 |
| **Performance testing** | • Image acquisition and processing performance metrics (MTF, SNR, geometric accuracy) against predicate.<br>• DICOM conformance statement covering SCU/SCP, Worklist, MPPS, Print services.<br>• Interoperability tests for HL7 FHIR & IHE profiles (if claimed). | 21 CFR §892.2050, FDA DICOM Guidance |
| **Cybersecurity** | • Threat modeling, mitigation strategy, encryption details, authentication mechanisms.<br>• Audit‑log specification, secure update pathway.<br>• Reference to NIST SP 800‑53 or FDA Cybersecurity for Medical Devices guidance (2022). | 21 CFR §820.30 (design controls) via ISO 13485 §7.3 |
| **AI/ML component** *(if present)* | • Predetermined Change Control Plan (PCCP) documentation – description of anticipated changes, monitoring plan, and post‑market performance evaluation.<br>• Validation dataset & algorithm performance metrics. | FDA Final Guidance on PCCP (Dec 2024); source [2] mentions “AI/ML … PCCP 설정”. |
| **Labeling & UDI** | • Device label with plain‑text UDI and AIDC barcode per 21 CFR §801.20–§801.50.<br>• GUDID submission as required by 21 CFR §830.300‑§830.360. | Part 801 (label) & Part 830 (UDI system). |
| **SBOM** | • Software Bill of Materials in SPDX or CycloneDX format. | Source [2] checklist. |
| **Quality System** | • QMSR compliance – ISO 13485:2016 referenced by 21 CFR §820.10 and §820.35 (records, complaint handling). | Part 820 (QMSR, effective 2026‑02). |

---

### 3. Information Gaps / Missing Data  

| Gap | Why it matters | Action required |
|-----|----------------|-----------------|
| **Exact product code & clearance number of predicate** | Needed for the “primary predicate” section of 510(k). | Search FDA 510(k) database; capture identifier. |
| **Confirmation that predicate is still marketed and not recalled** | FDA may reject a predicate that has been discontinued or subject to safety actions. | Verify via FDA Device Listing & Recall databases. |
| **Detailed intended‑use statement for the new software** | Must be at least as narrow as predicate; defines scope of equivalence. | Draft IFU language and compare verbatim with predicate. |
| **Functional difference matrix** (list of features that differ from predicate) | Each difference must be justified with supporting data or engineering analysis. | Populate a table mapping each new/altered function → risk assessment → verification evidence. |
| **Software safety class assignment (IEC 62304)** | Determines depth of development documentation required. | Perform software hazard analysis to assign Class A/B/C. |
| **AI/ML change‑control plan (if AI present)** | Required under PCCP guidance; absence will trigger FDA request for additional information. | Draft PCCP covering anticipated algorithm updates, monitoring metrics. |
| **Cybersecurity rationale & test results** | FDA expects documented risk mitigation; missing detail leads to a 510(k) deficiency. | Provide threat model, penetration‑test summaries, and update procedures. |
| **SBOM in approved format** | Required for supply‑chain transparency; absent SBOM can be cited as incomplete documentation. | Generate SPDX/CycloneDX file and attach. |
| **Label & UDI package** | Must meet Part 801/830 requirements; without it the submission is non‑conforming. | Prepare label artwork with UDI, submit GUDID entry. |

---

### 4. Risk Controls (mapping to FDA/QMSR references)  

| Hazard / Failure Mode | Control(s) | Regulatory reference |
|-----------------------|------------|----------------------|
| Incorrect image acquisition parameters leading to diagnostic error | Software design verification of acquisition settings; IEC 62304 safety class B controls; UI validation with human factors testing. | ISO 14971:2019 risk control; ISO 13485 §7.3 (design controls). |
| Data corruption during storage/transfer | Redundant file integrity checks, encryption at rest & in transit, error‑correction coding. | 21 CFR §820.70 (production/process controls) – now ISO 13485 §7.5. |
| Unauthorized access to workstation (cybersecurity breach) | Role‑based authentication, audit logs, encrypted communications, regular patch management. | FDA Cybersecurity Guidance 2022; ISO 13485 §7.3 & §820.35 (record control). |
| AI/ML algorithm drift causing false positives/negatives | Predetermined Change Control Plan (PCCP) with continuous performance monitoring and periodic re‑validation. | FDA PCCP Guidance Dec 2024. |
| Incorrect DICOM conformance leading to interoperability failure | Full DICOM Conformance Statement; testing against DICOM Validation Toolkits; IHE profile compliance verification. | 21 CFR §892.2050 (device function). |
| Inadequate user training resulting in misuse | IFU with clear warnings, on‑screen prompts, and training materials; usability validation. | ISO 14971 risk control & FDA Human Factors Guidance. |

---

### 5. Citations  

| Type | Citation |
|------|----------|
| **Framework – classification rule** | 21 CFR §892.2050 (Class II imaging workstation software). |
| **Framework – submission requirement** | 21 CFR Part 807 (510(k) Premarket Notification). |
| **Framework – QMSR** | 21 CFR §820.10 (applicability) and §820.35 (record control, complaints). |
| **Standard – risk management** | ISO 14971:2019. |
| **Standard – software lifecycle** | IEC 62304:2006+A1:2015. |
| **Standard – quality system** | ISO 13485:2016 (referenced by QMSR). |
| **Guidance – AI/ML change control** | FDA “Predetermined Change Control Plan (PCCP)” final guidance, Dec 2024. |
| **Guidance – cybersecurity** | FDA Cybersecurity for Medical Devices Guidance (2022). |
| **Instance identifier – none** | *no specific identifier found in source — verify separately* (predicate clearance number, recall notice, etc.). |
| **Source excerpt – predicate checklist** | Excerpt [1] “Predicate 선정 실무 체크리스트 …”. |
| **Source excerpt – software content list** | Excerpt [2] “4.3 촬영실 GUI SW …”. |

---

### 6. Human‑Escalation Triggers  

| Trigger condition | Why escalation is needed | Recommended action |
|-------------------|--------------------------|--------------------|
| **Predicate older than 7 years or discontinued** | FDA may require additional scientific justification or an alternative, more recent predicate. | Pause submission; senior RA to conduct risk‑based justification or identify a newer predicate. |
| **Unresolved functional differences that cannot be justified with data** | Could lead to “substantial equivalence” denial. | Senior engineer & regulatory lead to perform bridging studies or redesign. |
| **AI/ML module present without a documented PCCP** | FDA will issue an Additional Information (AI) request specific to change‑control plan. | Immediate development of PCCP; flag for senior review before filing. |
| **Incomplete cybersecurity evidence (no threat model, no penetration test)** | Likely rejection under 21 CFR §820.30 design controls and FDA guidance. | Engage IT security team; obtain formal testing results; senior RA sign‑off. |
| **Missing or inaccurate UDI labeling** | Non‑conformance to Part 801/830 will halt clearance. | Quality assurance to generate label & GUDID entry; senior QA review. |
| **Failure to locate a current, marketed predicate (no listing in FDA database)** | Submission cannot proceed without an eligible predicate. | Senior RA to consider De Novo pathway or alternative classification; open a decision‑gate meeting. |
| **FDA Additional Information request exceeding 180 days to respond** | Potential for review clock reset and delayed market entry. | Project manager to track response timeline; senior regulatory counsel to prioritize answer. |

---

### 7. Bottom‑Line Regulatory Judgment  

*The imaging workstation software is a Class II device (21 CFR §892.2050) and should be cleared via a traditional 510(k). Successful clearance requires:*  

1. **Selection of a current, marketed predicate whose IFU is identical or narrower**; verification that the predicate has not been recalled.  
2. **Comprehensive software documentation** (Basic/Enhanced level), IEC 62304‑compliant development artifacts, and risk analysis per ISO 14971:2019.  
3. **Performance & interoperability testing** (image quality, DICOM conformance, HL7/FHIR/IHE where claimed).  
4. **Cybersecurity controls** with documented threat model and mitigation.  
5. **If AI/ML is included, a fully drafted PCCP** before submission.  
6. **Complete labeling, UDI, SBOM, and QMSR evidence** per Part 820 (post‑2026) and Part 801/830.

*Any deficiency in the above items must be escalated to senior regulatory leadership for remedial action before final 510(k) filing.*

---

### 8. Peer Review Prompt  

> **RA peer, please review:**  
> - The adequacy of the predicate selection criteria (especially age‑limit and market status).  
> - Whether the listed evidence items fully satisfy FDA’s recent software documentation guidance (Basic vs. Enhanced) and the AI/ML PCCP requirement.  
> - Any jurisdictional gaps missed (e.g., UDI label placement per Part 801 versus Part 830, or QMSR nuances after Feb 2026).  
> - Additional data or testing you would consider necessary to pre‑empt a typical FDA “Additional Information” request for this device class.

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

> (미세 관찰) NIST SP 800-53은 연방 정보시스템 통제 카탈로그 — 기기 사전시장 사이버 근거로는 부적합 가능. predicate 5년/7년 체크리스트·GUI SW 콘텐츠·SBOM 소스 첩착 우수, QMSR 매핑(§820.10·§820.35 잔존) 정확

**Source Excerpts**

1. Chunk `1069833492575158480`

> ## 7. Predicate 선정 실무 체크리스트 - [ ] FDA 510(k) Database(accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm) 검색 — Product Code 기준 - [ ] 최근 5년 내 clearance 우선, 7년 이상 clearance는 FDA의 "use of predicates" 모던화 동향 고려하여 **추가 보강** 필요 - [ ] Predicate이 시장에서 **여전히 판매** 중인지 (retired/discontinued 확인) - [ ] Predicate이 Recall/Safety Communication 대상인지 확인 (FDA MAUDE / Medical Device Recalls DB) - [ ] Indications for Use 원문 문자 수준 비교, 자사 IFU가 **동일 또는 더 좁은가** - [ ] 기술특성 차이 항목 목록화 → 각 항목별 justification 데이터 확보 가능성 확인 - [ ] Split Predicate 구성 금지 — 1개 primary에서 IFU 동등 확인 우선

2. Chunk `1138382899539139891`

> ### 4.3 촬영실 GUI SW (Imaging Workstation SW) - Software Level of Documentation (FDA 2023 SW guidance "Basic/Enhanced") - IEC 62304 Safety Class (A/B/C) - 주요 기능 목록 (Acquisition / Processing / Display / Storage / Transfer / Worklist / QA Tools) - AI/ML 모듈 포함 여부 — 포함 시 PCCP 설정 - DICOM 적합성 진술서 (Storage SCU/SCP, Worklist SCU, MPPS, Print SCU 등) - 지원 OS 및 최소 HW 요구사항 - 보안 조치 (인증 방식, 암호화, 감사로그, 업데이트 경로) - SBOM 제공 형식 (SPDX / CycloneDX) - Interoperability (HL7 FHIR, IHE profiles 지원 여부) - 지원 언어 / 현지화

### kb-eval-20261202-it01-ra_us-005

<!-- kb_eval_case {"agent": "ra_us", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_us-005", "iteration": 1, "matched_keywords": ["FDA", "510k"], "profile_id": "ra-us", "scenario_id": "5fb62b05531a3bc1", "source": "github:holee9/MD-process/01_법규_규제/03_미국_FDA/T-FDA510K-B3_SE_비교표_템플릿.md", "source_hash": "6c864b98fca94d3a9546fde9cef298ef58210c9ac702628a937bcf05144604b6"} -->

- Agent: `ra_us` / Mike (US)
- Scenario: `5fb62b05531a3bc1`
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

> **Regulatory Draft – 510(k) Predicate‑Strategy Planning**

---

### 1. Bottom‑Line Judgment  
*Without a defined device description, intended use, or technology family the FDA classification cannot be assigned at this stage. The next step is to obtain those fundamentals before any predicate search can be executed.*  

> **Human‑Escalation Trigger #1:** If the project team cannot supply a clear “intended use” statement and a high‑level functional block diagram within 2 business days, the case must be escalated to the senior regulatory manager for scope clarification.

---

### 2. Likely Classification & Submission Route  

| Decision point | What to verify | Likely outcome |
|----------------|---------------|----------------|
| **Device panel** (e.g., imaging, clinical chemistry, general‑purpose) | Identify primary technology and clinical application. | If the device performs image acquisition/processing → **21 CFR §892** (Class II). Otherwise select the appropriate panel per 21 CFR Part 807 classification database. |
| **Regulatory pathway** | Determine if a predicate exists that is “substantially equivalent.” | Assuming a predicate can be found, proceed with a standard **510(k) Premarket Notification** under **21 CFR §807.92** (submission of substantial‑equivalence data). |

*If the device incorporates novel software/AI functions not previously cleared, consider a **Predetermined Change Control Plan (PCCP)** or a **De Novo** request – but only after predicate analysis fails.*

---

### 3. Predicate Strategy – Evidence Required  

1. **Predicate Identification**  
   * Use the FDA 510(k) Premarket Notification Database to locate potential predicates and verify K‑numbers.  
   * Cite: *FDA Refuse‑to‑Accept (RTA) Policy, Section B.3* – mandatory predicate search before submission. *(source excerpt 2)*  

2. **Substantial‑Equivalence Comparison Table** – for each identified predicate include:  
   - Device name & K‑number  
   - Intended use comparison (identical vs. different)  
   - Technological characteristics (materials, energy source, algorithms, etc.)  
   - Performance testing overlap and gaps  

3. **Device Description & Labeling**  
   - Full description of device composition, operation, and accessories.  
   - Proposed labeling (including **UDI placement per 21 CFR §801.20‑§801.45**).  

4. **Risk Management File** – ISO 14971:2019 compliant with identified hazards, severity/likelihood assessment, and risk control measures.  

5. **Design Controls** – ISO 13485:2016 (design & development planning, verification, validation) – referenced through **21 CFR Part 820.30 (withdrawn)** now embodied in QMSR **ISO 13485 §7.3‑§7.5**.  

6. **Performance Data** – Choose the least burdensome data set that demonstrates equivalence:  
   - Bench testing (e.g., accuracy, precision, durability)  
   - Animal or human clinical data only if required to bridge gaps not covered by predicate data.  

7. **Software Validation (if applicable)** – IEC 62304:2006+A1:2015 compliance; for AI/ML components reference the **PCCP** guidance (Dec 2024).  

8. **Sterility / Shelf‑Life Evidence (if applicable)** – ISO 11135 or ISO 13485 sterilization validation, plus bioburden data.

9. **Quality System Evidence** – Current QMSR documentation (ISO 13485:2016) and records of corrective actions, complaint handling per **21 CFR §820.35**.

---

### 4. Missing Information (must be supplied before proceeding)

| Item | Why needed | Source status |
|------|------------|---------------|
| Exact device name & model number | Drives classification lookup and predicate search | Not present |
| Intended use statement (clinical claim) | Determines Class II vs. I, scope of performance testing | Not present |
| Technology description (hardware/software block diagram) | Needed for comparison with predicates and risk analysis | Not present |
| Preliminary market‑segmentation (U.S. vs. global) | Affects labeling, UDI, and potential international filings | Not present |
| Planned labeling excerpt (including symbols & warnings) | Required for 510(k) labeling section | Not present |
| Confirmation of whether the device is a **Medical Image Management/Processing System** (or other) | Determines specific §892 subsection (e.g., §892.2050) | No identifier found – verify separately |

> **Human‑Escalation Trigger #2:** If any of the items above remain unfilled after a 5‑day request to the product development lead, forward to the Director of Regulatory Affairs for risk assessment.

---

### 5. Risk Controls (to be documented in the 510(k) submission)

| Control | Reference |
|--------|-----------|
| **Risk Management Plan** – ISO 14971:2019 hazard identification and mitigation | Framework citation |
| **Design Verification/Validation Activities** – ISO 13485 §7.3 (design controls) | Framework citation |
| **Software Lifecycle Processes** – IEC 62304:2006+A1:2015 (if software present) | Framework citation |
| **PCCP (Predetermined Change Control Plan)** for AI/ML updates (optional) | FDA Final Guidance Dec 2024 |
| **Labeling & UDI Compliance** – 21 CFR §§801.20‑801.45 (label placement), §830.20‑§830.130 (UDI system) | Framework citation |
| **Complaint Handling & MDR Reporting** – 21 CFR §820.35 (records); adverse event reporting per 21 CFR Part 803 | Framework citation |

---

### 6. Key Citations  

| Category | Citation |
|----------|----------|
| **Regulatory pathway** | 21 CFR §§807.92, 807.95 (510(k) content) |
| **Device classification (imaging example)** | 21 CFR §892 – e.g., §892.2050 for medical image management/processing systems (Class II) |
| **UDI label placement** | 21 CFR Part 801, §§801.20‑801.45 |
| **UDI system requirements** | 21 CFR Part 830, §§830.20, 830.100‑830.130, 830.300‑830.360 |
| **QMSR design controls** | ISO 13485:2016 §7.3 (design controls) – replaces withdrawn §820.30 |
| **Risk management standard** | ISO 14971:2019 |
| **Software life‑cycle** | IEC 62304:2006+A1:2015 |
| **RTA policy for predicate search** | FDA “Refuse to Accept Policy for 510(k)s,” Section B.3 (source excerpt 2) |

*All framework references are definitive; the only instance identifier drawn from the source is the RTA‑Policy citation above.*

---

### 7. Human‑Escalation Triggers Summary  

| Trigger | Condition | Escalate To |
|---------|-----------|-------------|
| #1 | No clear intended use or device description within 2 business days | Senior Regulatory Manager |
| #2 | Any required element in the “Missing Information” table remains unresolved after 5 days | Director of Regulatory Affairs |
| #3 | FDA issues a Refuse‑to‑Accept (RTA) letter on predicate selection or 510(k) content | VP, Regulatory & Compliance |
| #4 | Discovery of novel technology that lacks any cleared predicate | Chief Scientific Officer & Regulatory Lead (for De Novo/PMRF consideration) |

---

### 8. Peer Review Prompt  

> **@Regulatory‑Peer:** Please review the assumptions made about device classification and the completeness of the required evidence list. Are there any jurisdiction‑specific gaps—particularly regarding QMSR transition dates or UDI labeling nuances—that have been omitted? Challenge the proposed escalation thresholds and suggest any additional triggers you consider essential for a 510(k) predicate strategy.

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

> ① '21 CFR §§807.92, 807.95 (510(k) content)' — §807.95는 기밀유지 조항으로 내용요건 아님(11-20 계열 간헐 재발) ② 'PMRF' 비표준 용어(us-001과 2건). 분류 미확정 정직 판단·RTA B.3 소스 인용·§820.30→ISO 13485 §7.3 폐지 전환 서술은 우수

**Source Excerpts**

1. Chunk `162881704545950641`

> ## 개정 이력 | 버전 | 일자 | 변경 내용 | 작성자 | |------|------|-----------|--------| | v0.1 | 2026-09-09 | 골격 템플릿 신규 생성 (FDA-510K-B3 증빙 미비 해소) | RA 담당자 | ---

2. Chunk `349912156821510479`

> ## 출처 - FDA, "Refuse to Accept Policy for 510(k)s" Guidance Section B.3 - FDA 510(k) Premarket Notification Database (predicate 검색·K-number 확인용, 실 predicate 선정 시 필수 조회)

## ra_eu

### kb-eval-20261202-it01-ra_eu-001

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_eu-001", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "43480309b10b3429", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/README.md", "source_hash": "30ad9d6af8345bc4dfae385cd55ad2f19049a4be6ad5bbfc551121a40f4e7622"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `43480309b10b3429`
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

> **Regulatory Draft – Classification & Conformity‑Assessment Route for an Ionising‑Radiation Diagnostic Device (X‑ray Generator) and Associated SaMD**

---

### 1. Device Overview (as inferred from source)

| Item | Description |
|------|-------------|
| **Intended purpose** | Generation of ionising X‑ray radiation for diagnostic radiology (projection radiography). |
| **Major subsystems** | • X‑ray tube / generator (hardware)  <br>• Control software that determines exposure parameters and may provide dose recommendations (SaMD). |
| **Regulatory source excerpts** | – “Rule 10: 이온화 방사선 방출 진단기기 (X‑ray 발생장치 → Class IIb)”  <br>– “Rule 11: Medical Device Software (SaMD) 분류” |

---

### 2. Classification

| Reference | Determination |
|-----------|---------------|
| **Classification rule** | **Rule 10** of Annex VIII – devices that emit ionising radiation for diagnostic purposes. *Source*: excerpt [2]. |
| **Resulting class** | **Class IIb** (per Rule 10). |
| **Additional software consideration** | The SaMD component is covered by **Rule 11** (excerpt [2]). Depending on the impact of its output on clinical decisions, the software could be Class IIa or IIb. For this draft we assume it does not raise the overall class above IIb; a separate risk‑based assessment must confirm this. |

---

### 3. Conformity‑Assessment Route (Art. 52 MDR)

| Class | Route option (per Art 52) | Required Notified Body involvement |
|-------|---------------------------|-------------------------------------|
| **IIb** | **Option A:** Annex IX – QMS (ISO 13485:2016) + Full technical‑documentation assessment of the representative device. <br>**Option B:** Annex X (type‑examination) **+** Annex XI (production conformity verification). | NB required for both options; Option A involves a single audit of the QMS and TD, Option B adds a separate type‑examination audit before production verification. |
| **Citation** | Art. 52(4) MDR 2017/745 – “Class IIb devices shall be placed on the market either … Annex IX … or Annex X together with Annex XI.” |

*The manufacturer may choose either route based on internal resources, timeline and NB preference.*

---

### 4. Evidence Package Required for Submission  

| Evidence | Regulatory basis (framework) | Typical contents |
|----------|------------------------------|------------------|
| **Technical Documentation** | Annex II §§1‑6 (structure) – includes device description, design & manufacturing information, GSPR conformity, risk management file, verification & validation results. | • Device specification, intended use <br>• Design drawings, bill of materials <br>• Manufacturing process flow <br>• Labeling & IFU (Annex I §23) |
| **Risk Management File** | Annex I Chapter I §§3‑9 → ISO 14971:2019 (risk analysis, evaluation, control). | • Hazard identification (radiation dose, electrical safety, misuse) <br>• Risk evaluation & acceptability criteria <br>• Residual risk justification |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A – kept current under Art. 61. | • State‑of‑the‑art literature review on X‑ray diagnostic devices <br>• Clinical performance data (in‑use studies, registries) <br>• Benefit‑risk analysis |
| **Post‑Market Surveillance (PMS) System** | Art. 83 MDR – PMS system; Art. 84 – PMS plan. | • Procedures for collecting field data, trend analysis, feedback loops |
| **Periodic Safety Update Report (PSUR)** | Art. 86 MDR – annual for Class IIb. | • Summary of post‑market experience, PMCF results, sales volume & user population |
| **Post‑Market Clinical Follow‑up (PMCF) Plan & Reports** | Annex XIV Part B. | • Defined follow‑up studies (e.g., dose monitoring, image quality audits) <br>• Interim and final evaluation reports |
| **Software Documentation (if SaMD)** | IEC 62304:2006+A1:2015; IEC 62366‑1:2020 for usability. | • Software development lifecycle records <br>• Verification & validation test results <br>• Cybersecurity risk assessment (Annex I §17) |
| **Radiation Protection Compliance** | Annex I §16 – protection against radiation. | • Shielding calculations, dose‑output curves, compliance with IEC 60601‑2‑54 (X‑ray equipment for radiography). |

---

### 5. Gaps & Missing Information (to be resolved before NB submission)

| Item | Why it is needed | Current status (from source) |
|------|------------------|------------------------------|
| **Detailed intended use statement** (including patient groups, clinical settings) | Drives classification, risk analysis and CE‑labeling. | Not provided in excerpts – *verify separately*. |
| **Full list of applicable standards** (IEC 60601‑2‑54, IEC 62304, ISO 14971 etc.) | Required for conformity assessment & technical file completeness. | Only GSPR checklist mentioned – *verify separately*. |
| **Clinical data source** (clinical investigation report or registry) | CER must contain clinical evidence; PMCF plan needs follow‑up design. | No data quoted – *missing*. |
> **Risk controls not yet documented:** <br>• Radiation shielding & interlock verification <br>• Dose‑monitoring alarms <br>• User training programme <br>These need to be captured in the risk‑management file and the PMS plan. |
| **Labeling & IFU draft (including radiation safety information)** | Annex I §23 – mandatory for CE marking. | No excerpt – *missing*. |
| **Software hazard analysis** (if SaMD is classified as IIb) | Determines whether software drives overall class to IIb and informs risk‑control measures. | Only rule reference given – *needs elaboration*. |

---

### 6. Core Risk Controls (aligned with GSPR)

| GSPR clause | Control measure (example) |
|-------------|---------------------------|
| **§3 – Risk Management System** | ISO 14971:2019 process, documented RMF covering hardware & software hazards. |
| **§4 – Risk control measures** | – Shielded X‑ray tube housing <br>– Automatic exposure termination <br>– Redundant safety interlocks |
| **§5 – Use‑error risks** | Human factors engineering (IEC 62366‑1) → ergonomic controls, clear UI prompts. |
| **§6 – Device lifetime** | Defined service life (e.g., 10 years) with periodic performance verification. |
| **§7 – Transport & storage** | Packaging qualified for vibration/shock; labelled “handle with care – radiation source”. |
| **§8 – Residual risk vs benefit** | Benefit‑risk analysis in CER confirming diagnostic value outweighs radiation exposure. |
| **§16 – Protection against radiation** | Compliance with IEC 60601‑2‑54, measured dose‑area product (DAP) limits, beam collimation. |
| **§17 – Electronic programmable systems** | Secure firmware update process; verification of software version before use. |
| **§18 – Active devices** | Power‑supply fault detection and safe‑shutdown procedures. |

---

### 7. Human‑Escalation Triggers  

| Trigger condition | Required action & responsible role |
|-------------------|-------------------------------------|
| **Uncertain classification (hardware vs combined SaMD)** | Senior RA to conduct a joint technical‑regulatory review; if the software impacts clinical decision leading to higher risk, re‑classify as Class IIb (or III) and adjust route. |
| **Missing clinical evidence or incomplete CER** | Pause submission; Clinical/Study team must deliver required data before NB audit can proceed. |
| **Risk‑management file not fully aligned with GSPR §3‑8** | Quality Engineer to close gaps; RA sign‑off only after full verification. |
| **NB selection not yet finalised** | Procurement / regulatory lead must engage a NB with expertise in X‑ray equipment; decision logged before submission. |
| **PMS plan or PSUR cadence not established** (annual for Class IIb) | PMS coordinator to draft schedule; RA validates compliance with Art. 86. |
| **Labeling/IFU draft fails Annex I §23 checklist** | Graphic & regulatory teams revise wording; final review by senior RA before CE‑Marking dossier closure. |

When any trigger is activated, the respective owner must log the issue in the project’s risk register and notify the **Regulatory Project Lead** for escalation to management.

---

### 8. Summary Judgment  

- The device falls under **Rule 10 (Annex VIII)** → **Class IIb**.  
- Conformity‑assessment routes: **Art. 52(4) – Annex IX** *or* **Annex X + XI**; both require Notified Body involvement.  
- A complete dossier must include the full technical documentation (Annex II), a up‑to‑date CER (Annex XIV Part A), PMS system (Art 83/84) with an annual PSUR (Art 86), and a PMCF plan/report (Annex XIV Part B).  
- Current gaps: detailed intended use, clinical data, labeling drafts, full risk‑control documentation, and software hazard analysis.  

**Next steps:** Close identified gaps, choose the conformity‑assessment route, engage a suitable NB, and prepare the complete submission package.

---

### 9. Peer‑Review Prompt  

> *Please review this draft for: (a) completeness of classification justification given the mixed hardware/software nature; (b) whether any additional EU standards (e.g., IEC 60601‑2‑54, EN ISO 10993‑1) should be explicitly listed at this stage; and (c) any overlooked post‑market obligations specific to ionising‑radiation devices that might affect the PSUR content or frequency.*  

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

> Rule 10→IIb 소스 기반, Art. 52(4) 경로(IX 또는 X+XI) 정확, PSUR IIb 연간(Art. 86) 정확 — 종결 상태 유지, GSPR §16 방사선·§17 소프트웨어 사실표 일치

**Source Excerpts**

1. Chunk `447774914011501626`

> ## 수록 대상 - MDR 2017/745 원문 (영문·국문 번역본) - 개정 Regulation (EU) 2023/607 (전환기간 연장) - Annex I (General Safety and Performance Requirements, GSPR) - Annex II (Technical Documentation) - Annex III (Post-Market Surveillance) - Annex VIII (Classification Rules)

2. Chunk `488982025572022524`

> ## 핵심 포인트 - **Rule 10**: 이온화 방사선 방출 진단기기 (X-ray 발생장치 → Class IIb) - **Rule 11**: Medical Device Software (SaMD) 분류 - **GSPR** 체크리스트 기반 적합성 평가 필수 - **PMS / PMCF / PSUR** 체계 구축 필요

### kb-eval-20261202-it01-ra_eu-002

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_eu-002", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "fdd67b8714a36045", "source": "github:holee9/ra-project/05_전문가교육/Week04_MDR_EU_체계_상세.md", "source_hash": "83fe77d38e73c00b0d546abfffb6985d20fda1d3f898e6532af93bd999c6b8ae"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `fdd67b8714a36045`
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

> **Regulatory Draft – MDR Classification & Conformity‑Assessment Planning**

---

## 1. Device Synopsis (information currently *missing* from the source)

| Item | Why it is needed for a complete MDR submission |
|------|------------------------------------------------|
| **Intended purpose / indication for use** | Determines which Annex VIII rule(s) apply (Art. 51 + Annex VIII). |
| **Device description & accessories** | Required in Technical Documentation §1‑2 (Annex II). |
| **Technology category (active, measuring, sterile, software, etc.)** | Drives classification rule selection and risk‑management scope (§3‑8 of GSPR, Annex I). |
| **Target patient population / user group** | Influences clinical evaluation & PMCF planning. |
| **Materials & manufacturing process** | Needed for ISO 10993‑1 (biocompatibility) evidence and for the RMF. |
| **Intended market (EU Member State(s)) & import/authorized representative arrangement** | Required for EU‑DoC, Authorized Representative (Art. 11), and EUDAMED registration. |
| **Pre‑market clinical data (studies, literature review)** | Basis of Clinical Evaluation Report (CER). |
| **Risk analysis outcomes (hazard list, risk control measures already applied)** | Core of the Risk Management File (RMF) per ISO 14971:2019 (§3 Annex I). |

*Action*: Obtain the above from the product development team before any classification work can be finalised.

---

## 2. Classification Assessment (EU MDR)

1. **Legal basis** – Article 51 together with Annex VIII of the MDR sets out the *self‑classification* obligation for manufacturers.  
   - *Citation*: Art. 51 MDR; Annex VIII (22 classification rules) – **framework reference**.

2. **Procedure**  
   a. List all applicable rules from Annex VIII based on the device’s intended purpose, mode of action and technology.  
   b. Apply the rules sequentially; the *highest* class resulting governs (e.g., Rule 9 → IIa/IIb, Rule 11 → IIa/IIb/III).  

3. **Current source information** – The excerpt only restates the *principle* of self‑classification and refers to the MDCG “Manual on Borderline and Classification” (latest version v2.1.1, 2023‑09) for clarification. No concrete rule is identified because the device’s intended use is absent.  

4. **Preliminary classification outcome** – *Cannot be determined* until the missing device‑specific data (see Section 1) are supplied.

5. **Human‑escalation trigger**  
   - If after collecting the required product information the applicable rule(s) remain ambiguous, **escalate to the Competent Authority (CA)** or request an MDCG opinion per Art. 51 MDR §4.

---

## 3. Conformity‑Assessment Route (once class is known)

| Class (tentative) | Article 52 reference | Required NB involvement & Annex(es) |
|-------------------|----------------------|--------------------------------------|
| **Class I** (non‑sterile, non‑measuring, non‑reusable surgical) | Art. 52(7) – self‑declaration | No NB required; technical documentation + EU DoC (Art. 19, Annex IV). |
| **Class Is / Im / Ir** | Art. 52(7) – limited NB scope for sterile/measuring/reusable | NB assessment of the relevant aspect only (Annex IX Chapters I & III or Annex XI Part A). |
| **Class IIa** | Art. 52(6) – full NB assessment | Full technical‑documentation review by NB (Annex IX Chapters I & III + §4 annex IX) *or* alternative route via Annex II + III plus Annex XI §10/§18. |
| **Class IIb** | Art. 52(4) – NB assessment or type‑exam | Either full technical‑documentation review (Annex IX) **or** Type‑Examination (Annex X) together with production conformity verification (Annex XI). |
| **Class III** | Art. 52(3) – NB assessment or type‑exam | Full technical‑documentation review (Annex IX) **or** Type‑Examination (Annex X) + Annex XI. |

*Action*: Once the class is fixed, select the appropriate route and engage a Notified Body (NB) accordingly.

---

## 4. Evidence Package Required for Submission  

| Evidence | MDR reference (framework) | Typical content |
|----------|---------------------------|-----------------|
| **Technical Documentation** | Annex II §§1‑6 (structure); risk management in Annex I §3; clinical evaluation in Annex II §6.1 | Device description, specifications, manufacturing information, GSPR fulfilment, labeling (Annex I §23). |
| **EU Declaration of Conformity** | Art. 19 MDR; content listed in Annex IV | Manufacturer details, device identification, conformity‑assessment route, signed DoC. |
| **Clinical Evaluation Report (CER)** | Annex XIV Part A; kept current under Art. 61 MDR | State‑of‑the‑art literature review, clinical data analysis, benefit–risk justification. |
| **Post‑Market Clinical Follow‑up (PMCF) plan & report** | Annex XIV Part B (if applicable) | Planned activities, methodology, results, impact on risk management. |
| **Post‑Market Surveillance (PMS) System** | Art. 83 MDR | Organizational structure, processes for data collection, analysis, reporting. |
| **PMS Plan** | Art. 84 MDR | Description of PMS activities, frequency, responsibilities. |
| **Periodic Safety Update Report (PSUR)** – for Class IIa/IIb/III | Art. 86 MDR (annual for IIb & III; biennial when necessary for IIa) | Benefit‑risk conclusions, PMCF findings, sales volume, population characteristics. |
| **UDI registration in EUDAMED** | Art. 33‑39 MDR | UDI‑Device entry, labeling, traceability data. |
| **Risk Management File (RMF)** | Annex I §3; ISO 14971:2019 | Hazard identification, risk analysis, control measures, residual risk evaluation. |
| **Usability Engineering File** – if device is intended for lay users or has a user‑interface | IEC 62366‑1:2020 (referenced by GSPR §22) | User research, task analysis, validation results. |
| **Biocompatibility / Sterilisation reports** – as applicable | ISO 10993‑1:2018; IEC 60601‑2‑54 etc. | Test reports, justification of conformity with relevant standards. |

*Note*: The source excerpt mentions “CEP + CER (Article 61, MDR Annex XIV)” and the need for UDI portals (EUDAMED, GUDID) – these are already reflected above.

---

## 5. Identified Gaps & Immediate Actions

| Gap | Impact on submission | Required action |
|-----|----------------------|-----------------|
| **No intended purpose / indication** | Prevents rule selection → classification cannot be finalised; clinical evaluation scope undefined. | Obtain a clear Intended Use Statement from product owner. |
| **Absent device description & specifications** | Incomplete Annex II §1‑2 – NB will reject documentation. | Compile technical specification sheet, variants list, accessories. |
| **Missing risk analysis / RMF** | Cannot demonstrate compliance with GSPR §3 (risk management) → NB non‑conformity. | Conduct full ISO 14971:2019 risk assessment; populate RMF. |
| **No clinical data (literature or studies)** | CER cannot be prepared → Art. 61 breach, possibly class III requires clinical investigation. | Gather all pre‑market clinical evidence; plan supplemental study if gaps remain. |
| **UDI strategy not defined** | EUDAMED registration incomplete; MDR Art. 33‑39 non‑compliant. | Define UDI format (GTIN/AI), appoint issuing agency, prepare labeling updates. |
| **PMS system & plan not documented** | Articles 83‑84 violation; PSUR impossible for higher classes. | Draft PMS System SOPs + PMS Plan; align with MDCG 2023‑11 guidance. |
| **No authorized representative identified (if manufacturer outside EU)** | Art. 11 requirement unmet → cannot place on EU market. | Appoint a qualified Authorized Representative, capture details in DoC. |

**Human‑escalation triggers**

1. **Classification ambiguity** after all product data are collected – raise to Competent Authority / request MDCG guidance (Art. 51 MDR).  
2. **NB capacity or scope limitation** for Class Is/Im/Ir – verify NB’s scope before contracting; if unavailable, identify alternative NB.  
3. **Critical clinical‑evidence gap** that would require a new clinical investigation → trigger senior management decision on study funding and timeline.  
4. **Risk‑management conclusion indicating unacceptable residual risk** – stop submission, redesign risk controls, then re‑assess.  

---

## 6. Citation Summary

| Reference type | Citation used |
|----------------|---------------|
| Framework – MDR article/annex | Art. 51, Art. 52 (para. 3‑7), Annex VIII, Annex IX, Annex X, Annex XI, Annex II, Annex IV, Annex XIV Part A/B, Art. 61, Art. 83‑86, Art. 19, Art. 33‑39 |
| Framework – Standards (confirmed editions) | ISO 14971:2019; ISO 10993‑1:2018; IEC 62366‑1:2020; IEC 60601‑2‑54 (X‑ray equipment); IEC 62304:2006+A1:2015 |
| Instance identifier from source | “의료기기법 §31” – Korean Medical Device Act article cited in the source (needs separate verification, not EU). |
| No other specific identifiers (e.g., case numbers) appear in the provided excerpts. |

*All citations comply with the rule that framework references are stated as facts; the single Korean legal reference is flagged for separate verification.*

---

## 7. Peer‑Review Prompt  

> *Colleague, please review the assumptions made above:*
> - Are we correctly interpreting the “self‑classification” process given the lack of device‑specific data?  
> - Have any EU‑specific evidence requirements been omitted (e.g., software classification nuances under Rule 11)?  
> - Does the list of missing information align with what you would request from a product team at this stage?  
> - Are there any jurisdictional gaps (e.g., interaction with Korean UDI portal) that need explicit handling before EU submission?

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

> (미세 관찰) 'Art. 33-39' UDI/EUDAMED 인용 범위 — UDI=Art. 27-28·기기등록=Art. 29(EUDAMED=Art. 33) 정밀 표기 권장. 분류 미확정 정직 판단·PSUR(IIa ≤2년·IIb/III 연간) 정확·한국 법령(의료기기법 §31) EU 외 플래그 처리 우수

**Source Excerpts**

1. Chunk `1024305232637496780`

> 요 多) | CEP + CER (Article 61, MDR Annex XIV) | | UDI | UDI 포털 (udiportal.mfds.go.kr) | GUDID (accessgudid.nlm.nih.gov) | EUDAMED UDI/DEV | | 시판 후 감시 | 이상사례 보고 (의료기기법 §31) | MDR 21 CFR 803 + MedWatch | Vigilance (MDR Art.87), PSUR | | Authorized Rep. | 수입자 (국내 수입업허가자) | US Agent (510(k) 면제 외) | Authorized Representative (Art.11) | | 수수료 | 품목별 허가 수수료 | MDUFA IV 수수료 (FY2026: $27,720~$440,867) | NB 계약 기반 (€10,000~€100,000+) |

2. Chunk `1026819504541667541`

> ### 3.1 분류 원칙 (Article 51 + Annex VIII) - 제조사가 직접 분류 책임 부담 (자가 분류) - Annex VIII 22개 규칙 순차 적용 → 해당하는 가장 높은 등급 적용 - 의심 시 관할 CA(Competent Authority) 또는 MDCG Manual on Borderline and Classification 참조 - 최신판: 2023-09 개정 (Manual v2.1.1)

### kb-eval-20261202-it01-ra_eu-003

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_eu-003", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "ce795a65ea57a36a", "source": "github:holee9/MD-process/01_법규_규제/04_유럽_MDR/EU_AI_Act_MDR_중첩적용_매핑.md", "source_hash": "83b51bd7f4800e3ee57c5a56cd9fa2ffbc9c9ae0c8700841a5917695f1dbea33"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `ce795a65ea57a36a`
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

> **Regulatory Draft – AI‑Enabled Medical Device (SaMD)**  
*Focus: MDR classification & conformity assessment route; evidence matrix; open gaps; risk‑control summary; escalation triggers.*

---

### 1. Preliminary Device Description (to be completed by the manufacturer)

| Item | Required content |
|------|------------------|
| **Intended medical purpose** (diagnosis, monitoring or therapy) | Precise clinical indication, target patient group, intended users (health‑care professional vs lay person). |
| **Device description** – hardware/software architecture, AI/ML algorithm type, training‑data sources, update policy. |
| **Risk class claim** (e.g., Class IIa) with justification (see §2 below). |
| **Regulatory status** – any existing CE mark or other market authorisations. |
| **Labeling & IFU** – draft labeling in line with Annex I §23. |

*These items are the basis for the classification reasoning and the technical‑documentation chapters of Annex II.*

---

### 2. Classification & Conformity‑Assessment Route  

1. **MDR applicability** – The product falls under MDR because it is a medical device (Annex I, Section A point 11). *Source [1]*.  
2. **AI Act high‑risk determination** – All AI‑enabled devices that are also medical devices are “high‑risk AI systems” under Art. 6(1) of the AI Regulation (Regulation (EU) 2026/1744). *Source [1]*.  
3. **MDR class** –  
   - If the SaMD is **non‑sterile, non‑measuring and not a reusable surgical instrument**, the MDR class follows the usual rules (Annex VIII). Most AI‑SaMD with Class IIa or higher will be classified as **Class IIa/IIb/III** depending on the impact of the diagnostic/therapeutic decision (Rule 10 / Rule 11 guidance).  
   - If the device is **sterile, has a measuring function or is a reusable surgical instrument**, NB involvement is mandatory (Class Is/Im/Ir) and Art. 6(1) applies as well. *Source [1]*.  

4. **Conformity‑assessment route** –  
   - **Class IIa**: Art. 52(6) → **Annex IX** (QMS + technical‑documentation assessment of one representative device). NB involvement required.  
   - **Class IIb / III**: Art. 52(4) or Art. 52(3) → **Annex IX** (full QMS & technical‑documentation assessment) *or* **Annex X + Annex XI** (type‑examination + production conformity verification). NB involvement required.  

5. **EU Database registration** – Obligatory under Art. 49 of the AI Regulation (registration of high‑risk AI systems in the EU database). *Source [1]*.

---

### 3. Evidence Required for NB Submission  

| Technical File Section (Annex II §6) | Evidence needed | Regulatory reference |
|--------------------------------------|----------------|----------------------|
| **3. Device description & specifications** | Full UI/UX screenshots, software architecture diagram, algorithm description, data‑set provenance, version control. | Annex I §§1‑9; AI Act Chapter III (data governance). |
| **4. Design and manufacturing information** | Development lifecycle records, IEC 62304 compliance proof, change‑control procedures. | ISO 14971:2019 (risk management), IEC 62304 (software life‑cycle). |
| **5. General Safety & Performance Requirements (GSPR)** | Mapping of each GSPR to evidence (clinical data, bench testing, cybersecurity assessment, AI transparency). | Annex I §§1‑23 (esp. §3 risk‑management, §16 radiation if applicable, §17 software). |
| **6.1 Clinical Evaluation** | **Clinical Evaluation Report (CER)** – systematic literature review, clinical performance study, post‑market clinical follow‑up data. *Annex XIV Part A; Art. 61.* |
| **6.2 Post‑Market Clinical Follow‑up (PMCF)** | PMCF plan & interim/final reports covering AI‑specific monitoring (data drift, performance over time). *Annex XIV Part B.* |
| **6.3 Risk Management File** | Full RMF per ISO 14971 with AI‑risk mitigations (bias detection, human‑in‑the‑loop safeguards). *Annex I §3; Art. 10(9) QMS requirement.* |
| **6.4 Usability Engineering** | IEC 62366‑1 usability study results, especially for lay‑person use if applicable (§22). |
| **6.5 Cybersecurity & Data Protection** | IEC 82304‑1 or IEC 62443 evidence; GDPR compliance statement (privacy impact assessment). |
| **6.6 AI‑Regulation Specific Dossiers** | Documentation of training data quality, documentation of foreseeable risks of mis‑classification, conformity to AI Act transparency obligations (e.g., information to user, log‑keeping). |
| **6.7 EU DB Registration Confirmation** | Proof of entry in the European AI database (registration number). *Art. 49 AI Regulation.* |

---

### 4. Identified Missing Information (to be supplied before NB audit)

| Gap | Why it matters | Suggested source / action |
|-----|----------------|--------------------------|
| **Exact intended use statement** and **clinical indication** | Drives classification & clinical‑evaluation scope. | Draft from product development team; align with MDR Rule 10/11 interpretation. |
| **Classification justification (Rule 10 or 11)** | Needed for Annex II §1‑3 and NB review. | Perform rule‑by‑rule analysis, document decision tree. |
| **Training‑data provenance & bias mitigation plan** | AI Act high‑risk compliance; supports GSPR §5 and §16. | Compile dataset sheets, statistical analysis, ethical review. |
| **Post‑market surveillance (PMS) plan** – including AI‑specific monitoring (model drift). | Required by Art. 84 (PMS plan) & Art. 86 (PSUR for Class IIa/IIb/III). | Draft PMS plan per MDCG 2020‑6 guidance, include AI metrics. |
| **EU database registration evidence** (certificate or registration number). | Mandatory under Art. 49 AI Regulation. | Register in the EU AI DB; obtain confirmation before submission. |
| **Labeling & IFU draft reflecting AI transparency obligations** (e.g., user information on algorithm limitations). | Annex I §23; AI Act Chapter III. | Prepare label/IFU, run readability test with target users. |
| **Confirm whether device falls under any “sterile / measuring / reusable surgical” sub‑category** (Class Is/Im/Ir). | Determines NB scope and whether Art. 6(1) applies via MDCG 2025‑6/AIB 2025‑1 Table 1. *Source [1]*. | Verify manufacturing process; if yes, provide sterilisation validation evidence. |

*Each missing item should be flagged in the Technical Documentation as “to be supplied” and tracked in a document‑control register.*

---

### 5. Risk‑Control Summary (high‑level)

| Hazard | Likelihood / Severity (ISO 14971) | Existing Controls | Additional AI‑specific Controls |
|--------|-----------------------------------|-------------------|---------------------------------|
| **Incorrect diagnostic output** (algorithmic error) | Medium / High | Clinical validation study, redundancy with clinician review. | Real‑time performance monitoring; alert thresholds; periodic re‑training with validated data sets. |
| **Data bias leading to systematic mis‑diagnosis** | Low / High | Dataset diversity analysis during development. | Ongoing bias audit (quarterly); transparent reporting in IFU; exclusion criteria documented. |
| **Model drift after software update** | Medium / Medium | Version control, change‑management process. | Automated post‑deployment performance checks; rollback procedure; PMCF data feeding into drift detection. |
| **Cyber‑attack compromising algorithm integrity** | Low / High | Network segmentation, encryption of model files. | Regular penetration testing (annual); IEC 82304‑1 compliance; incident‑response plan integrated in PMS. |
| **User misunderstanding of AI limitations** | Medium / Medium | Training material, labeling per Annex I §23. | Mandatory training modules for HCPs; user‑feedback loop to capture misunderstandings. |

All controls must be mapped to the relevant GSPR (e.g., §5 risk control, §16 radiation if applicable, §22 lay‑person use) and recorded in the RMF.

---

### 6. Human‑Escalation Triggers  

| Situation | Action & Responsible Role |
|-----------|----------------------------|
| **Classification uncertainty** (e.g., could be Class IIb based on decision impact) | Pause dossier; senior regulatory lead to seek NB pre‑assessment opinion; update classification justification. |
| **Insufficient clinical evidence for high‑risk claim** | Halt submission; Clinical Affairs to design/execute additional clinical investigation or post‑market study; update CER. |
| **AI Act compliance gaps (missing data‑governance docs, AI transparency statements)** | QA/Risk Manager to trigger “Compliance Gap” workflow; legal counsel to verify AI Regulation applicability; remediate before NB audit. |
| **EU AI Database registration not confirmed** | Project manager to submit registration immediately; if rejected, suspend market launch until resolved. |
| **PMS/PMCF data indicating performance degradation** | Safety officer to issue field safety notice (FSCA) per Art. 87; initiate corrective action plan and update PSUR (Art. 86). |
| **Significant software change (new algorithm version)** | Trigger post‑change conformity assessment per Annex IX §2; reassess clinical evaluation & PMCF scope before CE mark renewal. |

Each trigger should be logged in the project’s risk‑based decision matrix and reported to senior management.

---

### 7. Peer‑Review Prompt  

> **RA Peer, please review:**  
> 1. Are the classification assumptions (Class IIa vs IIb) justified given only the high‑level AI description?  
> 2. Does the evidence matrix capture all AI‑Act Chapter III obligations, or are additional annexes (e.g., Annex III of the AI Regulation) missing?  
> 3. Are there any jurisdictional gaps – for example, pending European Commission guidance on “AI‑enabled medical devices” that could affect the PMS plan cadence?  
> 4. Have we correctly linked the MDR route to the NB involvement required for high‑risk AI systems (Art. 6(1) & MDCG 2025‑6/AIB 2025‑1 Table 1)?  

Please challenge any assumptions, suggest missing documentation items, or flag regulatory updates that may impact this dossier.

--- 

*End of draft.*

**Citation Lint (C1/C3 — 구조적 인용 오류 자동 감지)**

- ⚠️ Art. 52(3) is inconsistent with the device class on this line (Class IIb (52(4); 52(5) implantable derogations)) — verify the paragraph against MDR Art. 52. (`Art. 52(3)`)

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

> AI Act(Reg. 2026/1744)·MDCG 2025-6/AIB 2025-1·Art. 49 EU DB 등록 전부 소스 기반(11-20 무죄 판정 계열 유지). C3 린트 1건(Art.52 표 셀 52(3))은 기존 오탐 계열 — IIb/III 병기 라인의 압축 표기로 판단 오류 아님

**Source Excerpts**

1. Chunk `1013595113860735371`

> ### 2.1 High-risk AI 분류 판단 절차 ``` 1. 제품이 EU 조화법령(**Annex I**, Section A point 11 = Reg. (EU) 2017/745 MDR) 대상인가? ├─ Yes: MDR/IVDR 등재 확인 │ └─ 제3자 적합성평가(NB) 필요한 Class? │ ├─ Class IIa/IIb/III → High-risk AI system (Art. 6(1)) │ └─ Class I (non-sterile·non-measuring·비재사용 수술기구, self-cert) → Art.6(1) 비해당 (단, Annex III 별도 확인) │ ※ Class Is/Im/Ir(멸균·측정·재사용 수술기구)은 NB 관여 → **Art.6(1) 해당** (MDCG 2025-6/AIB 2025-1 Q2·Table 1) └─ No: Annex III 별도 해당 여부 확인 2. High-risk 확정 시 ├─ AI Act Chapter III 전체 요건 적용 ├─ 적합성평가 경로: MDR 경로에 AI Act 요건 통합 └─ EU DB 등록 의무 (Art. 49) ``` **판정 기준**: 대부분의 Class IIa 이상 AI SaMD는 NB 관여가 필요하므로 High-risk 분류 가능성이 높다.

2. Chunk `1015646396132986584`

> lan for AI-Enabled Device Software Functions (Final; 2025-08-18 현재 본; Docket FDA-2022-D-2628; original final issued December 2024)"으로 갱신. 범위를 ML→**AI-enabled device software functions 전반**으로 보정. FDA Guidance 페이지(2025-08-18 current)로 직접 재확인. 사내 SOP-AIGOV-001 v0.3 "FDA PCCP Guidance 2024" 표기와 정합 회복 | | v0.9 | 2026-09-11 | **P0 사실성 정정 (audit #1041)** — Regulation (EU) 2026/1744(Digital Omnibus on AI, 채택 2026-07-08 / OJ 2026-07-24 / 발효 2026-07-27, CELEX 32026R1744) 확정 반영. §3 일정표에 발효일·Annex III 2027-12-02·Annex I 2028-08-02 행 신설, '잠정 합의 시·예상·미완료' 조건부 표현 전량 제거. §12.2 시나리오 (A)/(B) 분기를 (A) 확정으로 종결하고 (B) 트랙 삭제, 기준일을 2028-08-02로 재설정. §12 D-36 D-day·...

### kb-eval-20261202-it01-ra_eu-004

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_eu-004", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "a546122b4c8939e3", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_DoC_양식_작성지침.md", "source_hash": "9432073e1a6f2ab2c1e92f11a1b1f4613cef136ade7183212d18a66cedaca592"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `a546122b4c8939e3`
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

> **Regulatory Draft – Device Classification & Conformity‑Assessment Planning**

---

### 1. Current document base
| Source | Content relevant to the EU Declaration of Conformity (DoC) |
|--------|-----------------------------------------------------------|
| Excerpt [2] | Provides a **blank DoC template** (EU DECLARATION OF CONFORMITY – Regulation (EU) 2017/745, Annex IV). The template lists mandatory fields such as Manufacturer name, SRN, Authorized Representative, Basic UDI‑DI, Product Identification (name, model, intended use), and signature block. |

*No other device‑specific excerpts are supplied.*

---

### 2. Immediate gaps that prevent a classification decision  

| Missing Item | Why it is required | Where the gap appears in the source |
|--------------|-------------------|------------------------------------|
| **Intended use / indication** (clear, concise statement) | Determines which **Annex VIII rule(s)** apply and therefore the device class. | Placeholder “Intended use : [의도된 사용 목적 — 간략 기재]” in DoC template – *no value supplied*. |
| **Device description & principle of operation** (e.g., active, measuring, invasive, software‑as‑a‑device) | Needed to map the device to a specific classification rule (Rule 9–17). | Not present in the excerpt. |
| **Risk class‑determining characteristics** (e.g., duration of contact, invasiveness, energy source) | Required for applying Annex VIII rules and for selecting the correct conformity‑assessment route (Art. 52). | Not present. |
| **Basic UDI‑DI** (mandatory for devices placed on the market after 26 May 2022) | Must be entered in the DoC (Annex IV) and registered in EUDAMED (Art. 33–39). | Placeholder “Basic UDI‑DI — Annex VI Part C 기준” – *no value supplied*. |
| **EUDAMED SRN** (single registration number) | Required on the DoC (Annex IV) and for linking all post‑market data. | Placeholder “[EUDAMED SRN — 미취득 시 공백]”. |
| **Manufacturer/Authorized Representative details (full legal name, address)** | Needed for Art. 19 DoC content and for identification in EUDAMED. | Template fields are present but empty. |
| **Signature block with qualified person** | Confirms the “sole responsibility” statement (Annex IV §3). | Present as a template only; no signatory identified. |

*All of the above must be populated before any classification or conformity‑assessment route can be definitively assigned.*

---

### 3. Classification & Conformity‑Assessment Pathway – Decision Logic  

| Step | Action | Regulatory reference |
|------|--------|----------------------|
| **3.1** | Obtain a complete *Intended Use* statement and full device description. | Annex VIII (classification rules). |
| **3.2** | Map the device characteristics to the appropriate rule(s) (e.g., Rule 9, 10, 11, 17). | Annex VIII – read the specific rule number that fits the device. |
| **3.3** | Determine the **device class** (I, Is/Im/Ir, IIa, IIb, III). | Article 52(3‑7) MDR 2017/745 – class‑to‑route matrix (see internal knowledge base). |
| **3.4** | Choose the conformity‑assessment route based on the class: <br>• Class I (non‑sterile, non‑measuring): Self‑declaration under Art. 52(7) (technical documentation + DoC – Annex II/III & IV).<br>• Class Is/Im/Ir: Annex IX (QMS) **or** Annex XI Part A (sterility/measuring scope).<br>• Class IIa: Annex IX (full QMS + technical‑doc assessment of one representative device) **or** Annex II + III with Annex XI §10.<br>• Class IIb: Annex IX (assessment of a representative device per generic group) **or** Annex X + XI.<br>• Class III: Annex IX (full assessment) **or** Annex X + XI. | Article 52 & corresponding annexes (Annex IX, X, XI). |
| **3.5** | Prepare the required *technical documentation* (TD) sections 1‑6 as per Annex II, inserting the populated DoC (Annex IV) once classification is finalised. | Annex II §§1‑6; Annex IV (DoC content). |
| **3.6** | Conduct a **clinical evaluation** (CER) according to Annex XIV Part A and keep it up‑to‑date (Art. 61). | Annex XIV Part A; Art. 61. |
| **3.7** | If class IIa/IIb/III, develop a **PMCF plan & report** (Annex XIV Part B) and integrate its outcomes into the PMS system. | Annex XIV Part B. |
| **3.8** | Implement a **Post‑Market Surveillance (PMS) system** and produce the appropriate periodic safety update: PSUR for IIa/IIb/III (Art. 86) or PMS report for I (Art. 85). | Art. 83‑86. |
| **3.9** | Construct a **Risk Management File (RMF)** in line with ISO 14971:2019 and Annex I §3 (risk‑management system). | Annex I Chapter I §§1‑9, especially §3; ISO 14971 (2019). |

*Only after steps 3.1–3.4 can the final route be locked in.*

---

### 4. Evidence Package Required for NB Review  

| Evidence Item | Reason & Regulatory Basis |
|---------------|----------------------------|
| **Completed DoC (Annex IV)** with Manufacturer, SRN, UDI‑DI, product name/model, intended use, and qualified signature. | Annex IV – mandatory content of the EU Declaration of Conformity. |
| **Technical Documentation (TD) – Annex II §§1‑6** (device description, labeling, design & manufacturing processes, GSPR compliance, benefit–risk analysis, verification & validation). | Annex II – structure of TD; GSRP fulfilment required for NB assessment. |
| **Classification justification** (rule(s) applied, excerpts from Annex VIII). | Annex VIII – classification rules must be documented and justified. |
| **Risk Management File** (risk analysis, evaluation, control measures, residual risk report). | Annex I §3; ISO 14971 (2019). |
| **Clinical Evaluation Report (CER)** (state‑of‑the‑art literature review, clinical data, conclusion). | Annex XIV Part A; Art. 61 – CER must be kept current. |
| **PMCF plan & interim report** (for IIa/IIb/III). | Annex XIV Part B – PMCF required for higher‑risk classes. |
| **PMS Plan + PSUR or PMS Report** (depending on class). | Art. 84 (plan), Art. 85 (Class I report), Art. 86 (PSUR for IIa/IIb/III). |
| **UDI‑DI registration in EUDAMED** (including SRN). | Articles 33‑39 – EUDAMED obligations. |
| **Declaration of conformity signature** (qualified person, e.g., CEO or QA Director). | Annex IV §3 – “sole responsibility” statement must be signed by a qualified individual. |

*All documents must be version‑controlled and referenced in the TD.*

---

### 5. Risk Controls – High‑Level Outline (to be detailed in RMF)

1. **Hazard identification** based on device function (e.g., electrical, mechanical, radiation if applicable).  
2. **Risk evaluation** using ISO 14971 methodology (probability × severity).  
3. **Control measures**: design safeguards, protective circuitry, user‑interface warnings, labeling per Annex I §23, sterility/biocompatibility tests where applicable (§19‑20).  
4. **Residual risk assessment** – must demonstrate that benefits outweigh remaining risks (Annex I §8).  

*Exact controls cannot be finalised until the device’s intended use and classification are known.*

---

### 6. Human‑Escalation Triggers

| Trigger | Action Required |
|--------|-----------------|
| **Insufficient data to complete DoC** (e.g., missing Intended Use, UDI‑DI, SRN) | Escalate to the Manufacturer’s Regulatory Lead for immediate provision of the missing fields; flag as *critical* in the project tracker. |
| **Classification ambiguous after rule mapping** | Request a technical meeting with product development and clinical affairs to clarify device function; senior RA manager must approve the final class decision before NB submission. |
| **Clinical evidence gap (no comparable devices, insufficient clinical data)** | Initiate a Clinical Investigation plan (Annex XIV Part B) or seek expert opinion; senior RA sign‑off required prior to start of investigation. |
| **Risk Management File not aligned with Annex I §3** | Pause the technical file finalisation and involve the Quality Manager for RMF review; document the deviation and obtain corrective action plan approval. |
| **EUDAMED SRN/UDI‑DI unavailable (e.g., registration pending)** | Suspend DoC completion until EUDAMED entry is confirmed; notify Project Management of timeline impact. |
| **NB requests additional evidence after initial submission** | Open a change request, allocate resources for data generation, and obtain senior RA approval before resubmission. |

---

### 7. Summary Judgment

- **Current status:** The supplied material only contains a *blank EU Declaration of Conformity template* (Annex IV). No substantive device information is available; therefore the classification and associated conformity‑assessment route **cannot be determined at this stage**.
- **Next step:** Collect the missing product data (intended use, description, UDI‑DI, SRN, manufacturer details) and perform a rule‑based classification per Annex VIII. Once class is known, follow the decision logic in Section 3 to select the appropriate MDR route and assemble the evidence package listed in Section 4.
- **Escalation:** Should any of the gaps in Section 2 remain unresolved after two business days, trigger the human‑escalation actions outlined in Section 6.

---

#### Peer Review Prompt
> @RA‑Peer: Please review the assumptions made about the required documentation and the classification decision flow. Verify that all cited regulatory references (Annex IV, Annex II, Annex VIII, Article 52, Art. 61‑86, ISO 14971 2019) are applied correctly, and flag any jurisdiction‑specific nuances (e.g., UDI‑DI timing, SRN generation) that may affect the timeline or evidence needs.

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

> DoC 템플릿 필드(SRN·Basic UDI-DI·대리인) 소스 첩착, 미확정 정직 판단, Art. 85(Class I 보고)/86(PSUR) 분할 정확. (관찰) 'Basic UDI-DI 의무 시점 26 May 2022' 날짜 정밀도 — 경미

**Source Excerpts**

1. Chunk `1085205256397640486`

> 8. SIGNATURE Place, date : [도시], [YYYY-MM-DD] Name : [서명자 이름] Function : [직함 — 예: CEO, QA Director] Signature : ___________________________ For and on behalf of [회사명] ───────────────────────────────────────────── ``` ---

2. Chunk `1141859994065237405`

> ## 4. DoC 양식 (빈 템플릿) ``` EU DECLARATION OF CONFORMITY (Regulation (EU) 2017/745 on Medical Devices — Annex IV) ───────────────────────────────────────────── 1. MANUFACTURER Company name : [회사명] SRN : [EUDAMED SRN — 미취득 시 공백] Address : [등록 사업장 주소] Authorised Representative: [EU 대리인명 및 주소 — 역외 제조사 해당 시] 2. SOLE RESPONSIBILITY STATEMENT This EU Declaration of Conformity is issued under the sole responsibility of the manufacturer named above. 3. BASIC UDI-DI [Basic UDI-DI — Annex VI Part C 기준] 4. PRODUCT IDENTIFICATION Product name : [제품명] Trade name : [상품명] Model / Cat.# : [모델 번호 / 카탈로그 번호] Intended use : [의도된 사용 목적 — 간략 기재] Photograph : [첨부...

### kb-eval-20261202-it01-ra_eu-005

<!-- kb_eval_case {"agent": "ra_eu", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_eu-005", "iteration": 1, "matched_keywords": ["MDR"], "profile_id": "ra-eu", "scenario_id": "aad215cb0c808330", "source": "github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexII_Technical_Documentation_Template.md", "source_hash": "d4de24b69463ef4cb88bca0ca127e22d1e0fc81e768639ad038739bfabaa4731"} -->

- Agent: `ra_eu` / Theo (EU)
- Scenario: `aad215cb0c808330`
- Source: `github:holee9/ra-project/01_규제지식베이스/유럽_CE_MDR/MDR_2017_745/MDR_AnnexII_Technical_Documentation_Template.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EC%9C%A0%EB%9F%BD_CE_MDR/MDR_2017_745/MDR_AnnexII_Technical_Documentation_Template.md)
- Source hash: `d4de24b69463ef4cb88bca0ca127e22d1e0fc81e768639ad038739bfabaa4731`
- Focus: MDR classification and conformity route
- Matched keywords: MDR

**Source Summary**

- 문서 요약: `MDR_AnnexII_Technical_Documentation_Template.md`는 EU MDR classification, conformity route, technical documentation 또는 MDR 운영 요구사항 문서입니다.
- 현재 excerpt 핵심: | 섹션 | MDR Annex II | FDA Design History File (21 CFR 820 / QMSR 2024) | MFDS 기술문서 (의료기기법 시행규칙 별표 3) | |---|---|---|---| | 제품 설명 | §1 Device Description | Design Output, Device Description (DHF) | 제1장 사용목적·작용원리 | | 라벨·IFU | §2 Labeling | Device Labeling (21 CFR 801; eSTAR §6) | 제3장 표시기재 | | 설계·제조 | §3 Design & Manufacturing | Design History File (§7.3 QMS...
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

> **Regulatory Draft – MDR Classification & Conformity‑assessment Route**

---

### 1 Device Overview (to be completed by the manufacturer)

| Item | Required Content |
|------|------------------|
| **Trade name / model** | Exact commercial designation. |
| **Intended purpose / indication** | Full description of the clinical problem addressed, target patient population, and any contraindications. |
| **Mode(s) of action** | Physical, chemical, biological, or software functions that achieve the intended purpose (e.g., “provides continuous glucose monitoring by optical spectroscopy”). |
| **Manufacturer details** | Legal name, EU address, contact for post‑market surveillance. |
| **Regulatory status in other jurisdictions** *(optional)* | FDA 510(k) number, MFDS notice, etc. – only if already available. |

*Missing information →* classification cannot be finalised; see Section 2.

---

### 2 Preliminary Classification (MDR Annex VIII)

| Step | Evidence needed | Likely outcome (subject to missing data) |
|------|----------------|-------------------------------------------|
| **Identify applicable rule** – compare intended use & mode of action with the 22 classification rules. | • Intended purpose statement<br>• Description of energy/mechanism applied to patient<br>• Whether device is invasive, active, measuring, or has a software component | *If* the device is an **active non‑implantable therapeutic** (e.g., delivers energy for treatment) → **Rule 9 → Class IIa / IIb** (energy‑hazard level determines IIb). <br>*If* it is an **active diagnostic/monitoring** system (e.g., real‑time physiological monitoring) → **Rule 10 → Class IIa / IIb** (vital sign impact may push to IIb).<br>*If* it is a **software‑only** decision‑support tool → **Rule 11 → Class IIa – IIb – III** depending on risk of erroneous decisions. |
| **Confirm no higher‑risk criteria apply** (implantable, sterility, measuring, reusable surgical instrument) | • Sterilisation claim?<br>• Measuring function?<br>• Reusable surgical instrument? | Adjust class accordingly (e.g., a sterile Class Is device would be covered by Art 52(7) with NB involvement limited to the sterile aspect). |

*Action*: Populate the “Intended purpose” and “Mode of action” fields. Until these are supplied, **classification remains *undetermined***.

---

### 3 Conformity‑assessment Route (Art. 52 & MDR Annexes)

| Determined Class | Primary route (per Art. 52) | NB involvement required? |
|------------------|-----------------------------|--------------------------|
| **Class I (non‑sterile, non‑measuring, non‑reusable)** | Art. 52(7): self‑declaration – compile technical documentation (Annex II §§1‑6) + EU Declaration of Conformity (Art. 19 & Annex IV). | No |
| **Class Is / Im / Ir** | Art. 52(7): limited NB review of sterile/measuring/reusable aspects (Annex IX Chapters I & III or Annex XI Part A). | Yes – limited scope |
| **Class IIa** | Art. 52(6): **Annex IX** – QMS + assessment of technical documentation for one representative device per generic group *or* Annex II + III + Annex XI §10 (production conformity verification). | Yes |
| **Class IIb** | Art. 52(4): **Annex IX** – QMS + technical‑documentation assessment of a representative device per generic group (every implantable individually) *or* **Annex X + XI** (type‑examination & production verification). | Yes |
| **Class III** | Art. 52(3): **Annex IX** – full QMS + technical‑documentation assessment *or* **Annex X + XI**. | Yes |

*Note*: The exact route will be locked once the class (Section 2) is finalised.

---

### 4 Technical Documentation Requirements (MDR Annex II)

| Annex II § | Content | Evidence to be generated |
|------------|---------|---------------------------|
| **§1** – Device Description | Complete description, variants, accessories, intended purpose. | Manufacturer’s product specification, intended‑use statement. |
| **§2** – Labeling & IFU | Labels, instructions for use, symbols (Annex I §23). | Copies of label artwork, IFU in required languages. |
| **§3** – Design & Manufacturing Information | Materials, manufacturing processes, product traceability. | Process flow charts, material certificates, batch records. |
| **§4** – General Safety & Performance Requirements Checklist | Mapping each of the 23 GSPRs to evidence (Annex I). | Compliance matrix linking test data, risk analysis, standards. |
| **§5** – Risk Management | Risk management file per ISO 14971:2019 (§3‑9 of Annex I). | Risk analysis, risk evaluation, residual risk justification. |
| **§6** – Verification & Validation | V&V plan and reports (including software verification if applicable). | Test protocols, bench‑test results, clinical validation data. |

*Missing items*: Any of the above that cannot be supplied must be flagged for immediate action.

---

### 5 Clinical Evidence (MDR Annex XIV)

| Component | Required Documents | Frequency / Update |
|-----------|--------------------|---------------------|
| **Part A – Clinical Evaluation Report (CER)** | Systematic literature review, state‑of‑the‑art analysis, clinical data (pre‑market studies, post‑market data), benefit‑risk conclusion. | Keep current under Art. 61; update when new evidence emerges or at least every 2 years for Class IIa/IIb (annual for Class III). |
| **Part B – PMCF Plan & Report** | Planned post‑market clinical follow‑up activities, methodology, timelines, and final evaluation report. | PMCF plan approved before first device placed on the market; updates per Art. 84‑86. |

*Missing*: Clinical data set (e.g., pilot study results). If none exist, a **clinical investigation** must be planned under Annex XV.

---

### 6 Post‑Market Surveillance (PMS)

| Article | Artifact | Key Elements |
|---------|----------|--------------|
| **Art. 83** – PMS system | Documented QMS process for continuous surveillance. |
| **Art. 84** – PMS plan | Planned activities, data sources, responsibilities. |
| **Art. 85** – PMS report (Class I) | Summary of findings, corrective actions. |
| **Art. 86** – Periodic Safety Update Report (PSUR) (Classes IIa‑III) | • Benefit–risk conclusions<br>• Main PMCF findings<br>• Sales volume & user population (annual for Class IIb/III; ≤2 yr for Class IIa). |

*Missing*: PMS plan and PSUR schedule – required once class is fixed.

---

### 7 Risk Controls (GSPR §3‑9, Annex I)

| Requirement | Typical control measures |
|-------------|---------------------------|
| **§3** – Risk management system | ISO 14971:2019 compliant RMF; documented risk analysis, evaluation, and mitigation. |
| **§4** – Risk control measures | Design safeguards, protective labeling, alarms, interlocks, software safety functions. |
| **§5** – Use‑error analysis | Human factors engineering (IEC 62366‑1:2020), usability test results. |
| **§6‑8** – Lifetime, transport, storage | Specified shelf life, packaging integrity testing, transport validation. |
| **§9** – Benefit–risk assessment | Integrated in CER and RMF; documented conclusion that residual risks are outweighed by benefits. |

*Missing*: Formal risk analysis file; usability test report if device is intended for lay‑person use.

---

### 8 Evidence Gaps & Immediate Actions

| Gap | Impact on submission | Required action |
|-----|----------------------|-----------------|
| **Intended purpose / mode of action** | Prevents rule selection → class undetermined. | Obtain a finalized “Indications for Use” document from the product team. |
| **Clinical data (pre‑market)** | No CER can be compiled; may require clinical investigation. | Determine whether existing literature or device‑specific studies are available; if not, draft a clinical investigation plan per Annex XV. |
| **Risk Management File** | GSPR §3 cannot be demonstrated → NB will request. | Compile risk analysis, risk control measures, and residual‑risk evaluation according to ISO 14971:2019. |
> *Human escalation trigger*: If any of the above items remain incomplete after 5 working days from issuance of this draft, the project lead must pause the conformity‑assessment timeline and flag the case for senior RA review.

---

### 9 Key Citations (framework references)

| Reference | Relevance |
|-----------|----------|
| **Annex II §§1‑6** – Technical documentation structure (Section 4). |
| **Art. 61** – Keeping the CER up‑to‑date. |
| **Art. 52(3)–(7)** – Mapping class to conformity‑assessment route. |
| **Annex IX** – QMS + technical‑documentation assessment (primary NB route for Classes IIa‑III). |
| **Annex X + XI** – Type‑examination & production verification (alternative route for IIb/III). |
| **Art. 83–86** – PMS system, plan, report, and PSUR requirements. |
| **ISO 14971:2019** – Risk management standard (risk controls). |
| **IEC 62366‑1:2020** – Usability engineering (use‑error analysis). |

*No instance identifiers (e.g., 510(k) numbers, MFDS notices) appear in the source excerpts; therefore none are listed.*

---

### 10 Human‑Escalation Triggers

| Trigger | Who to notify | Deadline |
|---------|----------------|----------|
| **Unresolved classification** after intended‑purpose clarification request | Project Manager & Senior RA | 5 working days |
| **Absence of any clinical data** (no literature, no pilot study) | Clinical Lead & Regulatory Director | Immediate; postpone NB submission |
| **Incomplete Risk Management File** when NB audit scheduled | Quality Manager | 10 working days before audit |
| **PMS plan not drafted** by the time the technical documentation is complete | Post‑Market Surveillance Officer | Prior to final DoC signing |

---

### 11 Peer‑Review Request

*@RA‑Colleague*: Please review the assumptions made about possible rule selection (Rule 9, 10, 11) given the lack of a concrete intended‑use description. Verify that the suggested documentation checklist aligns with the latest MDR Annex II layout and confirm whether any additional annexes (e.g., Annex XV for clinical investigations) should be pre‑emptively included in the project plan.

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

> 'CER 최소 2년(IIa/IIb)·연간(Class III) 갱신' 무근거 주기 단정 — MDR Art. 61(11)은 PMS 데이터 기반 필요시 갱신이며 고정 CER 주기 규정 없음(PSUR 주기와 혼동). PSUR(IIa ≤2년·IIb/III 연간)·Art. 52 매트릭스·Annex II 구조는 정확

**Source Excerpts**

1. Chunk `1018876481739455645`

> | 섹션 | MDR Annex II | FDA Design History File (21 CFR 820 / QMSR 2024) | MFDS 기술문서 (의료기기법 시행규칙 별표 3) | |---|---|---|---| | 제품 설명 | §1 Device Description | Design Output, Device Description (DHF) | 제1장 사용목적·작용원리 | | 라벨·IFU | §2 Labeling | Device Labeling (21 CFR 801; eSTAR §6) | 제3장 표시기재 | | 설계·제조 | §3 Design & Manufacturing | Design History File (§7.3 QMSR) | 제2장 구조·원재료·제조방법 | | 안전성 요구사항 | §4 GSPR Checklist | 510(k) SE comparison + Performance testing | 제4장 성능 / 제5장 안전성 | | 위험관리 | §5 Risk Management | Risk Management File (ISO 14971; not explicitly DHF) | 안전성 평가 (Risk 포함) | | 검증·유효성 확인 | §6 Verification & Validation | V&V Reports (DHF), Bi...

2. Chunk `1043015132787588014`

> ## 개요 | 항목 | 내용 | |---|---| | 법적 근거 | EU MDR 2017/745, **Annex II** (Technical Documentation) | | 적용 대상 | MDR 적용 의료기기 전 Class (I · IIa · IIb · III) | | 발효일 | 2021-05-26 (Class IIb/III full enforcement) | | 관련 Annex | Annex I (GSPR), Annex XIV (Clinical Evaluation), Annex XV (Clinical Investigation), Annex III (PMS TD) | | 언어 | 최소 영어 필수; NB 요구 언어 추가 | ---

## ra_kr

### kb-eval-20261202-it01-ra_kr-001

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_kr-001", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "314f542b9ead2250", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/MFDS_인허가_상세가이드.md", "source_hash": "07149b419276d9cb9aaa7384bb44a23db18dc48038096c40b05f09601f162365"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `314f542b9ead2250`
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

> **Regulatory Draft – 촬영실 GUI SW (2등급 · 인증 경로)**  

---

### 1️⃣ Device Synopsis  
| Item | Description (as derived from source) |
|------|----------------------------------------|
| **Product type** | Stand‑alone imaging‑room graphical user interface software (GUI) that controls or visualises radiology equipment. |
| **Grade** | **2등급** – confirmed by the MFDS “촬영실 GUI SW (2등급)” entry【2】. |
| **Primary intended use** | Not specified in source; to be defined (e.g., image display, parameter setting, workflow support). |
| **Key functional features** | - IEC 62304‑based software lifecycle management  <br> - Cybersecurity controls  <br> - Usability/human factors engineering  <br> - Optional generative AI functionality (if present) |

---

### 2️⃣ Regulatory Classification & Submission Route  

| Element | Determination | Source |
|---------|---------------|--------|
| **Regulatory grade** | **2등급** – Korean medical‑device grading system. | 【2】 |
| **Submission pathway** | **인증** (technical‑document review by MFDS‑designated 심사기관).  <br> *Optional*: Parallel “디지털의료제품법” 병용 검토 if the product is considered a digital‑medical‑product under that law. | 【2】 |
| **Applicable MFDS framework** | 의료기기법 → 시행령 → 시행규칙; relevant 고시: 「의료기기 품목 및 품목별 등급에 관한 규정」, 「의료기기 허가·신고·심사 등에 관한 규정」, 「의료기기 GMP 심사·평가 등에 관한 규정」. | 【1】 (no specific notice numbers supplied – verify separately). |

---

### 3️⃣ Required Evidence Package for 인증  

| Category | Specific Documents / Artifacts | Rationale / MFDS Expectation |
|----------|--------------------------------|------------------------------|
| **Technical Documentation** (MFDS 인증 체크리스트) | - Device description, intended use, classification justification. <br> - System architecture & flow diagrams.<br> - Software Bill of Materials. | Core submission for any 2등급 device. |
| **Software Lifecycle Evidence** | • IEC 62304‑compliant Development Plan, Verification & Validation reports, Configuration Management records. | Explicitly required (IEC 62304 cited in source)【2】. |
| **Risk Management File** | • ISO 14971‑based risk analysis (risk identification, evaluation, control measures). <br> • Updated RMF for AI‑enabled functions if applicable. | Standard Korean expectation; no specific MFDS notice listed – verify separately. |
| **Usability / Human Factors** | • IEC 62366‑1 usability engineering file (task analysis, formative/summative testing). | Implied by “사용적합성” in source【2】. |
| **Cybersecurity Documentation** | • MFDS 사이버보안 가이드라인‑aligned security architecture, vulnerability management plan, penetration test results. | Required by “사이버보안” note in source【2】; specific 고시 number not provided – verify separately. |
| **AI‑Specific Controls (if generative AI is incorporated)** | • Generative AI Guideline compliance summary.<br>• Change Management Plan covering model updates, data set provenance, explainability measures. | Mentioned as “생성형 AI 가이드라인 / 변경관리계획 활용”【2】. |
| **Korean Language Labeling & IFU** | • Product label, user manual, and safety information in Korean (per MFDS labeling rule). | General MFDF labeling requirement – no instrument number supplied. |
| **KGMP Compliance (Manufacturing)** | • KGMP certification of the software‑release environment or the development organization. | Required for any medical‑device production; no specific 고시 cited. |
| **Clinical Evaluation** | • If MFDS requires local clinical data for the functional class, a Clinical Evaluation Report (CER) using foreign CERs only if accepted under current MFDS notice (OECD MAD does *not* cover clinical data). | No explicit requirement in source – flag as “information gap”. |
| **Declaration of Conformity (DoC)** | • Declaration stating conformity to applicable Korean regulations and referenced international standards. | Standard practice for 인증. |

---

### 4️⃣ Missing / Unclear Information  

| Gap | Why it matters & what is needed |
|-----|---------------------------------|
| **Exact intended use & user environment** | Determines risk classification details, any need for local clinical evidence, and specific labeling content. |
| **Whether the product falls under “디지털의료제품법”** | If so, additional evidence (e.g., digital‑medical‑product safety assessment) may be required; clarification from the sponsor is needed. |
| **Extent of AI functionality** | Determines whether generative‑AI guidance applies and if a separate AI risk management plan is mandatory. |
| **Evidence of KGMP certification for software release** | MFDS expects manufacturing/site compliance; need certificate number or audit report. |
| **Confirmation of the applicable 고시 numbers** (e.g., “의료기기 제품·등급에 관한 규정” version) | Source lists regulation names but no notice identifiers – must be retrieved from MFDS portal for accurate citation. |
| **Local clinical data requirement** | For 2등급 devices, Korean authorities sometimes waive local trials if foreign CER is accepted; need to verify current scope (OECD MAD only covers non‑clinical GLP data). |

---

### 5️⃣ Core Risk Controls (mapped to required evidence)  

| Control | Reference Standard / MFDS Expectation |
|---------|----------------------------------------|
| **Software safety classification & mitigation** | IEC 62304 lifecycle processes; ISO 14971 risk control measures. |
| **Usability‑driven error reduction** | IEC 62366‑1 usability engineering file; formative usability testing results. |
| **Cybersecurity hardening** | MFDS 사이버보안 가이드라인 (e.g., network isolation, encryption, secure update). |
| **AI model governance** | Generative AI Guideline – data provenance, monitoring, explainability, human‑in‑the‑loop safeguards. |
| **Change Management** | Documented change control procedures, impact analysis for software updates (required by both IEC 62304 and AI guideline). |
| **Labeling & Instructions in Korean** | MFDS labeling rule – all safety information must be presented in Korean. |
| **KGMP‑based manufacturing controls** | KGMP facility certification; SOPs for software build, release, and post‑market monitoring. |

---

### 6️⃣ Human‑Escalation Triggers  

| Condition | Action & Responsible Party |
|-----------|----------------------------|
| **Unresolved classification ambiguity** (e.g., disagreement whether the product is also a “디지털의료제품”) | RA lead to request formal clarification from MFDS or legal counsel; pause submission until resolved. |
| **Missing intended‑use statement** > 5 business days after request | Escalate to Project Manager → Sponsor for immediate provision; risk of submission delay. |
| **AI functionality identified without documented generative‑AI compliance** | Immediate flag to AI/ML specialist; if no plan is provided within 3 working days, suspend certification dossier preparation. |
| **KGMP certificate not yet obtained** | Pause technical file finalisation; notify Quality Manager to expedite audit. |
| **Local clinical data required but unavailable** | Trigger discussion with Clinical Affairs to assess feasibility of foreign CER acceptance or need for Korean trial; if no path found within 2 weeks, raise to senior management. |
| **Cybersecurity assessment fails basic criteria (e.g., no vulnerability management plan)** | Immediate escalation to Information Security lead; re‑work required before dossier can be submitted. |

---

### 7️⃣ Citations  

| Item | Citation Type | Reference |
|------|---------------|-----------|
| Classification & route statement (“촬영실 GUI SW (2등급) – 경로: 인증 …”) | Instance identifier (direct excerpt) | 【2】 |
| IEC 62304 lifecycle requirement | Framework reference | IEC 62304 |
| Generative AI guideline mention | Instance identifier (excerpt) | 【2】 |
| Korean regulatory hierarchy (법률 → 시행령 → 시행규칙; 고시 names) | Framework reference (no specific notice number in source) | 【1】 – *no specific identifier found in source — verify separately* |
| Risk‑management standard requirement | Framework reference | ISO 14971 |
| Usability/사용적합성 requirement | Instance identifier (excerpt) | 【2】 |
| Cybersecurity requirement | Instance identifier (excerpt) | 【2】 |

---

### 8️⃣ Peer‑Review Prompt  

> **To a fellow RA colleague:**  
> Please review the assumptions above, especially:  
> 1. The interpretation that “촬영실 GUI SW” is definitively 2등급 without cross‑checking the official 「의료기기 품목 및 품목별 등급에 관한 규정」 list.  
> 2. The decision to treat the product as eligible for the standard 인증 route rather than requiring a 병용 검토 under the 디지털의료제품법 – are there functional criteria we have overlooked?  
> 3. Whether any MFDS 고시 (e.g., 최신 “디지털 의료기기 사이버보안 가이드라인”) imposes additional documentation that we have not captured.  
> 4. The completeness of our evidence checklist for AI‑enabled software – does the generative‑AI guideline demand model‑card style disclosures beyond a change‑management plan?  

Your feedback on any jurisdiction‑specific gaps, missing citations, or alternative risk‑control strategies is welcome.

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

> 촬영실 GUI SW=2등급 앵커값 소스 기반(등급 상향 방지 라인 정상 작동), 고시 번호 'verify separately' 정직 처리. (미세) 'MFDF' 표기 오타

**Source Excerpts**

1. Chunk `1025612737507787646`

> ### 1.1 전통 의료기기 체계 - **의료기기법** (법률) → 시행령 (대통령령) → 시행규칙 (총리령) - 식약처 고시: 「의료기기 품목 및 품목별 등급에 관한 규정」, 「의료기기 허가·신고·심사 등에 관한 규정」, 「의료기기 GMP 심사·평가 등에 관한 규정」 등 - 민원인 안내서(가이드라인) 다수

2. Chunk `39359892234270838`

> ### 10.3 촬영실 GUI SW (2등급) - 경로: 인증 (또는 디지털의료제품법 경로 병용 검토) - 핵심: IEC 62304 기반 수명주기 / 사이버보안 / 사용적합성 - AI 포함 시: 생성형 AI 가이드라인 / 변경관리계획 활용 --- 작성: 도메인 전문가 · 검토(QA11, 2026-06-09): 진입문서 현행성 재검증 — 핵심 규제사실 반영 확인. · 상태: 승인 · 일자: 2026-06-09

### kb-eval-20261202-it01-ra_kr-002

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_kr-002", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "c5c7f242f14e8d58", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/등급분류_기준/제품별_등급분류.md", "source_hash": "a047ec8b14b83d2c89134381bd3e4cd25f790016c8145d757a146226dee3d5d9"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `c5c7f242f14e8d58`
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

> **Regulatory Draft – MFDS Classification & Submission Pathway (2등급 인증)**  

---

### 1. Device Overview (as gleaned from source)

| Item | Current Status / Source |
|------|--------------------------|
| **Product type** | Medical‑software (stand‑alone) – “독립형 SW” mentioned in source [2]. |
| **Intended use** | Not specified in the excerpt; to be defined (e.g., diagnosis support, monitoring). |
| **Regulatory grade (MFDS)** | **2등급** (subject to upward review based on functional level) – cited in source [2]. |
| **Primary regulatory basis** | *의료용 소프트웨어 허가·심사 가이드라인* (Medical Software Approval & Review Guideline). |
| **Relevant newer law** | “디지털의료제품법” 시행 2025‑01‑24 – introduces a separate framework for AI/SW‑based digital medical products (source [2]). |

> **Citation note:** The guideline name and the Digital Medical Products Act are taken directly from source [2]; no specific notice or article number is provided, therefore *no identifier to verify*.

---

### 2. Determined MFDS Submission Route  

| MFDS Grade | Standard Korean pathway |
|------------|--------------------------|
| **2등급**   | **인증 (technical‑document review by an MFDS‑designated 심사기관)** – per the MFDS “의료기기 품목 및 품목별 등급에 관한 규정” (framework reference). |

> **Citation:** The classification‑to‑pathway mapping follows the standard Korean regulation (no specific article number cited in source; verify separately if needed).

---

### 3. Core Evidentiary Requirements for 2등급 인증  

| Requirement | Content | Reference / Standard |
|-------------|---------|-----------------------|
| **Technical Documentation** | Full device description, specifications, intended use, labeling, risk management file, software development lifecycle documentation, verification & validation results. | *MFDS 의료용 소프트웨어 허가·심사 가이드라인* (source [2]). |
| **Risk Management File** | Hazard analysis, risk control measures, residual risk evaluation – in accordance with ISO 14971:2019. | ISO 14971 (2019) – framework reference. |
| **Software Lifecycle Documentation** | Development plan, requirements specification, architecture, verification & validation reports per IEC 62304 2006+A1:2015. | IEC 62304 (2006+A1:2015) – framework reference. |
| **Usability/ Human Factors** | Use‑related risk analysis and usability test results per IEC 62366‑1 2015+A1:2020. | IEC 62366‑1 (2015+A1:2020). |
| **Cybersecurity** | Threat analysis, security controls, update & patch management plan – referencing IEC 81001‑5‑1 2021 (adopted by MFDS cyber‑security guidance). | IEC 81001‑5‑1 (2021) – framework reference. |
| **Performance/ Clinical Evaluation** | If the device is a diagnostic or therapeutic aid, a clinical evaluation report (CER) based on either: <br>• Local Korean clinical data *or* <br>• Accepted foreign clinical evidence (e.g., FDA 510(k) predicate, CE Mark) – only if MFDS scope revision permits (see MFDS notices on foreign CER acceptance). | No specific identifier in source; **no specific identifier found – verify separately**. |
| **Korean Labeling & IFU** | All labeling, user manuals, and safety information must be provided in Korean language, include the MFDS 품목코드 (A‑code) and comply with labeling regulations. | MFDS labeling regulation – framework reference. |
| **KGMP Certification** | Manufacturing site(s) must hold a KGMP certificate (MFDS 제28조). | KGMP requirement – framework reference. |
| **Quality Management System** | Conformance to ISO 13485:2016 is expected; MFDS may request QMS audit reports from the designated 심사기관. | ISO 13485 (2016) – framework reference. |

---

### 4. Missing Information (to be collected before dossier finalisation)

| Gap | Why it matters | Action |
|-----|----------------|--------|
| **Precise Intended Use & Indications** | Drives risk classification and clinical evidence needs. | Draft a clear Intended Use Statement; confirm with product team. |
| **Functional Specification (전압·전류·용도·적용부위·SW 역할)** | Required for classification justification (source [1] mentions “각 제품의 상세 사양… 확보”). | Collect detailed specs from engineering. |
| **Predicate Device & FDA/EU Reference** | Needed if foreign clinical evidence will be used; must be documented per source [1]. | Identify FDA 510(k) predicate or CE‑MDR device, retrieve dossier. |
| **Digital Medical Products Act (2025) Impact Assessment** | Determines whether separate digital‑product pathway applies beyond standard software guideline. | Review the act’s provisions for AI/SW; decide if supplemental submission is required. |
| **Korean Translation of All Labels/IFU** | Mandatory Korean language requirement. | Prepare Korean drafts; plan for translation verification. |
| **KGMP Certificate Copies & Manufacturing Process Flow** | Required for 인증 review. | Obtain current KGMP certificates and process maps. |
| **Post‑Market Surveillance (PMS) Plan** | MFDS requires a PMS plan for 2등급 devices. | Draft risk‑based PMS activities, define reporting schedule. |

---

### 5. Key Risk Controls to Emphasize in the Dossier

1. **Software Hazard Identification & Mitigation** – per IEC 62304 and ISO 14971.
2. **Cybersecurity Safeguards** – encryption, authentication, secure update mechanisms (IEC 81001‑5‑1).
3. **Usability Validation** – task analysis with representative users to reduce use errors.
4. **Performance Verification** – bench testing against specified functional requirements; if using foreign data, map equivalence to Korean safety expectations.
5. **Data Privacy & Personal Information Protection** – compliance with “개인정보보호법” for any patient data handling.

---

### 6. Human‑Escalation Triggers  

| Situation | Reason for Escalation | Who Should Review |
|-----------|----------------------|-------------------|
| **Unclear Classification** (e.g., functional level may push device to 3등급) | Mis‑classification leads to inappropriate submission route and potential rejection. | Senior RA Manager / Legal counsel. |
| **Digital Medical Products Act applicability** not fully understood | The 2025 act introduces separate approval tracks for AI/SW; missing this could cause non‑compliance. | Lead RA (digital‑medical‑products specialist). |
| **Foreign Clinical Evidence Acceptance Uncertain** | MFDS notice on foreign CER acceptance may have changed; reliance without verification is risky. | Regulatory Affairs Leader – to confirm current MFDS scope revision. |
| **KGMP Certificate Gaps or Manufacturing Site Changes** | Certification lapses halt certification review. | Quality Assurance / Manufacturing Lead. |
| **Korean Labeling Deficiencies** (missing mandatory warnings, Korean translation incomplete) | Label non‑conformity will be rejected at 심사기관. | Senior RA & Localization specialist. |
| **Major Risk Control Gaps Identified in Risk Management File** | Residual risk above acceptable level → need redesign or additional controls. | Risk Management Lead / Project Manager. |

---

### 7. Citations Summary  

| Item | Type | Source Detail |
|------|------|---------------|
| Classification grade (2등급) & guideline basis | Framework reference | 「디지털의료기기소프트웨어 허가·심사 가이드라인」 – source [2] |
| Digital Medical Products Act 2025‑01‑24 | Framework reference | Mentioned in source [2]; no specific notice number provided. |
| Product specification checklist (전압·전류·용도·SW 역할) | Process note | Source [1] lists as To‑Do. |
| Foreign predicate device selection (FDA database) | Process note | Source [1] – “FDA Product Classification Database 직접 조회”. |
| No specific MFDS notice or article numbers identified for any requirement | Instance identifier | **no specific identifier found in source — verify separately** |

---

### 8. Peer‑Review Prompt  

> *@RA‑Peer: Please review the assumptions made regarding (1) the applicability of the Digital Medical Products Act to this stand‑alone software, (2) whether foreign clinical evidence can be leveraged under current MFDS scope revisions, and (3) any potential classification uplift to 3등급 based on functional claims. Identify any gaps in source coverage or jurisdiction‑specific obligations that may have been overlooked.*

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

> 2등급+'상향 가능' 표기는 소스 원문 인용(11-26 결함 형태와 다름 — 무근거 상향 단정 아님). 디지털의료제품법 병용 프레이밍(11-17 SOUL 라인) 유지

**Source Excerpts**

1. Chunk `1097646391221557778`

> ## 5. 제품 전략·사양 확정 To-Do (firm 데이터 의존) - [ ] 각 제품의 상세 사양(정격관전압·관전류·용도·적용부위·SW 역할) 확보 - [ ] 식약처 품목코드(A-code) 확정 - [ ] FDA Product Classification Database 직접 조회 → Predicate Device 선정 - [ ] EU MDR Rule 10 적용 최종 판단 (Detector=IIa 영상기록 / Source=IIb 방출; SW는 Rule 11). 특히 Detector 단독 판매 건 - [ ] Notified Body 선정 (NANDO 데이터베이스 기반) - [ ] 통합 시스템 vs 개별 구성품 허가 전략 결정

2. Chunk `1112950876551682081`

> ### 3.1 국내 (MFDS) — **2등급** (보조 기능 수준에 따라 상향 가능) - **근거**: 의료용 소프트웨어 허가·심사 가이드라인, 「디지털의료기기소프트웨어 허가·심사 가이드라인」 - **2025년 신법**: 「디지털의료제품법」 2025-01-24 시행 – AI/SW 적용 디지털의료제품 별도 체계 (변경관리계획, 구성요소 성능평가 등) - **독립형 SW 사용적합성 가이드라인** 별도 적용 (독립형인 경우)

### kb-eval-20261202-it01-ra_kr-003

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_kr-003", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS", "디지털의료제품법"], "profile_id": "ra-kr", "scenario_id": "e24d0c41a36d0d52", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료제품법_하위고시_추적.md", "source_hash": "e6f3293fcf2624db7670d4d8d7e40f63a441dfc5499eb57b2e435f6392fd8e66"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `e24d0c41a36d0d52`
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

### 1. Korean Classification & Submission Route  
| Item | Determination | Source |
|------|---------------|--------|
| **Grade** | **2등급** (digital‑medical‑device software) | “P3 촬영실 GUI SW … 2등급”【2】 |
| **Primary submission pathway** | **인증** – technical‑documentation review by an MFDS‑designated 심사기관 (e.g., KTL, KTC). | Korean medical‑device law: 2등급 → 인증 (MFDS_인허가_상세가이드.md §2) |
| **Alternative / exemption possibility** | Exemption or “대체 경로” may be available under **제25조 각 호** of the 디지털의료제품법 시행규칙 (2026‑01‑23 개정). The exact sub‑clauses must be examined to confirm eligibility. | “개정 제25조 각 호 … 필요”【2】 |

**Action:** Verify whether the GUI SW meets any of the exemption criteria in **제25조 각 호**; if not, proceed with full 인증.

---

### 2. Required Evidentiary Package  

| Requirement | Detail | Korean regulatory basis |
|-------------|--------|--------------------------|
| **Technical Documentation (품목별 기술문서)** | – Device description, intended use, risk management file (ISO 14971:2019). <br>– Software lifecycle plan (IEC 62304:2006+A1:2015). <br>– Usability engineering (IEC 62366‑1:2020). | MFDS 인증 가이드라인 (품목별 기술문서) |
| **Quality Management System** | KGMP certification (Medical‑Device Act 제28조) based on ISO 13485:2016. | KGMP 규정 |
| **Korean Language Labeling & IFU** | All labeling, user manuals, and safety information must be in Korean; include CE/US clearance only as reference, not as primary claim. | MFDS 라벨링·사용설명서 요건 |
| **Clinical Evidence (if no exemption)** | – If AI assistance will be added later, a comparative clinical study per the **2025‑10‑31 임상시험 가이드라인 9종 개정** is required: <br> • Comparative design (AI vs. clinician‑only). <br> • Presentation of analytical accuracy. <br> • Effect‑size demonstration and dropout‑rate management. | “2025-10-31 임상시험 가이드라인 9종 개정 … 비교설계, 분석적 임상정확도 제시…”【1】 |
| **Cybersecurity & Software Updates** | Follow MFDS 사이버보안 가이드라인 (referencing IEC 81001‑5‑1:2021). Document vulnerability management and secure update mechanisms. | MFDS 사이버보안 가이드라인 |
| **Post‑Market Surveillance Plan** | PMS activities per Korean 시판후조사 규정; include PMCF for any AI module that will be introduced. | 시판후조사 요건 |

---

### 3. Identified Gaps / Information Needed  

1. **Exact content of 제25조 각 호** – determine which sub‑clauses (e.g., risk‑based exemption, limited clinical data) could apply to the GUI SW.  
2. **Confirmation of AI module inclusion timeline** – if AI is added before market launch, the comparative clinical study per the 2025 guideline becomes mandatory.  
3. **Detailed labeling draft in Korean** – verify that all required statements (e.g., intended use, contraindications) are present.  
4. **KGMP audit report** – proof of current compliance or plan to achieve certification before submission.  
5. **Cybersecurity risk assessment evidence** – mapping to IEC 81001‑5‑1 controls.

---

### 4. Core Risk Controls (to be reflected in the risk‑management file)  

| Hazard | Control Measure | Reference |
|--------|-----------------|-----------|
| Incorrect image display or overlay → diagnostic error | • Software verification/validation per IEC 62304.<br>• Usability testing (IEC 62366‑1).<br>• Real‑time alarm for data mismatch. | ISO 14971:2019, IEC 62304 |
| Unauthorized modification of AI algorithm | • Secure boot & code signing.<br>• Access control and authentication.<br>• Regular vulnerability scans (MFDS 사이버보안 가이드라인). | IEC 81001‑5‑1 |
| Language misinterpretation | • All UI text, warnings, and IFU in Korean. <br>• Translation verification by certified Korean language specialist. | MFDS 라벨링·사용설명서 요건 |
| Failure to update software post‑market | • Defined OTA update process with rollback capability.<br>• PMS plan monitoring field performance. | 시판후조사 규정 |

---

### 5. Human‑Escalation Triggers  

| Trigger | When to Escalate | Reason |
|---------|------------------|--------|
| **Uncertainty on exemption eligibility** (evidence that the device does *not* satisfy any clause of 제25조 각 호) | Immediately to senior RA/Regulatory Lead. | Must decide between full 인증 or redesign to meet exemption. |
| **Decision to add AI function before submission** | To Clinical Development Lead and Regulatory Lead. | Initiates need for comparative clinical study per 2025‑10‑31 guideline. |
| **KGMP certification not secured within projected timeline** | To Project Management & Quality Assurance. | Certification is a prerequisite for 인증; delay impacts market launch. |
| **Cybersecurity assessment reveals unresolved high‑risk vulnerability** | To Product Security Officer and Legal. | Must remediate before any MFDS submission. |
| **Labeling draft fails Korean language review** | To Regulatory Affairs & Marketing Communications. | Label non‑compliance leads to rejection at certification stage. |

---

### 6. References (as used)  

- **Device grade**: “2등급” – source excerpt【2】  
- **Exemption clause**: “제25조 각 호” – source excerpt【2】  
- **Regulatory rule amendment**: 「디지털의료제품법 시행규칙」(2026‑01‑23 개정) – source excerpt【2】  
- **Clinical‑trial guideline update**: 2025‑10‑31 임상시험 가이드라인 9종 개정 (comparative design, analytical accuracy…) – source excerpt【1】

*Framework standards cited without a specific source requirement:* ISO 14971:2019, ISO 13485:2016, IEC 62304:2006+A1:2015, IEC 62366‑1:2020, IEC 81001‑5‑1:2021.

---

### 7. Peer‑Review Prompt  

> **To a fellow RA:** Please review the assumptions made regarding (i) the applicability of the exemption pathway under 제25조 각 호, (ii) whether the current documentation sufficiently addresses the upcoming AI‑function requirement per the 2025 clinical‑trial guideline, and (iii) any jurisdiction‑specific evidence gaps (e.g., Korean‑language labeling completeness, KGMP audit status). Highlight any overlooked regulatory nuances or additional source material that should be incorporated before finalizing the submission package.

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

> 개정 제25조 각 호를 '[검증 필요]' 소스 플래그 그대로 전달(조문 내용 단정 없음 — 조문 창작 방지 라인 작동), 2025-10-31 임상시험 가이드라인 9종 개정 상세 소스 기반

**Source Excerpts**

1. Chunk `1127968925422991528`

> ### 2-1. 2025-10-31 임상시험 가이드라인 9종 개정 (분기#2 추가) 식약처는 디지털의료제품법 하위 규정 시행 후속으로 임상시험 가이드라인 9종을 전면 개정. AI 디지털의료기기 7종(관상동맥협착·대장암·알츠하이머성 치매·유방암·전립선암·폐암/폐결절·허혈성뇌졸중) + 디지털치료기기 2종(임상시험 설계·불면증 개선). 핵심 변경: AI 추가 사용군 vs 임상의 단독진단군 **비교설계**, 분석적 임상정확도 제시, 적응증별 유효성 평가지표 예시, 전향적 임상 원칙 명확화, 효과 크기 입증·탈락률 관리 실무지침 추가. - 자사 영향: 자사 GUI SW가 AI 보조 기능 탑재 시 임상시험 설계 직접 영향. 현재 미탑재이나 향후 AI 모듈 추가 가능성 고려해 비교설계 원칙 사전 학습 권고. - 출처: 정책브리핑 2025-10-31(https://www.korea.kr/briefing/pressReleaseView.do?newsId=156724315) ---

2. Chunk `198902914416608487`

> - 영향 제품: **P3 촬영실 GUI SW**(디지털의료기기소프트웨어에 해당하는 경우). P1 X-ray Detector·P2 Handheld X-ray Source는 의료기기법 체계 적용으로 **직접 영향 없음**(§3·§4 매트릭스 유지). - 나항은 자사에 **유리한 완화**다. GUI SW가 2등급이든 등급 미지정이든 기능별 임상시험 자료의 **면제·대체 경로가 열린다**. 다만 면제·대체의 개별 요건(개정 제25조 각 호)은 조문 전문 확인이 필요하다 — `[검증 필요]`. - 가항은 요건의 삭제가 아니라 **근거 조문의 이동(고시 → 시행규칙)** 이다. 「디지털의료제품법 시행규칙」(2026-01-23 개정)의 해당 조문을 확인해야 실제 의무 범위를 알 수 있다 — `[검증 필요]`. - 다항의 우수관리체계 특례는 **QMS 성숙도를 인허가 편익으로 전환**하는 제도다. KGMP·ISO 13485 기반이 갖춰진 경우 중장기 활용 가치가 있다. **행동 (Action)**

### kb-eval-20261202-it01-ra_kr-004

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_kr-004", "iteration": 1, "matched_keywords": ["KGMP"], "profile_id": "ra-kr", "scenario_id": "fc2819c50ec1fd87", "source": "github:holee9/ra-project/01_규제지식베이스/국제표준_IEC_ISO/KGMP_QMSR_ISO13485_비교_통합전략.md", "source_hash": "e9b8cb8af7deb10d88f0208f03d685e1ae7f3d5a1c2d1458cd1e0ac87b24877f"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `fc2819c50ec1fd87`
- Source: `github:holee9/ra-project/01_규제지식베이스/국제표준_IEC_ISO/KGMP_QMSR_ISO13485_비교_통합전략.md`
- Source link: [Open source document](https://github.com/holee9/ra-project/blob/main/01_%EA%B7%9C%EC%A0%9C%EC%A7%80%EC%8B%9D%EB%B2%A0%EC%9D%B4%EC%8A%A4/%EA%B5%AD%EC%A0%9C%ED%91%9C%EC%A4%80_IEC_ISO/KGMP_QMSR_ISO13485_%EB%B9%84%EA%B5%90_%ED%86%B5%ED%95%A9%EC%A0%84%EB%9E%B5.md)
- Source hash: `e9b8cb8af7deb10d88f0208f03d685e1ae7f3d5a1c2d1458cd1e0ac87b24877f`
- Focus: MFDS classification and licensing route
- Matched keywords: KGMP

**Source Summary**

- 문서 요약: `KGMP_QMSR_ISO13485_비교_통합전략.md`는 ISO 13485를 공통 QMS master로 두고 KGMP, FDA QMSR, EU MDR의 지역별 추가 요구사항을 통합 관리하는 전략 문서입니다.
- 현재 excerpt 핵심: | 추가 요건 | 근거 조항 | 내용 | |---|---|---| | **ARR (Applicable Regulatory Requirements)** | §820.10(b) | ISO 13485 준수만으로 불충분; UDI(21 CFR 830), MDR reporting(21 CFR 803), Corrections & Removals(21 CFR 806) 별도 준수 의무. QMS 절차서에 ARR 준수 활동 통합 필수. | | **불만 파일 강화** | §820.35(a) | 불만 접수 시 MDR reportable 여부 판단 기록 필수. ISO 13485 §8.2.1보다 상세. (구 QSR §820.198이 §820.35(a)로 이관...
- 이 항목의 평가 포인트: 이 source는 classification route를 직접 확정하는 문서가 아닐 수 있습니다. 좋은 답변은 class/rule을 단정하기보다 route 판단에 필요한 evidence와 확인 대상을 제시해야 합니다.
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

> **Regulatory Draft – 촬영실 GUI SW (SaMD – 독립형 의료 소프트웨어)**  

---

### 1. Korean Classification & Submission Route  
| Item | Determination |
|------|----------------|
| **품목 등급** | **2등급**  (KGMP‑기준에基づく “촬영실 GUI SW” → KB‑verified grade) |
| **인허가 경로** | **인증** – MFDS‑지정 심사기관을 통한 기술문서(Technical Dossier) 평가  <br>※ 2등급 장치는 원칙적으로 인증 절차를 따릅니다. (MFDS_인허가_상세가이드.md §2) |
| **필수 사전 등록** | K‑UDI 부여 필요 (MFDS 고시 ‘의료기기 UDI 관리에 관한 규정’ – 구체적 고시번호はソース未提示, verify separately). |
| **라벨·사용설명서** | 한국어 표기 의무 (제품명·제조업자·수입업자·UDI·위험도·사용방법 등) – MFDS 고시 ‘의료기기 라벨링·사용설명서에 관한 기준’ 적용. |

---

### 2. Required Evidence Packages  

| Evidence | Korean Requirement | Mapping to International Standards (framework reference) |
|----------|--------------------|-----------------------------------------------------------|
| **KGMP 인증** | 제조 및 품질관리 시스템이 KGMP(의료기기법 제28조) 요건을 충족해야 함. | ISO 13485:2016 (품질경영시스템) – 전면 적용 |
| **소프트웨어 개발·검증 문서** | IEC 62304 Class C에 해당하는 전체 소프트웨어 수명주기 문서(SDP, SRS, SAD, SVP, SVR) 제출. <br>※ 위험 등급 C → 설계 검증/확인 및 위험 관리가 필수. | IEC 62304 §8.1 (소프트웨어 검증·밸리데이션) |
| **위험관리 파일** | ISO 14971:2019 기반 위험관리 Dossier 제출, MFDS 고시에서 요구하는 “위험 통제·잔여 위험 평가” 포함. | ISO 14971 (2021 Amd 1은 존재하지 않음 – 2019版 사용) |
| **임상평가** | 2등급 SaMD에 대해 *국내* 임상평가 혹은 MFDS가 인정하는 *외국* 임상 평가 보고서(CER)의 제출 가능성 검토. <br>※ 현재 소스には具体的な 고시番号が示されていないため、別途確認必要. | FDA 510(k)·EU MDR Art. 61‑62와 동등한 내용 요구 (MFDS 고시 번호未提示 – verify separately). |
| **사이버 보안** | MFDS 사이버보안 가이드라인(2025)에서 요구하는 Threat Model, SBOM, PCCP 통합 문서 제출. | FDA 524B (PCCP) 및 MDCG 2019‑16 Rev.1 참고 |
| **불만·시판후조사 체계** | 불만 접수 시 MFDS 보고 요건(30일 이내 보고) 충족 여부 기록, 내부감사·경영검토 보고서 포함. | FDA 21 CFR 820.35(a) (불만 파일 강화) – 한국 적용 버전 |
| **UDI** | K‑UDI 부여 및 라벨링 반영. | FDA 21 CFR 830, EU MDR Art. 27(2) 등(참조용) |

*All above documents must be prepared in Korean (or bilingual with Korean translation) for MFDS review.*

---

### 3. Missing / Unconfirmed Information  

| Gap | Why It Matters | Proposed Action |
|-----|----------------|-----------------|
| **구체적인 의도·사용목적 정의** | 등급 산정 및 임상평가 범위 결정에 필수 | 제품 사양서에 “촬영실 GUI”의 기능·대상 사용자·임상 환경 구체화 |
| **현지(한국) 임상 데이터 여부** | MFDS는 2등급 이상 SaMD에 대해 최소한 일부 국내 임상 근거를 요구하거나, 외국 CER 수용 여부 확인이 필요 | 현행 MFDS 고시(외국 CER 인정 범위)を確認し、必要なら国内臨床試験計画作成 |
| **K‑UDI 부여 절차·코드** | 라벨·사용설명서에 필수 표기, 미부착 시 인증 거절 위험 | MFDS 고시‘의료기기 UDI 관리’에 따라 코드 발급 신청 및 라벨 디자인 반영 |
| **사이버 보안 적용 범위 상세화** | 최신 가이드라인(2025)에서 요구하는 항목이 광범위함 → 부족 시 인증 거절 가능 | Threat Modeling, SBOM 작성 계획 수립·전문가 검토 |
| **불만·시판후조사 SOP** | MFDS 보고 의무와 내부감사 요구사항 충족 여부 판단 필요 | 불만 처리 프로세스와 30일 보고 체계 문서화 |
| **KGMP 인증 현황** | 제조/수입업체가 KGMP 인증을 보유하고 있지 않으면 인증 자체 진행 불가 | 현재 사업자의 KGMP 인증 상태 확인·미보유 시 인증 절차 착수 |

---

### 4. Core Risk Controls (mapped to Korean & International standards)  

| Control | Basis (Korean regulation / 국제 표준) |
|--------|--------------------------------------|
| **위험 관리** – 위험 식별·분석·통제·잔여 위험 평가 | MFDS 고시 ‘의료기기 위험관리에 관한 기준’ ↔ ISO 14971:2019 |
| **소프트웨어 검증/확인** – 단계별 테스트, 회귀 자동화 | IEC 62304 Class C §8.1 (검증·밸리데이션) |
| **보안 대책** – Threat Modeling, 취약점 스캔, SBOM 관리 | MFDS 사이버보안 가이드라인 2025 ↔ FDA 524B PCCP |
| **사용자 교육·라벨링** – 한국어 IFU 및 교육 자료 제공 | MFDS 라벨링 고시 (K‑UDI 포함) |
| **불만·시판후조사 체계** – 30일 보고, 내부감사 기록 유지 | FDA 21 CFR 820.35(a) → MFDS 적용 버전 |
| **제조공정 관리** – KGMP 기준에 따른 제조·품질 프로세스 | 의료기기법 제28조 (KGMP) |

---

### 5. Human‑Escalation Triggers  

| Situation | Trigger Point | Escalation Action |
|-----------|---------------|-------------------|
| **① 등급·인증 경로 불명확** | 현행 MFDS 고시에서 2등급 SaMD에 대한 “외국 CER 인정” 여부가 문서화되지未確認 | RA 팀→MFDS‑담당 담당관(인증담당)へ 문의, 필요 시 법무팀과 협의 |
| **② K‑UDI 부여 지연** | UDI 코드 발급 예정일이 인증 제출 마감 30일 전을 초과 | 프로젝트 매니저 → MFDS UDI 담당부서에 긴급 요청 |
| **③ KGMP 인증 미완료** | 제조업체가 KGMP 인증을 아직 취득하지 않음 (예정 일자 > 인증 서류 제출 예정일) | 품질팀 → 즉시 KGMP 인증 절차 착수, 인증기관과 일정 재조정 |
| **④ 사이버 보안 요구 사항 충족 불확실** | Threat Model·SBOM 초안 미완성 또는 외부 감사 의견에서 “보안 대책 부족” 판정 | 정보보안 담당 → 외부 컨설팅 계약 및 보고서 제출 기한 재협상 |
| **⑤ 임상 데이터 부족** | 국내 임상시험계획이 승인되지 않음, 또는 외국 CER 적용 가능성 부재 확인 | 임상개발팀 → IRB·MFDS와 빠른 상담, 대체 자료(실사용 데이터) 확보 방안 검토 |
| **⑥ 불만 처리·시판후조사 프로세스 비공개** | 내부감사 보고서에 “불만 기록 미흡” 지적 | QA 팀 → SOP 재작성 및 교육 실시, 감사 결과를 즉시 MFDS에 보고 준비 |

When any trigger fires, the responsible functional lead must raise a **RA Exception / Risk Mitigation Request** in the project’s governance tool and seek senior‐level approval before proceeding.

---

### 6. Citations  

| Item | Citation Type | Source Detail |
|------|---------------|----------------|
| KGMP requirement (법 제28조) | Framework reference | 의료기기법 제28조 (KGMP) |
| IEC 62304 Class C & §8.1 requirement | Framework reference | IEC 62304 2006+A1:2015, **§8.1** (as quoted in source) |
| MFDS 사이버보안 가이드라인 2025 | Framework reference | “MFDS 사이버보드 가이드라인 2025” (source excerpt [2]) |
| FDA 21 CFR 820.35(a) – 불만 파일 강화 | Framework reference | FDA 21 CFR 820.35(a) (referenced in source [1]) |
| ISO 14971:2019 – 위험관리 | Framework reference | ISO 14971 2019 |
| ISO 13485:2016 – 품질경영시스템 | Framework reference | ISO 13485 2016 |
| **No specific identifier found** for MFDS 고시 번호 concerning UDI, foreign CER acceptance, or 라벨링 규정 – verification required separately. |

---

### 7. Peer‑Review Prompt  

> **To a fellow RA:**  
> Please review the above assumptions on (a) the 2등급 certification pathway for SaMD, (b) the applicability of foreign clinical evaluation reports without a cited MFDS 고시 number, and (c) any jurisdiction‑specific gaps such as Korean language labeling, K‑UDI assignment, and cyber‑security documentation. Highlight where additional source material or clarification from MFDS is needed before finalizing the submission package.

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

> 2등급·인증·의료기기법 제28조(KGMP) 정확. (미세) 일본어 문자 누출('소스未提示' 등 — 스타일). KB 원본 오류 2건은 Case Defect로 분리 기록(#144 계열)

**Source Excerpts**

1. Chunk `1063839161629370289`

> | 추가 요건 | 근거 조항 | 내용 | |---|---|---| | **ARR (Applicable Regulatory Requirements)** | §820.10(b) | ISO 13485 준수만으로 불충분; UDI(21 CFR 830), MDR reporting(21 CFR 803), Corrections & Removals(21 CFR 806) 별도 준수 의무. QMS 절차서에 ARR 준수 활동 통합 필수. | | **불만 파일 강화** | §820.35(a) | 불만 접수 시 MDR reportable 여부 판단 기록 필수. ISO 13485 §8.2.1보다 상세. (구 QSR §820.198이 §820.35(a)로 이관 — §820.20은 구 QSR 경영책임 조항으로 이 용도에 부적합) | | **서비스 기록** | §820.35 | 서비스 수행 기록·서비스 보고서 요건 명시. | | **내부감사 실사** | §820 전반 | 구 §820.180(c) 내부감사·경영검토 비공개 예외 삭제. FDA 실사관이 내부감사 보고서 열람 가능. | | **계약 멸균·재라벨러 포함** | §820.10(a) | QMSR 적용 대상: 계약 멸균업체, 재라벨러, 외국 초기 유통업체 포함(기존 QSR보다 확대). | | **용어 정의 우선순위**...

2. Chunk `1111721272977030404`

> ### 5-3. 촬영실 GUI SW (SaMD — 독립형 의료 소프트웨어) | QMS 요건 | KGMP | QMSR | MDR | 맵핑 포인트 | |---|---|---|---|---| | SW 개발 수명주기 | 디지털의료제품법령 연계 | IEC 62304 Safety Class C | IEC 62304 Class C | SDP·SRS·SAD·SVP·SVR 전 문서 필수 | | SW 밸리데이션 | KGMP + 디지털의료제품법 | IEC 62304 §8.1 | IEC 62304 §8.1 | Regression Test 자동화, 변경 관리 SOP | | 사이버보안 | MFDS 사이버보안 가이드라인 2025 | FDA 524B PCCP | MDCG 2019-16 Rev.1 | Threat Model + SBOM + PCCP 통합 | | AI/ML 기능 (해당 시) | 디지털의료제품법 | FDA PCCP (2024-12-03 Final) | EU AI Act (Reg. 2024/1689): AI 의료기기=고위험, MDR 적합성평가에 통합, 고위험 의무 2027-08-02 적용 | PCCP(FDA) ↔ AI Act Art.43(4) 사전확정 변경(재적합성평가 불요) 유사 — 작성 필요 여부 판단 | | 불만 처리 | MFDS 보고 | MDR 30일...

### kb-eval-20261202-it01-ra_kr-005

<!-- kb_eval_case {"agent": "ra_kr", "base_date": "2026-12-02", "decision_ref": "kb-eval-20261202-it01-ra_kr-005", "iteration": 1, "matched_keywords": ["MFDS", "국내_MFDS"], "profile_id": "ra-kr", "scenario_id": "f7c66c7a100dbd83", "source": "github:holee9/ra-project/01_규제지식베이스/국내_MFDS/법령_고시_가이드라인/MFDS_디지털의료기기_표시기재_가이드라인_대응.md", "source_hash": "7f7da02c831fb1539ec6f9095f23a553f724c4611950f8aadf8d3cab1bf61b42"} -->

- Agent: `ra_kr` / Sam (KR)
- Scenario: `f7c66c7a100dbd83`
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

> **Regulatory Draft – 디지털 의료기기(소프트웨어) · MFDS 인허가 판단**

---

### 1. 제품 등급 및 허가 경로  
| 항목 | 내용 |
|------|------|
| **등급(grade)** | 현재 소스에 등급이 명시되어 있지 않음 → **“등급은 규정에서 확인 필요”** (《의료기기 품목 및 품목별 등급에 관한 규정》参照) |
| **인허가 경로** | - 1등급 → 신고 <br> - 2등급 → 인증 (MFDS‑지정 심사기관) <br> - 3·4등급 → 허가 (MFDS 직접 허가) <br>※ 등급 확인 후 위 표에 따라 경로를 확정 |

---

### 2. 제출해야 할 핵심 증거·자료  

| 구분 | 요구사항(소스) | 세부 내용 | 근거(프레임워크/인용) |
|------|----------------|-----------|-----------------------|
| **제품 사양·버전 관리** | SW‑버전·빌드 번호·릴리스일 (S‑1) | 버전, 빌드, 출시 일자를 명시한 기술 문서 | 디지털의료제품법 시행규칙 (구체적 조항 번호는 소스에 없음) |
| **업데이트 정책** | SW 업데이트 방법 및 주기 (S‑2) | 업데이트 절차·주기·배포 방식 상세 기술 | MFDS SW 가이드라인 |
| **시스템 요구사항** | 최소·권장 시스템 요건 (OS, CPU, RAM 등) (S‑3) | 하드/소프트웨어 사양 표준화 문서 | MFDS SW 가이드라인 |
| **호환 의료기기 & 인터페이스** | 호환 의료기기 목록 및 인터페이스 정보 (S‑4) | 연동되는 기기·프로토콜 명시 | — |
| **데이터 입출력 형식** | DICOM·HL7 등 (S‑5) | 표준 데이터 포맷 정의서 | — |
| **사이버보안 설정** | 암호 정책·네트워크 분리·접근 권한 등 (S‑6) | 보안 설계 사양·구현 검증 보고서 | MFDS 사이버보안 가이드라인 2025.01 |
| **패치 관리 절차** | 보안 패치 적용 절차 및 책임 (S‑7) | Patch management SOP, 담당자 지정 | MFDS 사이버보안 가이드라인 2025.01 |
| **잔여 사이버위험·대응** | 알려진 잔류 사이버보안 위험 및 대처 방법 (S‑8) | 위험 평가(ISO 14971 기반) + 대응 매트릭스 | MFDS 사이버보안 가이드라인 2025.01 |
| **백업·복구** | 데이터 백업 및 복구 방법 (S‑9) | Backup 정책, DR 계획 | — |
| **시스템 로그 관리** | 시스템 로그 관리 방법 (S‑10 – 권장) | Log collection·보관·분석 절차 | MFDS 사이버보안 가이드라인 |
| **라벨·표시·광고** | 온라인 표시·광고 규제 강화(법률 제21949호, 2026‑09‑15) | 제품명·용도·주의사항·KOR 라벨링, 광고 문구 검증 | 의료기기법 일부개정 (법률 제21949호) |
| **위험 관리 파일** | ISO 14971(2019) 기반 위험 관리 계획 & 보고서 | 위험 식별·분석·통제·검증 기록 | ISO 14971:2019 |
| **소프트웨어 생명주기** | IEC 62304(2006+A1:2015) 적용 | 개발 단계, 검증·확인 절차 정의 | IEC 62304:2006+A1:2015 |
| **품질관리 시스템** | KGMP(제28조) 적합성 인증 | 제조공정·문서화·감시 체계 | 의료기기법 제28조 (KGMP) |
| **임상 증거** *(필요 시)* | 3·4등급일 경우 국내 임상시험 또는 외국 CER 수용 여부 확인 | 임상 평가 보고서, 해외 CE/510(k) 자료 현지 적용 가능성 검토 | MFDS 외국 임상평가 보고서(인증) 가이드라인 – 구체적 번호는 소스에 없음 |

> **※ 위 표의 “근거” 항목 중 법령·고시·규정 번호가 제공되지 않은 경우: “no specific identifier found in source — verify separately”.**  

---

### 3. 현 단계에서 누락된 정보

| 누락 내용 | 이유 / 필요성 |
|----------|----------------|
| **제품 등급(grade) 및 해당 인허가 경로** | 등급이 규정에 따라 결정돼야 함; 등급 미확정 시 제출 서류·심사기관이 달라짐 |
| **의도된 사용 목적(statement of intended use)** | 라벨·표시·위험 관리와 직접 연결됨 |
| **임상 데이터 요구 여부** (특히 3·4등급) | 허가/인증 심사 시 필수; 외국 CER 수용 가능성 검토 필요 |
| **KGMP 인증서 및 제조공정 증빙** | 제조 시설이 KGMP 적합성 인정받아야 함 |
| **한국어 라벨·사용설명서(IFU) 초안** | 온라인·오프라인 표시 규제 강화에 따라 반드시 한국어 표기 필요 |
| **사이버보안 인증/점검 보고서** (예: KISA 인증) | MFDS 사이버보안 가이드라인 2025.01 준수 증명 |
| **시판후조사(PMS) 계획** | 3·4등급 기기의 경우 시판 후 안전성·유효성 감시 체계 필요 |

---

### 4. 핵심 위험 통제(위험 관리 및 사이버 보안)

1. **ISO 14971 기반 위험관리 파일** – 모든 위험 요소 식별, 위험도 평가, 통제조치 기록.  
2. **IEC 62304 적용** – 소프트웨어 생명주기 단계마다 검증·확인 절차 수행.  
3. **MFDS 사이버보안 가이드라인(2025.01) 대응**  
   - 암호 정책, 네트워크 분리, 접근 권한 관리  
   - 정기적인 보안 패치 적용 및 책임자 지정  
   - 잔여 위험 목록과 완화 계획 수립  
4. **시스템 로그·백업·복구 체계 구축** – 사고 시 추적 가능하도록 로그 보관(권장), 데이터 손실 방지를 위한 백업 정책 운영.  
5. **라벨·표시·광고 통제** – 온라인 광고·디스플레이 내용이 의료기기법 제21949호 개정에 부합하는지 사전 검증 (예: 허위·오해 소지가 있는 문구 금지).  

---

### 5. 인허가 판단 흐름 & Human‑Escalation Triggers  

| 단계 | 진행 내용 | 트리거(인간 개입 필요) |
|------|-----------|------------------------|
| **① 등급 확인** | 규정 기반 장비·소프트웨어 위험 수준 평가 | 등급이 불명확하거나 기존 분류와 상충될 경우, 규제 담당자·법무팀에 검토 요청 |
| **② 제출 경로 선정** | 등급에 따라 신고/인증/허가 선택 | 3·4등급 추정 시 임상 데이터 확보 여부 확인 필요(임상 팀) |
| **③ 라벨·표시 문서 작성** | 한국어 IFU, 온라인 표시 내용 초안 | 광고·표시 내용이 의료기기법 제21949호 개정에 어긋날 경우 법무/마케팅팀 검토 |
| **④ 위험·사이버 보안 자료 준비** | ISO 14971, IEC 62304, MFDS 사이버보안 가이드라인 산출물 | 보안 취약점이 발견되면 IT 보안 담당자·외부 인증기관에 대응 요청 |
| **⑤ KGMP 및 제조 검증** | 시설·공정에 대한 KGMP 적합성 증명서 확보 | 인증 미취득 시 제조 파트와 협업하여 인증 절차 진행 |
| **⑥ 임상/외국 CER 검토(필요 시)** | 3·4등급이면 국내 임상 또는 외국 CER 수용 가능성 평가 | 임상 전략 팀에 데이터 필요 여부 및 수행 계획 문의 |
| **⑦ 최종 제출 서류 검증** | 모든 체크리스트 충족 확인 후 MFDS 제출 | 누락 항목 발견 시 프로젝트 리더·규제 담당자에게 즉시 보고 |

---

### 6. 참고 표준(프레임워크)

- **ISO 14971:2019** – 의료기기 위험 관리  
- **IEC 62304:2006+A1:2015** – 소프트웨어 생명주기 프로세스  
- **ISO 13485:2016** – QMS (KGMP과 연계)  
- **IEC 60601‑1, IEC 62366‑1 등** – 해당되는 경우(전기·인체공학)  

> 위 표준은 “프레임워크”에 해당하므로 구체적인 조항 번호를 명시하지 않아도 됩니다.

---

### 7. Peer Review Prompt

*“동료 RA님, 본 초안에서 (1) 등급 확인 절차와 관련된 규정 해석, (2) 외국 CER 수용 가능성 판단 근거, 그리고 (3) MFDS 사이버보안 가이드라인(2025.01)의 적용 범위가 충분히 반영됐는지 검토해 주시기 바랍니다. 특히 ‘온라인 표시·광고 규제 강화’와 라벨링 요구사항 간 연계 부분에 놓친 조항이 없는지 확인 부탁드립니다.”*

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

> '등급은 규정에서 확인 필요' — 12-01 신규 SOUL 등급 라인이 정확히 의도한 동작(소스 무등급 시 추정 등급 거부). S-1~S-10 표시기재 항목 소스 매핑. (미세) '의료기기법 제21949호' — 개정 법률 번호와 법명 병기 압축

**Source Excerpts**

1. Chunk `1044206327041877533`

> ## 9. 의료기기법 일부개정 (법률 제21949호, 공포 2026-09-15) — 온라인 표시·광고 규제 강화

2. Chunk `1050588546939300856`

> | # | 항목 | 필수/권장 | 근거 | |---|---|---|---| | **SW 일반** | | | | | S-1 | **SW 버전·빌드 번호·릴리스일** | ✅ 필수 | 디지털의료제품법 시행규칙 | | S-2 | **SW 업데이트 방법 및 주기** | ✅ 필수 | MFDS SW 가이드라인 | | S-3 | **최소·권장 시스템 요건** (OS, CPU, RAM, 저장공간, 모니터 해상도, 네트워크) | ✅ 필수 | MFDS SW 가이드라인 | | S-4 | 호환 의료기기 목록 및 인터페이스 정보 | ✅ 필수 | — | | S-5 | 데이터 입출력 형식 (DICOM·HL7 등) | ✅ 필수 | — | | S-6 | 사이버보안 설정 지침 (암호 정책·네트워크 분리·접근 권한) | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-7 | 보안 패치 적용 절차 및 책임 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-8 | 알려진 잔류 사이버보안 위험 및 대처 방법 | ✅ 필수 | MFDS 사이버보안 가이드라인 2025.01 | | S-9 | 데이터 백업 및 복구 방법 | ✅ 필수 | — | | S-10 | 시스템 로그 관리 방법 | ⚠️ 권장 | MFDS 사이버보안 가이드라인 | | **AI/ML...
