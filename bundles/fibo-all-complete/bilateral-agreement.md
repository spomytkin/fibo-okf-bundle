---
type: "Ontology Class"
title: "bilateral agreement"
description: "agreement where two parties commit to perform specific actions or obligations towards each other"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/BilateralAgreement"
tags:
  - "fibo"
  - "fnd"
  - "agreements"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements"
    title: "FIBO FND Agreements — Agreements (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Agreement"
x-fibo-restrictions:
  - "hasPartyRole exactly 2 PartyRole"
x-fibo-filler-iris:
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

agreement where two parties commit to perform specific actions or obligations towards each other

## FIBO relations

Subclass of:

- [Agreement](agreement.md)

Restrictions:

- hasPartyRole exactly 2 PartyRole

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
