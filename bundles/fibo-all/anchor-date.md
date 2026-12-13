---
type: "Ontology Class"
title: "anchor date"
description: "fixed reference point within a series or timeline"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/AnchorDate"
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
  - "https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate"
x-fibo-restrictions: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
---

fixed reference point within a series or timeline

It is an explicit date chosen to provide context or structure for analyzing data or events.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate](https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
