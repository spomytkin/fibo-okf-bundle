---
type: "Ontology Class"
title: "partnership"
description: "association of two or more legal persons to carry on as co-owners a business for profit"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/Partnership"
tags:
  - "fibo"
  - "be"
  - "partnerships"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships"
    title: "FIBO BE Partnerships — Partnerships (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/BusinessEntity"
  - "https://www.omg.org/spec/Commons/Organizations/LegalEntity"
x-fibo-restrictions:
  - "hasMember some (playsRole some Partner)"
  - "hasObjective min 0 ProfitObjective"
  - "isGovernedBy some PartnershipAgreement"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/ProfitObjective"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/Partner"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/PartnershipAgreement"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

association of two or more legal persons to carry on as co-owners a business for profit

Partnerships exist in many countries world-wide. Examples of the laws related to the establishment and operation of partnerships include the Partnership Act of 1890 in the United Kingdom and the Uniform Partnership Act in the United States.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/BusinessEntity](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/BusinessEntity)
- [https://www.omg.org/spec/Commons/Organizations/LegalEntity](https://www.omg.org/spec/Commons/Organizations/LegalEntity)

Restrictions:

- hasMember some (playsRole some Partner)
- hasObjective min 0 ProfitObjective
- isGovernedBy some PartnershipAgreement

Related concepts in this bundle:

- [Partner](partner.md)
- [PartnershipAgreement](partnership-agreement.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
