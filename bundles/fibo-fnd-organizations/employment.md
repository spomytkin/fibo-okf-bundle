---
type: "Ontology Class"
title: "employment"
description: "situation representing the state of being employed, i.e., the relationship that holds between an employer and employee for some period of time"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Organizations/FormalOrganizations/Employment"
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
  - "https://www.omg.org/spec/Commons/Organizations/Membership"
x-fibo-restrictions:
  - "hasEmployedParty some Employee"
  - "hasEmployingParty some Employer"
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

situation representing the state of being employed, i.e., the relationship that holds between an employer and employee for some period of time

This definition does not include workers in contingent arrangements, such as independent contractors, leased employees, temporary employees, on-call workers, and others that do not have a direct contractual relationship with the employer. The distinction is important for legal reasons, particularly for regulatory reporting with respect to responsible parties such as corporate officers, lending officers, others authorized or licensed to perform certain tasks, and traders, for example.

In the broadest sense, employment is the situation in which someone is fully engaged in doing something that they want to do. From a FIBO perspective, however, employment is understood to be more specific. It is the relationship between two parties, evidenced by an implicit or explicit contract, in which work is compensated and in which one party, a legal person, typically a formal organization, acts as the employer and the other, typically a legally capable natural person, as the employee.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Organizations/Membership](https://www.omg.org/spec/Commons/Organizations/Membership)

Restrictions:

- hasEmployedParty some Employee
- hasEmployingParty some Employer

Related concepts in this bundle:

- [Employee](employee.md)
- [Employer](employer.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
