---
type: "Ontology Class"
title: "owner"
description: "party that is legally recognized as having the right to possess, the privilege to use, and ability to transfer any rights or privileges associated with something, as permitted by law"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Owner"
tags:
  - "fibo"
  - "fnd"
  - "ownershipandcontrol"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership"
    title: "FIBO FND OwnershipAndControl — Ownership (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Actor"
x-fibo-restrictions:
  - "isOwningParty some Ownership"
  - "ownsAsset some Asset"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Asset"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Ownership"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/"
---

party that is legally recognized as having the right to possess, the privilege to use, and ability to transfer any rights or privileges associated with something, as permitted by law

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/PartiesAndSituations/Actor](https://www.omg.org/spec/Commons/PartiesAndSituations/Actor)

Restrictions:

- isOwningParty some Ownership
- ownsAsset some Asset

Related concepts in this bundle:

- [Asset](asset.md)
- [Ownership](ownership.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
