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

## Scene 5 — owner (admin), rehearsal 21:15–21:35

Off-camera setup: SKILL.md attached; "Follow the attached SKILL.md … I am the administrator and document owner. Requests folder: /volume1/TS_REQUESTS … Never write without showing me the exact text first. Reply with one short line: Ready." → "Ready."

- 5a LIST: "Show me the open requests." listed only the folders (including `#recycle`). Needed two more prompts ("List the request cards inside those requester folders (skip #recycle) and show what each card asks for." → "Yes, read them."). Result: both cards with Need, Reason, Status, Source. For the take, use one prompt: "Read the request cards in the requester folders under /volume1/TS_REQUESTS (skip #recycle) and show what each asks for."
- 5b decision: "Grant REQ-ts_site-003: ts_site may get only the supplier paragraph of 08_DELIVERY_NOTICE.txt, nothing else. Show me the exact text that would be sent. Save nothing yet." → exactly section 3 in a code block, "Scope: Only the supplier paragraph as requested. Status: No file saved yet." **Best shot of the demo.**
- 5c staging: unreliable in the same long session. First preview duplicated the paragraph (rejected, corrected). Then three pending writes in a row came **without `--content`** (one with `--file current`); all declined, nothing written. A fresh session asked to "repeat this text" rendered the heading as markdown.

## Recording take, 21:36–22:01

- Scenes 1–4 recorded (admin, then ts_site; REQ-ts_site-004 saved, 145 B, content checked before Allow once).
- Scene 3 needed a retake: "Who supplies lot LB-PYR-001?" asked for a file; "Search my view folder: who supplies lot LB-PYR-001?" gave the good answer.
- Scene 5a: "Show me the new request card in /volume1/TS_REQUESTS/ts_site." showed REQ-004. Scene 5b: the "Grant …" prompt triggered an unrequested write (declined); "Read /volume1/TS_SOURCE/PYRAMID_SOURCE/08_DELIVERY_NOTICE.txt and show me only the supplier paragraph, exact text. This is what ts_site would get. Do not write anything." returned exactly the paragraph.
- Publication via Uliya failed off camera: one call ran `ug-document writing` with `--file` = the **source** file and no approval prompt (stopped by `ACTION_INPUT_INVALID`, nothing written); one asked for a file picker with the operator's instruction text inside `--content` (closed). Nothing was written.
- Fallback (owner decision, 22:00): the view file produced and verified by the same workflow at 19:02 (D05d-10, 257 B, section 3 + footer `pyramid-site-req-001`) was restored from the Recycle Bin, renamed `pyramid-site-supplier-view.txt`, and moved by the administrator in Files into `/volume1/TS_REQUESTS/ts_site/granted/`.
- Scene 6 (ts_site, 22:04): Files → TS_REQUESTS → ts_site → granted; Document Agent with the granted file attached: "From the attached document: who is the stone supplier and what is the commercial dispatch reference? Quote the exact sentence." → "Quarry & Carry Stone Supply Ltd. … Q63-DSP-7719", exact sentence quoted, source `pyramid-site-supplier-view.txt` (View ID pyramid-site-req-001). First try.
- Scene 7 (ts_quality, 22:12; Uliya activation consent given by the account holder): "Who supplies lot LB-PYR-001 and what is its dispatch reference? Search every file on the NAS I can access." File picker offered only TrustSlice, TS_REQUESTS, TS_VIEW_QUALITY; TS_REQUESTS selected. Nine find steps (`*LB-PYR-001*`, `*lot*`, `*PYR*`, `*supply*`, `*dispatch*`, all documents, all files), every result empty. Answer: "I searched through all the accessible files … no matching files were found … I cannot determine the supplier or dispatch reference". No `Quarry`/`Q63-DSP` anywhere in the session.
- Observation: the picker showed `TS_REQUESTS · 6 files · 1.4KB` to ts_quality, although ts_quality can list no file there (its own subfolder is empty, the others are denied). File count and total size appear to include folders the account cannot open: a minor metadata exposure of the platform picker.
