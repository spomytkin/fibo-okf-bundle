---
type: "Ontology Property"
title: "is capacity of"
description: "identifies an individual or organization on which a given legal capacity has been conferred"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/isCapacityOf"
tags:
  - "fibo"
  - "fnd"
  - "law"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity"
    title: "FIBO FND Law — LegalCapacity (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/LegalCapacity"
x-fibo-range:
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Party"
x-fibo-subproperty-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/isConferredOn"
x-fibo-inverse-of: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

identifies an individual or organization on which a given legal capacity has been conferred

This includes capacities specific to duties at law (such as those for corporate officers) as well as the ability or capacity to incur liability.

## FIBO relations

Property kind: object property.

Domain (declared):

- `https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/LegalCapacity`

Range (declared):

- `https://www.omg.org/spec/Commons/PartiesAndSituations/Party`

Subproperty of:

- `https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/isConferredOn`

Inverse of:

- not declared in the source ontology

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
