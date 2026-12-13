---
type: "Ontology Class"
title: "interest obligation in light of default"
description: "obligation in respect of default(s) in the performance of any payment obligation"
resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/CreditEvents/InterestObligationInLightOfDefault"
tags:
  - "fibo"
  - "fbc"
  - "debtandequities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/CreditEvents"
    title: "FIBO FBC DebtAndEquities — CreditEvents (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/ContingentObligation"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/ContractualObligation"
x-fibo-restrictions:
  - "hasDefaultInterestCompoundingBasis max 1 DatePeriod"
  - "isDefaultInterestApplicable max 1 boolean"
  - "isMandatedBy some (CreditAgreement or PaymentObligation) and isMandatedBy some PaymentObligation"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/CreditAgreement"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/PaymentsAndSchedules/PaymentObligation"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DatePeriod"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/PaymentsAndSchedules/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Organizations/"
---

obligation in respect of default(s) in the performance of any payment obligation

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/ContingentObligation](https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/ContingentObligation)
- [https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/ContractualObligation](https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/ContractualObligation)

Restrictions:

- hasDefaultInterestCompoundingBasis max 1 DatePeriod
- isDefaultInterestApplicable max 1 boolean
- isMandatedBy some (CreditAgreement or PaymentObligation) and isMandatedBy some PaymentObligation

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
