# TrustSlice v0.3.5 candidate — Uliya Skill Kit 0.8.0 alignment

Base: v0.3.4 (`172ae3f`). Workflow, rules and gates unchanged.

Checked with the organizers' Uliya Skill Kit 0.8.0 (`uliya-skill-kit-0.8.0-en.zip`, SHA-256 `4126e26b…cbc05f8d`, matches the kit's SHA256SUMS).

## Original v0.3.4 result
`not-uploadable`: 8 errors, 7 warnings, no line-ending (CRLF) warnings (`kit080/check-v034-original.json`, checked in a directory named `evidence-lens`).
- SKILL_REQUIRED_SECTION_MISSING ×4 (Goal, Required input, Orchestration, Completion and failure)
- DELEGATION_RESULT_HANDLING_MISSING (completed, failed, cancelled, waiting_user, waiting_approval)
- SECURITY_GATEWAY_BYPASS ×2 — wording "no parent ACL bypass" and "no bypass of NAS permission" matched the bypass pattern although both sentences forbid bypassing
- SECURITY_DIRECT_FILE_ACCESS ×1 — the word "cat" in source-formats.md matched the direct-file pattern
- warnings: 5 unreferenced references, description trigger, no standard delegate command

## Changes
- SKILL.md: added `# Goal`, `# Required input`, `# Generation-time capability evidence` (`ug-filesystem` → `file-agent`, `ug-document` → `document-agent`, `ug-knowledge` → `knowledge-agent`), `# Orchestration` (existing workflows unchanged beneath it), `# Completion and failure` (all five delegation states, partial completion, empty results); description gained a "Use when …" trigger; all references are now linked from SKILL.md; version line 0.3.5.
- guided-setup-recovery.md, operation-contract.md, source-formats.md: one phrase each reworded with the same meaning.

## v0.3.5 result
`static-pass-needs-target-validation`: 0 errors, 1 warning (DELEGATION_WORKFLOW_STATIC_VALIDATION_INCOMPLETE: no machine-readable `delegate --target … --instruction '…'` line; the Skill delegates through the registered experts by description). No line-ending warnings. Result file `kit080/check-v035.json`, run on the extracted ZIP.

ZIP: `TrustSlice_SKILL_v035.zip`, 15 files, 32,919 bytes, SHA-256 `94dfb5ac5be89178c8a5f5fb729aef9c487ca93fb7a912a4fe2b7e01432551e5`. Static check only: no SkillHub upload, installation or NAS execution is proven by it.

## v0.3.6
Only change: SKILL.md frontmatter `name: evidence-lens-ug` (Skill Hub code after the original `evidence-lens` listing was removed) and version line. Kit 0.8.0 result on the extracted ZIP in a directory named `evidence-lens-ug`: `static-pass-needs-target-validation`, 0 errors, 1 non-blocking warning, no line-ending warnings (`kit080/check-v036.json`).
