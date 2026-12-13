---
type: "Ontology Class"
title: "exercise terms"
description: "contract terms specific to the conditions, conventions and other stipulations related to the exercise of an option or entitlement"
resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/ExerciseConventions/ExerciseTerms"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/ContractualCommitment"
x-fibo-restrictions:
  - "uses some ExerciseConvention"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/ExerciseConventions/ExerciseConvention"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/BusinessDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
---

contract terms specific to the conditions, conventions and other stipulations related to the exercise of an option or entitlement

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/ContractualCommitment](https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/ContractualCommitment)

Restrictions:

- uses some ExerciseConvention

Related concepts in this bundle:

- [ExerciseConvention](exercise-convention.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
