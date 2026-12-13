---
type: "Ontology Class"
title: "pension plan"
description: "legally binding arrangement having an explicit retirement objective or - in order to satisfy tax related conditions or contract provisions - the benefits can not be paid at all or without a significant penalty unless the beneficiary is older than a legally defined retirement age"
resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/PensionPlans/PensionPlan"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Agreement"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/PensionPlans/RetirementArrangement"
x-fibo-restrictions:
  - "isFundedBy min 0 (PensionFund or PensionInsuranceContract)"
  - "isUnprotected exactly 1 boolean"
  - "specifies min 0 PensionAccount"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/Funds/PensionFund"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/PensionPlans/PensionAccount"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Funds/PensionPlans/PensionInsuranceContract"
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

legally binding arrangement having an explicit retirement objective or - in order to satisfy tax related conditions or contract provisions - the benefits can not be paid at all or without a significant penalty unless the beneficiary is older than a legally defined retirement age

A pension plan is a retirement arrangement that establishes conditions for contributions, accrual of pension benefits, or provision of pension benefits to members or beneficiaries, in other words.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Agreement](https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/Agreement)
- [RetirementArrangement](retirement-arrangement.md)

Restrictions:

- isFundedBy min 0 (PensionFund or PensionInsuranceContract)
- isUnprotected exactly 1 boolean
- specifies min 0 PensionAccount

Related concepts in this bundle:

- [PensionAccount](pension-account.md)
- [PensionInsuranceContract](pension-insurance-contract.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
