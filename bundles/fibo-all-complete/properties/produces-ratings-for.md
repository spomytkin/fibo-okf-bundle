---
type: "Ontology Property"
title: "produces ratings for"
description: "issuer for which ratings are produced or posted through"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/producesRatingsFor"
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
x-fibo-property-kind: object
x-fibo-domain:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingParty"
x-fibo-range:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingIssuer"
x-fibo-subproperty-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/produces"
x-fibo-inverse-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/usesRatingParty"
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

issuer for which ratings are produced or posted through

## FIBO relations

Property kind: object property.

Domain (declared):

- `https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingParty`

Range (declared):

- `https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/RatingIssuer`

Subproperty of:

- `https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/produces`

Inverse of:

- `https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Ratings/usesRatingParty`

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
