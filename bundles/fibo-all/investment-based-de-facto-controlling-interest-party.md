---
type: "Ontology Class"
title: "investment-based de facto controlling interest party"
description: "party that holds investment-based control over some other party"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/InvestmentBasedDeFactoControllingInterestParty"
tags:
  - "fibo"
  - "be"
  - "ownershipandcontrol"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties"
    title: "FIBO BE OwnershipAndControl — ControlParties (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/DeFactoControllingInterestParty"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/Investor"
x-fibo-restrictions:
  - "isControllingPartyIn only InvestmentBasedDeFactoControl"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/InvestmentBasedDeFactoControl"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

party that holds investment-based control over some other party

## FIBO relations

Subclass of:

- [DeFactoControllingInterestParty](de-facto-controlling-interest-party.md)
- [https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/Investor](https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/Investor)

Restrictions:

- isControllingPartyIn only InvestmentBasedDeFactoControl

Related concepts in this bundle:

- [InvestmentBasedDeFactoControl](investment-based-de-facto-control.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
