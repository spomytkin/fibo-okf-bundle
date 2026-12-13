---
type: "Ontology Class"
title: "dated structured collection"
description: "structured collection whose elements are required to have a date and time"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedStructuredCollection"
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
  - "https://www.omg.org/spec/Commons/Collections/StructuredCollection"
x-fibo-restrictions:
  - "hasMember some DatedCollectionConstituent"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedCollectionConstituent"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
---

structured collection whose elements are required to have a date and time

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Collections/StructuredCollection](https://www.omg.org/spec/Commons/Collections/StructuredCollection)

Restrictions:

- hasMember some DatedCollectionConstituent

Related concepts in this bundle:

- [DatedCollectionConstituent](dated-collection-constituent.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
