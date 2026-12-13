---
type: "Ontology Class"
title: "physical address"
description: "physical address where communications can be addressed, papers served or representatives located for any kind of organization or person"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/PhysicalAddress"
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
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/Address"
x-fibo-restrictions:
  - "hasCityName max 1 Literal"
  - "hasCountry max 1 Country"
  - "hasIndividualPostcode max 1 Postcode"
  - "hasMunicipality max 1 Municipality"
  - "hasPostalCode max 1 Literal"
  - "hasSubdivision some CountrySubdivision"
  - "isIndexTo min 0 PhysicalLocation"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/Postcode"
  - "https://www.omg.org/spec/Commons/Locations/Country"
  - "https://www.omg.org/spec/Commons/Locations/CountrySubdivision"
  - "https://www.omg.org/spec/Commons/Locations/Municipality"
  - "https://www.omg.org/spec/Commons/Locations/PhysicalLocation"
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

physical address where communications can be addressed, papers served or representatives located for any kind of organization or person

An address may be used as an index to the location of a building, apartment, office within an office block, or other structure or parcel of land, often using political boundaries and street names as references, along with other information such as house or building numbers or names. Some addresses also contain secondary elements such as apartment or building numbers, or special codes to aid routing of mail and packages.

## FIBO relations

Subclass of:

- [Address](address.md)

Restrictions:

- hasCityName max 1 Literal
- hasCountry max 1 Country
- hasIndividualPostcode max 1 Postcode
- hasMunicipality max 1 Municipality
- hasPostalCode max 1 Literal
- hasSubdivision some CountrySubdivision
- isIndexTo min 0 PhysicalLocation

Related concepts in this bundle:

- [Postcode](postcode.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
