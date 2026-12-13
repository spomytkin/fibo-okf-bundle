---
type: "Ontology Class"
title: "property inspection"
description: "event that involves analyzing one or more aspects of a real property"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Places/RealProperty/PropertyInspection"
tags:
  - "fibo"
  - "fnd"
  - "places"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Places/RealProperty"
    title: "FIBO FND Places — RealProperty (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentEvent"
x-fibo-restrictions:
  - "evaluates some RealProperty"
  - "hasOutput min 0 PropertyInspectionReport"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/RealProperty/PropertyInspectionReport"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/RealProperty/RealProperty"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/ContextualIdentifiers/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/SitesAndFacilities/"
---

event that involves analyzing one or more aspects of a real property

The concept of a property inspection is separate from conducting an overarching appraisal. Examples are termite inspections, construction inspections, evaluation for completion of some milestone, improvement, correction, etc.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentEvent](https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/AssessmentEvent)

Restrictions:

- evaluates some RealProperty
- hasOutput min 0 PropertyInspectionReport

Related concepts in this bundle:

- [PropertyInspectionReport](property-inspection-report.md)
- [RealProperty](real-property.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
