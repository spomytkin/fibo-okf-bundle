---
type: "Ontology Class"
title: "limited liability company"
description: "private limited company that combines the pass through taxation of a sole proprietorship or partnership with the limited liability of a corporation"
resource: "https://spec.edmcouncil.org/fibo/ontology/BE/PrivateLimitedCompanies/PrivateLimitedCompanies/LimitedLiabilityCompany"
tags:
  - "fibo"
  - "be"
  - "privatelimitedcompanies"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BE/PrivateLimitedCompanies/PrivateLimitedCompanies"
    title: "FIBO BE PrivateLimitedCompanies — PrivateLimitedCompanies (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/BE/PrivateLimitedCompanies/PrivateLimitedCompanies/PrivateCompanyWithLimitedLiability"
x-fibo-restrictions:
  - "playsRole min 0 (hasManagingMember some ManagingMember)"
  - "playsRole some (hasControllingOrganizationMember some LimitedLiabilityCompanyMember)"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/PrivateLimitedCompanies/PrivateLimitedCompanies/LimitedLiabilityCompanyMember"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/PrivateLimitedCompanies/PrivateLimitedCompanies/ManagingMember"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LegalPersons/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/ControlParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/Executives/"
  - "https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/Organizations/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

private limited company that combines the pass through taxation of a sole proprietorship or partnership with the limited liability of a corporation

## FIBO relations

Subclass of:

- [PrivateCompanyWithLimitedLiability](private-company-with-limited-liability.md)

Restrictions:

- playsRole min 0 (hasManagingMember some ManagingMember)
- playsRole some (hasControllingOrganizationMember some LimitedLiabilityCompanyMember)

Related concepts in this bundle:

- [LimitedLiabilityCompanyMember](limited-liability-company-member.md)
- [ManagingMember](managing-member.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
