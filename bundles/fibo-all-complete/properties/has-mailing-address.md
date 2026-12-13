---
type: "Ontology Property"
title: "has mailing address"
description: "identifies a physical address where an independent party can receive communications, including letters and packages"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/hasMailingAddress"
tags:
  - "fibo"
  - "fnd"
  - "parties"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties"
    title: "FIBO FND Parties — Parties (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Party"
x-fibo-range:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/PhysicalAddress"
x-fibo-subproperty-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddress"
x-fibo-inverse-of: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

identifies a physical address where an independent party can receive communications, including letters and packages

## FIBO relations

Property kind: object property.

Domain (declared):

- `https://www.omg.org/spec/Commons/PartiesAndSituations/Party`

Range (declared):

- `https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/PhysicalAddress`

Subproperty of:

- `https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddress`

Inverse of:

- not declared in the source ontology

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
