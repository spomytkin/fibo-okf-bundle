---
type: "Ontology Class"
title: "report"
description: "document that provides a structured description of something, prepared on ad hoc, periodic, recurring, regular, or as required basis"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/Report"
tags:
  - "fibo"
  - "fnd"
  - "arrangements"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting"
    title: "FIBO FND Arrangements — Reporting (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/Documents/Document"
x-fibo-restrictions:
  - "hasReportDate min 0 ExplicitDate"
  - "hasReportDateTime min 0 DateTime"
  - "hasReportingPeriod min 0 DatePeriod"
  - "isProvidedBy some ReportingParty"
  - "isReportedTo some PartyRole"
  - "isSubmittedBy min 0 Submitter"
  - "isSubmittedTo min 0 PartyRole"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/ReportingParty"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/Submitter"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DatePeriod"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/DateTime"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/PartyRole"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Documents/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
---

document that provides a structured description of something, prepared on ad hoc, periodic, recurring, regular, or as required basis

Reports may refer to specific periods, events, occurrences, or subjects, and may be communicated or presented in oral, electronic, or written form.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Documents/Document](https://www.omg.org/spec/Commons/Documents/Document)

Restrictions:

- hasReportDate min 0 ExplicitDate
- hasReportDateTime min 0 DateTime
- hasReportingPeriod min 0 DatePeriod
- isProvidedBy some ReportingParty
- isReportedTo some PartyRole
- isSubmittedBy min 0 Submitter
- isSubmittedTo min 0 PartyRole

Related concepts in this bundle:

- [ReportingParty](reporting-party.md)
- [Submitter](submitter.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
