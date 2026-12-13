---
type: "Ontology Class"
title: "disclosure provision"
description: "contractual provision that outlines the requirements and responsibilities of one or both parties to reveal certain information to each other"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/DisclosureProvision"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/ContractualCommitment"
x-fibo-restrictions: []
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

contractual provision that outlines the requirements and responsibilities of one or both parties to reveal certain information to each other

Disclosure provisions are crucial in ensuring transparency, mitigating risks, and maintaining trust between the parties. Typical elements of a disclosure provision include (1) scope - defining the kind of information that must be disclosed, (2) materiality - which usually states that only information material to the agreement must be disclosed, (3) timing - specifying when such disclosures must be made, (4) ongoing requirements - outlining whether or not disclosures any time significant changes or new information must be made available over some period of time, (5) method - specifying how such disclosures must be made, for example, in writing, (6) exclusions - information that is explicitly out of scope with respect to disclosure requirements, (7) confidentiality - restrictions related to whether or not the information is confidential and on how it may be used, and (8) penalities - specifying consequences for failing to disclose relevant information.

## FIBO relations

Subclass of:

- [ContractualCommitment](contractual-commitment.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
