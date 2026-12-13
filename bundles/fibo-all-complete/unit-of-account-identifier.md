---
type: "Ontology Class"
title: "unit of account identifier"
description: "sequence of characters that can be used to uniquely identify a nominal monetary unit"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/UnitOfAccountIdentifier"
tags:
  - "fibo"
  - "fnd"
  - "accounting"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount"
    title: "FIBO FND Accounting — CurrencyAmount (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/CodeElement"
  - "https://www.omg.org/spec/Commons/Identifiers/Identifier"
x-fibo-restrictions:
  - "hasTag exactly 1 string"
  - "identifies some UnitOfAccount"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/UnitOfAccount"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
---

sequence of characters that can be used to uniquely identify a nominal monetary unit

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/CodesAndCodeSets/CodeElement](https://www.omg.org/spec/Commons/CodesAndCodeSets/CodeElement)
- [https://www.omg.org/spec/Commons/Identifiers/Identifier](https://www.omg.org/spec/Commons/Identifiers/Identifier)

Restrictions:

- hasTag exactly 1 string
- identifies some UnitOfAccount

Related concepts in this bundle:

- [UnitOfAccount](unit-of-account.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
