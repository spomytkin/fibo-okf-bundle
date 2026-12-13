---
type: "Ontology Class"
title: "establishment"
description: "an enterprise (or part of an enterprise) that operates from a single physical location"
resource: "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/EconomicIndicators/Establishment"
tags:
  - "fibo"
  - "ind"
  - "economicindicators"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/EconomicIndicators"
    title: "FIBO IND EconomicIndicators — EconomicIndicators (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/EconomicIndicators/InstitutionalUnit"
x-fibo-restrictions:
  - "hasAddress exactly 1 PhysicalAddress"
  - "isConstituentOf min 0 Enterprise"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/PhysicalAddress"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/EconomicIndicators/EconomicIndicators/Enterprise"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/FunctionalEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/FunctionalEntities/Publishers/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/GovernmentEntities/GovernmentEntities/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/AgentsAndPeople/People/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/ClassificationSchemes/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/Documents/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/Occurrences/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/ProductsAndServices/ProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/IND/Indicators/Indicators/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

an enterprise (or part of an enterprise) that operates from a single physical location

The physical location of a certain economic activity - for example, a factory, mine, store, or office. An individual establishment is generally classified by having one NAICS code associated with it for statistical purposes, whereas an enterprise may be classified by multiple NAICS codes. The statistical structure is defined based on the operating structure and the accounting data produced by that entity. A given location may only need to publish revenues, whereas an operating unit (establishment) has employment statistics, etc. An establishment is defined as a producing unit at a single geographical location at which or from which economic activity is conducted and for which, at a minimum, employment data are available. In the case of a home-based business, the actual physical location would be specified as two distinct institutional units - as a household from a personal living and consumer perspective and as an establishment / operating unit due to the statistics required of the business.

## FIBO relations

Subclass of:

- [InstitutionalUnit](institutional-unit.md)

Restrictions:

- hasAddress exactly 1 PhysicalAddress
- isConstituentOf min 0 Enterprise

Related concepts in this bundle:

- [Enterprise](enterprise.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
