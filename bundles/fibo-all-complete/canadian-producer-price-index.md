---
type: "Ontology Class"
title: "Canadian producer price index"
description: "an economic indicator representing a measure of the change over time in the prices of a fixed-basket of domestic producer goods and services"
resource: "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/NorthAmericanIndicators/CAEconomicIndicators/CanadianProducerPriceIndex"
tags:
  - "fibo"
  - "ind"
  - "economicindicators"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/NorthAmericanIndicators/CAEconomicIndicators"
    title: "FIBO IND EconomicIndicators — CAEconomicIndicators (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/EconomicIndicators/ProducerPriceIndex"
x-fibo-restrictions:
  - "appliesTo some (IndustrialProductsSector or NewHousingSector or RawMaterialsSector)"
  - "hasPublisher value CanadianStatisticsPublisher"
  - "isPublishedBy value StatisticsCanada"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/NorthAmericanIndicators/CAEconomicIndicators/CanadianStatisticsPublisher"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/NorthAmericanIndicators/CAEconomicIndicators/IndustrialProductsSector"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/NorthAmericanIndicators/CAEconomicIndicators/NewHousingSector"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/NorthAmericanIndicators/CAEconomicIndicators/RawMaterialsSector"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/NorthAmericanIndicators/CAEconomicIndicators/StatisticsCanada"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/GovernmentEntities/GovernmentEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/GovernmentEntities/NorthAmericanJurisdiction/CAGovernmentEntitiesAndJurisdictions/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/ClassificationSchemes/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/EconomicIndicators/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
  - "https://www.omg.org/spec/LCC/Countries/ISO3166-1-CountryCodes/"
---

an economic indicator representing a measure of the change over time in the prices of a fixed-basket of domestic producer goods and services

Note that Canada does not produce a high level, cross industry PPI per se. Canadian PPIs are published by industry sector. Three of the most important are captured in the union defined herein, which may be expanded over time to integrate others, as needed.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/EconomicIndicators/ProducerPriceIndex](https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/EconomicIndicators/ProducerPriceIndex)

Restrictions:

- appliesTo some (IndustrialProductsSector or NewHousingSector or RawMaterialsSector)
- hasPublisher value CanadianStatisticsPublisher
- isPublishedBy value StatisticsCanada

Related concepts in this bundle:

- [IndustrialProductsSector](industrial-products-sector.md)
- [NewHousingSector](new-housing-sector.md)
- [RawMaterialsSector](raw-materials-sector.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
