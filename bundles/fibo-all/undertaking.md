---
type: "Ontology Class"
title: "undertaking"
description: "Some undertaking to act."
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/Undertaking"
tags:
  - "fibo"
  - "fnd"
  - "transactionsext"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions"
    title: "FIBO FND TransactionsExt — REATransactions (master-2026-12-06)"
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
x-fibo-subclass-of: []
x-fibo-restrictions:
  - "bestows some ContingentRight"
  - "givesRiseTo some Commitment"
  - "hasContractParty some ContractParty"
  - "isMadeAsPartOf some Agreement"
  - "isUndertakingTo some ContingentObligation"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Agreement"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Commitment"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/ContractParty"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/ContingentObligation"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/ContingentRight"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/ClientsAndAccounts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

Some undertaking to act.

This could be an undertaking to deliver something, to do something and so on. These correspond to negative and positive pledges in the contract.

## FIBO relations

Restrictions:

- bestows some ContingentRight
- givesRiseTo some Commitment
- hasContractParty some ContractParty
- isMadeAsPartOf some Agreement
- isUndertakingTo some ContingentObligation

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
