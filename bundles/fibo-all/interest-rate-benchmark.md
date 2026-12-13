---
type: "Ontology Class"
title: "interest rate benchmark"
description: "classifier for regularly updated interest rates that are publicly accessible, typically set by a central bank or group of financial institutions"
resource: "https://spec.edmcouncil.org/fibo/ontology/IND/InterestRates/InterestRates/InterestRateBenchmark"
tags:
  - "fibo"
  - "ind"
  - "interestrates"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/IND/InterestRates/InterestRates"
    title: "FIBO IND InterestRates — InterestRates (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/QuantityKind"
x-fibo-restrictions:
  - "classifies some ReferenceInterestRate"
  - "hasRateResetTimeOfDay min 0 DateTime"
  - "hasReferenceCurrency exactly 1 Currency"
  - "hasTenor min 0 Duration"
  - "isProducedBy min 0 Publisher"
  - "isProvidedBy min 0 MarketDataProvider"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers/MarketDataProvider"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers/Publisher"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/Currency"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/InterestRates/InterestRates/ReferenceInterestRate"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DateTime"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/Duration"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/FinancialServicesEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
---

classifier for regularly updated interest rates that are publicly accessible, typically set by a central bank or group of financial institutions

Benchmark rates, such as EURIBOR, the Fed Funds rate, and many others including those identified as FpML rates, are used as benchmarks for a variety of debt instruments.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/QuantitiesAndUnits/QuantityKind](https://www.omg.org/spec/Commons/QuantitiesAndUnits/QuantityKind)

Restrictions:

- classifies some ReferenceInterestRate
- hasRateResetTimeOfDay min 0 DateTime
- hasReferenceCurrency exactly 1 Currency
- hasTenor min 0 Duration
- isProducedBy min 0 Publisher
- isProvidedBy min 0 MarketDataProvider

Related concepts in this bundle:

- [ReferenceInterestRate](reference-interest-rate.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
