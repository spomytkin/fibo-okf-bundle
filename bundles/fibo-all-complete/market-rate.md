---
type: "Ontology Class"
title: "market rate"
description: "value of a rate established in the marketplace for a set of instruments or that describes the economic climate for an industry and/or political region (e.g., SOFR, Prime)"
resource: "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/MarketRate"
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
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/Ratio"
x-fibo-restrictions:
  - "hasQuotationDateTime min 0 CombinedDateTime"
  - "hasRateValue exactly 1 decimal"
  - "isValueOf min 0 ScopedMeasure"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/ScopedMeasure"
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

value of a rate established in the marketplace for a set of instruments or that describes the economic climate for an industry and/or political region (e.g., SOFR, Prime)

Market rates include but may not be limited to the following:
	(1) Index: Statistical composite that measures changes in the economy or in financial markets, often expressed in percentage changes from a base year or from the previous month
	(2) Money Rate: Benchmark or guideline for interest rates determined by central banks or economical climate as a whole
	(3) Bankers' Acceptance Rate: Benchmark reflecting market fluctuations of Bankers' Acceptance issued instruments
	(4) Commercial Paper Rate: Benchmark reflecting market fluctuations of Commercial Paper issued instruments
	(5) Certificate of Deposit Rate: Benchmark reflecting market fluctuations of Certificate of Deposit issued instruments
	(6) Interbank Rate
	(7) Prime
	(8) Time Deposit Rate: Benchmark reflecting market fluctuations of Deposit/Redeposit issued instruments

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/QuantitiesAndUnits/Ratio](https://www.omg.org/spec/Commons/QuantitiesAndUnits/Ratio)

Restrictions:

- hasQuotationDateTime min 0 CombinedDateTime
- hasRateValue exactly 1 decimal
- isValueOf min 0 ScopedMeasure

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
