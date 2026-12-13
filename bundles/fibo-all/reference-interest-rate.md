---
type: "Ontology Class"
title: "reference interest rate"
description: "market rate that is a rate of interest paid by or agreed among some bank or set of banks"
resource: "https://spec.edmcouncil.org/fibo/ontology/IND/InterestRates/InterestRates/ReferenceInterestRate"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/InterestRate"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/MarketRate"
x-fibo-restrictions:
  - "hasQuantityKind some InterestRateBenchmark"
  - "hasRateResetTimeOfDay min 0 DateTime"
  - "hasReferenceCurrency exactly 1 Currency"
  - "hasTenor only Duration"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/Currency"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/InterestRates/InterestRates/InterestRateBenchmark"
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

market rate that is a rate of interest paid by or agreed among some bank or set of banks

The reference rate is a moving index such as EURIBOR, the prime rate or the rate on benchmark U.S. Treasuries.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/InterestRate](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/InterestRate)
- [https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/MarketRate](https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/MarketRate)

Restrictions:

- hasQuantityKind some InterestRateBenchmark
- hasRateResetTimeOfDay min 0 DateTime
- hasReferenceCurrency exactly 1 Currency
- hasTenor only Duration

Related concepts in this bundle:

- [InterestRateBenchmark](interest-rate-benchmark.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
