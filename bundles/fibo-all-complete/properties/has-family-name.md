---
type: "Ontology Property"
title: "has family name"
description: "indicates the name shared in common to identify the members of a family, as distinguished from each member's given name"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/hasFamilyName"
tags:
  - "fibo"
  - "fnd"
  - "agentsandpeople"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People"
    title: "FIBO FND AgentsAndPeople — People (master-2026-12-06)"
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
x-fibo-domain: []
x-fibo-range: []
x-fibo-subproperty-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/hasPersonName"
x-fibo-inverse-of: []
x-fibo-equivalent-property:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/hasLastName"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/hasSurname"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Documents/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/IdentifiersAndIndices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/"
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
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
---

indicates the name shared in common to identify the members of a family, as distinguished from each member's given name

'Family name' is more commonly used in the United Kingdom than in the United States to refer to someone's surname.

## FIBO relations

Property kind: datatype property.

Domain (declared):

- not declared in the source ontology

Range (declared):

- not declared in the source ontology

Subproperty of:

- `https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/hasPersonName`

Inverse of:

- not declared in the source ontology

Equivalent property:

- `https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/hasLastName`
- `https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/hasSurname`

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`, `x-fibo-equivalent-property`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
