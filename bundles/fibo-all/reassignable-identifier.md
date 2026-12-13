---
type: "Ontology Class"
title: "reassignable identifier"
description: "identifier that uniquely identifies something for a given time period, and that may be reused to identify something else at a different point in time"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/IdentifiersAndIndices/ReassignableIdentifier"
tags:
  - "fibo"
  - "fnd"
  - "arrangements"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/IdentifiersAndIndices"
    title: "FIBO FND Arrangements — IdentifiersAndIndices (master-2026-12-06)"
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
  - "hasAssignmentTerminationDate max 1 CombinedDateTime"
  - "hasInitialAssignmentDate max 1 CombinedDateTime"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Arrangements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualIdentifiers/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
---

identifier that uniquely identifies something for a given time period, and that may be reused to identify something else at a different point in time

If no assignment termination date is provided, the identifier is considered to be assigned and valid. If there is no initial assignment date, then the identifier is assumed to be assigned up until the termination date, if any.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Identifiers/Identifier](https://www.omg.org/spec/Commons/Identifiers/Identifier)

Restrictions:

- hasAssignmentTerminationDate max 1 CombinedDateTime
- hasInitialAssignmentDate max 1 CombinedDateTime

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
