=== Daily Monitoring Report ===
Date: 2026-12-16
Timestamp: 2026-12-16T08:00:00+09:00

## 1. System Status
=================
- [x] Honcho API healthy
- [x] Advisory API (:8643) healthy
- [x] KB watch: 2 files changed, all reflected in pgvector
- [x] PostgreSQL pgvector ready
- [x] Redis responsive
- [x] Honcho deriver running
- [x] Backup last run OK (OK 20261216-043000 daily, 3h ago)

## 2. Growth Metrics
=================
Latest report: reports/growth-2026-12-16.json

### Current Metrics
{
  "correction_rate": {
    "value": 0.13333333333333333,
    "numerator": 2,
    "denominator": 15,
    "case_defects": {
      "count": 0,
      "corrected": 0,
      "capture_failed": 0,
      "source_mismatch": 0,
      "kb_source_error": 0,
      "unevaluated_legacy": 0
    },
    "excluding_case_defects": {
      "value": 0.13333333333333333,
      "numerator": 2,
      "denominator": 15,
      "meaning": "conditional correction rate over cases with no input-defect flag; NOT agent attribution (output defects are not judged here, #147)"
    },
    "samples": [
      {
        "session": "kb-eval-feedback-2026-12-15",
        "actor": "ra_us",
        "score": 1,
        "changed": {
          "note": "다중 심각 → 1점: ① '21 CFR §807.92 (definition of substantial equivalence)' 오인용 — SE 정의는 FD&C §513(i)·§807.87 계열, §807.92는 510(k) Summary(§807.92(b)·(c) 내용 배치도 경계 오인용) ② '21 CFR §820.30(b)(6)' QMSR 폐지조항 잔존 — PCCP 이탈 통보의 현행 근거로 인용(폐지, 설계변경은 ISO 13485 §7.3/QMSR). 나머지 우수: De Novo '§860.200-§860.260' 정확(SOUL 라인), §820.75/§820.70/§820.100 전환 표기 3곳"
        },
        "case_defect": null
      },
      {
        "session": "kb-eval-feedback-2026-12-15",
        "actor": "ra_us",
        "score": 1,
        "changed": {
          "note": "다중 심각 → 1점: ① 'Subpart B of 21 CFR §807' 오인용 — Subpart B는 등록·목록(510(k)=Subpart E) ② 'FDA \"General Principles of Software Validation\" guidance (Dec 2024 PCCP)' — 2002 GPSV 가이던스와 2024-12 PCCP 가이던스의 오결합 ③ (관찰) 'Performance testing of medical imaging devices' (2022) 가이던스명 불명확. RTA B.1-B4/C.3-C.4 소스 매핑은 우수"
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
    "value": 2,
    "yellow_total": 0,
    "correction_total": 2,
    "yellow_by_domain": {},
    "correction_by_domain": {
      "unclassified": 2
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
        "session": "kb-eval-feedback-2026-12-15",
        "domain": "unclassified",
        "yellow_reason": null,
        "record_type": "score_given",
        "type": "score_given"
      },
      {
        "session": "kb-eval-feedback-2026-12-15",
        "domain": "unclassified",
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
scan complete: 0 CONTENT finding(s) across 479 tracked files
```
