---
type: "Ontology Property"
title: "has investment entity"
description: "relates a legal person to a directly owned formal organization or subsidiary, depending on the percent ownership interest"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasInvestmentEntity"
tags:
  - "fibo"
  - "be"
  - "ownershipandcontrol"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties"
    title: "FIBO BE OwnershipAndControl — OwnershipParties (master-2026-12-06)"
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
x-fibo-domain: []
x-fibo-range: []
x-fibo-subproperty-of: []
x-fibo-inverse-of: []
x-fibo-property-chains:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasInvestmentOwnership o https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasOwnedEntity"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

relates a legal person to a directly owned formal organization or subsidiary, depending on the percent ownership interest

## FIBO relations

Property kind: object property.

Domain (declared):

- not declared in the source ontology

Range (declared):

- not declared in the source ontology

Subproperty of:

- not declared in the source ontology

Inverse of:

- not declared in the source ontology

Property chains:

- `https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasInvestmentOwnership o https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasOwnedEntity`

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`, `x-fibo-property-chains`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
