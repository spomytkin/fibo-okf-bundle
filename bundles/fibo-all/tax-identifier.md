---
type: "Ontology Class"
title: "tax identifier"
description: "identifier assigned to a taxpayer that enables compulsory financial charges and other levies to be imposed on the taxpayer by a governmental organization in order to fund government spending and various public expenditures"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/TaxIdentifier"
tags:
  - "fibo"
  - "fnd"
  - "parties"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties"
    title: "FIBO FND Parties — Parties (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/Identifiers/Identifier"
x-fibo-restrictions:
  - "identifies exactly 1 Party"
  - "isApplicableIn some Jurisdiction"
  - "isMemberOf exactly 1 TaxIdentificationScheme"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/TaxIdentificationScheme"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Party"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/Jurisdiction"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

identifier assigned to a taxpayer that enables compulsory financial charges and other levies to be imposed on the taxpayer by a governmental organization in order to fund government spending and various public expenditures

Tax identifiers are used for various tax-related purposes in the United States and in other countries under the Common Reporting Standard (CRS).

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Identifiers/Identifier](https://www.omg.org/spec/Commons/Identifiers/Identifier)

Restrictions:

- identifies exactly 1 Party
- isApplicableIn some Jurisdiction
- isMemberOf exactly 1 TaxIdentificationScheme

Related concepts in this bundle:

- [TaxIdentificationScheme](tax-identification-scheme.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
