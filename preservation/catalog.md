# Document preservation and citation catalog

Cite the original publisher first. Keep a separate stable catalog record for provenance, recovery links, and any verified preservation copy. A citation is not a claim that WhyDRS distributes or licenses the document.

## Catalog

| Record | Original publisher and citation | Access and preservation status |
| --- | --- | --- |
| SEC Release 34-17638: OPRA Plan approval | U.S. Securities and Exchange Commission, March 18, 1981, 22 SEC Docket 484. [Later SEC release confirming the original citation](https://www.sec.gov/rules-regulations/2000/11/options-price-reporting-authority). | [Existing WhyDRS repository copy](../regulatory/1981-03-18-sec-release-34-17638-opra-plan-approval-22-sec-docket-484.pdf). The later release is a citation, not a duplicate of the original order. No IPFS copy is listed. Verified repository bytes: 1,176,923; SHA-256: `eb44c380be308b586820604661753e33218ce8be976d64ceed3b0fdb6d811443`. |

## Add a record

1. Record the title, creator/publisher, publication date or edition, canonical URL, and a short immutable record ID. Preserve the original citation when adding an independently archived link.
2. Try the original and a reputable preservation copy. If the original is gone, label the archive with its capture date and disclose any uncertainty about completeness. Note if a link requires payment, a library account, or special access; do not bypass access restrictions.
3. Before uploading to GitHub, a web server, or IPFS, verify redistribution rights for the exact bytes, including any third-party material. Record the rights basis and cite evidence from the rights holder or an authoritative source. A public link, a file's age, a public filing, or an uploader's license badge is not sufficient by itself. Keep uncertain material link-only. Do not publish page previews unless their reuse is separately cleared.
4. Preserve approved files unchanged. Record exact byte count and SHA-256 (for example, `wc -c < original.pdf` and `shasum -a 256 original.pdf`). Clearly label OCR, redactions, compression, or attribution overlays as separate derivatives rather than recording their hashes as the original's.
5. Keep small, permitted files in the existing file browser where practical; for larger approved files, record a **file-level** IPFS CID and an optional stable HTTPS gateway alongside the original and archive URLs. Verify retrieved bytes against the recorded SHA-256 independently and confirm availability with a pin or provider. A CID and a SHA-256 file hash are not interchangeable. A catalog record can remain stable even when a collection-directory CID changes.
6. When a source moves, append a dated provenance entry and update the preferred link; never silently substitute different bytes. If hosting must end, remove the organization-controlled copy, pointer and pin as applicable. Stopping our pin cannot remove copies served by others.

Technical references: [IPFS content identifiers](https://docs.ipfs.tech/concepts/content-addressing/), [pinning](https://docs.ipfs.tech/quickstart/pin/), and [IPFS privacy](https://docs.ipfs.tech/concepts/privacy-and-encryption/). For U.S. federal works see [the federal open licensing guide](https://resources.data.gov/open-licenses/), which distinguishes federal government works from third-party content.

### Copyable record template

- Stable record ID:
- Title, author, publisher, date/edition:
- Original URL and alternate archive/catalog URL:
- Rights status and evidence:
- Hosted copy (if approved), bytes, SHA-256:
- File CID and retrieval verification date (if applicable):
- Change or access notes:
