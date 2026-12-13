---
type: "Ontology Class"
title: "rating scale"
description: "system for assigning a value to something according to some scale with respect to quality, a standard, or ranking"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingScale"
tags:
  - "fibo"
  - "fnd"
  - "arrangements"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings"
    title: "FIBO FND Arrangements — Ratings (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/Classifiers/ClassificationScheme"
x-fibo-restrictions:
  - "defines some RatingScore"
  - "hasBestMeasure max 1 decimal"
  - "hasWorstMeasure max 1 decimal"
  - "isManagedBy exactly 1 RatingScalePublisher"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingScalePublisher"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingScore"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

system for assigning a value to something according to some scale with respect to quality, a standard, or ranking

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Classifiers/ClassificationScheme](https://www.omg.org/spec/Commons/Classifiers/ClassificationScheme)

Restrictions:

- defines some RatingScore
- hasBestMeasure max 1 decimal
- hasWorstMeasure max 1 decimal
- isManagedBy exactly 1 RatingScalePublisher

Related concepts in this bundle:

- [RatingScalePublisher](rating-scale-publisher.md)
- [RatingScore](rating-score.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
