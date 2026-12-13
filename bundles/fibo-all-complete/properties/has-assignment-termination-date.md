---
type: "Ontology Property"
title: "has assignment termination date"
description: "the date on which an identifier is released from its assignment to some resource"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/IdentifiersAndIndices/hasAssignmentTerminationDate"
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
x-fibo-property-kind: datatype
x-fibo-domain: []
x-fibo-range:
  - "https://www.omg.org/spec/Commons/DatesAndTimes/CombinedDateTime"
x-fibo-subproperty-of:
  - "https://www.omg.org/spec/Commons/DatesAndTimes/hasObservedDateTime"
x-fibo-inverse-of: []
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

the date on which an identifier is released from its assignment to some resource

## FIBO relations

Property kind: datatype property.

Domain (declared):

- not declared in the source ontology

Range (declared):

- `https://www.omg.org/spec/Commons/DatesAndTimes/CombinedDateTime`

Subproperty of:

- `https://www.omg.org/spec/Commons/DatesAndTimes/hasObservedDateTime`

Inverse of:

- not declared in the source ontology

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
