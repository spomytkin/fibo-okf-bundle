---
type: "Ontology Class"
title: "cash flow"
description: "the movement of money from some source to some sink"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CashFlows/CashFlow"
tags:
  - "fibo"
  - "fnd"
  - "cashflows"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CashFlows"
    title: "FIBO FND CashFlows — CashFlows (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedCollectionConstituent"
x-fibo-restrictions:
  - "hasMonetaryAmount exactly 1 MonetaryAmount"
  - "hasSourceOfMoney"
  - "hasTargetOfMoney"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Documents/"
---

the movement of money from some source to some sink

From the perspective of an individual investor, the transaction date is the day when the investor's order is executed in the market. However, the process doesn't end there. The value date, on the other hand, is when the transaction actually settles, meaning when the buyer receives the securities and the seller gets the money. This lag between the transaction and value dates is known as the settlement period, which can vary depending on the type of security involved.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedCollectionConstituent](https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedCollectionConstituent)

Restrictions:

- hasMonetaryAmount exactly 1 MonetaryAmount
- hasSourceOfMoney
- hasTargetOfMoney

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
