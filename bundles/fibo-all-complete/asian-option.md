---
type: "Ontology Class"
title: "Asian option"
description: "option whose exercise terms involve a payoff determined by the average underlying price (either the strike price or the settlement price) of the underlying asset over a predetermined period"
resource: "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/ExoticOptions/AsianOption"
tags:
  - "fibo"
  - "der"
  - "derivativescontracts"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/ExoticOptions"
    title: "FIBO DER DerivativesContracts — ExoticOptions (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/Options/ExoticOption"
x-fibo-restrictions:
  - "hasAsianTailPeriod exactly 1 DatePeriod"
  - "hasExerciseDate exactly 1 ExplicitDate"
  - "isClassifiedBy exactly 1 AsianOptionClassifier"
  - "isClassifiedBy exactly 1 AveragingStrategy"
  - "usesCurrencyInAveraging exactly 1 Currency"
  - "usesWeightedAverage exactly 1 boolean"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/ExoticOptions/AsianOptionClassifier"
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/ExoticOptions/AveragingStrategy"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/Currency"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DatePeriod"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/DerivativesBasics/"
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/Options/"
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/Swaps/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/InstrumentPricing/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/ExerciseConventions/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/Baskets/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesClassification/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

option whose exercise terms involve a payoff determined by the average underlying price (either the strike price or the settlement price) of the underlying asset over a predetermined period

These options allow the buyer to purchase (or sell) the underlying asset at the average price instead of the spot price. There are various ways to interpret the word 'average,' and that needs to be specified in the options contract. Typically, the average price is a geometric or arithmetic average of the price of the underlying asset at discreet intervals, which are also specified in the options contract. Because of the averaging feature, Asian options reduce the volatility inherent in the option; therefore, Asian options are typically cheaper than European or American options. They are used by traders who are exposed to the underlying asset over some time, such as consumers and suppliers of commodities, etc.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/Options/ExoticOption](https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/Options/ExoticOption)

Restrictions:

- hasAsianTailPeriod exactly 1 DatePeriod
- hasExerciseDate exactly 1 ExplicitDate
- isClassifiedBy exactly 1 AsianOptionClassifier
- isClassifiedBy exactly 1 AveragingStrategy
- usesCurrencyInAveraging exactly 1 Currency
- usesWeightedAverage exactly 1 boolean

Related concepts in this bundle:

- [AsianOptionClassifier](asian-option-classifier.md)
- [AveragingStrategy](averaging-strategy.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
