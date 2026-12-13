---
type: "Ontology Class"
title: "tax authority"
description: "regulatory agency that has jurisdiction over the assessment, determination, collection, imposition and other aspects of any tax"
resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/RegulatoryAgencies/TaxAuthority"
tags:
  - "fibo"
  - "fbc"
  - "functionalentities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/RegulatoryAgencies"
    title: "FIBO FBC FunctionalEntities — RegulatoryAgencies (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/RegulatoryAgency"
x-fibo-restrictions:
  - "hasJurisdiction some Jurisdiction"
  - "issues min 0 TaxIdentifier"
  - "manages some TaxIdentificationScheme"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/TaxIdentificationScheme"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/TaxIdentifier"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/Jurisdiction"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/GovernmentEntities/GovernmentEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/BusinessAuthorizations/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

regulatory agency that has jurisdiction over the assessment, determination, collection, imposition and other aspects of any tax

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/RegulatoryAgencies/RegulatoryAgency](https://www.omg.org/spec/Commons/RegulatoryAgencies/RegulatoryAgency)

Restrictions:

- hasJurisdiction some Jurisdiction
- issues min 0 TaxIdentifier
- manages some TaxIdentificationScheme

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
