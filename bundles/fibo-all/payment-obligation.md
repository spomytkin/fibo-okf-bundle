---
type: "Ontology Class"
title: "payment obligation"
description: "legally enforceable duty to pay a sum of money according to the terms stated in a contract"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/PaymentsAndSchedules/PaymentObligation"
tags:
  - "fibo"
  - "fnd"
  - "paymentsandschedules"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/PaymentsAndSchedules"
    title: "FIBO FND PaymentsAndSchedules — PaymentsAndSchedules (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Commitment"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/Duty"
x-fibo-restrictions:
  - "hasPartyRole some Payee"
  - "isConferredBy only Contract"
  - "isObligationOf some Payer"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/ProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

legally enforceable duty to pay a sum of money according to the terms stated in a contract

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Commitment](https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Commitment)
- [https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/Duty](https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/Duty)

Restrictions:

- hasPartyRole some Payee
- isConferredBy only Contract
- isObligationOf some Payer

Related concepts in this bundle:

- [Payee](payee.md)
- [Payer](payer.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
