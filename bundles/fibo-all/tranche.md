---
type: "Ontology Class"
title: "tranche"
description: "segment of a pool of securities, typically debt instruments"
resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/PoolBackedSecurities/Tranche"
tags:
  - "fibo"
  - "sec"
  - "poolbackedsecurities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/PoolBackedSecurities"
    title: "FIBO SEC PoolBackedSecurities — PoolBackedSecurities (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/PoolBackedSecurities/StructuredFinanceInstrument"
x-fibo-restrictions:
  - "comprises some N1f21d9b2e17e4299b2d776c31a4c0a55"
  - "hasAttachmentPoint min 0 AttachmentPoint"
  - "hasDetachmentPoint min 0 DetachmentPoint"
  - "hasEstimatedTotalCollateralValueAtIssuance min 0 CollateralValueAsOfDate"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/Pools/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

segment of a pool of securities, typically debt instruments

A tranche is one of a number of related securities in the same offering that represents a partition of a debt pool whose cash flow is derived from the combined cash flows of the instruments in that partition.

## FIBO relations

Subclass of:

- [StructuredFinanceInstrument](structured-finance-instrument.md)

Restrictions:

- comprises some N1f21d9b2e17e4299b2d776c31a4c0a55
- hasAttachmentPoint min 0 AttachmentPoint
- hasDetachmentPoint min 0 DetachmentPoint
- hasEstimatedTotalCollateralValueAtIssuance min 0 CollateralValueAsOfDate

Related concepts in this bundle:

- [AttachmentPoint](attachment-point.md)
- [DetachmentPoint](detachment-point.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
