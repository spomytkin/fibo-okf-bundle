---
type: "Ontology Class"
title: "ACTUS contract role classifier"
description: "classifier for various roles that are relevant to how the contract is processed by a particular contract party"
resource: "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSContractTerms/ACTUSContractRoleClassifier"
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
  - "https://www.omg.org/spec/Commons/Classifiers/Classifier"
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/CodeElement"
  - "https://www.omg.org/spec/MVF/MultipleVocabularyFacility/VocabularyEntry"
x-fibo-restrictions:
  - "classifies some Role"
  - "denotes some Role"
  - "isClassifiedBy value ACTUSContractTermGroup-ContractIdentification"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/ACTUS/ACTUSContractTerms/ACTUSContractTermGroup-ContractIdentification"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/Role"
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

classifier for various roles that are relevant to how the contract is processed by a particular contract party

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Classifiers/Classifier](https://www.omg.org/spec/Commons/Classifiers/Classifier)
- [https://www.omg.org/spec/Commons/CodesAndCodeSets/CodeElement](https://www.omg.org/spec/Commons/CodesAndCodeSets/CodeElement)
- [https://www.omg.org/spec/MVF/MultipleVocabularyFacility/VocabularyEntry](https://www.omg.org/spec/MVF/MultipleVocabularyFacility/VocabularyEntry)

Restrictions:

- classifies some Role
- denotes some Role
- isClassifiedBy value ACTUSContractTermGroup-ContractIdentification

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
