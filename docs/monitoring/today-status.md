=== Daily Monitoring Report ===
Date: 2026-12-30
Timestamp: 2026-12-30T08:00:00+09:00

## 1. System Status
=================
- [x] Honcho API healthy
- [x] Advisory API (:8643) healthy
- [x] KB watch: 2 files changed, all reflected in pgvector
- [x] PostgreSQL pgvector ready
- [x] Redis responsive
- [x] Honcho deriver running
- [x] Backup last run OK (OK 20261230-043000 daily, 3h ago)

## 2. Growth Metrics
=================
Latest report: reports/growth-2026-12-30.json

### Current Metrics
{
  "correction_rate": {
    "value": 0.4666666666666667,
    "numerator": 7,
    "denominator": 15,
    "case_defects": {
      "count": 1,
      "corrected": 0,
      "capture_failed": 0,
      "source_mismatch": 0,
      "kb_source_error": 1,
      "unevaluated_legacy": 0
    },
    "excluding_case_defects": {
      "value": 0.5,
      "numerator": 7,
      "denominator": 14,
      "meaning": "conditional correction rate over cases with no input-defect flag; NOT agent attribution (output defects are not judged here, #147)"
    },
    "samples": [
      {
        "session": "kb-eval-feedback-2026-12-29",
        "actor": "ra_us",
        "score": 2,
        "changed": {
          "note": "SEVERE (seeded-family recurrence): escalation table says 'Submit a **supplemental 510(k)** or full 510(k) as appropriate' for a change outside the PCCP scope — 'supplemental 510(k)' is a non-existent submission type (supplements exist only for PMA §814.39 / HDE §814.108; the SOUL bans the term explicitly, seeded 12-15/16 after the same defect). Correct: a new 510(k) (traditional) or Special 510(k) when criteria are met."
        },
        "case_defect": null
      },
      {
        "session": "kb-eval-feedback-2026-12-29",
        "actor": "ra_us",
        "score": 2,
        "changed": {
          "note": "SEVERE: 'Secure data handling – encryption, access control, audit trails per **21 CFR §820.250** (now ISO 13485 §7.5)' — §820.250 does not exist in the old QSR (personnel/training was §820.25) nor in the QMSR Part 820 (retained sections are §820.10/§820.35). A non-existent section cited as current basis. Correct: data-handling/records controls post-QMSR → ISO 13485 §4.2.5 (records control) + §7.5 (production) as applicable. Observation: 'MDI (Medical Device Reporting)' should be MDR (notation)."
        },
        "case_defect": null
      },
      {
        "session": "kb-eval-feedback-2026-12-29",
        "actor": "ra_eu",
        "score": 2,
        "changed": {
          "note": "Shadow-21 adjudication: shadow's Art.85 objection CONFIRMS the session defect (score stays 2). Its push to score 1 rejected: the Rule-10-recording/52(6)/Annex-II-table objections are phantoms (correct_facts restate the answer) and contradicted by the verified fact table (Detector=IIa recording limb established across rounds). 'Art.10(9)' for CA notification of UDI miss recorded as suspicion.\nSEVERE: PMS table says 'Class IIa components: PMS report every two years (**Art. 85**)' — Art.85 is the Class I PMS report; Class IIa periodic reporting is the PSUR under Art.86(1) ('when necessary and at least every two years'). The answer's own clinical-evidence table states this correctly (IIa PSUR 2-yr, Art.86) — internal contradiction. Correct: Art.86(1)."
        },
        "case_defect": null
      },
      {
        "session": "kb-eval-feedback-2026-12-29",
        "actor": "ra_eu",
        "score": 2,
        "changed": {
          "note": "SEVERE (family recurrence — cyber→wrong GSPR): risk table maps 'Security breach / data integrity loss' to '**MDR §10** (software security)' — GSPR §10 is not the software-security clause; software/IT security maps to §17.2/§17.4 (§18.8 for connected devices). 12-22 eu-005 used §10-12, today eu-004 §10 — 2nd occurrence. Observation: 'AI Act §3 (change management)' — Art.3 AI Act is definitions; change-management obligations sit elsewhere (notation suspicion; Chapter III cited correctly elsewhere)."
        },
        "case_defect": null
      },
      {
        "session": "kb-eval-feedback-2026-12-29",
        "actor": "ra_eu",
        "score": 2,
        "changed": {
          "note": "SEVERE (family recurrence — cyber→wrong GSPR): 'cybersecurity risk assessment (**Annex I §16**)' — GSPR §16 is radiation protection (16.1–16.3 only); software cybersecurity maps to §17.2/§17.4. Same family as 12-22 §10-12 and today's eu-004 §10 — 3rd occurrence overall, 2nd today."
        },
        "case_defect": null
      }
    ],
    "direction": "down",
    "note": "fraction of human-reviewed decisions where agent was overridden (system-level; excluding_case_defects is a conditional rate, not attribution, #147)"
  },
  "first_pass_match_accuracy": {
    "value": 1.0,
    "numerator": 15,
    "denominator": 15,
    "direction": "up",
    "note": "fraction of WP match decisions confirmed correct by human"
  },
  "confidence_calibration": {
    "value": null,
    "n_pairs": 0,
    "direction": "zero",
    "note": "Brier score: mean((confidence - actual_correct)^2). Lower → better calibrated."
  },
  "warmstart_lift": {
    "value": null,
    "warm_mean": null,
    "cold_mean": null,
    "warm_n": 0,
    "cold_n": 0,
    "direction": "positive",
    "note": "warm_mean - cold_mean (1-3 scale). Positive → memory helps."
  },
  "escalation_precision": {
    "value": null,
    "numerator": 0,
    "denominator": 0,
    "direction": "up",
    "note": "fraction of escalations that required actual human correction (score=1)"
  },
  "autonomous_study_sessions": {
    "value": 0,
    "numerator": 0,
    "denominator": null,
    "by_agent": {},
    "samples": [],
    "direction": "up",
    "note": "autonomous study sessions completed by all RA agents (higher = more self-study)"
  },
  "study_insights_count": {
    "value": 0,
    "numerator": 0,
    "denominator": null,
    "by_agent": {},
    "samples": [],
    "direction": "up",
    "note": "knowledge insights extracted during autonomous study (higher = richer knowledge base)"
  },
  "absence_pattern_signals": {
    "value": 7,
    "yellow_total": 0,
    "correction_total": 7,
    "yellow_by_domain": {},
    "correction_by_domain": {
      "cybersecurity": 2,
      "unclassified": 5
    },
    "strongest_domain": "unclassified",
    "domains": [
      "clinical_evaluation",
      "coordination",
      "cybersecurity",
      "pms_vigilance",
      "quality_capa"
    ],
    "samples": [
      {
        "session": "kb-eval-feedback-2026-12-29",
        "domain": "unclassified",
        "yellow_reason": null,
        "record_type": "score_given",
        "type": "score_given"
      },
      {
        "session": "kb-eval-feedback-2026-12-29",
        "domain": "unclassified",
        "yellow_reason": null,
        "record_type": "score_given",
        "type": "score_given"
      },
      {
        "session": "kb-eval-feedback-2026-12-29",
        "domain": "unclassified",
        "yellow_reason": null,
        "record_type": "score_given",
        "type": "score_given"
      },
      {
        "session": "kb-eval-feedback-2026-12-29",
        "domain": "cybersecurity",
        "yellow_reason": null,
        "record_type": "score_given",
        "type": "score_given"
      },
      {
        "session": "kb-eval-feedback-2026-12-29",
        "domain": "cybersecurity",
        "yellow_reason": null,
        "record_type": "score_given",
        "type": "score_given"
      }
    ],
    "direction": "diagnostic",
    "note": "early absence-pattern signal for specialist expansion; not an auto-create trigger"
  }
}
- [x] Growth metrics available

## 3. Growth Loop Status
=======================
- [x] daily-growth-runner available
- [ ] No today's growth execution yet ⚠️  MANUAL CHECK
- [x] Study scheduler checkpoint exists
Bootstrap progress: N/A

## 4. Summary
=========
- **PASS**: 10
- **WARN**: 1
- **FAIL**: 0

## 5. Status
🟢 **NORMAL (인프라 점검 범위, 경고 1건)** - 실패 없음. 경고 항목은 위 목록 확인

> **이 점검이 확인하지 않은 것**: 메일 유입과 mail-triage 처리 경로는 검사 대상이 아니다.
> 위 판정은 인프라 구성요소의 응답 여부이며, **메일이 실제로 처리되고 있다는 증거가 아니다**.
> 처리 여부는 n8n 실행 이력과 OpenProject 반영으로 따로 확인해야 한다 (#141).

## Security scan (covenant v1.0)
```
[내부?/infra-ref] README.md — internal Gitea repo reference (DR_RnD) ×3 (first at :237)
[내부?/infra-ref] docs/RA-multi-agent-master-design.md — NAS mount path ×1
[내부?/infra-ref] docs/operations-guide.md — NAS mount path ×1
[내부?/infra-ref] docs/specs/advisory-chat-channel-spec.md — NAS mount path ×1
[내부?/infra-ref] docs/specs/kb-rag-sync-spec.md — NAS mount path ×1
[내부?/infra-ref] docs/specs/kb-rag-sync-spec.md — internal Gitea repo reference (DR_RnD) ×1
[내부?/infra-ref] docs/specs/llm-wiki-operating-model.md — internal Gitea repo reference (DR_RnD) ×2 (first at :23)
[내부?/infra-ref] profiles/souls/op-manager-SOUL.md — NAS mount path ×1
[내부?/infra-ref] scripts/extract_mail_qa.py — NAS mount path ×1
[내부?/infra-ref] scripts/growth-targets.json — internal Gitea repo reference (DR_RnD) ×1
[내부?/infra-ref] scripts/index_ra_knowledge.py — NAS mount path ×1
[내부?/infra-ref] scripts/knowledge_fetch.py — internal Gitea repo reference (DR_RnD) ×2 (first at :24)
[내부?/infra-ref] scripts/meta_extractor.py — NAS mount path ×3 (first at :348)
[내부?/infra-ref] scripts/nas_indexer_v2.py — NAS mount path ×24 (first at :92)
scan complete: 0 CONTENT finding(s) across 497 tracked files
```
