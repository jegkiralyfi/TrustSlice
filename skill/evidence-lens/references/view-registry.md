# Arbitrary-count view registry
Views are owner-controlled records, not hard-coded departments. Any number of named views/categories, subject to resource and approval limits. IDs, paths and roles actual administrator inputs, never examples as grants.

Required fields: view_id, view_name, purpose, audience_description (not identity proof), source_scopes (explicit), include_categories, exclude_categories, output_destination (existing verified directory), version, state (DRAFT/OWNER_APPROVED/RETIRED/STALE), owner_review reference, expires_on (date or none), stale_policy (block or warn), approval_mode (owner_review_once only), review_required_categories, created_for, intended owner. Admin confirms identity/ACL outside Skill. Each version separate TXT. Registry owner-only, not readable by consumer ASK. Record actual returned paths, not filename hints. Unverified old or duplicate records excluded from active registry; no silent overwrite.

Starter examples (not fixed roles):
- Sales: VALUE_PROPOSITION; exclude CLIENT_IDENTITY, FEE, PAYMENT_TERMS.
- Delivery: OBLIGATIONS, CLIENT_IDENTITY, CONTRACT_DATES, DEADLINES; exclude FEE, PAYMENT_TERMS.
- Finance: CLIENT_IDENTITY, CONTRACT_DATES, DEADLINES, FEE, PAYMENT_TERMS; exclude VALUE_PROPOSITION, OBLIGATIONS.
- Auditor, Quality, Engineering and individual requester views equally valid.

Storage examples (admin configures actual paths/ACL):
TS_SOURCE/ owner only
TS_PRIVATE_CONFIG/registry/ owner only
TS_PRIVATE_CONFIG/review/ owner only
TS_PRIVATE_CONFIG/staging/ owner only
TS_VIEW_<audience>/ approved files and current release record; consumer read-only
TS_REQUESTS/<requester>/incoming/ requester read/write, owner read/write
TS_REQUESTS/<requester>/granted/ requester read-only, owner read/write
TS_REQUESTS/<requester>/decisions/ requester read-only, owner read/write

Root/shared parent must prevent unauthorized replacement/deletion of protected children; prefer separate protected shares if inheritance ambiguous. Other requesters denied. Exclude source, private registry/review/stage from Universal Search; not ACL. Do not place public and owner-private records in consumer-accessible share. Owner-managed current record in lifecycle.md. Protected receipt tracks source hash, actual stage/destination, current policy/version, exact approval, gateway and read-back; public record approved-view hash only, never source hash/path. No assumption of transactional manifest maintenance.
