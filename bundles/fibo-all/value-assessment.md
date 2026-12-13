---
type: "Ontology Class"
title: "value assessment"
description: "assessment event to estimate the value of something"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/ValueAssessment"
tags:
  - "fibo"
  - "fnd"
  - "arrangements"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments"
    title: "FIBO FND Arrangements — Assessments (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentEvent"
x-fibo-restrictions:
  - "appliesMethodology min 0 ValuationMethod"
  - "hasAppraiser some AgentRole"
  - "hasOutput min 0 Appraisal"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/Appraisal"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/ValuationMethod"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/AgentRole"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
---

assessment event to estimate the value of something

Note that an appraiser in this context may be a licensed appraiser, such as a real estate appraiser or auction house, or a calculation agent, depending on the circumstances.

## FIBO relations

Subclass of:

- [AssessmentEvent](assessment-event.md)

Restrictions:

- appliesMethodology min 0 ValuationMethod
- hasAppraiser some AgentRole
- hasOutput min 0 Appraisal

Related concepts in this bundle:

- [Appraisal](appraisal.md)
- [ValuationMethod](valuation-method.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
