---
type: "Ontology Class"
title: "publisher"
description: "role of person(s) or organization(s) responsible for the printing or distribution of an item, whether in digital or print (physical) form"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers/Publisher"
tags:
  - "fibo"
  - "be"
  - "functionalentities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers"
    title: "FIBO BE FunctionalEntities — Publishers (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole"
x-fibo-restrictions:
  - "isPlayedBy min 0 Party"
x-fibo-filler-iris:
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Party"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

role of person(s) or organization(s) responsible for the printing or distribution of an item, whether in digital or print (physical) form

Publishers may also include banks, government agencies and the like.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole](https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole)

Restrictions:

- isPlayedBy min 0 Party

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
