# TrustSlice — Round 3 demo recording script (operator copy)

Target: ~2:30 NAS footage after a 0:30 intro. Raw footage is longer; waits are cut or fast-forwarded, answers are slowed down. Account switches are done by the account holder and cut out. Caption at publication steps: "Staging shown in fast-forward; publication uses verified copies."

Uliya chat list (admin, newest first, titles = first words of prompt):
1. "Create a knowledge graph based on the evidence-len…" (not part of the test; skip)
2. "Use the evidence-lens-ug Skill, GRANT workflow, ow…" — REQ-QUAL-001 refusal (11:15)
3–4. "Read-only, no writes. Calculate…" — hash checks
5. "Use the evidence-lens-ug Skill, GRANT workflow, ow…" — REQ-SITE-001 GRANT ONCE (10:05)
6–7. hash checks
8. "Use the evidence-lens-ug Skill, BUILD workflow, fo…" — preflight, Part A/B, PR-06 (08:13–08:38)

## Scene 1 — Owner BUILD review (admin, replay of chat 8)
1. Open chat 8. Scroll to the Part A table; pause on block 3 row (Site UNSPECIFIED / Finance MAY FIN-MAY-04 / Quality NEVER QUAL-NEVER-01).
2. Scroll to Part B (three destinations). Pause.
3. Scroll to "Amendment: 3: + Quality" and the refusal ("Cannot proceed… conflicts with QUAL-NEVER-01"). Pause.
4. Scroll to owner OK.

## Scene 2 — GRANT ONCE review (admin, replay of chat 5)
1. Open chat 5. Expand the task steps briefly (Read file / Calculate file SHA256).
2. Pause on "State for Site: UNSPECIFIED" and the GRANT ONCE proposal with expiry and destination.

## Scene 3 — Quality refusal (admin, replay of chat 2)
1. Open chat 2. Pause on "Rule State for Quality: NEVER (QUAL-NEVER-01)" and "GRANT ONCE allowed: No".

## Scene 4 — Site live (ts_site)
1. New intelligent task chat. Paste the granted-scope ASK prompt (scope `/volume1/TS_REQUESTS/ts_site/granted`) with the supplier question. Show steps running; slow down on the answer.
2. Optional: new chat, edition-2 view ASK (scope `/volume1/TS_VIEW_SITE`) showing "not in your approved view… REQUEST".

## Scene 5 — Finance live (ts_finance)
1. New chat, ASK with scope `/volume1/TS_VIEW_FINANCE` and the supplier question in one prompt ("answer from that file only"). Slow down on the answer.

## Scene 6 — Quality live (ts_quality)
1. New chat, ASK with scope `/volume1/TS_VIEW_QUALITY`, same question. Slow down on "not present in the approved scope… request".

Closing caption (editor): "Same question, three people, three different answers — decided by the owner's rules and enforced by NAS permissions."
