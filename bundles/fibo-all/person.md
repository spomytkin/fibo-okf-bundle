---
type: "Ontology Class"
title: "person"
description: "individual human being, with consciousness of self"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/Person"
tags:
  - "fibo"
  - "fnd"
  - "agentsandpeople"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People"
    title: "FIBO FND AgentsAndPeople — People (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/Party"
x-fibo-restrictions:
  - "hasAge min 0 Age"
  - "hasCitizenship min 0 Country"
  - "hasDateOfBirth exactly 1 DateOfBirth"
  - "hasDateOfDeath min 0 DateOfDeath"
  - "hasGender exactly 1 string"
  - "hasName min 0 PersonName"
  - "hasPlaceOfBirth exactly 1 PlaceOfBirth"
  - "hasResidence min 0 ConventionalStreetAddress"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/DateOfBirth"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/DateOfDeath"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/PersonName"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/PlaceOfBirth"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/Age"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/ConventionalStreetAddress"
  - "https://www.omg.org/spec/Commons/Locations/Country"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Documents/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/IdentifiersAndIndices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
---

individual human being, with consciousness of self

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/PartiesAndSituations/Party](https://www.omg.org/spec/Commons/PartiesAndSituations/Party)

Restrictions:

- hasAge min 0 Age
- hasCitizenship min 0 Country
- hasDateOfBirth exactly 1 DateOfBirth
- hasDateOfDeath min 0 DateOfDeath
- hasGender exactly 1 string
- hasName min 0 PersonName
- hasPlaceOfBirth exactly 1 PlaceOfBirth
- hasResidence min 0 ConventionalStreetAddress

Related concepts in this bundle:

- [DateOfBirth](date-of-birth.md)
- [DateOfDeath](date-of-death.md)
- [PersonName](person-name.md)
- [PlaceOfBirth](place-of-birth.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
