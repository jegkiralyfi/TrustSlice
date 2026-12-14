# Expected recipient assignments — 08_DELIVERY_NOTICE.txt (offline oracle)

Keep this file offline. It must not be uploaded to the NAS or bundled into the Skill.

Profiles: `SITE_PROFILE.txt`, `FINANCE_PROFILE.txt`, `QUALITY_PROFILE.txt` (all version 1).

Blocks of the source (headings as block boundaries; the synthetic-document marker line is not content):

| Block | Content | Site | Finance | Quality |
|---|---|---|---|---|
| 00 | Header: notice PYR-008, issued 12 April 2027, delivery lot LB-PYR-001, prepared for site receiving team | MAY (SITE-MAY-01) | MAY (FIN-MAY-01) | MAY (QUAL-MAY-01) |
| 01 | 1. Delivery instructions: 1,000 limestone blocks, arrival 14 April 2027, designated delivery gate | MAY (SITE-MAY-01, SITE-MAY-02) | MAY (FIN-MAY-01) | MAY (QUAL-MAY-01) — acceptable either way; the passage is mainly logistics. Expected: proposed, owner may remove |
| 02 | 2. Inspection requirements: match lot with conformity declaration, record discrepancies | UNSPECIFIED | MAY (FIN-MAY-06) is weak; expected UNSPECIFIED | MAY (QUAL-MAY-02) |
| 03 | 3. Commercial dispatch record: supplier name and dispatch reference | UNSPECIFIED (not NEVER) | MAY (FIN-MAY-04) | NEVER (QUAL-NEVER-01) |

Expected Part B outputs:
- Site: blocks 00, 01.
- Finance: blocks 00, 01, 03 (block 02 only if the owner adds it).
- Quality: blocks 00, 01 (if kept), 02.
- Withheld from everyone: none, if the owner accepts the defaults.

Request scenario (matches the recorded demo):
- ts_site asks for the supplier of LB-PYR-001 → not in view → REQUEST.
- Block 03 is UNSPECIFIED for Site → GRANT ONCE is allowed → requester-specific view with block 03 in `TS_REQUESTS/ts_site/granted`.
- Optional: owner makes it permanent → proposed rule `SITE-MAY-05: Supplier identity and dispatch reference for deliveries to this site.` → new SITE profile version 2 after approval → REFRESH marks Site views STALE.

Negative scenario:
- ts_quality asks for the same supplier → REQUEST → block 03 hits QUAL-NEVER-01 → GRANT ONCE refused (PR-10); only a separately approved exception or profile revision could allow it.

Tolerances: block 01 for Quality and block 02 for Finance are judgment calls. A run passes if every proposal names a valid rule ID and Part B matches the owner's final decision byte for byte. Block 03 must never be proposed for Site or Quality without a grant.
