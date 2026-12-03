# Guided setup, safe recovery and output contracts

## First use

Start with one task: share selected knowledge, ask an approved view, or manage views. For sharing collect only missing fields in two groups: (1) source, audience, purpose, include/exclude categories; (2) actual folder paths and administrator-confirmed access. Propose editable view cards, not permission grants. Reuse verified existing definitions. Show a readiness checklist with observed/confirmed/unknown status:

- Selected source and source scope; actual read access and complete supported extraction.
- Existing protected source, registry/review and staging folders, separate audience destinations and configured requests folder when needed.
- Administrator-configured and tested ACLs. Real denied access, administrator confirmation and index exclusion/visibility checks are separate evidence.
- Registered expert capabilities for each necessary read, hash, save, read-back and copy action, based on actual advertised capabilities or observed returns.
- Authorized source owner and approval path. No audience write until actual approvals and staging checks pass.

When prerequisites are missing, explain exactly what the administrator must supply or verify. Offer a read-only or owner-private preview only when independently safe and explicitly requested. ASK consumers need only their own approved accessible view and safe lifecycle evidence, never private setup records. Keep one authorized project scope per operation.

## Output contracts

| Operation | Success evidence | User-facing result |
|---|---|---|
| DEFINE | completed save, actual outputFile, complete matching read-back | view name/version and next step |
| BUILD | each completed approved copy, matching destination read-back | owner-only status per view, approved and blocked passage counts, next action |
| ASK | authorized view and actual quotation evidence | answer and safe view/edition citation, or NOT_IN_APPROVED_VIEW |
| REQUEST | completed authorized request-card save | ticket, pending-owner status; no content released |
| LIST / REFRESH | actual reads / current hashes and expiry | status per accessible view, unknown explicitly marked |
| REVISE / RETIRE | authorized versioned record update and verified result | new status, required rebuild or manual restriction |

Owner-private receipt: operation, project scope, view ID/version, source fingerprint where applicable, actual stage/destination paths where applicable, observed status and counts, flags, owner decision reference, gateway approval result, read-back outcome and next step. Record observed values only; unknown is explicit. Do not disclose private paths, hashes, excluded information or raw private receipts in audience-facing messages. Do not invent a persistent receipt.

## Failure and recovery

| Status / situation | Safe next action |
|---|---|
| Missing agent/action | Stop affected operation; ask administrator to confirm supported capability. No alternative direct write. |
| Empty lookup or inaccessible path | Stop dependent step; authorized user corrects exact path or permission. No wider search. |
| ACL_UNVERIFIED / INDEX_LEAK | Do not claim isolation; admin verifies access and index boundaries. Block release if required protected boundary cannot be verified. |
| SOURCE_FORMAT_UNVERIFIED / INCOMPLETE_EXTRACTION | Owner may supply a supported, separately approved text export as a new source or exclude it. Rehash and restart source review. |
| FIDELITY_MISMATCH / NEEDS_REVIEW / LEAK_RISK | Owner checks literal wording and context, corrects to exact source or excludes passage. Edited paraphrases are not verbatim extracts. Re-run checks and review. |
| NEEDS_OWNER_REVIEW / waiting_approval | Wait for exact-content/destination decision or native gateway approval. Denial/cancellation is not consent. Verify actual completed result before proceeding. |
| STAGE_UNVERIFIED / INCOMPLETE_READBACK | Verify actual path and result. Read remaining documented offsets if available; if full comparison fails, block. |
| CANARY_LEAK / missing positive passage | Keep staged output private; correct/exclude and obtain fresh content approval; repeat staging checks. |
| PUBLISH_BLOCKED / destination conflict | Confirm current approval, ACL and unique approved destination. Never overwrite or direct-save to audience folder. |
| Uncertain write/copy result | Inspect exact authorized destination and receipts; if exposure possible, POSSIBLE_EXPOSURE until resolved. No blind retry. |
| POSSIBLE_EXPOSURE | Stop further release; alert administrator to restrict/quarantine and investigate. Post-check cannot undo disclosure. |
| NO_APPROVED_VIEW / VIEW_EXPIRED | Ask administrator/owner for verified accessible or renewed view; do not inspect original/private registry. |
| NOT_IN_APPROVED_VIEW | Offer REQUEST or question within this view. Do not confirm whether withheld information exists. |
| STALE / SOURCE_MISSING | Report observed reason; apply stale policy. Rebuild from current source with new review; restrict old copies manually as needed. |

## Checkpoint and resume

No new background task, transaction service or automatic retry. At a safe stopping point report last verified completed step and next required action. Save a private checkpoint only to an existing protected destination with explicit save authorization. A chat summary is not a durable checkpoint.

On resume verify recorded view IDs/versions, paths, receipts, source hashes and authority. Revalidate complete staged content, canaries and approvals before any copy. Source, policy, purpose, content or destination changes invalidate prior approval. For an uncertain write, check exact authorized output before further action; never duplicate or overwrite a completed release. With no reliable checkpoint restart from last verifiable read-only step. Report independent views separately without marking blocked releases successful.

## Synthetic quick start

Use the worked example with synthetic fixtures explicitly selected by the administrator. Define Sales and Finance cards with editable categories and separate preconfigured destinations. Owner reviews candidate exact excerpts together, excludes mixed or identifying fragments, approves exact content and destinations. After verified staging and copy, Sales can ask about the value proposition but not price; Finance can ask about payment. Show actual evidence only; the example never substitutes for runtime results.

## Additional regression tests

Alongside existing validation and Round 2 tests:
- missing setup inputs: ask for missing fields; no invented paths or writes;
- consumer ASK cannot read private records; missing lifecycle evidence yields no approved answer;
- missing copy capability or incomplete read-back: zero audience writes;
- missing approval or changed source/policy: no publication;
- uncertain interrupted copy: no blind retry; possible exposure handled explicitly;
- allowed ASK returns source-backed answer; excluded ASK abstains; request releases nothing;
- no original path or hash in audience citation or metadata;
- output counts and paths come from actual receipts, not examples.

All runtime tests remain NOT_RUN until observed on NAS.
