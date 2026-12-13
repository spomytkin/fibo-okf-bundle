---
type: "Ontology Class"
title: "board member"
description: "party that has fiduciary responsibility with respect to the organization, including but not limited to determining and executing corporate policy"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives/BoardMember"
tags:
  - "fibo"
  - "be"
  - "ownershipandcontrol"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives"
    title: "FIBO BE OwnershipAndControl — Executives (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/BusinessAuthorizations/ResponsibleParty"
  - "https://www.omg.org/spec/Commons/Organizations/OrganizationMember"
x-fibo-restrictions:
  - "isPlayedBy some (isAPartyTo some BoardAgreement)"
  - "isPlayedBy some (isMemberOf some (playsRole some BoardOfDirectors))"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/BoardAgreement"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives/BoardOfDirectors"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/CorporateControl/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/CorporateOwnership/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/BusinessAuthorizations/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

party that has fiduciary responsibility with respect to the organization, including but not limited to determining and executing corporate policy

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/BusinessAuthorizations/LegallyDelegatedAuthority](https://www.omg.org/spec/Commons/BusinessAuthorizations/LegallyDelegatedAuthority)
- [https://www.omg.org/spec/Commons/BusinessAuthorizations/ResponsibleParty](https://www.omg.org/spec/Commons/BusinessAuthorizations/ResponsibleParty)
- [https://www.omg.org/spec/Commons/Organizations/OrganizationMember](https://www.omg.org/spec/Commons/Organizations/OrganizationMember)

Restrictions:

- isPlayedBy some (isAPartyTo some BoardAgreement)
- isPlayedBy some (isMemberOf some (playsRole some BoardOfDirectors))

Related concepts in this bundle:

- [BoardOfDirectors](board-of-directors.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
