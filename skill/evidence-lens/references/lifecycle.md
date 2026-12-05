# View lifecycle and consumer trust anchor
No background monitoring, atomic status update or automatic revocation.

## Owner-maintained CURRENT release record
At setup administrator establishes trusted exact current record path for each audience/granted scope, e.g. CURRENT.txt, in owner-writable, consumer-read-only folder. Test actual ACL including parent-folder delete/rename rights. Consumers cannot modify/replace/impersonate record in own writable folders. Owner creates/updates it outside Skill in supported Files UI after verifying published output; Skill may draft it privately but must not direct-save or silently overwrite audience record. Owner verifies full actual current record after placement. For changed/revoked release restrict/remove outdated record and files before replacement; no atomicity guaranteed.

Example fields (actual values required, one entry per active view):
view_id: example-view
edition: 1
filename: example-view-v1.txt
status: ACTIVE
view_sha256: actual SHA-256 of accessible approved view, never original source hash
reviewed_at: actual owner review time with timezone
verified_as_of: actual source/profile/policy/release check time with timezone
expires_on: optional explicit expiry date, or none
stale_policy: block or warn (source-only staleness)
policy_state: VERIFIED or BLOCKED (owner-maintained, no private rule IDs/hash)
stale_reason: none or SOURCE or POLICY
valid_until: owner-chosen cutoff with timezone, no later than applicable grant/exception validity, after which owner rechecks before ASK

Record may state STALE, RETIRED, SOURCE_MISSING or VIEW_EXPIRED. Use neutral IDs, no secret/private source data. Filename resolves only inside configured read-only audience/granted directory; no absolute alternate path, traversal, PROFILE files, private registry or requester-writable path. Ambiguous duplicate active editions, missing/untrusted record or cutoff, missing hash, unverified status or wrong hash blocks ASK. Only actual verified publication activated; manual provenance tracked privately. Missing trusted record after verified content publication PUBLISHED_NOT_ASK_READY. No consumer private-registry/profile read.

## REFRESH
Owner reads protected profile index and actual build receipt, re-hashes exact source AND actual registered profile, compares profile version/hash, exception scope/expiry, member mapping and expiry. Changed source hash -> STALE (source); changed profile/policy/exception or mapping -> STALE (policy), always block; missing/mismatch profile/index -> PROFILE_UNVERIFIED, always block; missing source -> SOURCE_MISSING; expired -> VIEW_EXPIRED. Report as-of date, reason, next action; no automatic changes. Owner explicitly updates/restricts current records and old copies; new review before rebuild. ASK sees last owner-verified status only; valid_until bounds permitted snapshot but cannot prove no source/policy change between checks. If real-time freshness required stop/request owner verification. With known source-only STALE and warn policy, answer only within otherwise valid snapshot with prominent warning. Policy changes, unverified profiles, blocked/unknown policy_state or reason, block policy, missing source, retired, expired, unknown state or passed cutoff refuse. Before a profile change activates, owner restricts/removes affected CURRENT records AND old published copies; if interruption occurs remain inactive. No guarantee of atomic revocation. ASK relies on owner-maintained verified snapshot, not PROFILE/private index.

## Optional Files tags
Existing generic tags only, supported ug-filemgr tag-get-by-name / tag-add-file, conditional approval and only after actual P1 test. Missing tag not created. Display metadata, not trusted status or ACL. No secret values in tags.
