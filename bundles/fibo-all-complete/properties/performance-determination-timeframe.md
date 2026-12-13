---
type: "Ontology Property"
title: "performance determination timeframe"
description: "The timeframe on which the performance is reported (e.g."
resource: "https://spec.edmcouncil.org/fibo/ontology/MD/CIVTemporal/FundsTemporal/performanceDeterminationTimeframe"
tags:
  - "fibo"
  - "md"
  - "civtemporal"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/MD/CIVTemporal/FundsTemporal"
    title: "FIBO MD CIVTemporal — FundsTemporal (master-2026-12-06)"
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
x-fibo-property-kind: object
x-fibo-domain:
  - "https://spec.edmcouncil.org/fibo/ontology/MD/CIVTemporal/FundsTemporal/PerformanceDeterminationMethod"
x-fibo-range:
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DatePeriod"
x-fibo-subproperty-of: []
x-fibo-inverse-of: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/InstrumentPricing/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/CollectiveInvestmentVehicles/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/Funds/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/Pools/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
---

The timeframe on which the performance is reported (e.g. 1month, 1 year, YTD).

## FIBO relations

Property kind: object property.

Domain (declared):

- `https://spec.edmcouncil.org/fibo/ontology/MD/CIVTemporal/FundsTemporal/PerformanceDeterminationMethod`

Range (declared):

- `https://www.omg.org/spec/Commons/DatesAndTimes/DatePeriod`

Subproperty of:

- not declared in the source ontology

Inverse of:

- not declared in the source ontology

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
