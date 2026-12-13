---
type: "Ontology Class"
title: "project"
description: "state of affairs and unique and temporary organization, designed to deliver a tangible output"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/Project"
tags:
  - "fibo"
  - "fnd"
  - "goalsandobjectives"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives"
    title: "FIBO FND GoalsAndObjectives — Objectives (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Situation"
x-fibo-restrictions:
  - "hasDescription some string"
  - "hasGoal min 0 Goal"
  - "hasInput min 0"
  - "hasName min 0 ProjectName"
  - "hasObjective min 0 Objective"
  - "hasOutput min 0"
  - "isIdentifiedBy min 0 ProjectIdentifier"
  - "isMemberOf min 0 Program"
x-fibo-filler-iris:
  - "http://www.w3.org/2001/XMLSchema#string"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/Goal"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/Objective"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/Program"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/ProjectIdentifier"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/ProjectName"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/ContextualIdentifiers/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

state of affairs and unique and temporary organization, designed to deliver a tangible output

A project has a fixed - generally fairly short - timeframe, and a project manager is responsible for delivering the output on time and on budget.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/PartiesAndSituations/Situation](https://www.omg.org/spec/Commons/PartiesAndSituations/Situation)

Restrictions:

- hasDescription some string
- hasGoal min 0 Goal
- hasInput min 0
- hasName min 0 ProjectName
- hasObjective min 0 Objective
- hasOutput min 0
- isIdentifiedBy min 0 ProjectIdentifier
- isMemberOf min 0 Program

Related concepts in this bundle:

- [Goal](goal.md)
- [Objective](objective.md)
- [Program](program.md)
- [ProjectIdentifier](project-identifier.md)
- [ProjectName](project-name.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
