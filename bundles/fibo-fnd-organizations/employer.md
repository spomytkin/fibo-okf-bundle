---
type: "Ontology Class"
title: "employer"
description: "party that provides compensation, including wages or a salary and potentially other benefits, in exchange for work performed by one or more people, and that has the right to control and direct the employee in the material details of how the work is to be performed"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/Employer"
tags:
  - "fibo"
  - "fnd"
  - "organizations"
sources:
  - id: "fibo-2026q3"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations"
    title: "FIBO FND Organizations — FormalOrganizations (2026Q3)"
generated:
  by: "fibo-okf-compiler/0.1.0"
  at: "2026-11-28T20:58:58Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-11-28T20:58:58Z"
status: stable
stale_after: "2026-12-31"
okf_version: "0.3"
fibo_release: "2026Q3"
x-fibo-release-commit: "2d73435a4419b66b7c9f44cb9763e35fe8ac7890"
x-fibo-mapping-state: exact
x-fibo-subclass-of:
  - "https://www.omg.org/spec/Commons/Organizations/MemberBearingOrganization"
x-fibo-restrictions:
  - "hasEmployee some Employee"
  - "isEmployingParty some Employment"
  - "isPlayedBy some LegalPerson"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/GoalsAndObjectives/Objectives/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
---

party that provides compensation, including wages or a salary and potentially other benefits, in exchange for work performed by one or more people, and that has the right to control and direct the employee in the material details of how the work is to be performed

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Organizations/MemberBearingOrganization](https://www.omg.org/spec/Commons/Organizations/MemberBearingOrganization)

Restrictions:

- hasEmployee some Employee
- isEmployingParty some Employment
- isPlayedBy some LegalPerson

Related concepts in this bundle:

- [Employee](employee.md)
- [Employment](employment.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
