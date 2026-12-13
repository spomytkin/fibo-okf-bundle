---
type: "Ontology Class"
title: "minimum margin"
description: "The lowest amount an account can reach before needing to be replenished."
resource: "https://spec.edmcouncil.org/fibo/ontology/MD/DerivativesTemporal/FuturesTemporal/MinimumMargin"
tags:
  - "fibo"
  - "md"
  - "derivativestemporal"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/MD/DerivativesTemporal/FuturesTemporal"
    title: "FIBO MD DerivativesTemporal — FuturesTemporal (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Asset"
x-fibo-restrictions:
  - "hasAsOfDate some ExplicitDate"
  - "isHeldBy some FuturesTradingAccountHolder"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/MD/DerivativesTemporal/FuturesTemporal/FuturesTradingAccountHolder"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/InstrumentPricing/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
---

The lowest amount an account can reach before needing to be replenished.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Asset](https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/Asset)

Restrictions:

- hasAsOfDate some ExplicitDate
- isHeldBy some FuturesTradingAccountHolder

Related concepts in this bundle:

- [FuturesTradingAccountHolder](futures-trading-account-holder.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
