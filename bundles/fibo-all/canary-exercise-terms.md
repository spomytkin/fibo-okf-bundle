---
type: "Ontology Class"
title: "canary exercise terms"
description: "exercise terms that stipulate that an option may only be exercised on predetermined dates until the first step is reached, but not after that point"
resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/ExerciseConventions/CanaryExerciseTerms"
tags:
  - "fibo"
  - "sec"
  - "debt"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/ExerciseConventions"
    title: "FIBO SEC Debt — ExerciseConventions (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/ExerciseConventions/BermudanExerciseTerms"
x-fibo-restrictions:
  - "uses value CanaryExerciseConvention"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/ExerciseConventions/CanaryExerciseConvention"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/BusinessDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
---

exercise terms that stipulate that an option may only be exercised on predetermined dates until the first step is reached, but not after that point

## FIBO relations

Subclass of:

- [BermudanExerciseTerms](bermudan-exercise-terms.md)

Restrictions:

- uses value CanaryExerciseConvention

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
