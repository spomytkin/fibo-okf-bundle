---
type: "Ontology Class"
title: "request"
description: "event in which some party asks another party for something at some point in time"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/Request"
tags:
  - "fibo"
  - "fnd"
  - "arrangements"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting"
    title: "FIBO FND Arrangements — Reporting (master-2026-12-06)"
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
  - "exemplifies some RequestActivity"
  - "hasRequestDate min 0 ExplicitDate"
  - "hasRequestDateTime min 0 DateTime"
  - "isRequestedBy some Requester"
  - "isRequestedOf some PartyRole"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/RequestActivity"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/Requester"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DateTime"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Documents/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

event in which some party asks another party for something at some point in time

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/Occurrence](https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/Occurrence)

Restrictions:

- exemplifies some RequestActivity
- hasRequestDate min 0 ExplicitDate
- hasRequestDateTime min 0 DateTime
- isRequestedBy some Requester
- isRequestedOf some PartyRole

Related concepts in this bundle:

- [RequestActivity](request-activity.md)
- [Requester](requester.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
