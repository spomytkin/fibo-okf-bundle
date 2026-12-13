---
type: "Ontology Class"
title: "statute law"
description: "law enacted by a legislature"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/StatuteLaw"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCore/Law"
x-fibo-restrictions:
  - "isInForceIn some Jurisdiction"
x-fibo-filler-iris:
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/Jurisdiction"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
---

law enacted by a legislature

In the United States, statutes may also be called acts, such as the Civil Rights Act of 1964 or the Sarbanes-Oxley Act. Federal laws must be passed by both houses of Congress, the House of Representative and the Senate, and then usually require approval from the president before they can take effect.

## FIBO relations

Subclass of:

- [Law](law.md)

Restrictions:

- isInForceIn some Jurisdiction

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
