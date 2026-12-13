---
type: "Ontology Class"
title: "street address"
description: "index to a location that consists of a primary address number, predirectional, street name, suffix, postdirectional, and an optional secondary unit"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/StreetAddress"
tags:
  - "fibo"
  - "fnd"
  - "places"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses"
    title: "FIBO FND Places — Addresses (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/AddressComponent"
x-fibo-restrictions:
  - "hasPostdirectionalSymbol min 0 PostdirectionalSymbol"
  - "hasPredirectionalSymbol min 0 PredirectionalSymbol"
  - "hasPrimaryAddressNumber max 1 PrimaryAddressNumber"
  - "hasSecondaryUnit min 0 SecondaryUnit"
  - "hasStreetName some StreetName"
  - "hasStreetSuffix min 0 StreetSuffix"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/PostdirectionalSymbol"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/PredirectionalSymbol"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/PrimaryAddressNumber"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/SecondaryUnit"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/StreetName"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/StreetSuffix"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Arrangements/IdentifiersAndIndices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/Analytics/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Classifiers/"
  - "https://www.omg.org/spec/Commons/CodesAndCodeSets/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/ContextualDesignators/"
  - "https://www.omg.org/spec/Commons/Designators/"
  - "https://www.omg.org/spec/Commons/Identifiers/"
  - "https://www.omg.org/spec/Commons/Locations/"
  - "https://www.omg.org/spec/Commons/SitesAndFacilities/"
  - "https://www.omg.org/spec/Commons/TextDatatype/"
---

index to a location that consists of a primary address number, predirectional, street name, suffix, postdirectional, and an optional secondary unit

## FIBO relations

Subclass of:

- [AddressComponent](address-component.md)

Restrictions:

- hasPostdirectionalSymbol min 0 PostdirectionalSymbol
- hasPredirectionalSymbol min 0 PredirectionalSymbol
- hasPrimaryAddressNumber max 1 PrimaryAddressNumber
- hasSecondaryUnit min 0 SecondaryUnit
- hasStreetName some StreetName
- hasStreetSuffix min 0 StreetSuffix

Related concepts in this bundle:

- [PostdirectionalSymbol](postdirectional-symbol.md)
- [PredirectionalSymbol](predirectional-symbol.md)
- [PrimaryAddressNumber](primary-address-number.md)
- [SecondaryUnit](secondary-unit.md)
- [StreetName](street-name.md)
- [StreetSuffix](street-suffix.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
