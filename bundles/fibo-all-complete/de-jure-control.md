---
type: "Ontology Class"
title: "de jure control"
description: "control that exists as a matter of law, i.e., legitimate, legal control of something"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/DeJureControl"
tags:
  - "fibo"
  - "fnd"
  - "ownershipandcontrol"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control"
    title: "FIBO FND OwnershipAndControl — Control (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/LegalConstruct"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/Control"
x-fibo-restrictions: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

control that exists as a matter of law, i.e., legitimate, legal control of something

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/LegalConstruct](https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/LegalConstruct)
- [Control](control.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
