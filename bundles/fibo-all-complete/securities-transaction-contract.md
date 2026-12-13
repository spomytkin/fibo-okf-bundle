---
type: "Ontology Class"
title: "securities transaction contract"
description: "The contract (written or implied) which governs the transaction of securities in the secondary Market."
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/SecuritiesTransactions/SecuritiesTransactionContract"
tags:
  - "fibo"
  - "fnd"
  - "transactionsext"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/SecuritiesTransactions"
    title: "FIBO FND TransactionsExt — SecuritiesTransactions (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/EconomicContract"
x-fibo-restrictions:
  - "governs some FinancialSecuritiesSecondaryMarketTransaction"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/SecuritiesTransactions/FinancialSecuritiesSecondaryMarketTransaction"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/MarketTransactions/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
---

The contract (written or implied) which governs the transaction of securities in the secondary Market.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/EconomicContract](https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/EconomicContract)

Restrictions:

- governs some FinancialSecuritiesSecondaryMarketTransaction

Related concepts in this bundle:

- [FinancialSecuritiesSecondaryMarketTransaction](financial-securities-secondary-market-transaction.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
