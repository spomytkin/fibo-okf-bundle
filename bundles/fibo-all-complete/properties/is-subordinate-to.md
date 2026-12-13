---
type: "Ontology Property"
title: "is subordinate to"
description: "indicates the primary contract referenced by a subordinate agreement, such as a collateral agreement"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/isSubordinateTo"
tags:
  - "fibo"
  - "fnd"
  - "agreements"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts"
    title: "FIBO FND Agreements — Contracts (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/WrittenContract"
x-fibo-range:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/WrittenContract"
x-fibo-subproperty-of:
  - "https://www.omg.org/spec/Commons/Documents/refersTo"
x-fibo-inverse-of: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Documents/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

indicates the primary contract referenced by a subordinate agreement, such as a collateral agreement

This property may also be used as the basis for linking agreements based on priority, such as linking a second or junior lien to the primary lien on some collateral

## FIBO relations

Property kind: object property.

Domain (declared):

- `https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/WrittenContract`

Range (declared):

- `https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/WrittenContract`

Subproperty of:

- `https://www.omg.org/spec/Commons/Documents/refersTo`

Inverse of:

- not declared in the source ontology

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
