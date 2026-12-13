---
type: "Ontology Class"
title: "market category classifier"
description: "classifier representing the controlled vocabulary that delineates the nature of the exchange or data reporting services provider where possible"
resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/MarketCategoryClassifier"
tags:
  - "fibo"
  - "fbc"
  - "functionalentities"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets"
    title: "FIBO FBC FunctionalEntities — Markets (master-2026-12-06)"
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
x-fibo-restrictions:
  - "classifies some (CryptoAssetServicesProvider or DataReportingServicesProvider or Exchange or TradeReportingFacility)"
  - "isDefinedIn value ISO10383-ClassificationScheme"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/CryptoAssetServicesProvider"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/DataReportingServicesProvider"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/Exchange"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/ISO10383-ClassificationScheme"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/Markets/TradeReportingFacility"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Lifecycles/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Reporting/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RegistrationAuthorities/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/Commons/SitesAndFacilities/"
---

classifier representing the controlled vocabulary that delineates the nature of the exchange or data reporting services provider where possible

As of October 2022, the controlled vocabulary includes two codes that are not semantically useful, namely 'not specified', or NSPD, and 'other', or OTHR. These are included for the sake of completeness but ignored with respect to how the exchange or market is classified. If something has one of these two codes as a market category, they will be classified either as an operating-level or segment-level marketas appropriate with no other distinction in terms of how they are instantiated.

## FIBO relations

Subclass of:

- [https://www.omg.org/spec/Commons/Classifiers/Classifier](https://www.omg.org/spec/Commons/Classifiers/Classifier)

Restrictions:

- classifies some (CryptoAssetServicesProvider or DataReportingServicesProvider or Exchange or TradeReportingFacility)
- isDefinedIn value ISO10383-ClassificationScheme

Related concepts in this bundle:

- [CryptoAssetServicesProvider](crypto-asset-services-provider.md)
- [DataReportingServicesProvider](data-reporting-services-provider.md)
- [Exchange](exchange.md)
- [TradeReportingFacility](trade-reporting-facility.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
