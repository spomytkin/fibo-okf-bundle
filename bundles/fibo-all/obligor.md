---
type: "Ontology Class"
title: "obligor"
description: "party that is bound legally or by agreement to repay a debt, make a payment, do something, or refrain from doing something"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Obligor"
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
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole"
x-fibo-restrictions:
  - "hasObligation some Commitment"
  - "isPlayedBy some N8f0539eeba9d4e61a549a6dda0cab789"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

party that is bound legally or by agreement to repay a debt, make a payment, do something, or refrain from doing something

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole](https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole)

Restrictions:

- hasObligation some Commitment
- isPlayedBy some N8f0539eeba9d4e61a549a6dda0cab789

Related concepts in this bundle:

- [Commitment](commitment.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
