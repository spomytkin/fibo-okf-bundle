---
type: "Ontology Class"
title: "owners' equity"
description: "owners' share in a business plus operating profit"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/OwnersEquity"
tags:
  - "fibo"
  - "fnd"
  - "ownership"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership"
    title: "FIBO FND Ownership — Ownership (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/Expression"
x-fibo-restrictions:
  - "appliesTo min 0 FormalOrganization"
  - "hasArgument some PaidInCapital"
  - "hasArgument some RetainedEarnings"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/"
---

owners' share in a business plus operating profit

Owner's equity is represented by capital investments and accumulated earnings less any dividends or other financial obligations. It is typically used to talk about equity in a business, but may also refer to the net assets of a pool or special purpose vehicle.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/QuantitiesAndUnits/Expression](https://www.omg.org/spec/Commons/QuantitiesAndUnits/Expression)

Restrictions:

- appliesTo min 0 FormalOrganization
- hasArgument some PaidInCapital
- hasArgument some RetainedEarnings

Related concepts in this bundle:

- [PaidInCapital](paid-in-capital.md)
- [RetainedEarnings](retained-earnings.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
