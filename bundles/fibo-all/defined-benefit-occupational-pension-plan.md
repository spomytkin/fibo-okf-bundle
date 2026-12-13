---
type: "Ontology Class"
title: "defined benefit occupational pension plan"
description: "occupational pension plan that provides retirement benefits determined in advance according to a prescribed benefit formula, with the sponsoring employer or plan sponsor bearing the primary responsibility for financing any shortfall required to provide the promised benefits"
resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/PensionPlans/DefinedBenefitOccupationalPensionPlan"
tags:
  - "fibo"
  - "sec"
  - "funds"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/PensionPlans"
    title: "FIBO SEC Funds — PensionPlans (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/PensionPlans/OccupationalPensionPlan"
x-fibo-restrictions:
  - "isClassifiedBy some DefinedBenefitOccupationalPensionPlanClassifier"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/PensionPlans/DefinedBenefitOccupationalPensionPlanClassifier"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Guaranty/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/ClientsAndAccounts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/Funds/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
---

occupational pension plan that provides retirement benefits determined in advance according to a prescribed benefit formula, with the sponsoring employer or plan sponsor bearing the primary responsibility for financing any shortfall required to provide the promised benefits

## FIBO relations

Subclass of:

- [OccupationalPensionPlan](occupational-pension-plan.md)

Restrictions:

- isClassifiedBy some DefinedBenefitOccupationalPensionPlanClassifier

Related concepts in this bundle:

- [DefinedBenefitOccupationalPensionPlanClassifier](defined-benefit-occupational-pension-plan-classifier.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
