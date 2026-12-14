# TrustSlice — vision

None of the following is part of the hackathon entry. Each step needs its own development and validation.

## The question behind TrustSlice

A NAS already knows who can open a file. An AI NAS also has to know who should learn what is inside it. File access is not the same as permission to every fact, inference or conclusion that can be drawn from the file. TrustSlice addresses the first, practical layer of this problem: owner-approved views of confidential documents, enforced by NAS permissions.

## Next for the Skill

- **Request inbox for owners** inside the NAS, so open requests do not have to be looked up by path.
- **Automatic refresh** when a source document or a profile changes, with stale views marked and re-built.
- **A profile-derived "requestable" footer** generated automatically in BUILD (tested manually in Round 3: it stopped the assistant from guessing and made it offer REQUEST).
- **Fewer manual steps** once the platform saves multi-line text natively and copies reliably into nested folders.

## Beyond documents

- **Tables:** approved views of spreadsheets and CSV files, such as product prices without profit margins, or totals without client identities. Large datasets need column-, row- and query-level restrictions instead of copies.
- **Slides:** a team receives only the approved slides; confidential slides and speaker notes stay private.
- **Databases:** ERP and CRM data through authenticated, read-only queries that check permissions at query time, instead of exported copies. Combined queries can reveal what single queries hide, so inference control needs its own safeguards.

## Beyond the office: the family NAS

Many NAS devices serve households. They hold phone backups, family photos, camera recordings, tax papers and years of personal history.

- **The tax adviser** gets the income and expense records needed for the return, not bank details, private correspondence or unrelated files.
- **The babysitter** gets emergency contacts, allergy instructions and the bedtime routine, and nothing else.
- **Admin is not an all-access pass.** Being a spouse, a parent or the NAS administrator should not authorise asking the AI what another family member did all day, reconstructing their movements or searching their private memories.
- **Privacy changes over time.** A childhood bath photo may become an adult's deeply private image; photos from a former relationship may need different treatment after a separation. Permission should be reviewable, with purpose and duration.
- **Children gain a voice.** Decisions made for a small child can be handed back to the young person later.
- **No need to explain why.** Each family member sets personal limits through guided questions, without telling the administrator the sensitive reason. A request that crosses a boundary is declined or forwarded to the right person without revealing whether the information exists.

The same three roles apply at home: a profile says what each person may and must never see, the person the information belongs to approves what is shared, and the NAS enforces it with permissions.

## Platform level

With authenticated identities, permission checks before every retrieval, protected indexing, consent management and auditable access decisions, the principle could extend across UGOS apps and AI agents. Monitoring for unintended information exposure, not monitoring people, could become a separate product.

**Make stored knowledge useful without turning access to a shared device into access to everyone's private life.**
