---
type: "Ontology Class"
title: "controlled thing"
description: "something over which some party exercises some form of control with respect to some situation"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/ControlledThing"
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
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Undergoer"
x-fibo-restrictions:
  - "hasControllingParty some ControllingParty"
  - "isControlledThingIn some Control"
  - "isInitiallyControlledOn exactly 1 CombinedDateTime"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/Control"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/ControllingParty"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

something over which some party exercises some form of control with respect to some situation

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/PartiesAndSituations/Undergoer](https://www.omg.org/spec/Commons/PartiesAndSituations/Undergoer)

Restrictions:

- hasControllingParty some ControllingParty
- isControlledThingIn some Control
- isInitiallyControlledOn exactly 1 CombinedDateTime

Related concepts in this bundle:

- [Control](control.md)
- [ControllingParty](controlling-party.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
