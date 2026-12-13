---
type: "Ontology Class"
title: "c d o deal"
description: "An Issue of a set of CDO tranches as part of an offering to the market."
resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations/CDODeal"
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
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/DebtOffering"
x-fibo-restrictions:
  - "appliesTo some CollateralizedDebtObligation"
  - "hasMember some CDOPortfolio"
  - "hasMember some MezzanineCDOTranche"
  - "hasMember some SeniorCDOTranche"
  - "hasMember some SubordinatedCDOEquity"
  - "hasMember some SuperSeniorCDOTranche"
  - "isManagedBy some CDOPortfolioManager"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations/CDOPortfolio"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations/CDOPortfolioManager"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations/CollateralizedDebtObligation"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations/MezzanineCDOTranche"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations/SeniorCDOTranche"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations/SubordinatedCDOEquity"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/CollateralizedDebtObligations/SuperSeniorCDOTranche"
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

An Issue of a set of CDO tranches as part of an offering to the market.

Multiple tranches of securities are issued by the CDO issue (usually referred to simply as the CDO), offering investors various maturity and credit risk characteristics. Note that it is in the sense of CDO as an issue that one might say that a CDO "has tranches". The CDO as an individual instrument (labelled CDO in this model) does not have tranches but is itself a member of one or another tranche.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/DebtOffering](https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/DebtOffering)

Restrictions:

- appliesTo some CollateralizedDebtObligation
- hasMember some CDOPortfolio
- hasMember some MezzanineCDOTranche
- hasMember some SeniorCDOTranche
- hasMember some SubordinatedCDOEquity
- hasMember some SuperSeniorCDOTranche
- isManagedBy some CDOPortfolioManager

Related concepts in this bundle:

- [CDOPortfolio](c-d-o-portfolio.md)
- [CDOPortfolioManager](c-d-o-portfolio-manager.md)
- [CollateralizedDebtObligation](collateralized-debt-obligation.md)
- [MezzanineCDOTranche](mezzanine-c-d-o-tranche.md)
- [SeniorCDOTranche](senior-c-d-o-tranche.md)
- [SubordinatedCDOEquity](subordinated-c-d-o-equity.md)
- [SuperSeniorCDOTranche](super-senior-c-d-o-tranche.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
