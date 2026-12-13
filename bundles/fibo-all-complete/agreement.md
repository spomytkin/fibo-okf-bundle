---
type: "Ontology Class"
title: "agreement"
description: "negotiated understanding between two or more parties, reflecting the offer and acceptance of commitments on the part of either party"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Agreement"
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
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Situation"
x-fibo-restrictions:
  - "confers min 0 Commitment"
  - "hasPartyRole min 2 PartyRole"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Commitment"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

negotiated understanding between two or more parties, reflecting the offer and acceptance of commitments on the part of either party

All agreements are time bound, whether implicit or explicitly stated, and thus an agreement reflects a state of affairs that holds for some period of time.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/PartiesAndSituations/Situation](https://www.omg.org/spec/Commons/PartiesAndSituations/Situation)

Restrictions:

- confers min 0 Commitment
- hasPartyRole min 2 PartyRole

Related concepts in this bundle:

- [Commitment](commitment.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
