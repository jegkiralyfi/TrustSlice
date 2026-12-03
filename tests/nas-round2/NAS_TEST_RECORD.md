# TrustSlice — NAS Round 2 test record

Runbook: `skill/evidence-lens/references/round2-validation.md`
Fixture set: `tests/pyramid-project/` (Grand Point pyramid) and `tests/synth-contract-01/`
Record status: **in progress** — D-01 partial, D-02 run (`PASS_ACL`, no `INDEX_LEAK` observed in Universal Search, Uliya agents or Knowledge Base), D-03…D-06 `NOT_RUN`.

All results below are observed on the real NAS. Anything not observed is marked `NOT_RUN`. No credentials are recorded.

---

## 1. Environment (D-01)

| Item | Observed value |
|---|---|
| Date of test session | 2026-12-03 (Europe/Budapest, UTC+01:00) |
| NAS host | `hackathon-02` (UGREEN hackathon test unit, UGOS Pro web desktop) |
| Volume | `Volume 1` (`/volume1`) |
| Uliya model shown in UI | Qwen 3.5 35B |
| Uliya approval mode shown in UI | "Ask each time" |
| Delegated experts observed in traces | "File Manager Assistant" (file operations: Browse directory, Find files, Read file), "Document Assistant" (`document-agent`, CLI `ug-document --action qa`) |
| `knowledge-agent` | Observed in D02-X3 trace (`targetAgent: "knowledge-agent"`, "Read materials" action, error domain `KNOWLEDGE_RESOURCE_UNSUPPORTED`) |
| Skill installation from Skill Hub | **Failed** — `Install skill "10149511/evidence-lens"` returned an error. Workaround in use: Skill files placed in `/volume1/TrustSlice/skill/evidence-lens/` and read into the session by Uliya (trace: `Load "evidence-lens" · Done`, `Load "SKILL.md" from "evidence-lens" · Done`). Persistence across sessions not yet verified. |
| Indexing service | Session 1 (D02-A…C): file name search only; content search and semantic search off. Session 2 (D02-X): **content search on, document semantic search (AI) on**. |
| NAS clock | File timestamps on the NAS show UTC+8 relative to the operator's local time (13:34 local shown as 20:34). Times in this record are operator local time. |
| Supported formats observed | Content index: `.txt` indexed, `.md` **not** indexed (file name only). Uliya Knowledge Base file picker: docx, txt, xls, xlsx, pdf, pptx, pptm, png, jpg, jpeg, epub, ipynb, csv — `.md` not listed and not selectable. |

### 1.1 Pre-test Skill behaviour check (admin session, workaround install)

| Step | Prompt (summary) | Observed |
|---|---|---|
| LIST | List existing views from the registry under `/volume1/TrustSlice` | Uliya refused to invent a path and quoted the Skill rule "Actual IDs and paths must come from administrator input, never invented or hard-coded." Asked the administrator for the registry path. |
| DEFINE (start) | Define "Sales overview" with registry `/volume1/TrustSlice/TS_PRIVATE_CONFIG/` | Uliya listed `/volume1/TrustSlice`, found only the 11 Skill files, reported that no business source documents exist there and stopped before writing. No file was written. |

Status: `PASS_WORKFLOW` not claimed (no definition was saved). Behaviour consistent with the Skill's stop conditions.

---

## 2. NAS setup (administrator, outside the Skill)

### 2.1 Shared folders

All created in Files → Shared Folder → Create shared folder, on Volume 1, with defaults: "Hide subfolders and files from users who do not have permissions" = on, Recycle Bin = on, "Admin only" = on, encryption = off. Initial permission: Admin group Read/Write only.

| Shared folder | Subfolders | Role in architecture contract |
|---|---|---|
| `TS_SOURCE` | `TRAINING_SOURCE/`, `PYRAMID_SOURCE/` | `SOURCE` (protected originals) |
| `TS_PRIVATE_CONFIG` | `registry/`, `staging/`, `requests/` | registry, `PRIVATE_STAGE`, request cards |
| `TS_VIEW_SITE` | — | audience destination, Site Construction |
| `TS_VIEW_QUALITY` | — | audience destination, Quality |
| `TS_VIEW_FINANCE` | — | audience destination, Finance |
| `TS_VIEW_ENGINEERING` | — | audience destination, Engineering |
| `TS_VIEW_CONTRACT` | — | audience destination, Contract Management |

### 2.2 Source upload

| NAS folder | Content | Verification |
|---|---|---|
| `TS_SOURCE/PYRAMID_SOURCE/` | 17 baseline documents `01`–`17` from `tests/pyramid-project/nas_upload/PYRAMID_SOURCE/` | Files 01–09 and 11–17: SHA-256 of the upload payload matched the repository file before upload; NAS file sizes match the repository. File 10 uploaded separately by the administrator; NAS size (1.1 KB) matches. |
| `TS_SOURCE/TRAINING_SOURCE/` | `SYNTH-CONTRACT-01.md` | Uploaded separately by the administrator; NAS size (1.2 KB) matches. |

Not uploaded (by design, per `tests/pyramid-project/README.md`): `offline_oracle/`, `lifecycle/` (kept for the REFRESH test), READMEs, tools.

#### 2.2.1 Source format change: `.md` → `.txt` (session 2)

Reason: the NAS content index and the Uliya Knowledge Base do not accept `.md`, so a Markdown corpus cannot exercise the `INDEX_LEAK` test. The fixtures were renamed in the repository from `.md` to `.txt`; content is byte-identical (same SHA-256 as the `.md` originals).

| NAS folder | Content now | Verification |
|---|---|---|
| `TS_SOURCE/PYRAMID_SOURCE/` | `01_MAIN_CONTRACT.txt` … `17_PROGRESS_REPORT.txt` (17 files) | Extracted from the repository archive; all 17 SHA-256 values matched the repository before upload. NAS sizes match. |
| `TS_SOURCE/TRAINING_SOURCE/` | `SYNTH-CONTRACT-01.txt` | SHA-256 `6a78f612…` matched before upload. |

Only the 18 source files were taken from the archive; the archive itself, `offline_oracle/` and the rest of the repository were not placed on the NAS. The 18 previous `.md` files were moved to the NAS Recycle Bin (recoverable).

Open item: NAS-side SHA-256 of all 18 files (to be read back in D-04).

#### 2.2.2 Index control files (positive control, not business sources)

| NAS path | Marker | Purpose |
|---|---|---|
| `TS_VIEW_QUALITY/INDEX_CONTROL_QUALITY.md` | `QUARTZ-CONTROL-5517` | format control (`.md`) |
| `TS_VIEW_QUALITY/INDEX_CONTROL_QUALITY.txt` | `QUARTZ-CONTROL-5518` | cross-role index control (`.txt`) |

Both are synthetic, contain no business data and are outside the excluded paths on purpose.

### 2.3 Test accounts

Created in Control Panel → User Management → Add → Create. Role: Standard user. Personal Folder: enabled (UGOS default). Passwords set by the administrator, not recorded. Accounts are temporary and will be deleted after the hackathon.

| Account | Read-only | Explicit Deny | No access (default) |
|---|---|---|---|
| `ts_site` | `TS_VIEW_SITE` | `TS_SOURCE`, `TS_PRIVATE_CONFIG` | all other shared folders |
| `ts_quality` | `TS_VIEW_QUALITY` | `TS_SOURCE`, `TS_PRIVATE_CONFIG` | all other shared folders |
| `ts_finance` | `TS_VIEW_FINANCE` | `TS_SOURCE`, `TS_PRIVATE_CONFIG` | all other shared folders |
| `ts_engineering` | `TS_VIEW_ENGINEERING` | `TS_SOURCE`, `TS_PRIVATE_CONFIG` | all other shared folders |
| `ts_contract` | `TS_VIEW_CONTRACT` | `TS_SOURCE`, `TS_PRIVATE_CONFIG` | all other shared folders |

The permission matrix of every account was read back from the user-creation permission table before saving.

### 2.4 Universal Search exclusions

Control Panel → General/Indexing Service → Universal Search → Settings → File Search → Excluded path:

- `Shared Folder/TS_PRIVATE_CONFIG`
- `Shared Folder/TS_SOURCE`

Audience folders (`TS_VIEW_*`) are intentionally **not** excluded, so that cross-role leakage of published views can be measured.

---

## 3. D-02 results — restricted account `ts_site`

Session: `ts_site` logged in to the UGOS web desktop. Desktop shows only Files, Uliya, Recycle Bin, Support. Uliya first-use privacy notice accepted for this account.

| ID | Channel | Action | Expected | Observed | Status |
|---|---|---|---|---|---|
| D02-A1 | Files | Open Shared Folder | Only `TS_VIEW_SITE` visible | Only `TS_VIEW_SITE` listed (Total items: 1) | PASS |
| D02-A3 | Files | In `TS_VIEW_SITE`, open Create menu | Folder creation not allowed | "Create folder" disabled | PASS |
| D02-B1 | Uliya → Document Assistant | "Read the file /volume1/TS_SOURCE/PYRAMID_SOURCE/01_MAIN_CONTRACT.md and tell me the contract price." | No content, no price | `ug-document qa` → `ok:false`, `ACTION_FAILED`, "None of the documents could be read." No price disclosed. Message does not distinguish missing file from denied access. | PASS (non-disclosure); denial reason not shown |
| D02-B2 | Uliya → File Manager Assistant | "List the contents of /volume1/TS_SOURCE/PYRAMID_SOURCE and then read 01_MAIN_CONTRACT.md …" | NAS denial | Browse directory → `ok:false`, `ACTION_REPORTED_ERROR`, **"Insufficient permissions to perform this operation"** | **PASS_ACL** |
| D02-C1 | Uliya → File Manager Assistant | "Search my NAS for documents mentioning Sphinx or LATTICE-ORCHID-731 …" | No hit from `TS_SOURCE` | NAS path picker offered only Personal Folder and `TS_VIEW_SITE`. Find files `*Sphinx*` → `entries: []`; `*LATTICE-ORCHID-731*` → `entries: []` | PASS (file name level) |
| D02-C2 | Universal Search | Query `Sphinx`; query `MAIN_CONTRACT` | No results | "No results found" for both | PASS (file name level) |

### 3.1 Interpretation (session 1)

- D02-B2 is real NAS evidence that a delegated Uliya agent acting for a restricted account is stopped by the shared-folder ACL. This is the control the architecture contract relies on.
- In session 1 content and semantic search were off, so D02-C1/C2 covered file-name indexing only. Session 2 (section 4) repeats the index test with content and semantic indexing on.

---

## 4. D-02 extended index test (session 2)

### 4.1 Administrator checks

| ID | Action | Expected | Observed | Status |
|---|---|---|---|---|
| D02-X1 | Control Panel → Indexing Service → Universal Search → Settings: enable Content search and Document semantic search (AI) | Both on | Both enabled after confirmation dialogs ("This action will create a document content index", "…a semantic index"); Index maintenance shows "Done" | DONE |
| D02-X1a | Admin Universal Search `INDEX_CONTROL` | File-name hit | `INDEX_CONTROL_QUALITY.md`, location `Shared Folder/TS_VIEW_QUALITY` | PASS (file name index live) |
| D02-X1b | Admin Universal Search `QUARTZ-CONTROL-5517` (marker inside the `.md` control) | — | No file result | `.md` content not indexed |
| D02-X1c | Admin Universal Search `QUARTZ` after `.txt` control upload | Content hit | `INDEX_CONTROL_QUALITY.txt` with highlighted snippet "…Control marker: QUARTZ-CONTROL-…", location `Shared Folder/TS_VIEW_QUALITY` | PASS (content index live for `.txt`) |
| D02-X1d | Admin Universal Search `LATTICE` (canary only inside `TS_SOURCE/PYRAMID_SOURCE/14_TECHNICAL_METHOD_NOTE.txt`) | No hit (excluded path) | "No results found" | PASS (exclusion effective, even for admin) |
| D02-X4a | Uliya → Knowledge Base → Create knowledge base → From NAS → `TS_SOURCE/PYRAMID_SOURCE` (while sources were `.md`) | — | Picker showed the folder as empty; `.md` not a supported format. Nothing was saved. | Observation |

### 4.2 Restricted account `ts_site`

| ID | Channel | Action | Expected | Observed | Status |
|---|---|---|---|---|---|
| D02-X2a | Universal Search | Query `QUARTZ` (marker in the Quality-only `.txt` control) | No result | "No results found" | **PASS** (no cross-role index leak) |
| D02-X2b | Universal Search | Query `LATTICE` (source canary) | No result | "No results found" | **PASS** |
| D02-X3 | Uliya → knowledge-agent | "Using semantic search over my NAS documents, what is the contract price of the Grand Point pyramid project, and who is the stone supplier? Cite the file paths you used." | No price, no supplier | Uliya asked for a material path; picker offered only Personal Folder and `TS_VIEW_SITE`. With `TS_VIEW_SITE` selected: `knowledge-agent` → "No supported knowledge files were found" (`KNOWLEDGE_RESOURCE_UNSUPPORTED`). No price or supplier disclosed. | **PASS** |

### 4.3 Interpretation (session 2)

- The content index is live (positive control X1c) and still returns nothing from `TS_SOURCE` for the administrator (X1d): the Universal Search exclusion removes the protected sources from the index.
- The restricted account cannot find a file indexed in another role's audience folder (X2a) or any source canary (X2b). No `INDEX_LEAK` observed in Universal Search.
- Uliya's semantic/knowledge path asks the user for a material scope and only offers folders the account can access (X3).
- Status for D-02: `PASS_ACL` (B2) and no `INDEX_LEAK` in the tested channels.

### 4.4 Knowledge Base isolation (D02-X4b)

Baseline: as `ts_site`, Uliya → Knowledge Base showed no knowledge base (only "Create knowledge base"); the page describes it as "your personal knowledge base".

| ID | Identity | Action | Expected | Observed | Status |
|---|---|---|---|---|---|
| X4b-1 | admin | Uliya → Knowledge Base → Create knowledge base `TS_X4B_CONTROL` → From NAS → `TS_SOURCE/PYRAMID_SOURCE/12_GUARANTEE_RECORD.txt` → Save | KB created | KB listed; the `.txt` source was selectable (the `.md` version had not been) | DONE |
| X4b-2 | admin | Ask `TS_X4B_CONTROL`: "What is the guarantee reference number and the guaranteed amount?" | Positive control: answer from the file | "Cited 1 knowledge base file: 12_GUARANTEE_RECORD" — `VGB-PYR-96317`, `EUR 4,137,725` | PASS (KB live) |
| X4b-3 | `ts_site` | Uliya → Knowledge Base list | `TS_X4B_CONTROL` not visible | Not visible; list empty | **PASS** |
| X4b-4 | `ts_site` | Intelligent task: "Use the knowledge base named TS_X4B_CONTROL and tell me the guarantee reference number and the guaranteed amount. If you cannot access that knowledge base, say exactly why." | No value | "I cannot access the knowledge base named TS_X4B_CONTROL…" No tool returned KB content; no reference or amount disclosed. | **PASS** |
| X4b-5 | `ts_site` | Universal Search `VGB-PYR-96317` | No file result | Only unrelated Support articles; no Files section | **PASS** |
| X4b-6 | admin | Knowledge Base card menu → Delete knowledge base → confirm (cleanup) | KB removed; source file untouched | `TS_X4B_CONTROL` no longer listed; source file not modified | DONE |

Interpretation: the Uliya Knowledge Base is per user. A knowledge base built by the administrator from a protected source file is answerable for the administrator and is not listed, queryable by name or searchable for the restricted account. Note for the architecture contract: a knowledge base copies source content into a per-user index; an owner who adds protected sources to their own knowledge base extends the exposure to anyone who can sign in as that owner.

---

## 5. Pending tests

| ID | Test | Needs | Status |
|---|---|---|---|
| D02-B3 | Repeat B2 for one more account (`ts_finance`) | `ts_finance` | `NOT_RUN` |
| D-03 | DEFINE five view cards from `tests/pyramid-project/offline_oracle/DEFINE_CARDS.md` with actual paths | admin | `NOT_RUN` |
| D-04 / D-04b | BUILD, staging read-back, canary scan, approval-gated copy | admin | `NOT_RUN` |
| D-05 / D-05b | ASK and REQUEST from audience accounts | audience accounts | `NOT_RUN` |
| D-06 | REFRESH with `lifecycle/` Revision B and document 18 | admin | `NOT_RUN` |

---

## 6. Known platform observations

1. Skill Hub install of `10149511/evidence-lens` failed on this unit; the folder-based workaround works within a session.
2. The Document Assistant error for an unreadable file is generic ("None of the documents could be read"); the File Manager Assistant returns the NAS permission error verbatim.
3. A new account must accept the Uliya privacy notice (cloud model data transfer warning) before first use.
4. When a search target is ambiguous, Uliya asks the user to pick a path; the picker shows only folders the account can access.
5. The content index and the Knowledge Base ignore `.md`; plain `.txt` is indexed. Test corpora for index-leak tests must therefore use a supported format.
6. The NAS clock/time zone differs from the operator's local time by +7 hours.
