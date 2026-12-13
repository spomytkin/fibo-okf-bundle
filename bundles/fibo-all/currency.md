---
type: "Ontology Class"
title: "currency"
description: "medium of exchange value, defined by reference to the geographical location of the monetary authorities responsible for it"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/Currency"
tags:
  - "fibo"
  - "fnd"
  - "currencyamount"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount"
    title: "FIBO FND CurrencyAmount — CurrencyAmount (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/MeasurementUnit"
x-fibo-restrictions:
  - "hasMinorUnit max 1"
  - "hasNumericCode some XMLSchema#string"
  - "hasTextualName some XMLSchema#string"
  - "isUsedBy some GeopoliticalEntity"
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

medium of exchange value, defined by reference to the geographical location of the monetary authorities responsible for it

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/QuantitiesAndUnits/MeasurementUnit](https://www.omg.org/spec/Commons/QuantitiesAndUnits/MeasurementUnit)

Restrictions:

- hasMinorUnit max 1
- hasNumericCode some XMLSchema#string
- hasTextualName some XMLSchema#string
- isUsedBy some GeopoliticalEntity

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
