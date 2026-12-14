# Owner-private project and release registry
Profiles replace category cards; no owner-facing DEFINE category operation. Arbitrary project members/teams, no fixed role cap. Existing v0.3.3 definitions migrate only via explicitly approved PROFILE and new BUILD, never treated as policy grants.

Trusted setup records actual project, expected member set, owner authority, configured view and granted roots, exact source scopes/destinations, tested ACL mapping (including parent delete/rename), incoming/decisions directories and current record paths. Consumer discovery uses only configured view/granted roots the signed-in session can open, not private registry or arbitrary caller paths. Admin access to originals is not approved ASK access. No trusted consumer mapping -> ASK blocks. Actual configured paths supplied through trusted admin setup, not guessed from role.

PROFILE_INDEX.txt owner-private: one entry per expected member: project, profile_id, nas_account, member, actual PROFILE.txt path, version, sha256, status ACTIVE/RETIRED, activated, purpose, source scopes, actual destination, expiry/stale policy if applicable, ACL evidence. Current exact index path and expected set verified by owner. Missing/duplicate/mismatch PROFILE_UNVERIFIED. Stable index replacement owner-controlled after verified private version; never silently overwrite. See profile-contract.md.

Per published view private receipt: view_id, edition, member/account, purpose, profile_id/version/hash, source path/hash, included exact block IDs/rule IDs, exception/request snapshot and scope if any, canonical approval reference and verification method, staged/destination actual paths/hashes, gateway results, canary/positive counts, ACL evidence, status, validity and current record. No guessed values/private paths/hash in consumer output. Owner review of exact output/destination (owner_review_once) required; profile alone not release consent. PUBLISHED_NOT_ASK_READY until trusted consumer CURRENT verified.

Storage examples, admin configures actual paths/ACL:
TS_SOURCE/ owner only
TS_PRIVATE_CONFIG/registry/ owner only
TS_PRIVATE_CONFIG/review/ owner only
TS_PRIVATE_CONFIG/staging/ owner only
TS_VIEW_<audience>/ PROFILE.txt, approved files, CURRENT; consumer read-only
TS_REQUESTS/<requester>/incoming/ requester read/write, owner read/write
TS_REQUESTS/<requester>/granted/ requester read-only, owner read/write, CURRENT
TS_REQUESTS/<requester>/decisions/ requester read-only, owner read/write

Root/shared parent must prevent unauthorized replacement/deletion; separate protected shares if ambiguous. Other requesters denied. Exclude source/private registry/review/stage from Universal Search; not ACL. Profile contents themselves a disclosure; no sensitive literal rules or other members' details. No consumer access to private registry. No transaction or automatic manifest guarantee.
