---
type: "Ontology Class"
title: "ledger entry"
description: "ledger entry — FIBO class with no definition in the source ontology (unverified; synthesized description)."
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/TransactionsExt/REATransactions/LedgerEntry"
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
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-gate:
  - "missing-definition"
x-fibo-subclass-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedCollectionConstituent"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/RegistryEntry"
x-fibo-restrictions:
  - "hasMonetaryAmount exactly 1 MonetaryAmount"
  - "hasPostingDate exactly 1 PostingDate"
  - "hasTransactionDate exactly 1 TransactionDate"
  - "isRegisteredIn some LedgerAccount"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/ClientsAndAccounts/LedgerAccount"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/ClientsAndAccounts/PostingDate"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/ClientsAndAccounts/TransactionDate"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/MonetaryAmount"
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

No definition in the source ontology; label, superclass and restrictions are as declared there. The description above is synthesized by the compiler, not FIBO text.

Unverified: this class did not pass the compiler's consistency check (missing-definition), so it carries no `verified` entry. Treat its annotations as unconfirmed.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedCollectionConstituent](https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/DatedCollectionConstituent)
- [https://www.omg.org/spec/Commons/RegistrationAuthorities/RegistryEntry](https://www.omg.org/spec/Commons/RegistrationAuthorities/RegistryEntry)

Restrictions:

- hasMonetaryAmount exactly 1 MonetaryAmount
- hasPostingDate exactly 1 PostingDate
- hasTransactionDate exactly 1 TransactionDate
- isRegisteredIn some LedgerAccount

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
