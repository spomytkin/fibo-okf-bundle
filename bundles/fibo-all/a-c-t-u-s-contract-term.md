---
type: "Ontology Class"
title: "ACTUS contract term"
description: "code denoting a term describing an aspect of one or more ACTUS contract type(s)"
resource: "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSContractTerms/ACTUSContractTerm"
tags:
  - "fibo"
  - "actus"
  - "root"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSContractTerms"
    title: "FIBO ACTUS Root — ACTUSContractTerms (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/CodeElement"
  - "https://www.omg.org/spec/MVF/MultipleVocabularyFacility/VocabularyEntry"
x-fibo-restrictions:
  - "characterizes some ACTUSContractType"
  - "hasParameterName exactly 1 string"
  - "hasTag some string"
  - "hasTextualName some string"
  - "isClassifiedBy some ACTUSContractTermGroup"
  - "isDefinedIn value AlgorithmicContractTypesDataDictionary"
  - "isIncludedIn value AlgorithmicContractTypesDataDictionary"
x-fibo-filler-iris:
  - "http://www.w3.org/2001/XMLSchema#string"
  - "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSContractTerms/ACTUSContractTermGroup"
  - "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSContractTerms/AlgorithmicContractTypesDataDictionary"
  - "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSTaxonomy/ACTUSContractType"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSTaxonomy/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
  - "https://www.omg.org/spec/MVF/MultipleVocabularyFacility/"
---

code denoting a term describing an aspect of one or more ACTUS contract type(s)

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/CodesAndCodeSets/CodeElement](https://www.omg.org/spec/Commons/CodesAndCodeSets/CodeElement)
- [https://www.omg.org/spec/MVF/MultipleVocabularyFacility/VocabularyEntry](https://www.omg.org/spec/MVF/MultipleVocabularyFacility/VocabularyEntry)

Restrictions:

- characterizes some ACTUSContractType
- hasParameterName exactly 1 string
- hasTag some string
- hasTextualName some string
- isClassifiedBy some ACTUSContractTermGroup
- isDefinedIn value AlgorithmicContractTypesDataDictionary
- isIncludedIn value AlgorithmicContractTypesDataDictionary

Related concepts in this bundle:

- [ACTUSContractTermGroup](a-c-t-u-s-contract-term-group.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
