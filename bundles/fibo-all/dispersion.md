---
type: "Ontology Class"
title: "dispersion"
description: "degree of scatter or variability shown by observations"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/Dispersion"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/StatisticalMeasure"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/Expression"
x-fibo-restrictions:
  - "appliesTo some FinitePopulation"
  - "hasCollectionSize max 1 nonNegativeInteger"
  - "hasObservedValue some StructuredCollection"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/FinitePopulation"
  - "https://www.omg.org/spec/Commons/Collections/StructuredCollection"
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

degree of scatter or variability shown by observations

A measure of statistical dispersion is a nonnegative real number that is zero if all the data are the same and increases as the data become more diverse.

## FIBO relations

Subclass of:

- [StatisticalMeasure](statistical-measure.md)
- [https://www.omg.org/spec/Commons/QuantitiesAndUnits/Expression](https://www.omg.org/spec/Commons/QuantitiesAndUnits/Expression)

Restrictions:

- appliesTo some FinitePopulation
- hasCollectionSize max 1 nonNegativeInteger
- hasObservedValue some StructuredCollection

Related concepts in this bundle:

- [FinitePopulation](finite-population.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
