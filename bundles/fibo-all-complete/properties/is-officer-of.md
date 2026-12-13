---
type: "Ontology Property"
title: "is officer of"
description: "indicates the organization that the person has some authority over and managerial responsibility for"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives/isOfficerOf"
tags:
  - "fibo"
  - "be"
  - "ownershipandcontrol"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives"
    title: "FIBO BE OwnershipAndControl — Executives (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives/CorporateOfficer"
x-fibo-range:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/ControlledParty"
x-fibo-subproperty-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/isPartyControlling"
x-fibo-inverse-of:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives/hasCorporateOfficer"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/CorporateControl/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/CorporateOwnership/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/BusinessAuthorizations/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

indicates the organization that the person has some authority over and managerial responsibility for

## FIBO relations

Property kind: object property.

Domain (declared):

- `https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives/CorporateOfficer`

Range (declared):

- `https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/ControlledParty`

Subproperty of:

- `https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/isPartyControlling`

Inverse of:

- `https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives/hasCorporateOfficer`

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
