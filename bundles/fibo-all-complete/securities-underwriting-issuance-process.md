---
type: "Ontology Class"
title: "securities underwriting issuance process"
description: "The process by which debt instruments are offered to the market by a syndicate of underwriters who underwrite the issue."
resource: "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/SecuritiesUnderwritingIssuanceProcess"
tags:
  - "fibo"
  - "bp"
  - "securitiesissuance"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance"
    title: "FIBO BP SecuritiesIssuance — MuniIssuance (master-2026-12-06)"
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
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/IssuanceProcess/SecuritiesIssuanceProcess"
x-fibo-restrictions:
  - "hasAgent some IssuanceAgent"
  - "hasFinancialAdvisor some IssuanceFinancialAdvisor"
  - "hasIssuerCounsel some IssuerCounsel"
  - "hasObligor some Obligor"
  - "hasPayingAgent some PayingAgent"
  - "hasPrinter some IssuancePrinter"
  - "hasRemarketingAgent some RemarketingAgent"
  - "hasServicer some Servicer"
  - "hasSubscriber some Subscriber"
  - "hasTransferAgent some TransferAgent"
  - "hasTrustee some Trustee"
  - "produces some UnderwritingProcessDetails"
  - "requestedBy some UnderwritingIssuanceRequestor"
  - "underwrittenBy some PotentialMuniUnderwriter"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/IssuanceProcess/Subscriber"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/IssuanceProcess/UnderwritingProcessDetails"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/IssuanceAgent"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/IssuanceFinancialAdvisor"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/IssuancePrinter"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/IssuerCounsel"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/Obligor"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/PayingAgent"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/PotentialMuniUnderwriter"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/RemarketingAgent"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/Servicer"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/TransferAgent"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/Trustee"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/MuniIssuance/UnderwritingIssuanceRequestor"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/BP/Process/FinancialContextAndProcess/"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/DebtIssuance/"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/IssuanceDocuments/"
  - "https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/IssuanceProcess/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/FinancialProductsAndServices/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Agreements/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/"
  - "https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
  - "https://www.omg.org/spec/Commons/Documents/"
  - "https://www.omg.org/spec/Commons/PartiesAndSituations/"
  - "https://www.omg.org/spec/Commons/QuantitiesAndUnits/"
  - "https://www.omg.org/spec/Commons/RegulatoryAgencies/"
  - "https://www.omg.org/spec/Commons/RolesAndCompositions/"
---

The process by which debt instruments are offered to the market by a syndicate of underwriters who underwrite the issue.

## FIBO relations

Subclass of:

- [https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/IssuanceProcess/SecuritiesIssuanceProcess](https://spec.edmcouncil.org/fibo/ontology/BP/SecuritiesIssuance/IssuanceProcess/SecuritiesIssuanceProcess)

Restrictions:

- hasAgent some IssuanceAgent
- hasFinancialAdvisor some IssuanceFinancialAdvisor
- hasIssuerCounsel some IssuerCounsel
- hasObligor some Obligor
- hasPayingAgent some PayingAgent
- hasPrinter some IssuancePrinter
- hasRemarketingAgent some RemarketingAgent
- hasServicer some Servicer
- hasSubscriber some Subscriber
- hasTransferAgent some TransferAgent
- hasTrustee some Trustee
- produces some UnderwritingProcessDetails
- requestedBy some UnderwritingIssuanceRequestor
- underwrittenBy some PotentialMuniUnderwriter

Related concepts in this bundle:

- [IssuanceAgent](issuance-agent.md)
- [IssuanceFinancialAdvisor](issuance-financial-advisor.md)
- [IssuancePrinter](issuance-printer.md)
- [IssuerCounsel](issuer-counsel.md)
- [Obligor](obligor.md)
- [PayingAgent](paying-agent.md)
- [PotentialMuniUnderwriter](potential-muni-underwriter.md)
- [RemarketingAgent](remarketing-agent.md)
- [Servicer](servicer.md)
- [TransferAgent](transfer-agent.md)
- [Trustee](bp-securities-issuance-trustee.md)
- [UnderwritingIssuanceRequestor](underwriting-issuance-requestor.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
