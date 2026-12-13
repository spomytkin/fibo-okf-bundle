---
type: "Ontology Class"
title: "calendar period"
description: "time interval that occurs within a system that fixes the beginning and length of a segment of the year with respect to that system"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/CalendarPeriod"
tags:
  - "fibo"
  - "fnd"
  - "financialdates"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates"
    title: "FIBO FND FinancialDates — FinancialDates (master-2026-12-06)"
generated:
  by: "fibo-okf-compiler/0.2.0"
  at: "2026-12-06T12:00:00Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-12-06T12:00:00Z"
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-subclass-of:
  - "https://www.omg.org/spec/Commons/DatesAndTimes/TimeInterval"
x-fibo-restrictions: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
---

time interval that occurs within a system that fixes the beginning and length of a segment of the year with respect to that system

A calendar-specified date may be figured with respect to a calendar week, a calendar month, a calendar quarter, or a calendar year.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/DatesAndTimes/TimeInterval](https://www.omg.org/spec/Commons/DatesAndTimes/TimeInterval)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
