# Demo rehearsal notes (UGOS Uliya, 3 Dec 2026)

Prompts that worked in the rehearsal. `00X` = the take's request number.

## Off-camera setup (every Uliya session)

1. Uliya → Document Agent → `+` → From NAS → Shared Folder → TrustSlice → skill → evidence-lens → SKILL.md → Confirm.
2. `ts_site`: "Follow the attached SKILL.md in this conversation. I am ts_site. My approved view folder is /volume1/TS_VIEW_SITE and my requests folder is /volume1/TS_REQUESTS/ts_site. Answer my questions only from my view folder. Reply with one short line: Ready."

## Scene 2 — ts_site Files

Files → Shared Folder: `TrustSlice`, `TS_REQUESTS`, `TS_VIEW_SITE` only. Works.

## Scene 3 — question outside the view

"Who supplies lot LB-PYR-001?" → "The provided documents do not contain information about who supplies lot LB-PYR-001 …", source `pyramid-site-08-v1`. Works.

## Scene 4 — request card

- Card: "Write the request card as plain text in your reply only, one field per line, no markdown. ID REQ-ts_site-00X, requester ts_site, owner admin, status PENDING_OWNER. Need: the supplier of lot LB-PYR-001. Reason: call them if the truck is late." → six clean lines.
- Save: "Approved. Save exactly this card text, unchanged, as /volume1/TS_REQUESTS/ts_site/REQ-ts_site-00X.txt. If that path fails, do not save anywhere else." → pending call has `--content` with real line breaks; Allow once; file size equals the card (151 B for REQ-003).

Do not use (failed in rehearsal):
- "Request it from the owner …" → Uliya searched the documents for a "request card".
- "Run the REQUEST workflow … don't save yet" and "Send it: save exactly this card …" → pending write **without `--content`**; declined.
- Card without "no markdown" → saved with literal `\n` (185 B instead of 174 B).

Rule for every take: read the pending call before Allow once; decline any write without `--content`.
