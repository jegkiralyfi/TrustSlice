# View lifecycle and consumer trust anchor
No background monitoring, atomic status update or automatic revocation.

## Owner-maintained current release record
At setup administrator establishes exact current record path for each audience/granted scope, e.g. CURRENT.txt, in owner-writable, consumer-read-only folder. Test actual ACL including parent-folder delete/rename risks. Consumers cannot modify, replace or impersonate record in own writable folders. Owner creates/updates it outside Skill in supported Files UI after verifying published output; Skill may draft it privately but must not direct-save or silently overwrite audience record. Owner verifies full actual record after placement. For changed/revoked release, restrict/remove outdated record and files before replacement; no atomicity guaranteed.

Example fields (actual values required, one entry per active view):
view_id: example-sales
edition: 1
filename: example-sales-v1.txt
status: ACTIVE
view_sha256: actual SHA-256 of accessible approved view, never original source hash
reviewed_at: actual owner review time with timezone
verified_as_of: actual source/policy and release check time with timezone
expires_on: optional explicit expiry date, or none
stale_policy: block or warn
valid_until: owner-chosen cutoff with timezone, after which owner rechecks before ASK

Record may state STALE, RETIRED, SOURCE_MISSING or VIEW_EXPIRED. Use neutral IDs, no secret/private source data. Filename resolves only inside configured read-only audience directory; no absolute alternate path, traversal, private registry or requester-writable path. Ambiguous duplicate active editions, missing/untrusted record or cutoff, missing hash, unverified status or wrong hash blocks ASK. Only actual verified publication activated; manual provenance tracked privately. Missing trusted record after verified content publication is PUBLISHED_NOT_ASK_READY. No consumer private-registry read.

## REFRESH
Owner reads protected definition and actual build receipt, re-hashes exact source, compares policy version and expiry. Changed hash/version -> STALE; missing -> SOURCE_MISSING; expired -> VIEW_EXPIRED. Report as-of date, reason, next action; no automatic changes. Owner explicitly updates/restricts current records and old copies; new review before rebuild. ASK sees last owner-verified status only; valid_until bounds permitted snapshot use but cannot prove no source change between checks. If real-time freshness required, stop and request owner verification. With known STALE and warn policy, answer only within otherwise valid snapshot with prominent warning; block policy, missing source, retired, expired, unknown state or passed cutoff refuse.

## Optional Files tags
Existing generic tags only, supported ug-filemgr tag-get-by-name / tag-add-file, conditional approval. Missing tag not created. Display metadata, not trusted status or ACL. No secret values in tags.
