---
type: "Ontology Class"
title: "settlement netting provision"
description: "netting provision that specifies the way in which on a given payment date, each party will aggregate the amounts of a currency to be delivered by it, and only the difference in the aggregate amounts will be delivered by the party with the larger aggregate obligation"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/SettlementNettingProvision"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/NettingProvision"
x-fibo-restrictions: []
x-fibo-subclass-expressions:
  - "(NovationNettingProvision or PaymentNettingProvision)"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/NovationNettingProvision"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/PaymentNettingProvision"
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

netting provision that specifies the way in which on a given payment date, each party will aggregate the amounts of a currency to be delivered by it, and only the difference in the aggregate amounts will be delivered by the party with the larger aggregate obligation

## FIBO relations

Subclass of:

- [NettingProvision](netting-provision.md)

Subclass expressions:

- (NovationNettingProvision or PaymentNettingProvision)

Related concepts in this bundle:

- [NovationNettingProvision](novation-netting-provision.md)
- [PaymentNettingProvision](payment-netting-provision.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-subclass-expressions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
