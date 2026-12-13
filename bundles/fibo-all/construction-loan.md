---
type: "Ontology Class"
title: "construction loan"
description: "loan covering construction and development costs, secured by a mortgage on the property financed"
resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/RealEstateLoans/ConstructionLoans/ConstructionLoan"
tags:
  - "fibo"
  - "loan"
  - "realestateloans"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/RealEstateLoans/ConstructionLoans"
    title: "FIBO LOAN RealEstateLoans — ConstructionLoans (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/CreditFacility"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/MasterAgreement"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/CollateralizedLoan"
x-fibo-restrictions:
  - "hasMilestoneProvision min 0 ContractMilestone"
  - "isCollateralizedBy min 0 RealProperty"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/ContractMilestone"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/RealProperty/RealProperty"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/ClientsAndAccounts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/RealProperty/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
---

loan covering construction and development costs, secured by a mortgage on the property financed

A construction loan credit facility tranche (sub-facility) is a portion of a construction loan that is released in stages, or tranches, to fund specific phases of a construction project. Each tranche (committed sub-facility) is released once the borrower reaches a certain milestone, such as pouring concrete or completing the foundation. The borrower typically only pays interest on the amount that has been released at any given time.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/CreditFacility](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/CreditFacility)
- [https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/MasterAgreement](https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/MasterAgreement)
- [https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/CollateralizedLoan](https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/CollateralizedLoan)

Restrictions:

- hasMilestoneProvision min 0 ContractMilestone
- isCollateralizedBy min 0 RealProperty

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
