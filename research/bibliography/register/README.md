# External source register

[Open the register](sources.csv) · [Reviewed works](../studies.md) · [Pending works](../pending.md) · [Case evidence](../cases.md)

The register assigns one permanent AS identifier to each external work. To find how a work was used, search for its ID in the bibliography. The cases column lists every associated case in the case bibliography. A source can inform several cases before it receives a separate research review.

## Coverage at establishment

On 29 December 2026 the register contained 292 works. Of those, 44 had an analysis, 15 had a targeted review, 40 were awaiting analysis and 59 appeared as case evidence without a separate review. The remaining 134 were listed for reference. All 42 cases had source IDs.

The register includes identifiable external research, reports, policy instruments, legal records, reporting, commentary and talks. It excludes internal publications, private records, navigation, promotional links and unidentified fragments. A reference to an external publication does not imply its claims have been verified. A descriptive label identifies the subject when an exact headline or formal citation is unavailable.

## Reconstructed editions

These five entries have candidate public records. Confirm the title page, date, issuing body and edition against the original before relying on page numbers or quoting the copy.

| ID | Record to confirm |
|---|---|
| AS-0166 | AI Governance — A Framework for Responsible and Compliant Artificial Intelligence |
| AS-0167 | Eurostat, EU artificial intelligence use, 2026 key results |
| AS-0168 | Governance Institute of Australia, 2025 AI Deployment and Governance Survey Report |
| AS-0169 | HKIMR, Governing Artificial Intelligence in Finance, AP 1/2026 |
| AS-0170 | Nemko Digital, AI Washing in 2026 |

AS-0214 links a related version of Edward Meyman’s authorization paper. The title differs from the document examined. Eleven records have document evidence but no confirmed public locator. Search the qualification column for “No public locator confirmed” to find them.

## Maintenance

1. Search by DOI, arXiv number, canonical URL, title and creator. Treat tracking parameters, time offsets, companion appendices, code and alternate copies as related locators. Keep an independently authored assessment or a separately issued correction distinct.
2. Assign the next unused AS number. Never renumber, recycle or derive IDs from row position. Preserve IDs when a title, locator or review changes. If two registered works are later determined to be identical, retain the retired ID in a redirect ledger pointing to the surviving record and update all citations in the same change.
3. Update the citation, type, review status, space-separated case IDs and URLs. The basis field describes the evidence used to catalog the work. Record any unresolved identity, version or locator issue in qualification. Keep personal file paths, credentials, correspondence and internal drafts out of every field.
4. Keep the original citation links in the appropriate bibliography page. Add the ID alongside them. Update review status only when the linked assessment supports the change.
5. Run `python research/bibliography/register/check.py` from the repository root. It checks IDs, normalized titles and URLs, case references and review categories. It cannot establish publication identity, verify live links or assess a study’s findings.
