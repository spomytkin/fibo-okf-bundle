---
type: "Ontology Class"
title: "group"
description: "collection of agents (people, organizations, software agents, etc.) that are considered as a unit"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/Group"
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
  at: "2026-12-21T02:32:00Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-12-21T02:32:00Z"
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-subclass-of:
  - "https://www.omg.org/spec/Commons/Collections/Collection"
x-fibo-restrictions:
  - "hasMember only Agent"
x-fibo-filler-iris:
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Agent"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
---

collection of agents (people, organizations, software agents, etc.) that are considered as a unit

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Collections/Collection](https://www.omg.org/spec/Commons/Collections/Collection)

Restrictions:

- hasMember only Agent

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
