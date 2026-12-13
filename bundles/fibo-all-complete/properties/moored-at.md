---
type: "Ontology Property"
title: "moored at"
description: "Textual description (name etc.) of where the vessel is to be moored if it has a permanent mooring place."
resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansSpecific/MarineFinance/mooredAt"
tags:
  - "fibo"
  - "loan"
  - "loansspecific"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansSpecific/MarineFinance"
    title: "FIBO LOAN LoansSpecific — MarineFinance (master-2026-12-06)"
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
x-fibo-property-kind: datatype
x-fibo-domain:
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansSpecific/MarineFinance/MarineFinancing"
x-fibo-range:
  - "http://www.w3.org/2001/XMLSchema#string"
x-fibo-subproperty-of: []
x-fibo-inverse-of: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
---

Textual description (name etc.) of where the vessel is to be moored if it has a permanent mooring place.

## FIBO relations

Property kind: datatype property.

Domain (declared):

- `https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansSpecific/MarineFinance/MarineFinancing`

Range (declared):

- `http://www.w3.org/2001/XMLSchema#string`

Subproperty of:

- not declared in the source ontology

Inverse of:

- not declared in the source ontology

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
