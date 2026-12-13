---
type: "Ontology Class"
title: "ACTUS contract type"
description: "classifier for an algorithmic capability, i.e., the rules, from which the cashflows for a credit agreement, financial instrument or related contract, based on their characteristics, can be analyzed"
resource: "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSTaxonomy/ACTUSContractType"
tags:
  - "fibo"
  - "actus"
  - "root"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSTaxonomy"
    title: "FIBO ACTUS Root — ACTUSTaxonomy (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/Classifiers/Classifier"
  - "https://www.omg.org/spec/MVF/MultipleVocabularyFacility/VocabularyEntry"
x-fibo-restrictions:
  - "hasCoverageDescription only string"
  - "isDefinedIn value AlgorithmicContractTypesClassificationScheme"
  - "isIncludedIn value AlgorithmicContractTypesClassificationScheme"
x-fibo-filler-iris:
  - "http://www.w3.org/2001/XMLSchema#string"
  - "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSTaxonomy/AlgorithmicContractTypesClassificationScheme"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
  - "https://www.omg.org/spec/MVF/MultipleVocabularyFacility/"
---

classifier for an algorithmic capability, i.e., the rules, from which the cashflows for a credit agreement, financial instrument or related contract, based on their characteristics, can be analyzed

Cashflows in ACTUS are classified as basic, combined / derivatives, or credit enhancement, and then each of these areas breaks down into a number of subclassifications.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Classifiers/Classifier](https://www.omg.org/spec/Commons/Classifiers/Classifier)
- [https://www.omg.org/spec/MVF/MultipleVocabularyFacility/VocabularyEntry](https://www.omg.org/spec/MVF/MultipleVocabularyFacility/VocabularyEntry)

Restrictions:

- hasCoverageDescription only string
- isDefinedIn value AlgorithmicContractTypesClassificationScheme
- isIncludedIn value AlgorithmicContractTypesClassificationScheme

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
