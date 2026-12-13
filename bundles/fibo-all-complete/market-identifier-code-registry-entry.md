---
type: "Ontology Class"
title: "market identifier code registry entry"
description: "entry in a market identifier code registry that conforms to ISO 10383"
resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/InternationalRegistriesAndAuthorities/MarketIdentifierCodeRegistryEntry"
tags:
  - "fibo"
  - "fbc"
  - "functionalentities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/InternationalRegistriesAndAuthorities"
    title: "FIBO FBC FunctionalEntities — InternationalRegistriesAndAuthorities (master-2026-12-06)"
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
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/RegistryEntry"
x-fibo-restrictions:
  - "comprises some MarketIdentifier"
  - "hasInitialRegistrationDate exactly 1 string"
  - "hasMarketIdentifierCodeStatus exactly 1 MarketIdentifierCodeStatus"
  - "hasRegistrationRevisionDate max 1 string"
  - "isIncludedIn value MarketIdentifierCodeRegistry"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/InternationalRegistriesAndAuthorities/MarketIdentifierCodeRegistry"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/MarketIdentifier"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/MarketIdentifierCodeStatus"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/GovernmentEntities/GovernmentEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/FinancialServicesEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/LCC/Countries/ISO3166-1-CountryCodes/"
---

entry in a market identifier code registry that conforms to ISO 10383

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/RegistrationAuthorities/RegistryEntry](https://www.omg.org/spec/Commons/RegistrationAuthorities/RegistryEntry)

Restrictions:

- comprises some MarketIdentifier
- hasInitialRegistrationDate exactly 1 string
- hasMarketIdentifierCodeStatus exactly 1 MarketIdentifierCodeStatus
- hasRegistrationRevisionDate max 1 string
- isIncludedIn value MarketIdentifierCodeRegistry

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
