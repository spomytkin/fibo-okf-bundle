---
okf_version: "0.3"
title: "FIBO LOAN — 9 ontologies (master-2026-12-06)"
description: "FIBO LOAN domain compiled from OWL to OKF: classes, subclass relations and restrictions. 9 of 15 ontologies; 6 excluded by the OWL consistency gate (see index body)."
license: "MIT"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
stale_after: "2027-03-31"
---

# FIBO LOAN — 9 ontologies (master-2026-12-06)

An OKF v0.3 bundle compiled from the Financial Industry Business Ontology (FIBO), LOAN domain, from the latest master (commit `33a92cd34285d532c158da97bb42add089f135d3`, 2026-10-27).

- Pinned FIBO release: **master-2026-12-06** (commit `33a92cd34285d532c158da97bb42add089f135d3`).
- `stale_after` is the next quarterly FIBO release (2027-03-31, quarter-end 2027Q1) — assumption: FIBO publishes Production releases at quarter-end. Re-run the compiler against the new release when it ships.
- One concept file per class defined in the included ontologies (78 classes). Classes defined elsewhere that the module files only annotate with restrictions are NOT emitted as concepts.
- `owl:imports` are recorded in each concept as `x-fibo-imports` and are not resolved — the compiler does not walk the whole FIBO tree.
- No human steward has verified this bundle; trust tier is machine-confirmed via `process:owl-consistency-check` (parse + label/definition/restriction checks, no OWL reasoner run).

## Build notes (producer staging)

The fibo-okf-compiler 0.2.0 emits one ontology per invocation: it takes the first `owl:Ontology` subject in the module directory as the module namespace and only emits classes under it. A LOAN module directory holds several ontologies, so the producer staged one `.rdf` file per directory and ran the compiler once per ontology (15 ontologies). This bundle merges the 9 that passed the gate. The compiler itself was not modified.

## Excluded ontologies (gate failures, 6 of 15)

- **LoanApplications**: gate fail: 5 classes without skos:definition/rdfs:comment
- **LoanEvents**: gate fail: 4 classes without skos:definition/rdfs:comment
- **LoanProducts**: gate fail: 12 classes without skos:definition/rdfs:comment
- **Loans**: gate fail: 1 problem — SecuredLoan subclass is owl:unionOf; compiler only handles direct owl:Restriction (compiler limitation, class itself has label+definition)
- **LoansRegulatory**: gate fail: 7 classes without skos:definition/rdfs:comment
- **MortgageOrigination**: gate fail: 1 class (GovernmentSponsoredLoan) without skos:definition/rdfs:comment

## Concepts

- [assessment boundary](assessment-boundary.md)
- [card account](card-account.md)
- [card authentication value](card-authentication-value.md)
- [card authentication value 2](card-authentication-value2.md)
- [card expiration date](card-expiration-date.md)
- [card identification number](card-identification-number.md)
- [card product](card-product.md)
- [card security code](card-security-code.md)
- [card validation code](card-validation-code.md)
- [card validation code 2](card-validation-code2.md)
- [card verification code or value](card-verification-code-value.md)
- [card verification value](card-verification-value.md)
- [card verification value 2](card-verification-value2.md)
- [cardholder](cardholder.md)
- [closed-end mortgage loan](closed-end-mortgage-loan.md)
- [closed-end reverse mortgage](closed-end-reverse-mortgage.md)
- [commercial credit card agreement](commercial-credit-card-agreement.md)
- [commercial loan](commercial-loan.md)
- [construction loan](construction-loan.md)
- [construction type](construction-type.md)
- [consumer credit card agreement](consumer-credit-card-agreement.md)
- [consumer loan](consumer-loan.md)
- [credit card account](credit-card-account.md)
- [credit card agreement](credit-card-agreement.md)
- [credit card network](credit-card-network.md)
- [credit card product](credit-card-product.md)
- [credit card](credit-card.md)
- [debit card account](debit-card-account.md)
- [debit card product](debit-card-product.md)
- [debit card](debit-card.md)
- [environmental program](environmental-program.md)
- [environmental project](environmental-project.md)
- [ethnicity](ethnicity.md)
- [green loan](green-loan.md)
- [green project use of proceeds provision](green-project-use-of-proceeds-provision.md)
- [green project](green-project.md)
- [HMDA covered loan contract](h-m-d-a--covered-loan-contract.md)
- [HMDA disposition](h-m-d-a--disposition.md)
- [HMDA pre-approval request](h-m-d-a--pre-approval-request.md)
- [HMDA report](h-m-d-a--report.md)
- [home equity line of credit](home-equity-line-of-credit.md)
- [how submitted](how-submitted.md)
- [issuing financial institution](issuing-financial-institution.md)
- [loan secured by real estate](loan-secured-by-real-estate.md)
- [magnetic stripe verification code or value](magnetic-stripe-verification-code-value.md)
- [marine finance](marine-financing.md)
- [mortgage](mortgage.md)
- [motor vehicle loan](motor-vehicle-loan.md)
- [observed indicator value structure](observed-indicator-value-structure.md)
- [observed indicator value](observed-indicator-value.md)
- [open-end mortgage loan](open-end-mortgage-loan.md)
- [open-end reverse mortgage](open-end-reverse-mortgage.md)
- [payment card agreement](payment-card-agreement.md)
- [payment card](payment-card.md)
- [primary card account number](primary-card-account-number.md)
- [private student loan](private-student-loan.md)
- [race](race.md)
- [regulated student loan](regulated-student-loan.md)
- [reverse mortgage loan](reverse-mortgage-loan.md)
- [secured consumer loan](secured-consumer-loan.md)
- [smart card](smart-card.md)
- [student loan](student-loan.md)
- [sustainability business objective](sustainability-business-objective.md)
- [sustainability business strategy](sustainability-business-strategy.md)
- [sustainability key performance indicator identifier](sustainability-key-performance-indicator-identifier.md)
- [sustainability key performance indicator](sustainability-key-performance-indicator.md)
- [sustainability-linked loan](sustainability-linked-loan.md)
- [sustainability performance target identifier](sustainability-performance-target-identifier.md)
- [sustainability performance target](sustainability-performance-target.md)
- [sustainability structuring agent](sustainability-structuring-agent.md)
- [target indicator value](target-indicator-value.md)
- [three-digit verification code or value](three-digit-verification-code-value.md)
- [transition loan](transition-loan.md)
- [transition project](transition-project.md)
- [transition strategy](transition-strategy.md)
- [transition use of proceeds provision](transition-use-of-proceeds-provision.md)
- [universal loan identifier](universal-loan-identifier.md)
- [unsecured consumer loan](unsecured-consumer-loan.md)
