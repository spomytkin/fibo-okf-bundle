---
type: "Ontology Class"
title: "entity ownership"
description: "ownership by some party of an interest in some non-governmental formal organization"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/EntityOwnership"
tags:
  - "fibo"
  - "be"
  - "ownershipparties"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties"
    title: "FIBO BE OwnershipParties — OwnershipParties (master-2026-12-06)"
generated:
  by: "fibo-okf-compiler/0.2.0"
  at: "2026-12-06T12:00:00Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-12-06T12:00:00Z"
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-subclass-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Ownership"
x-fibo-restrictions:
  - "hasOwnedEntity some Nf05eb0ad40274caaaf07849c2924e665"
  - "hasOwnershipPercentage min 0"
  - "hasOwningEntity some LegalPerson"
  - "isClassifiedBy exactly 1 RelationshipStatus"
  - "isConferredBy min 0 N0d4afc762dc941028fa2dde7040c9a17"
  - "isQualifiedBy min 0 RelationshipQualifier"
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

- hasOwnedEntity some Nf05eb0ad40274caaaf07849c2924e665
- hasOwnershipPercentage min 0
- hasOwningEntity some LegalPerson
- isClassifiedBy exactly 1 RelationshipStatus
- isConferredBy min 0 N0d4afc762dc941028fa2dde7040c9a17
- isQualifiedBy min 0 RelationshipQualifier

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
