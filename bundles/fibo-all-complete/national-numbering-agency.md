---
type: "Ontology Class"
title: "national numbering agency"
description: "registration authority responsible for issuing and managing National Securities Identifying Numbers for securities in accordance with the ISO 6166 standard in some jurisdiction (typically that of a country)"
resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIdentification/NationalNumberingAgency"
tags:
  - "fibo"
  - "sec"
  - "securities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIdentification"
    title: "FIBO SEC Securities — SecuritiesIdentification (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/RegistrationAuthority"
x-fibo-restrictions:
  - "hasCoverageArea some GeopoliticalEntity"
  - "issues some NationalSecuritiesIdentifyingNumber"
  - "manages some NationalSecuritiesIdentifyingNumberRegistry"
  - "registers some NationalSecuritiesIdentifyingNumber"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIdentification/NationalSecuritiesIdentifyingNumber"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIdentification/NationalSecuritiesIdentifyingNumberRegistry"
  - "https://www.omg.org/spec/Commons/Locations/GeopoliticalEntity"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/FunctionalEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/IdentifiersAndIndices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesListings/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/ContextualIdentifiers/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/"
  - "https://www.omg.org/spec/LCC/Countries/CountryRepresentation/"
---

registration authority responsible for issuing and managing National Securities Identifying Numbers for securities in accordance with the ISO 6166 standard in some jurisdiction (typically that of a country)

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/RegistrationAuthorities/RegistrationAuthority](https://www.omg.org/spec/Commons/RegistrationAuthorities/RegistrationAuthority)

Restrictions:

- hasCoverageArea some GeopoliticalEntity
- issues some NationalSecuritiesIdentifyingNumber
- manages some NationalSecuritiesIdentifyingNumberRegistry
- registers some NationalSecuritiesIdentifyingNumber

Related concepts in this bundle:

- [NationalSecuritiesIdentifyingNumber](national-securities-identifying-number.md)
- [NationalSecuritiesIdentifyingNumberRegistry](national-securities-identifying-number-registry.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
