---
type: "Ontology Class"
title: "trustee"
description: "party that holds and manages assets for the benefit of another"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/Trustee"
tags:
  - "fibo"
  - "be"
  - "trusts"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts"
    title: "FIBO BE Trusts — Trusts (master-2026-12-06)"
generated:
  by: "fibo-okf-compiler/0.2.0"
  at: "2026-12-13T12:00:00Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-12-13T12:00:00Z"
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-subclass-of:
  - "https://www.omg.org/spec/Commons/BusinessAuthorizations/LegallyDelegatedAuthority"
  - "https://www.omg.org/spec/Commons/Organizations/OrganizationMember"
x-fibo-restrictions:
  - "isPlayedBy some (isAPartyTo exactly 1 TrustAgreement)"
  - "isPlayedBy some (isMemberOf only Trust)"
  - "isPlayedBy some (manages only Trust)"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/Trust"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/TrustAgreement"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/BusinessAuthorizations/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

party that holds and manages assets for the benefit of another

The trustee is legally obliged to make all trust-related decisions with the beneficiary's interests in mind, and may be liable for damages in the event of not doing so. Trustees may be entitled to a payment for their services, if specified in the trust agreement. In the specific case of the bond market, a trustee administers a bond issue for a borrower, and ensures that the issuer meets all the terms and conditions associated with the borrowing.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/BusinessAuthorizations/LegallyDelegatedAuthority](https://www.omg.org/spec/Commons/BusinessAuthorizations/LegallyDelegatedAuthority)
- [https://www.omg.org/spec/Commons/Organizations/OrganizationMember](https://www.omg.org/spec/Commons/Organizations/OrganizationMember)

Restrictions:

- isPlayedBy some (isAPartyTo exactly 1 TrustAgreement)
- isPlayedBy some (isMemberOf only Trust)
- isPlayedBy some (manages only Trust)

Related concepts in this bundle:

- [Trust](trust.md)
- [TrustAgreement](trust-agreement.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
