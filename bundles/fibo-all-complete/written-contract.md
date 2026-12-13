---
type: "Ontology Class"
title: "written contract"
description: "formal contract that is written and signed by the parties thereto"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/WrittenContract"
tags:
  - "fibo"
  - "fnd"
  - "agreements"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts"
    title: "FIBO FND Agreements — Contracts (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/Contract"
x-fibo-restrictions:
  - "hasCounterparty some Counterparty"
  - "hasDateOfIssuance min 0 Date"
  - "hasEffectiveDateTimeStamp min 0 DateTimeStamp"
  - "hasExecutionDate min 0 Date"
  - "hasExecutionDateTimeStamp min 0 DateTimeStamp"
  - "hasPrincipalParty some ContractPrincipal"
  - "isAssignable exactly 1 boolean"
  - "isEvidencedBy some ContractDocument"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/ContractDocument"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/ContractPrincipal"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/Counterparty"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/Date"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DateTimeStamp"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Documents/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

formal contract that is written and signed by the parties thereto

## FIBO relations

Subclass of:

- [Contract](contract.md)

Restrictions:

- hasCounterparty some Counterparty
- hasDateOfIssuance min 0 Date
- hasEffectiveDateTimeStamp min 0 DateTimeStamp
- hasExecutionDate min 0 Date
- hasExecutionDateTimeStamp min 0 DateTimeStamp
- hasPrincipalParty some ContractPrincipal
- isAssignable exactly 1 boolean
- isEvidencedBy some ContractDocument

Related concepts in this bundle:

- [ContractDocument](contract-document.md)
- [ContractPrincipal](contract-principal.md)
- [Counterparty](counterparty.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
