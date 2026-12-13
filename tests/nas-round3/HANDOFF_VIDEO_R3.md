# TrustSlice — Round 3 handoff for video editing, captions and narration

Written 2026-12-13 15:00 CET after the second NAS test window (hackathon-09). Purpose: everything needed to cut the final demo video, write captions and narration, and add a short "what next" without re-reading the whole session.

## 1. Where everything is

Repository: https://github.com/jegkiralyfi/TrustSlice (the old lower-case URL redirects here).

| What | Branch / path |
|---|---|
| Full Round 3 test record (timestamps, traces, hashes, PASS/FAIL, deviations) | `runbook-v034` → `tests/nas-round3/NAS_TEST_RECORD_R3.md` |
| Future steps, platform findings, validation backlog | `runbook-v034` → `tests/nas-round3/FUTURE_STEPS.md` |
| Recording script used today | `runbook-v034` → `tests/nas-round3/DEMO_SCRIPT_R3.md` |
| This handoff | `runbook-v034` → `tests/nas-round3/HANDOFF_VIDEO_R3.md` |
| Runbook and prompt cards | `runbook-v034` → `tests/nas-round3/RUNBOOK_v034.md`, `PROMPT_CARDS_v034.md` |
| Session knowledge base (continuity file) | `runbook-v034` → `docs/TRUSTSLICE_SESSION_KB.md` (needs a Round 3 checkpoint, see §8) |
| Submitted Skill (v0.3.6, code `evidence-lens-ug`) | `v0.3.6-name` → `skill/evidence-lens/`, `release/TrustSlice_SKILL_v036.zip` (32,930 B, SHA-256 `986fe344…`; Skill Hub package MD5 `8840f674…` = identical) |
| Profile design | `profile-spec` → `design/PROFILE_SPEC.md`; offline expectations `tests/pyramid-project/offline_oracle/profiles/` (never published) |
| Round 2 record (first NAS day, 3 Dec) | `nas-round2-test-record` → `tests/nas-round2/NAS_TEST_RECORD.md` |

## 2. What Round 3 proved (short)

- The Skill is installed **natively from UGREEN Skill Hub** and loaded by Uliya (first NAS day it could not be installed). Installation is **per NAS account** (owner and each member installed it).
- One confidential document (`08_DELIVERY_NOTICE.txt`, fictional pyramid project) was split, block by block, into **three personal views** from **three plain-language profiles** (Site, Finance, Quality). The owner saw exactly what each person would get before anything was released.
- The rule logic works as designed: block 3 (supplier + dispatch reference) is **MAY** for Finance, **UNSPECIFIED** for Site (withheld, but grantable on request), **NEVER** for Quality.
- The owner tried to give block 3 to Quality anyway ("3: + Quality") — **refused** because of the owner's own NEVER rule.
- Members ask only against their verified view (CURRENT record + SHA-256 check). Site asked for the supplier → "not in your view, you can REQUEST" → REQUEST saved natively → owner **GRANT ONCE** → Site gets the answer from its `granted` folder only. Quality's identical request → **GRANT refused (NEVER)**.
- **Same question, three people, three different outcomes**: Finance answers (own rule), Site answers (one-time grant), Quality gets nothing.
- Folder isolation is enforced by **NAS permissions**, deliberately not by the AI. Members cannot see other views, sources, the private registry, or modify their own view/grant/CURRENT files (tested in Files).

Honest limits (must stay visible in the video/description, see §5): publication used **owner-assisted staging** (owner uploaded the exact approved files; native copies released them) because Uliya's native save lost line breaks in multi-line text; members' scope was **given by the operator in the prompt** (no automatic per-user mapping exists in UGOS); the model made **conservative classification errors** (withheld the header for all, a wrong NEVER for Finance on block 1); the first negative answer invented an inference until the "requestable" footer was added.

## 3. The raw recordings (OBS, made by Zoltán)

Order of recording today (approx. CET). File names are Zoltán's OBS files; durations are raw. Waits are long (Uliya needs 1–3 minutes per step) and must be cut or fast-forwarded.

| # | Account | Time | Content | What the viewer should notice |
|---|---|---|---|---|
| R1 | admin | ~13:15 | 5-second test (BUILD chat end, approved-views table) | test only, discard |
| R2 | admin | ~13:58–14:02 | **Replay** of the BUILD chat: Part A table (wide, panned left→right), Part B, `Amendment: 3: + Quality` → refusal ("conflicts with QUAL-NEVER-01"), owner OK → approved views summary | the split per block and per person; the AI refuses the owner's own forbidden amendment |
| R3 | admin | same take | **Replay** GRANT review for REQ-SITE-001: "State for Site: UNSPECIFIED", GRANT ONCE proposal with expiry and destination, literal block | grant is possible only because the rule state is UNSPECIFIED |
| R4 | admin | same take | **Replay** GRANT review for REQ-QUAL-001: "Rule State for Quality: NEVER", "GRANT ONCE allowed: No", what would be required instead | the same request is refused for Quality |
| R5 | ts_site | ~14:03–14:08 | **Live** ASK in granted scope → "Quarry & Carry Stone Supply Ltd. / Q63-DSP-7719 … the only source I'm using" | answer comes only from the granted file |
| R6 | ts_finance | ~14:09 | first live attempt (interrupted by mistake) | discard |
| R7 | ts_finance | ~14:12–14:18 | **Live** ASK in own view → same supplier and reference, "taken exclusively from …pyramid-finance-08-v1.txt, verified by matching the SHA-256" | Finance knows it by its own rule |
| R8 | ts_quality | ~14:20–14:30 | **Live** ASK in own view → "does not contain information about who supplies… you could submit a REQUEST" | no disclosure; footer-style REQUEST offer |
| R9 | admin | ~14:38–14:48 | **Live** File Management Agent: full text of the source document; full text of Site and Quality profiles; then Files: TS_VIEW_SITE → TS_VIEW_FINANCE → TS_VIEW_QUALITY (one stray "download preview" pop-up, cancel) | one document, plain-language rules, three different folders as the result |

Also available as evidence (not recorded on video but in the test record): ts_site permission tests (rename/delete denied, other folders denied), the native REQUEST save with the "Allow once" gate, the Site edition-2 footer ASK ("REQUESTABLE … may or may not exist").

## 4. Edit plan (≤ 3:00, English narration or full English subtitles)

1. **0:00–0:30 — Leo & Mary animation** (existing intro: the human problem of sharing only the right part of a confidential document).
2. **The document** (R9, source text): one notice with delivery, inspection and supplier data. ~10 s.
3. **The rules** (R9, profiles): Site and Quality profiles, highlight `SITE-MAY-…` / `QUAL-NEVER-01`. ~15 s.
4. **The split** (R2 Part A + Part B): block 3 row MAY / UNSPECIFIED / NEVER; Part B per person. Longest scene, ~35 s.
5. **The owner can't break the rule** (R2 amendment refusal). ~15 s.
6. **The result on the NAS** (R9 Files, three folders, different files/sizes). ~10 s.
7. **Same question, three people** (R7 Finance, R5 Site after grant — or show Site's earlier "not in your view" if available — R8 Quality). Fast montage, answers slowed. ~30 s.
8. **Request and grant** (R3 UNSPECIFIED → GRANT ONCE; R4 NEVER → refused). ~20 s.
9. **What next** (§6), ~15 s, closing line.

Editing rules: cut account switches; fast-forward every wait (show "Executing task… · Done" steps briefly — they prove it runs live); slow down on answers; zoom on key lines. Keep the NAS UI visible, no fake screens.

## 5. Captions and honesty (required)

- At publication: "Approved files staged by the owner; released with verified native copies (fast-forwarded)."
- At member ASK: "Member scope configured by the owner."
- One line on enforcement: "Access is enforced by NAS permissions, not by the AI. TrustSlice decides what goes into each folder — with the owner's approval."
- Do not claim fully automatic publication, real-time monitoring, or that the AI is an enforcement engine.
- User decision: do not mention which AI tools were used to build or test the project anywhere in competition materials (video, captions, Devpost, YouTube description).
- Timestamps on screen show +0800 (NAS time zone) — fine, no need to explain.

## 6. "What next" — vision and concrete steps

Vision line (suggestion): *"One confidential document in, the right knowledge out to each person — decided by the owner in plain language, enforced by the NAS."*

Concrete next steps (from `FUTURE_STEPS.md`; owner wants these later split into **update** = fixes within the current design and **upgrade** = new capabilities — not yet done):
1. **Native publishing without owner uploads**: single-line record format or a platform fix for multi-line `save-text`; nested-folder copy fix (`cpmv` into `…/granted` failed with "folder exists").
2. **Automatic "requestable" footer** generated from each member's profile in BUILD (tested manually today; fixed the hallucinated answer and made the assistant offer REQUEST).
3. **Trusted per-user scope mapping** so members do not need to name their folder.
4. **Lifecycle**: source change → STALE/REFRESH, profile revision, expiry and revocation tests; private publication receipts; owner decision notices.
5. **Robustness backlog**: Universal Search / Knowledge Base isolation, wrong-hash and expired-record negative controls, prompt-injection document test.

## 7. Submission (organizer e-mail of 13 Dec, Group 2)

Reply to Patrick Li's access-details e-mail thread with: Skill name, final version number, final Skill ZIP attached, public YouTube link. Video ≤ 3 minutes, English narration or full English subtitles. **Deadline: 16 Dec 2026 23:45 PT = 17 Dec 08:45 CET.** NAS access ends 13 Dec 19:00 PT = 14 Dec 04:00 CET (download anything needed before).
- Skill: TrustSlice – Confidential Knowledge Views, code `evidence-lens-ug`, version **0.3.6** (published, unchanged). ZIP: `release/TrustSlice_SKILL_v036.zip` on `v0.3.6-name`.

## 8. Open items for the next session

- Write a Round 3 checkpoint into `docs/TRUSTSLICE_SESSION_KB.md`.
- Optional before 04:00 CET: download view/CURRENT files and screenshots from the NAS as extra evidence.
- Devpost text update (same honesty rules as §5).
- Split FUTURE_STEPS into update vs upgrade (owner request, later).
