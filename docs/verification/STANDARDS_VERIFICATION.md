> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

# Standards verification method

Use this method before any normative claim about a standard (edition, clause names, sub-characteristics,
thresholds, control IDs) enters a rule, template, skill, or goal. It applies to ISO/IEC, W3C, OWASP, and
any other standard cited in this repository.

## 1. Scope and rule

- A claim is **verified** only when it meets the acceptance rule in section 4.
- An unverified claim is **not removed silently**. It is marked `unverified` in the artifact that uses it,
  with the reason, so a reader can see what is settled and what is not (GEN-03, GEN-04).

## 2. Source hierarchy

Rank sources by how close they are to the normative text:

| Rank | Source | Use |
|---|---|---|
| 1 | Normative text (purchased or free copy from the publisher) | Final authority |
| 2 | The publisher's own page (iso.org, w3.org, owasp.org) | Edition, scope, structure |
| 3 | National standards body or accredited webstore preview | Structure and names; front matter only |
| 4 | Works that quote the standard with a clause number | Corroboration |
| 5 | Vendor, blog, or training pages | Context only; never sole support |

## 3. Procedure

1. **State the claim exactly**, with the artifact and line it appears in.
2. **Find two independent sources** at rank 1–4. Sources that copy each other count as one.
3. **Compare the wording.** Record the name as the source writes it, not as remembered.
4. **Cross-check with at least two independent models** when no rank-1 source is available. Ask each
   model for the name, a source URL, and a status (`confirmed-2-sources`, `confirmed-1-source`,
   `unconfirmed`, `differs`). Record each model's answer and its sources.
5. **Resolve disagreement.** If sources or models disagree, the claim stays `unverified` and the owner decides.
   Agreement between models is supporting evidence only; a model's memory is never a source.
6. **Record the result** in the ADR that adopts the claim (section 5).

## 4. Acceptance rule

A claim is adopted when **all** hold:

- at least two independent rank 1–4 sources state it, **or** the owner accepts a single rank 1–4 source in writing;
- the wording in the repository matches the source wording, or the difference is recorded;
- no source at rank 1–3 contradicts it.

Anything else is adopted only as `unverified`, with the open item named in the ADR.

## 5. Recording

Each adopted claim gets an ADR entry with:

- the claim, the artifact changed, and the verification status;
- the source URLs and the retrieval date;
- the models consulted, if any, and whether they agreed;
- the open items, named one by one.

## 6. Re-verification triggers

Re-run the procedure when any of these happens:

- a new edition or amendment of the standard is published;
- a release changes a normative claim;
- a source the claim depends on disappears or changes its wording;
- a reader reports a mismatch.

## 7. Checklist for a new normative claim

- [ ] Claim stated exactly, with its location
- [ ] Two independent rank 1–4 sources, with URLs and retrieval date
- [ ] Wording compared; differences recorded
- [ ] Models consulted only as supporting evidence, with their answers recorded
- [ ] ADR entry written with status and open items
- [ ] Artifacts that use the claim updated, and unverified parts marked
- [ ] Validator green (`python3 validators/validate.py`)
