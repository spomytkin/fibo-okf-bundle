---
type: "Ontology Property"
title: "is initially controlled on"
description: "indicates the date or date and time that some level of authority or influence was first put in place"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control/isInitiallyControlledOn"
tags:
  - "fibo"
  - "fnd"
  - "ownershipandcontrol"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Control"
    title: "FIBO FND OwnershipAndControl — Control (master-2026-12-06)"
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
x-fibo-characteristics:
  - "functional"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

indicates the date or date and time that some level of authority or influence was first put in place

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

Characteristics: functional.

Typed relations are carried in the frontmatter (`x-fibo-property-kind`, `x-fibo-domain`, `x-fibo-range`, `x-fibo-subproperty-of`, `x-fibo-inverse-of`, `x-fibo-characteristics`); this body intentionally contains no links, so hub properties do not explode the bundle graph.
