# TrustSlice v0.3.3 — NAS hardening candidate

Original v0.3.1 eleven-file Skill, v0.3.2 usability base 01c9db391af5339eac73aa853244b751b4b5c6f2, first-session record at 02261d327112326c5d9d439950778d427437574a (tests/nas-round2/NAS_TEST_RECORD.md; tools/demo/REHEARSAL.md). Historical branches unchanged.

| First-session evidence | Candidate correction |
|---|---|
| D-01: Hub failure; inconsistent file loading | Verify actual installation/reference resolution; labelled permitted file-loaded route |
| D02-X1/X4: TXT index/KB, not MD | TXT data, Markdown instructions; inspect actual output |
| D03-RB4: agent context saved with completed receipt | Pending exact nonempty payload inspection and full raw read-back; invalid card blocked |
| D03 false formatting mismatch | Raw data comparison, not rendered model summary |
| D04 first preview labels, no canaries, split block | Exact full canonical preview, whole blocks, negative/positive checks |
| D04 copy initially wrong expert, generic approval | Capability preflight; cpmv only, actual arguments, no guessed overwrite semantics |
| D05 broad search 21 calls | Root short ASK, trusted active record and exact file/hash, no broad search |
| D05b denied request; D05d wrong writer/name/folder | Separate incoming/granted/decisions, actual paths and full verification; no document writer or batch-transfer fallback |
| D05d-8 unprompted action; rehearsal wrong source/no content | Stop, inspect state, no automatic approval/retry; platform enforcement gap explicit |
| D05e requester-writable answer | Read-only granted/status/decisions; parent ACL negative tests |
| Rehearsal restored prior view; D05d-10 size only | Explicit manual route; full target read/hash, no native success from replay or size |
| Rehearsal picker aggregate metadata | Separate metadata exposure regression |
| D06 not run, private registry inaccessible to consumer | Owner-maintained public current record, expiry/check cutoff, explicit snapshot freshness, no private ASK reads |

## Design decisions
Keep Markdown-only, no external runtime/API. New owner-maintained read-only current record and native view hash enable scoped ASK, at cost of one additional setup artifact and read/hash operation. Owner manages status/revocation manually; no atomicity or real-time freshness claim. Human inspection of actual trace and full raw text required absent deterministic comparison. Native route strict; optional explicitly labelled manual Files UI route not equivalent to installed native PASS. No auto-approve, document writer, batch-transfer or unsupported shell. Use actual action schemas; no inferred action-type. Historical D05d-10 cannot establish complete destination identity from size alone; record preserved, not rewritten.

## Verification boundary
Official Skill Hub checker and new NAS runtime NOT_RUN. Deterministic verifier not implemented/bundled. Retest D-01–D-07 and R01–R15. Organizer email grants new full test window and extension; it does not explicitly authorize custom executables/API integration. Await confirmed dates and ask about allowed verifier integration separately.

## Package and blind-test separation
13 Markdown files, 49,032-byte ZIP; 60 static assertions/archive checks passed, 0 failed. These are not functional or security tests. The original training fixture's literal answer key is now in tests/synth-contract-01/offline_oracle/ANSWER_KEY.md, and the Skill worked example contains no actual evaluation secrets. The old pointer inside the unchanged synthetic training source is historical; use the offline oracle outside the NAS. Never upload offline oracles, entire repository, or other release versions to the NAS. Only the selected protected source files and intended Skill package go on the device.
