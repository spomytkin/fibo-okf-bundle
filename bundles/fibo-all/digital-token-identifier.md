---
type: "Ontology Class"
title: "digital token identifier"
description: "globally unique identifier conformant with ISO 24165 for the registration of digital tokens"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/DigitalTokenIdentifier"
tags:
  - "fibo"
  - "fnd"
  - "ownershipandcontrol"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership"
    title: "FIBO FND OwnershipAndControl — Ownership (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/RegisteredIdentifier"
x-fibo-restrictions:
  - "identifies some DigitalTokenRegistryRecord"
  - "isMemberOf exactly 1 DigitalTokenRegistrationScheme"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/DigitalTokenRegistrationScheme"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/OwnershipAndControl/Ownership/DigitalTokenRegistryRecord"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Law/LegalCapacity/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/"
---

globally unique identifier conformant with ISO 24165 for the registration of digital tokens

The DTI is an identifier for the record in the registry for the token, which includes the type of token, a link to the digital ledger, and other relevant details.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/RegistrationAuthorities/RegisteredIdentifier](https://www.omg.org/spec/Commons/RegistrationAuthorities/RegisteredIdentifier)

Restrictions:

- identifies some DigitalTokenRegistryRecord
- isMemberOf exactly 1 DigitalTokenRegistrationScheme

Related concepts in this bundle:

- [DigitalTokenRegistrationScheme](digital-token-registration-scheme.md)
- [DigitalTokenRegistryRecord](digital-token-registry-record.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
