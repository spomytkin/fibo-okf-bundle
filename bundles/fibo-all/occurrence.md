---
type: "Ontology Class"
title: "occurrence"
description: "happening of an OccurrenceKind, i.e., an event"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/Occurrence"
tags:
  - "fibo"
  - "fnd"
  - "datesandtimes"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences"
    title: "FIBO FND DatesAndTimes — Occurrences (master-2026-12-06)"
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
x-fibo-subclass-of: []
x-fibo-restrictions:
  - "exemplifies exactly 1 OccurrenceKind"
  - "hasLocation min 0 Location"
  - "isClassifiedBy min 0 OccurrenceKind"
x-fibo-subclass-expressions:
  - "(hasEventDate exactly 1 Date or hasEventDateValue exactly 1 CombinedDateTime or holdsDuring exactly 1 DatePeriod)"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/OccurrenceKind"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/Date"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DatePeriod"
  - "https://www.omg.org/spec/Commons/Locations/Location"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
---

happening of an OccurrenceKind, i.e., an event

Each occurrence has a date time stamp, which identifies when the event occurred, and, optionally, a location (possibly virtual), that identifies where the occurrence happened.

## FIBO relations

Restrictions:

- exemplifies exactly 1 OccurrenceKind
- hasLocation min 0 Location
- isClassifiedBy min 0 OccurrenceKind

Subclass expressions:

- (hasEventDate exactly 1 Date or hasEventDateValue exactly 1 CombinedDateTime or holdsDuring exactly 1 DatePeriod)

Related concepts in this bundle:

- [OccurrenceKind](occurrence-kind.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-subclass-expressions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
