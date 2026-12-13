---
type: "Ontology Class"
title: "market spread"
description: "statistical measure providing the difference (or spread) between two market rates"
resource: "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/MarketSpread"
tags:
  - "fibo"
  - "ind"
  - "indicators"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators"
    title: "FIBO IND Indicators — Indicators (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/ScopedMeasure"
x-fibo-restrictions:
  - "hasArgument exactly 2 MarketRate"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/MarketRate"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
---

statistical measure providing the difference (or spread) between two market rates

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/ScopedMeasure](https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/ScopedMeasure)

Restrictions:

- hasArgument exactly 2 MarketRate

Related concepts in this bundle:

- [MarketRate](market-rate.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
