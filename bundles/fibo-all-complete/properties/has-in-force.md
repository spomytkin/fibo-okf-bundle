---
type: "Ontology Property"
title: "has in force"
description: "relates a jurisdiction or situation to a rule, regulation or law (collectively \"law\") that is currently in force in that situation or jurisdiction"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/hasInForce"
tags:
  - "fibo"
  - "fnd"
  - "law"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore"
    title: "FIBO FND Law — LegalCore (master-2026-12-06)"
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
x-fibo-domain: []
x-fibo-range:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/Law"
x-fibo-subproperty-of: []
x-fibo-inverse-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/isInForceIn"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
---

relates a jurisdiction or situation to a rule, regulation or law (collectively "law") that is currently in force in that situation or jurisdiction

## FIBO relations

Property kind: object property.

Domain (declared):

- not declared in the source ontology

Range (declared):

- `https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/Law`

Subproperty of:

- not declared in the source ontology

Inverse of:

- `https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/isInForceIn`

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
