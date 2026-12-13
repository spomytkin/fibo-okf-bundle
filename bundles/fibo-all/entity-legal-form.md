---
type: "Ontology Class"
title: "entity legal form"
description: "a classifier for a legal entity that indicates the nature of that entity as defined from a legal or regulatory perspective, in the jurisdiction in which it was established"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/EntityLegalForm"
tags:
  - "fibo"
  - "be"
  - "leientities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities"
    title: "FIBO BE LEIEntities — LEIEntities (master-2026-12-06)"
generated:
  by: "fibo-okf-compiler/0.2.0"
  at: "2026-12-06T12:00:00Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-12-06T12:00:00Z"
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-subclass-of:
  - "https://www.omg.org/spec/Commons/Classifiers/Classifier"
x-fibo-restrictions:
  - "classifies some LegalPerson"
  - "hasLegalFormAbbreviation min 0"
  - "hasTextualName min 0"
  - "hasTransliteratedLegalFormAbbreviation min 0"
  - "hasTransliteratedName min 0"
  - "isApplicableIn some Jurisdiction"
  - "isDefinedIn some EntityLegalFormScheme"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
---

a classifier for a legal entity that indicates the nature of that entity as defined from a legal or regulatory perspective, in the jurisdiction in which it was established

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Classifiers/Classifier](https://www.omg.org/spec/Commons/Classifiers/Classifier)

Restrictions:

- classifies some LegalPerson
- hasLegalFormAbbreviation min 0
- hasTextualName min 0
- hasTransliteratedLegalFormAbbreviation min 0
- hasTransliteratedName min 0
- isApplicableIn some Jurisdiction
- isDefinedIn some EntityLegalFormScheme

Related concepts in this bundle:

- [EntityLegalFormScheme](entity-legal-form-scheme.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
