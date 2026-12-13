---
type: "Ontology Class"
title: "license"
description: "grant of permission needed to do something"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/License"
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
x-fibo-subclass-of:
  - "https://www.omg.org/spec/Commons/Documents/LegalDocument"
x-fibo-restrictions:
  - "confers some LegalCapacity"
  - "hasPartyRole some Licensee"
  - "holdsDuring exactly 1 DatePeriod"
  - "isIssuedBy some Licensor"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/LegalCapacity"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/Licensee"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/Licensor"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DatePeriod"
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

grant of permission needed to do something

Note that in some cases, a license may also be considered an agreement or contract, depending on the specifics of the license and jurisdiction.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Documents/LegalDocument](https://www.omg.org/spec/Commons/Documents/LegalDocument)

Restrictions:

- confers some LegalCapacity
- hasPartyRole some Licensee
- holdsDuring exactly 1 DatePeriod
- isIssuedBy some Licensor

Related concepts in this bundle:

- [LegalCapacity](legal-capacity.md)
- [Licensee](licensee.md)
- [Licensor](licensor.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
