---
type: "Ontology Class"
title: "constitution"
description: "set of basic principles by which an organization is governed, especially in relation to the rights of the people it governs"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/Constitution"
tags:
  - "fibo"
  - "fnd"
  - "law"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore"
    title: "FIBO FND Law — LegalCore (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/Collections/Collection"
x-fibo-restrictions:
  - "governs some Law"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/Law"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
---

set of basic principles by which an organization is governed, especially in relation to the rights of the people it governs

A constitution is an aggregate of fundamental principles or established precedents that constitute the legal basis of a polity, organisation or other type of entity and commonly determine how that entity is to be governed.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Collections/Collection](https://www.omg.org/spec/Commons/Collections/Collection)

Restrictions:

- governs some Law

Related concepts in this bundle:

- [Law](law.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
