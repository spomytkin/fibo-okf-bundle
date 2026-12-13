---
type: "Ontology Class"
title: "loan application"
description: "request by a potential borrower to a potential lender to borrow money containing information used to decide whether to grant the loan"
resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoanApplications/LoanApplication"
tags:
  - "fibo"
  - "loan"
  - "loansgeneral"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoanApplications"
    title: "FIBO LOAN LoansGeneral — LoanApplications (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/Documents/Document"
x-fibo-restrictions:
  - "comprises min 0 CombinedLoanToValueRatio"
  - "comprises min 0 LoanToValueRatio"
  - "comprises some AllBorrowersMonthlyIncome"
  - "comprises some BorrowerMonthlyIncome"
  - "comprises some TotalDebtExpenseRatio"
  - "hasApplicationDate exactly 1 ExplicitDate"
  - "hasDateReceived min 0 ExplicitDate"
  - "isPreApprovalRequested some boolean"
  - "isSubmittedBy some Requester"
x-fibo-filler-iris:
  - "http://www.w3.org/2001/XMLSchema#boolean"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/Requester"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoanApplications/AllBorrowersMonthlyIncome"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoanApplications/BorrowerMonthlyIncome"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoanApplications/TotalDebtExpenseRatio"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/CombinedLoanToValueRatio"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/LoanToValueRatio"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/CreditRatings/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/ClientsAndAccounts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

request by a potential borrower to a potential lender to borrow money containing information used to decide whether to grant the loan

The request typicaly includes most, if not all, of the information used to decide whether to grant the loan.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Documents/Document](https://www.omg.org/spec/Commons/Documents/Document)

Restrictions:

- comprises min 0 CombinedLoanToValueRatio
- comprises min 0 LoanToValueRatio
- comprises some AllBorrowersMonthlyIncome
- comprises some BorrowerMonthlyIncome
- comprises some TotalDebtExpenseRatio
- hasApplicationDate exactly 1 ExplicitDate
- hasDateReceived min 0 ExplicitDate
- isPreApprovalRequested some boolean
- isSubmittedBy some Requester

Related concepts in this bundle:

- [AllBorrowersMonthlyIncome](all-borrowers-monthly-income.md)
- [BorrowerMonthlyIncome](borrower-monthly-income.md)
- [TotalDebtExpenseRatio](total-debt-expense-ratio.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
