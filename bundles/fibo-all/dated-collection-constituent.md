---
type: "Ontology Class"
title: "dated collection constituent"
description: "element of a collection that is associated with a date and time"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedCollectionConstituent"
tags:
  - "fibo"
  - "fnd"
  - "datesandtimes"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates"
    title: "FIBO FND DatesAndTimes — FinancialDates (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/Collections/Constituent"
x-fibo-restrictions:
  - "hasObservedDateTime some CombinedDateTime"
x-fibo-filler-iris:
  - "https://www.omg.org/spec/Commons/DatesAndTimes/CombinedDateTime"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
---

element of a collection that is associated with a date and time

Note that the use of several options for the representation of a date and time stamp enables extensions for milliseconds, nanoseconds using an xsd:string that has the format of an xsd:dateTime datatype but extends the level of granularity consistently. An example of where this is required is to represent prices that change multiple times in a given day.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Collections/Constituent](https://www.omg.org/spec/Commons/Collections/Constituent)

Restrictions:

- hasObservedDateTime some CombinedDateTime

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
