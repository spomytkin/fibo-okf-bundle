---
type: "Ontology Property"
title: "is stage of"
description: "relates a stage in a product or trade lifecycle or process to the lifecycle or process that it is a stage of"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/isStageOf"
tags:
  - "fibo"
  - "fnd"
  - "arrangements"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles"
    title: "FIBO FND Arrangements — Lifecycles (master-2026-12-06)"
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
x-fibo-property-kind: object
x-fibo-domain: []
x-fibo-range: []
x-fibo-domain-expressions:
  - "(LifecycleStage or LifecycleStageOccurrence)"
x-fibo-subproperty-of:
  - "https://www.omg.org/spec/Commons/Collections/isPartOf"
x-fibo-inverse-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/hasStage"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/Designators/"
---

relates a stage in a product or trade lifecycle or process to the lifecycle or process that it is a stage of

## FIBO relations

Property kind: object property.

Domain (declared):

- (LifecycleStage or LifecycleStageOccurrence) (anonymous class expression)

Range (declared):

- not declared in the source ontology

Subproperty of:

- `https://www.omg.org/spec/Commons/Collections/isPartOf`

Inverse of:

- `https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/hasStage`

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`, `x-fibo-domain-expressions`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
