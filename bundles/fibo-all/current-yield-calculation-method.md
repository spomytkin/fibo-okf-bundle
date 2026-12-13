---
type: "Ontology Class"
title: "current yield calculation method"
description: "The ratio of the interest payment amount to the clean price."
resource: "https://spec.edmcouncil.org/fibo/ontology/MD/DebtTemporal/DebtAnalytics/CurrentYieldCalculationMethod"
tags:
  - "fibo"
  - "md"
  - "debttemporal"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/MD/DebtTemporal/DebtAnalytics"
    title: "FIBO MD DebtTemporal — DebtAnalytics (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/MD/DebtTemporal/DebtAnalytics/YieldCalculationMethod"
x-fibo-restrictions:
  - "hasArgument some CleanPrice"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/InstrumentPricing/CleanPrice"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/InstrumentPricing/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/InterestRates/InterestRates/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/Bonds/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/MortgageBackedSecurities/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/PoolBackedSecurities/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/Pools/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
---

The ratio of the interest payment amount to the clean price.

This is a kind of yield that applies to debt instruments only as it relates to the clean price. It differs from the simple yield in that simple yield relates to the actual price paid for the bond, which on will differ from the clean price by the amount of accrued interest.

## FIBO relations

Subclass of:

- [YieldCalculationMethod](yield-calculation-method.md)

Restrictions:

- hasArgument some CleanPrice

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
