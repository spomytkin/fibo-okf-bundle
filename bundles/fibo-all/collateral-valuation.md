---
type: "Ontology Class"
title: "collateral valuation"
description: "assessment activity resulting in the valuation of real property as collateral"
resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoanEvents/CollateralValuation"
tags:
  - "fibo"
  - "loan"
  - "loansgeneral"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoanEvents"
    title: "FIBO LOAN LoansGeneral — LoanEvents (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentActivity"
x-fibo-restrictions:
  - "evaluates only Collateral"
  - "isProvidedBy some Appraiser"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/Collateral"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/Appraiser"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/PaymentsAndSchedules/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
---

assessment activity resulting in the valuation of real property as collateral

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentActivity](https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentActivity)

Restrictions:

- evaluates only Collateral
- isProvidedBy some Appraiser

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
