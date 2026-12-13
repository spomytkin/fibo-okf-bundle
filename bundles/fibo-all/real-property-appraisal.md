---
type: "Ontology Class"
title: "real property appraisal"
description: "value assessment that estimates the amount of money some real property is worth"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Places/RealProperty/RealPropertyAppraisal"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/Appraisal"
x-fibo-restrictions:
  - "evaluates some RealProperty"
  - "hasInput min 0 PropertyInspectionReport"
  - "isProvidedBy some Appraiser"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/Appraiser"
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

value assessment that estimates the amount of money some real property is worth

The valuation uses one or more methodologies and is conducted by an appraiser or technology with a logical model that performs the same function.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/Appraisal](https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Assessments/Appraisal)

Restrictions:

- evaluates some RealProperty
- hasInput min 0 PropertyInspectionReport
- isProvidedBy some Appraiser

Related concepts in this bundle:

- [PropertyInspectionReport](property-inspection-report.md)
- [RealProperty](real-property.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
