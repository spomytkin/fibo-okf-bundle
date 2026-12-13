---
type: "Ontology Class"
title: "borrower disclosure requirement"
description: "borrower disclosure requirement — FIBO class with no definition in the source ontology (unverified; synthesized description)."
resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoansRegulatory/BorrowerDisclosureRequirement"
tags:
  - "fibo"
  - "loan"
  - "loansgeneral"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoansRegulatory"
    title: "FIBO LOAN LoansGeneral — LoansRegulatory (master-2026-12-06)"
generated:
  by: "fibo-okf-compiler/0.2.0"
  at: "2026-12-13T12:00:00Z"
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-gate:
  - "missing-definition"
x-fibo-subclass-of:
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoansRegulatory/DisclosureRequirement"
x-fibo-restrictions:
  - "confers some ProductDisclosureRight"
  - "governs some BorrowerAssessment"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoanApplications/BorrowerAssessment"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoansRegulatory/ProductDisclosureRight"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/LoanApplications/"
  - "https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
---

No definition in the source ontology; label, superclass and restrictions are as declared there. The description above is synthesized by the compiler, not FIBO text.

Unverified: this class did not pass the compiler's consistency check (missing-definition), so it carries no `verified` entry. Treat its annotations as unconfirmed.

## FIBO relations

Subclass of:

- [DisclosureRequirement](disclosure-requirement.md)

Restrictions:

- confers some ProductDisclosureRight
- governs some BorrowerAssessment

Related concepts in this bundle:

- [ProductDisclosureRight](product-disclosure-right.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
