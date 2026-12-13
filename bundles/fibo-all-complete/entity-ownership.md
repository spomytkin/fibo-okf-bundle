---
type: "Ontology Class"
title: "entity ownership"
description: "ownership by some party of an interest in some non-governmental formal organization"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/EntityOwnership"
tags:
  - "fibo"
  - "be"
  - "ownershipandcontrol"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties"
    title: "FIBO BE OwnershipAndControl — OwnershipParties (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Ownership"
x-fibo-restrictions:
  - "hasOwnedEntity some (BusinessEntity or LegalEntity or NotForProfitOrganization)"
  - "hasOwnershipPercentage min 0 decimal"
  - "hasOwningEntity some LegalPerson"
  - "isClassifiedBy exactly 1 RelationshipStatus"
  - "isConferredBy min 0 (Contract or OwnersEquity)"
  - "isQualifiedBy min 0 RelationshipQualifier"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/NotForProfitOrganization"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/RelationshipQualifier"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/RelationshipStatus"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/BusinessEntity"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/Contract"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/OwnersEquity"
  - "https://www.omg.org/spec/Commons/Organizations/LegalEntity"
  - "https://www.omg.org/spec/Commons/Organizations/LegalPerson"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

ownership by some party of an interest in some non-governmental formal organization

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Ownership](https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Ownership)

Restrictions:

- hasOwnedEntity some (BusinessEntity or LegalEntity or NotForProfitOrganization)
- hasOwnershipPercentage min 0 decimal
- hasOwningEntity some LegalPerson
- isClassifiedBy exactly 1 RelationshipStatus
- isConferredBy min 0 (Contract or OwnersEquity)
- isQualifiedBy min 0 RelationshipQualifier

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
