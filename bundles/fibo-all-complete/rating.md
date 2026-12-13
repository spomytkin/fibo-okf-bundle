---
type: "Ontology Class"
title: "rating"
description: "standing of something at a particular time, indicated by at least one scores with respect to some scale, based on an assessment by some party"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/Rating"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/Opinion"
x-fibo-restrictions:
  - "hasDateOfIssuance exactly 1 Date"
  - "hasEffectiveDate max 1 Date"
  - "hasRatingScore some RatingScore"
  - "isGeneratedBy exactly 1 RatingParty"
  - "isIssuedBy exactly 1 RatingIssuer"
  - "rates exactly 1"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingIssuer"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingParty"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingScore"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/Date"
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

standing of something at a particular time, indicated by at least one scores with respect to some scale, based on an assessment by some party

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/Opinion](https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/Opinion)

Restrictions:

- hasDateOfIssuance exactly 1 Date
- hasEffectiveDate max 1 Date
- hasRatingScore some RatingScore
- isGeneratedBy exactly 1 RatingParty
- isIssuedBy exactly 1 RatingIssuer
- rates exactly 1

Related concepts in this bundle:

- [RatingIssuer](rating-issuer.md)
- [RatingParty](rating-party.md)
- [RatingScore](rating-score.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
