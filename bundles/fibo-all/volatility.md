---
type: "Ontology Class"
title: "volatility"
description: "statistical measure of the dispersion around the average of some random variable over some period of time"
resource: "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/Volatility"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/Dispersion"
x-fibo-restrictions:
  - "hasArgument some DatedStructuredCollection"
  - "hasDatePeriod some DatePeriod"
x-fibo-subclass-expressions:
  - "(StandardDeviation or Variance)"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedStructuredCollection"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/StandardDeviation"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/Variance"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DatePeriod"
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

statistical measure of the dispersion around the average of some random variable over some period of time

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/Dispersion](https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/Dispersion)

Restrictions:

- hasArgument some DatedStructuredCollection
- hasDatePeriod some DatePeriod

Subclass expressions:

- (StandardDeviation or Variance)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-subclass-expressions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
