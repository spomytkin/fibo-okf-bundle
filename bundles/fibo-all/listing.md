---
type: "Ontology Class"
title: "listing"
description: "catalog entry for a securities offering managed by an exchange that provides the terms under which that security is made available on that exchange"
resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesListings/Listing"
tags:
  - "fibo"
  - "sec"
  - "securitieslistings"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesListings"
    title: "FIBO SEC SecuritiesListings — SecuritiesListings (master-2026-12-06)"
generated:
  by: "fibo-okf-compiler/0.2.0"
  at: "2026-12-06T12:00:00Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-12-06T12:00:00Z"
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-subclass-of: []
x-fibo-restrictions:
  - "hasCurrency some Currency"
  - "hasDelistingDate min 0"
  - "hasLastTradingDateTime min 0 DateTime"
  - "hasListingDate exactly 1"
  - "hasLotSize min 0"
  - "hasRegistrationStatus max 1 RegistrationStatus"
  - "hasTickSize min 0 MonetaryAmount"
  - "lists exactly 1 SecuritiesOffering"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/InstrumentPricing/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/ProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/"
  - "https://www.omg.org/spec/Commons/SitesAndFacilities/"
---

catalog entry for a securities offering managed by an exchange that provides the terms under which that security is made available on that exchange

## FIBO relations

Restrictions:

- hasCurrency some Currency
- hasDelistingDate min 0
- hasLastTradingDateTime min 0 DateTime
- hasListingDate exactly 1
- hasLotSize min 0
- hasRegistrationStatus max 1 RegistrationStatus
- hasTickSize min 0 MonetaryAmount
- lists exactly 1 SecuritiesOffering

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`); the links above are the human-readable graph.
