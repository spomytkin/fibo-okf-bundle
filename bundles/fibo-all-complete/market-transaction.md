---
type: "Ontology Class"
title: "market transaction"
description: "Any transaction which defines a supply of some negotiable item in return for some Consideration."
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/MarketTransactions/MarketTransaction"
tags:
  - "fibo"
  - "fnd"
  - "transactionsext"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/MarketTransactions"
    title: "FIBO FND TransactionsExt — MarketTransactions (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/EconomicTransaction"
x-fibo-restrictions:
  - "consideration some EconomicResource"
  - "hasCounterparty some TransactionCounterparty"
  - "hasPrincipalParty some TransactionPrincipal"
  - "paymentTerms some MarketTransactionPaymentTerms"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/MarketTransactions/MarketTransactionPaymentTerms"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/MarketTransactions/TransactionCounterparty"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/MarketTransactions/TransactionPrincipal"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/EconomicResource"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/PaymentsAndSchedules/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
---

Any transaction which defines a supply of some negotiable item in return for some Consideration. The Market Transaction has a Principal and a Counterparty, i.e. it is not symmetrical.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/EconomicTransaction](https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/EconomicTransaction)

Restrictions:

- consideration some EconomicResource
- hasCounterparty some TransactionCounterparty
- hasPrincipalParty some TransactionPrincipal
- paymentTerms some MarketTransactionPaymentTerms

Related concepts in this bundle:

- [MarketTransactionPaymentTerms](market-transaction-payment-terms.md)
- [TransactionCounterparty](transaction-counterparty.md)
- [TransactionPrincipal](transaction-principal.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
