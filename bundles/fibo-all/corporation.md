---
type: "Ontology Class"
title: "corporation"
description: "formal organization that is a legal entity (artificial person) distinct from its owners, created under the jurisdiction of the laws of a state or nation"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/Corporation"
tags:
  - "fibo"
  - "be"
  - "legalentities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies"
    title: "FIBO BE LegalEntities — CorporateBodies (master-2026-12-06)"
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
x-fibo-subclass-of:
  - "https://www.omg.org/spec/Commons/Organizations/LegalEntity"
x-fibo-restrictions:
  - "hasLegalName some string"
  - "isConstitutedBy min 0 InstrumentOfIncorporation"
  - "isIncorporatedIn exactly 1 Jurisdiction"
x-fibo-filler-iris:
  - "http://www.w3.org/2001/XMLSchema#string"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/InstrumentOfIncorporation"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/Jurisdiction"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
---

formal organization that is a legal entity (artificial person) distinct from its owners, created under the jurisdiction of the laws of a state or nation

A corporation has three distinguishing characteristics: (1) separation of ownership from management and general liability, i.e., its liability to creditors is limited to its resources, unlike some partnerships and sole proprietorships, (2) the ability to negotiate contracts and own property, and (3) transferable ownership, irrespective of changes in membership or the lifetimes of its stockholders.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Organizations/LegalEntity](https://www.omg.org/spec/Commons/Organizations/LegalEntity)

Restrictions:

- hasLegalName some string
- isConstitutedBy min 0 InstrumentOfIncorporation
- isIncorporatedIn exactly 1 Jurisdiction

Related concepts in this bundle:

- [InstrumentOfIncorporation](instrument-of-incorporation.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
