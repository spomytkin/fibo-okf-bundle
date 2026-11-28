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
  - id: "fibo-2026q3"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations"
    title: "FIBO FND Organizations — FormalOrganizations (2026Q3)"
generated:
  by: "fibo-okf-compiler/0.1.0"
  at: "2026-11-28T20:58:58Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-11-28T20:58:58Z"
status: stable
stale_after: "2026-12-31"
okf_version: "0.3"
fibo_release: "2026Q3"
x-fibo-release-commit: "2d73435a4419b66b7c9f44cb9763e35fe8ac7890"
x-fibo-mapping-state: exact
x-fibo-subclass-of:
  - "https://www.omg.org/spec/Commons/Collections/Collection"
x-fibo-restrictions:
  - "hasMember only Agent"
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

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
