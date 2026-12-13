---
type: "Ontology Class"
title: "limited liability company member"
description: "owner of an interest in a limited liability company"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/PrivateLimitedCompanies/PrivateLimitedCompanies/LimitedLiabilityCompanyMember"
tags:
  - "fibo"
  - "be"
  - "privatelimitedcompanies"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/PrivateLimitedCompanies/PrivateLimitedCompanies"
    title: "FIBO BE PrivateLimitedCompanies — PrivateLimitedCompanies (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/DeJureControllingInterestParty"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/EntityControllingParty"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/EntityOwner"
  - "https://www.omg.org/spec/Commons/Organizations/OrganizationMember"
x-fibo-restrictions:
  - "isControllingMemberOf min 0 (isPlayedBy some LimitedLiabilityCompany)"
  - "isPlayedBy exactly 1 LegallyCompetentNaturalPerson"
  - "isPlayedBy some (isMemberOf some LimitedLiabilityCompany)"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/LegallyCompetentNaturalPerson"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/PrivateLimitedCompanies/PrivateLimitedCompanies/LimitedLiabilityCompany"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

owner of an interest in a limited liability company

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/DeJureControllingInterestParty](https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/DeJureControllingInterestParty)
- [https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/EntityControllingParty](https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/EntityControllingParty)
- [https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/EntityOwner](https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/EntityOwner)
- [https://www.omg.org/spec/Commons/Organizations/OrganizationMember](https://www.omg.org/spec/Commons/Organizations/OrganizationMember)

Restrictions:

- isControllingMemberOf min 0 (isPlayedBy some LimitedLiabilityCompany)
- isPlayedBy exactly 1 LegallyCompetentNaturalPerson
- isPlayedBy some (isMemberOf some LimitedLiabilityCompany)

Related concepts in this bundle:

- [LimitedLiabilityCompany](limited-liability-company.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
