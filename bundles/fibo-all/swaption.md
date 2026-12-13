---
type: "Ontology Class"
title: "swaption"
description: "over-the-counter option that confers the right but not the obligation, to enter into a swap transaction at some time in the future"
resource: "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/ExoticOptions/Swaption"
tags:
  - "fibo"
  - "der"
  - "exoticoptions"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/ExoticOptions"
    title: "FIBO DER ExoticOptions — ExoticOptions (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/Options/ExoticOption"
x-fibo-restrictions:
  - "hasUnderlier some N1a2498aadd6f488a9ba9dbea52b87fb0"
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

over-the-counter option that confers the right but not the obligation, to enter into a swap transaction at some time in the future

A swaption, also known as a swap option, refers to an option to enter into an interest rate swap or some other type of swap. In exchange for an options premium, the buyer gains the right but not the obligation to enter into a specified swap agreement with the issuer on a specified future date.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/Options/ExoticOption](https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/Options/ExoticOption)

Restrictions:

- hasUnderlier some N1a2498aadd6f488a9ba9dbea52b87fb0

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
