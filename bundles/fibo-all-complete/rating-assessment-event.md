---
type: "Ontology Class"
title: "rating assessment event"
description: "individual assessment resulting in a grade or score and potentially a report describing the score"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingAssessmentEvent"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentEvent"
x-fibo-restrictions:
  - "exemplifies exactly 1 RatingAssessmentActivity"
  - "hasOutput min 0 RatingReport"
  - "hasOutput some Rating"
  - "isProvidedBy some RatingParty"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/Rating"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingAssessmentActivity"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingParty"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingReport"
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

individual assessment resulting in a grade or score and potentially a report describing the score

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentEvent](https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentEvent)

Restrictions:

- exemplifies exactly 1 RatingAssessmentActivity
- hasOutput min 0 RatingReport
- hasOutput some Rating
- isProvidedBy some RatingParty

Related concepts in this bundle:

- [Rating](rating.md)
- [RatingAssessmentActivity](rating-assessment-activity.md)
- [RatingParty](rating-party.md)
- [RatingReport](rating-report.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
