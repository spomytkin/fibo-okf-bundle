---
type: "Ontology Class"
title: "credit protection terms"
description: "legal terms that define triggering events and associated conditions related to settlement"
resource: "https://spec.edmcouncil.org/fibo/ontology/DER/CreditDerivatives/CreditDefaultSwaps/CreditProtectionTerms"
tags:
  - "fibo"
  - "der"
  - "creditderivatives"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/DER/CreditDerivatives/CreditDefaultSwaps"
    title: "FIBO DER CreditDerivatives — CreditDefaultSwaps (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/DerivativesBasics/DerivativeTerms"
x-fibo-restrictions:
  - "allowsSubstitution min 0 boolean"
  - "hasBuyer some DeliverableObligationBuyer"
  - "hasScheduledTerminationDate min 0 ExplicitDate"
  - "hasSeller some DeliverableObligationSeller"
  - "specifies some DeliverableObligation"
  - "specifies some TriggeringEvent"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/DER/CreditDerivatives/CreditDefaultSwaps/DeliverableObligation"
  - "https://spec.edmcouncil.org/fibo/ontology/DER/CreditDerivatives/CreditDefaultSwaps/DeliverableObligationBuyer"
  - "https://spec.edmcouncil.org/fibo/ontology/DER/CreditDerivatives/CreditDefaultSwaps/DeliverableObligationSeller"
  - "https://spec.edmcouncil.org/fibo/ontology/DER/CreditDerivatives/CreditDefaultSwaps/TriggeringEvent"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers/"
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/DerivativesBasics/"
  - "https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/Swaps/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/CreditEvents/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/InstrumentPricing/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/Settlement/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Documents/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/ProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/MarketIndices/BasketIndices/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

legal terms that define triggering events and associated conditions related to settlement

Note that there may be additional payment schedules or a more complex calculation formula required depending on the terms of the contract.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/DerivativesBasics/DerivativeTerms](https://spec.edmcouncil.org/fibo/ontology/DER/DerivativesContracts/DerivativesBasics/DerivativeTerms)

Restrictions:

- allowsSubstitution min 0 boolean
- hasBuyer some DeliverableObligationBuyer
- hasScheduledTerminationDate min 0 ExplicitDate
- hasSeller some DeliverableObligationSeller
- specifies some DeliverableObligation
- specifies some TriggeringEvent

Related concepts in this bundle:

- [DeliverableObligation](deliverable-obligation.md)
- [DeliverableObligationBuyer](deliverable-obligation-buyer.md)
- [DeliverableObligationSeller](deliverable-obligation-seller.md)
- [TriggeringEvent](triggering-event.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
