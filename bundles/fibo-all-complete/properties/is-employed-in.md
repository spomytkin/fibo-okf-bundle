---
type: "Ontology Property"
title: "is employed in"
description: "indicates the context of employment in which someone is employed"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/isEmployedIn"
tags:
  - "fibo"
  - "fnd"
  - "organizations"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations"
    title: "FIBO FND Organizations — FormalOrganizations (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/Employee"
x-fibo-range:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/Employment"
x-fibo-subproperty-of:
  - "https://www.omg.org/spec/Commons/Organizations/isOrganizationMember"
x-fibo-inverse-of: []
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
---

indicates the context of employment in which someone is employed

## FIBO relations

Property kind: object property.

Domain (declared):

- `https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/Employee`

Range (declared):

- `https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/Employment`

Subproperty of:

- `https://www.omg.org/spec/Commons/Organizations/isOrganizationMember`

Inverse of:

- not declared in the source ontology

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
