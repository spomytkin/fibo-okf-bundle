---
type: "Ontology Class"
title: "controlling party"
description: "actor that exercises some form of control in the context of some situation"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/ControllingParty"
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
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Actor"
x-fibo-restrictions:
  - "isControllingPartyIn some Control"
  - "isPartyControlling some ControlledThing"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/Control"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/ControlledThing"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

actor that exercises some form of control in the context of some situation

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/PartiesAndSituations/Actor](https://www.omg.org/spec/Commons/PartiesAndSituations/Actor)

Restrictions:

- isControllingPartyIn some Control
- isPartyControlling some ControlledThing

Related concepts in this bundle:

- [Control](control.md)
- [ControlledThing](controlled-thing.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
