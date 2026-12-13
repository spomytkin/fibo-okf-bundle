---
type: "Ontology Class"
title: "trust"
description: "fiduciary relationship and legal entity in which one party, known as a trustor, gives another party, the trustee, the right to hold title to and manage assets for the benefit of a third party, the beneficiary"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/Trust"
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
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/BusinessEntity"
  - "https://www.omg.org/spec/Commons/Organizations/LegalEntity"
x-fibo-restrictions:
  - "hasPartyRole some TrustBeneficiary"
  - "hasPartyRole some Trustee"
  - "hasPartyRole some Trustor"
  - "isGovernedBy exactly 1 TrustAgreement"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/TrustAgreement"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/TrustBeneficiary"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/Trustee"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Trusts/Trusts/Trustor"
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

fiduciary relationship and legal entity in which one party, known as a trustor, gives another party, the trustee, the right to hold title to and manage assets for the benefit of a third party, the beneficiary

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/BusinessEntity](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/BusinessEntity)
- [https://www.omg.org/spec/Commons/Organizations/LegalEntity](https://www.omg.org/spec/Commons/Organizations/LegalEntity)

Restrictions:

- hasPartyRole some TrustBeneficiary
- hasPartyRole some Trustee
- hasPartyRole some Trustor
- isGovernedBy exactly 1 TrustAgreement

Related concepts in this bundle:

- [TrustAgreement](trust-agreement.md)
- [TrustBeneficiary](trust-beneficiary.md)
- [Trustee](trustee.md)
- [Trustor](trustor.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
