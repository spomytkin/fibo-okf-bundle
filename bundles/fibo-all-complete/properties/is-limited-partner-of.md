---
type: "Ontology Property"
title: "is limited partner of"
description: "indicates the organization that the limited partner participates in"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/isLimitedPartnerOf"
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
x-fibo-property-kind: object
x-fibo-domain:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/LimitedPartner"
x-fibo-range:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/Partnership"
x-fibo-subproperty-of:
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/actsOn"
x-fibo-inverse-of:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/hasLimitedPartner"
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

indicates the organization that the limited partner participates in

## FIBO relations

Property kind: object property.

Domain (declared):

- `https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/LimitedPartner`

Range (declared):

- `https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/Partnership`

Subproperty of:

- `https://www.omg.org/spec/Commons/PartiesAndSituations/actsOn`

Inverse of:

- `https://spec.edmcouncil.org/fibo/ontology/BE/Partnerships/Partnerships/hasLimitedPartner`

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
