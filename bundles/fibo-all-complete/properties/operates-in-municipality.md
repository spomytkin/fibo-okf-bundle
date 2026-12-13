---
type: "Ontology Property"
title: "operates in municipality"
description: "indicates the municipality or business center in which in which an exchange, data reporting services provider, or crypto asset services provider operates"
resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/operatesInMunicipality"
tags:
  - "fibo"
  - "fbc"
  - "functionalentities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets"
    title: "FIBO FBC FunctionalEntities — Markets (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/Locations/Municipality"
x-fibo-subproperty-of:
  - "https://www.omg.org/spec/Commons/Locations/hasMunicipality"
x-fibo-inverse-of: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/Commons/SitesAndFacilities/"
---

indicates the municipality or business center in which in which an exchange, data reporting services provider, or crypto asset services provider operates

## FIBO relations

Property kind: object property.

Domain (declared):

- not declared in the source ontology

Range (declared):

- `https://www.omg.org/spec/Commons/Locations/Municipality`

Subproperty of:

- `https://www.omg.org/spec/Commons/Locations/hasMunicipality`

Inverse of:

- not declared in the source ontology

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
