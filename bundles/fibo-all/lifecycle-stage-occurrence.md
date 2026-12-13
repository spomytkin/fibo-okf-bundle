---
type: "Ontology Class"
title: "lifecycle stage occurrence"
description: "realization of a phase in a given lifecycle"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/LifecycleStageOccurrence"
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
x-fibo-subclass-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/Occurrence"
x-fibo-restrictions:
  - "comprises some LifecycleEventOccurrence"
  - "exemplifies exactly 1 LifecycleStage"
  - "isStageOf some LifecycleOccurrence"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/LifecycleEventOccurrence"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/LifecycleOccurrence"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/LifecycleStage"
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

realization of a phase in a given lifecycle

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/Occurrence](https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/Occurrence)

Restrictions:

- comprises some LifecycleEventOccurrence
- exemplifies exactly 1 LifecycleStage
- isStageOf some LifecycleOccurrence

Related concepts in this bundle:

- [LifecycleEventOccurrence](lifecycle-event-occurrence.md)
- [LifecycleOccurrence](lifecycle-occurrence.md)
- [LifecycleStage](lifecycle-stage.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
