---
type: "Ontology Class"
title: "statistical population"
description: "statistical universe filtered by time and region"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/StatisticalPopulation"
tags:
  - "fibo"
  - "fnd"
  - "utilities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics"
    title: "FIBO FND Utilities — Analytics (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/FinitePopulation"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/StatisticalUniverse"
x-fibo-restrictions:
  - "hasPopulationSize only nonNegativeInteger"
  - "isCharacterizedBy some ExplicitDatePeriod"
  - "isCharacterizedBy some StatisticalArea"
x-fibo-filler-iris:
  - "http://www.w3.org/2001/XMLSchema#nonNegativeInteger"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/StatisticalArea"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDatePeriod"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Arrangements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
---

statistical universe filtered by time and region

A common aim of statistical analysis is to produce information about some chosen population. In statistical inference, a subset of the population (a statistical sample) is chosen to represent the population in a statistical analysis. If a sample is chosen properly, characteristics of the entire population that the sample is drawn from can be estimated from corresponding characteristics of the sample.

## FIBO relations

Subclass of:

- [FinitePopulation](finite-population.md)
- [StatisticalUniverse](statistical-universe.md)

Restrictions:

- hasPopulationSize only nonNegativeInteger
- isCharacterizedBy some ExplicitDatePeriod
- isCharacterizedBy some StatisticalArea

Related concepts in this bundle:

- [StatisticalArea](statistical-area.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
