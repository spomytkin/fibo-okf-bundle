---
type: "Ontology Class"
title: "trustor"
description: "party that establishes a trust and places property under the protection and management of one or more trustees for the benefit of at least one beneficiary"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/Trustor"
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
  - "https://www.omg.org/spec/Commons/Organizations/OrganizationMember"
x-fibo-restrictions:
  - "isPlayedBy only Party"
  - "isPlayedBy some (isAPartyTo exactly 1 TrustAgreement)"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/TrustAgreement"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Party"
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

party that establishes a trust and places property under the protection and management of one or more trustees for the benefit of at least one beneficiary

It is not always necessary to identify the trustor who may be also be a trustee and/or one of the beneficiaries. In legal parlance, a trustor is called a settlor in the UK and a grantor in the US, whereas in common usage he or she may also be called a creator, donor, initiator, owner, or trust maker.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Organizations/OrganizationMember](https://www.omg.org/spec/Commons/Organizations/OrganizationMember)

Restrictions:

- isPlayedBy only Party
- isPlayedBy some (isAPartyTo exactly 1 TrustAgreement)

Related concepts in this bundle:

- [TrustAgreement](trust-agreement.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
