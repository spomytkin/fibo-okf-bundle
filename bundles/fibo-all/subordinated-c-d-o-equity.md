---
type: "Ontology Class"
title: "subordinated c d o equity"
description: "The subordinated (also known as equity) CDO tranche is the most junior tranche in the CDO issue."
resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations/SubordinatedCDOEquity"
tags:
  - "fibo"
  - "sec"
  - "debt"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations"
    title: "FIBO SEC Debt — CollateralizedDebtObligations (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/Security"
x-fibo-restrictions: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/FunctionalEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/DER/CreditDerivatives/CreditDefaultSwaps/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/BusinessDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/AssetBackedSecurities/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/Bonds/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/MortgageBackedSecurities/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/PoolBackedSecurities/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/SyntheticCDOs/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/Funds/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/Pools/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

The subordinated (also known as equity) CDO tranche is the most junior tranche in the CDO issue. If there are defaults or the CDO's collateral otherwise underperforms, scheduled payments to senior and mezzanine tranches take precedence over those to subordinated/equity tranches.

This is not a tranche of the debt in the CDO but an equity interest in the pool of underlying. There is a very bottom piece, not a tranche, but rather called the preferred shares (or just pref shares, or equity) that is the very bottom most layer in a CDO and is also referred to as the "first loss piece" since, like equity in a corporation, losses are incurred here before any of the actual bond holders take losses. This isn't a tranche

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/Security](https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/Security)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
