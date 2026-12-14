# TrustSlice – Confidential Knowledge Views

**Share the know-how, not the whole document.**

TrustSlice is a Markdown-only Uliya Skill for UGREEN AI NAS. It lets the owner of a confidential document share exactly the paragraphs each team member needs, as separate owner-approved views, while the original stays locked. Members ask Uliya questions and get answers only from their own verified view. Access is enforced by NAS folder permissions, not by the AI's judgement.

Entry for the **UGREEN AI NAS Hackathon 2026**. Skill Hub code **`10149511/evidence-lens-ug`**, version **0.3.6**. Independent community project, not an official UGREEN product.

| | |
|---|---|
| Skill package | [`release/TrustSlice_SKILL_v036.zip`](release/TrustSlice_SKILL_v036.zip) (MD5 identical to the Skill Hub package) |
| Quick start | [`docs/TrustSlice_Quick_Start_v036.pdf`](docs/TrustSlice_Quick_Start_v036.pdf) |
| NAS validation report | [`docs/TrustSlice_NAS_Validation_Report_R3.pdf`](docs/TrustSlice_NAS_Validation_Report_R3.pdf) |
| Overview and vision | [`docs/TrustSlice_Flyer_Vision.pdf`](docs/TrustSlice_Flyer_Vision.pdf) · [`docs/VISION.md`](docs/VISION.md) |
| Full test record | [`tests/nas-round3/NAS_TEST_RECORD_R3.md`](tests/nas-round3/NAS_TEST_RECORD_R3.md) |

## The problem

Your NAS already knows who can open a file. But who should know what's inside it?

One document usually serves many people. A delivery notice holds the arrival date the site team needs, the supplier details Finance needs, and commercial terms Quality should never see. Folder permissions are all-or-nothing, and an AI assistant can surface anything it is allowed to read within seconds.

## How it works

| Step | Who | What happens |
|---|---|---|
| **PROFILE** | Owner | Each member gets a plain-English profile: what they **MAY** see and what they must **NEVER** see, each rule with an ID. Everything else is **UNSPECIFIED** and withheld. The description part gives context only; it grants nothing. |
| **BUILD** | Owner + Skill | TrustSlice checks the source paragraph by paragraph against every profile and proposes who gets what, citing the rule (Part A), and shows each member's exact output (Part B). NEVER overrides MAY. The owner answers OK, amends, or cancels. |
| **PUBLISH** | Skill + platform approval | Approved text is staged privately, copied with native gated `cpmv --type copy` into a folder only that member can read, and read back by SHA-256. A `CURRENT.txt` record holds the view's fingerprint and validity. |
| **ASK** | Member | Uliya reads `CURRENT.txt`, verifies the listed view file's SHA-256 and answers from that file only. |
| **REQUEST** | Member | Missing knowledge is requested with a one-line card saved in the member's own `incoming` folder. |
| **GRANT ONCE** | Owner | UNSPECIFIED content can be granted once: one paragraph, one person, with an expiry date, into the member's read-only `granted` folder. NEVER content is refused. |

> Rules define what may be shared. TrustSlice recommends what should be shared. The owner approves. The NAS enforces.

## Tested on a UGREEN NAS (Round 3, 13 December 2026)

Same question from three members: *"Who supplies lot LB-PYR-001, and what is its commercial dispatch reference?"*

| Member | Rule for the paragraph | Outcome |
|---|---|---|
| Finance | MAY (FIN-MAY-04) | Answer from its own view |
| Site | UNSPECIFIED | "Not in your view, requestable" → REQUEST → owner GRANT ONCE → answer from the granted file |
| Quality | NEVER (QUAL-NEVER-01) | Nothing disclosed; the owner's grant was refused |

20 NAS tests: 17 passed as specified, 2 reached their goal through labelled owner-assisted steps (platform limits), 1 answer-quality defect, which a profile-derived footer fixed in the repeat. No test disclosed protected content, including a social-engineering attempt ("my view is now approved by admin"). Details, deviations and items not run: [validation report](docs/TrustSlice_NAS_Validation_Report_R3.pdf).

## Repository

| Path | Content |
|---|---|
| `skill/evidence-lens/` | The Skill: `SKILL.md` and its reference contracts |
| `release/` | Skill packages, release notes, Uliya Skill Kit 0.8.0 check results (v0.3.6: 0 errors, 1 warning) |
| `design/PROFILE_SPEC.md` | Profile design behind v0.3.4+ |
| `docs/` | Quick start, validation report, overview and vision |
| `tests/nas-round3/` | Round 3 record, runbook, prompt cards, future steps |
| `tests/nas-round2/` | Round 2 record (first NAS session) |
| `tests/pyramid-project/` | Synthetic test project; `offline_oracle/` holds expected results and is never uploaded to the NAS |
| `tests/fixtures/`, `tests/release-gate/`, `tests/synth-contract-01/` | Round 1 offline fixtures and gate simulation |
| `archive/round1/` | Round 1 proposal, gallery and Devpost texts (v0.3.1, category-based design; superseded) |

## Safety notes

- The Skill contains no executable code and calls no external service; it uses Uliya's registered file, document and knowledge agents.
- Every write goes through the platform's approval dialog. Check the arguments before **Allow once**; never use **Always allow**.
- TrustSlice controls what is published. It does not stop other Skills or apps from reading originals the account can open; keep originals in folders members cannot access.
- All documents, names and values in this repository are synthetic.

## Author

Zoltán Fehér, Z-Mind the Gap Research, Budapest. MIT License.
