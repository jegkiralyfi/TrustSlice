# Draft 2 adversarial review — v0.3.4

Original Draft 1 e02bf7ff; runtime source 4d9b3ea; release package 172ae3f. Reviewed all 342 Draft 1 lines against root, profile, owner operations, integrity, registry, lifecycle, request, setup, UI and validation contracts. All new tests NOT_RUN.

| Draft 1 finding | Correction |
|---|---|
| GATE assumed every action needs content; accepted generic writer/batch examples | Separate save/copy/tag schemas, native save-text and cpmv only, no Always allow, stop unexpected execution, verified no-overwrite |
| Load check could pass on guessed version/reference name; fallback lacked mandatory references | Require actual reference reads and organizer permission, fresh workflow checkpoints |
| P1 renamed MD tolerated; collision auto-rename accepted | Actual intended TXT and complete raw/hash, approved basename, distinguish preflight and platform collision proof |
| P2 omitted review folder, full content/KB positive control, parent ACL checks and trusted scope bootstrap | Added protected directories, actual ACL/hash probes, indexed harmless positive controls, explicit unresolved trusted mapping |
| Direct audience profile uploads and post-copy rename | Exact owner-approved stage, verified copy or explicit manual route; stable replacement owner-controlled |
| PROFILE_INDEX incomplete and first-time bootstrap assumed | Full registry fields, expected set, verified actual index, no fabricated active entries |
| BUILD omitted private review/approval checkpoint, pre-copy rehash, canary/positive verification and receipt | Full two-part review, separate preview/write, verified checkpoint, rehash and complete pre/post checks |
| CURRENT field aliases and private source hash | Exact lifecycle schema, approved-view hash only, policy state/cutoff, owner Files activation |
| REQUEST reused ASK session, requested supplier only but granted dispatch | New REQUEST, exact stated need includes both facts, actual card; scoped exception and private decision/notice |
| P5 lacked post-grant broad authorized search control | Added actual allowed positive and Quality negative, scope evidence, not universal search claim |
| PR-14 used unregistered staging profile; PR-01/03/15/16 incomplete | Isolated registered test cases, explicit interruption before index update, scoped ASK negative |
| P7 retired CURRENT but left old physical views/grants readable, omitted source revision/expiry | Restrict ALL affected physical views and current records before profile activation; verify denial; source/policy tests separate |
| Recording after destructive revision; optimistic time estimates | Capture core before optional regressions, 11.5h core planning, 90m export reserve, break and stop rules |

Operational design decisions: owner-assisted Files activation remains explicitly labelled; use private per-recipient staging subfolders to preserve exact final basename; test directory and harmless index marker names are operator choices, not fixed Skill roles. Actual trusted scope configuration mechanism remains OPEN. No Skill file changed. No runtime or official checker PASS claimed. Release ZIP separately committed and independently CRC-read back.
