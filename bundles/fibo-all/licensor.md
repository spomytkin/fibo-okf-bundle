---
type: "Ontology Class"
title: "licensor"
description: "a party who grants a license"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/Licensor"
tags:
  - "fibo"
  - "fnd"
  - "legalcapacity"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity"
    title: "FIBO FND LegalCapacity — LegalCapacity (master-2026-12-06)"
generated:
  by: "fibo-okf-compiler/0.2.0"
  at: "2026-12-06T12:00:00Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-12-06T12:00:00Z"
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-subclass-of:
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole"
x-fibo-restrictions:
  - "isPlayedBy some Ne227647bf0e841d39a0eb9223d136160"
  - "issues some License"
  - "licenses some owl#Thing"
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

a party who grants a license

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole](https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole)

Restrictions:

- isPlayedBy some Ne227647bf0e841d39a0eb9223d136160
- issues some License
- licenses some owl#Thing

Related concepts in this bundle:

- [License](license.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
