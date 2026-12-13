---
type: "Ontology Class"
title: "association"
description: "not-for-profit organization that is owned by and acts on behalf of its members"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/FunctionalEntities/Association"
tags:
  - "fibo"
  - "be"
  - "functionalentities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/FunctionalEntities"
    title: "FIBO BE FunctionalEntities — FunctionalEntities (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/NotForProfitOrganization"
x-fibo-restrictions:
  - "playsRole min 0 CooperativeSociety"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/FunctionalEntities/CooperativeSociety"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/ClassificationSchemes/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

not-for-profit organization that is owned by and acts on behalf of its members

Associations include trade or business associations, industry sector-specific groups, and professional associations, among others. They also commonly include cooperative farms and markets.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/NotForProfitOrganization](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/NotForProfitOrganization)

Restrictions:

- playsRole min 0 CooperativeSociety

Related concepts in this bundle:

- [CooperativeSociety](cooperative-society.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
