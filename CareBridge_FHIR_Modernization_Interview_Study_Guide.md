# CareBridge FHIR Modernization Program

## Engineering Manager and Solution Architect Interview Study Guide

**Prepared for:** Koushik Chandra Maji  
**Target roles:** Engineering Manager, Senior Engineering Manager, Solution Architect, Modernization Architect  
**Primary domain:** US healthcare payer and care-management ecosystem  
**Technology landscape:** Azure, .NET 8, Angular, FHIR R4, microservices, event-driven integration, RAG, MCP, agentic AI, DevSecOps

---

> **Portfolio disclosure:** CareBridge is a representative portfolio case study based on common patterns in large US healthcare payer modernization programs. The company, measurements, budgets, incidents, and outcomes below are internally consistent planning assumptions created for interview preparation. They must not be presented as confidential work performed for CVS Health, Aetna, or any other named organization unless that is factually true. In an interview, describe it as a case study, a representative program, or anonymize the client as a large US healthcare payer.

---

# 1. Executive Summary

## 1.1 Project name

**CareBridge FHIR Modernization Platform**

Full program title:

**CareBridge: Azure-Based FHIR Interoperability, Digital Operations, and AI-Assisted Care Modernization Program**

## 1.2 Client profile

The representative client is a large US healthcare payer and care-delivery organization inspired by the operating complexity of national enterprises such as CVS Health and Aetna. It supports:

- Commercial insurance
- Medicare Advantage
- Medicaid managed care
- Employer-sponsored plans
- Pharmacy benefit services
- Provider network management
- Care-management programs
- Retail and virtual-care partnerships
- Member and provider digital channels

To avoid a false claim, the resume and interview version should say:

> Large US healthcare payer and care-services organization serving approximately 15 million members across commercial, Medicare Advantage, and Medicaid lines of business.

## 1.3 Program problem statement

The client operated an on-premises interoperability platform called the **Legacy Healthcare Interoperability Gateway**, or **LHIG**. It had grown over approximately 14 years through acquisitions, regulatory changes, and point-to-point integrations. It used .NET Framework, WCF, ASP.NET MVC, AngularJS, SQL Server, Oracle, an enterprise service bus, HL7 v2, X12, SOAP, SFTP, and overnight ETL jobs.

The platform had partial FHIR support, but FHIR was only a thin facade over stored procedures and SOAP services. The organization did not have a governed canonical healthcare model, real-time longitudinal member view, consistent API security model, cloud elasticity, or an AI-ready data foundation.

## 1.4 Modernization objective

Modernize the platform incrementally to Azure while maintaining healthcare operations and enabling:

- FHIR R4-based interoperability
- Domain-aligned .NET microservices
- Angular-based provider, care-management, and operations portals
- Secure API exposure through Azure API Management
- Event-driven processing through Azure Service Bus and Event Grid
- Managed FHIR storage through Azure Health Data Services
- Hybrid coexistence with on-premises systems
- Governed AI use cases using RAG, MCP tools, and human-reviewed agents
- Automated DevSecOps, observability, disaster recovery, and compliance evidence

## 1.5 My representative role

**Lead Solution Architect transitioning into Engineering Manager execution ownership**

Responsibilities:

- Led current-state assessment and target-state architecture
- Built domain decomposition and FHIR resource ownership model
- Defined Azure service selection and nonfunctional requirements
- Created migration, coexistence, security, AI, and DevSecOps strategies
- Participated in fixed-bid estimation and risk pricing
- Organized engineering teams around business domains
- Governed cross-team dependencies, architecture decisions, release quality, and production readiness
- Managed leadership communication, scope control, delivery risks, and team health

## 1.6 Program scale and internally consistent baseline

| Measure | Planning baseline |
|---|---:|
| Covered members | 15.2 million |
| Active providers | 940,000 practitioners and facilities |
| Historical claims | 510 million claim headers, approximately 2.1 billion claim lines |
| Monthly claim transactions | 4.2 million new or adjusted claims |
| Eligibility transactions | 9.5 million per month, peak approximately 420 requests/second |
| Prior authorizations | 315,000 per month |
| Documents attached to prior authorizations | Approximately 128,000 per business day, average 7.6 pages |
| Applications in assessed portfolio | 25 |
| Interfaces discovered | 220 |
| On-premises virtual machines | 120 |
| Databases | 31 SQL Server and 11 Oracle instances or schemas in scope |
| Internal users | 8,200 |
| External provider users | Approximately 36,000 registered, 12,000 monthly active |
| Delivery team at peak | 52 people |
| Initial program duration | 24 months plus 90-day hypercare and optimization |
| Fixed-bid implementation baseline | USD 11.8 million, excluding long-term Azure run cost |
| Estimated steady-state Azure run cost | USD 142,000 to 176,000 per month at target adoption |

These values are deliberately consistent throughout this guide. Do not casually change them during an interview.

---

# 2. Existing System: Legacy Healthcare Interoperability Gateway

## 2.1 Existing architecture

```mermaid
flowchart TB
    classDef external fill:#E8F1FB,stroke:#3973AC,color:#102A43
    classDef legacy fill:#FFF4E5,stroke:#C77800,color:#4A2A00
    classDef data fill:#F3E8FF,stroke:#805AD5,color:#2D1B4E
    classDef enterprise fill:#E6FFFA,stroke:#2C7A7B,color:#173F3F
    classDef risk fill:#FDECEC,stroke:#C53030,color:#742A2A
    classDef ops fill:#EDF2F7,stroke:#4A5568,color:#1A202C

    subgraph EXT["External organizations and exchange channels"]
        Providers["Providers and hospitals"]
        Labs["Labs and clinical partners"]
        Pharmacy["Pharmacies and PBM partners"]
        Clearing["Clearinghouses and vendors"]
        Channels["HL7 v2 • X12 EDI • SOAP<br/>SFTP/files • limited REST/FHIR"]
        Providers --> Channels
        Labs --> Channels
        Pharmacy --> Channels
        Clearing --> Channels
    end

    subgraph DC1["Primary on-premises data center — VMware-hosted Windows estate"]
        subgraph DMZ["DMZ and partner perimeter"]
            Connectivity["VPN / leased lines<br/>partner certificates"]
            F5["F5 load balancers<br/>reverse proxy"]
            SFTP["SFTP and managed file drop"]
            Rest["Limited REST APIs<br/>thin FHIR R4 facade"]
        end

        subgraph UX["User-facing applications"]
            ProviderPortal["Provider portal<br/>ASP.NET MVC + AngularJS"]
            CarePortal["Care-management portal<br/>ASP.NET MVC + AngularJS"]
            OpsApps["Operations and call-center apps<br/>ASP.NET MVC"]
            Reports["SSRS operational reports"]
        end

        subgraph INT["Shared integration and service tier"]
            LIG["Legacy Healthcare<br/>Integration Gateway"]
            Engine["HL7/X12 interface engine<br/>validation and translation"]
            ESB["Enterprise service bus<br/>routing and orchestration"]
            WCF["WCF/SOAP services<br/>coarse-grained contracts"]
            Workers["Windows Services<br/>file polling and scheduling"]
            Batch["SSIS / overnight ETL<br/>reconciliation and extracts"]
        end

        subgraph APPS["Legacy business modules"]
            Member["Member management"]
            Eligibility["Eligibility and benefits"]
            Claims["Claims inquiry"]
            Provider["Provider directory"]
            PriorAuth["Prior authorization"]
            Care["Care management"]
            Clinical["Clinical exchange"]
            Rx["Pharmacy"]
        end

        subgraph DATA["Shared operational data layer"]
            SQL["SQL Server / selected Always On<br/>shared schemas and stored procedures"]
            Oracle["Oracle / RAC<br/>claims-oriented workloads"]
            Files["File shares<br/>documents and inbound/outbound files"]
        end

        subgraph OPS["Operations and security"]
            AD["Active Directory<br/>group-based access"]
            Config["Certificates, service accounts<br/>and server configuration"]
            Monitoring["Siloed application/server logs<br/>manual correlation"]
            Release["Monthly manual deployment<br/>12–16 hour release window"]
        end
    end

    subgraph CORE["Enterprise systems of record and acquired platforms"]
        Enrollment["Enrollment / membership"]
        ClaimsCore["Claims adjudication platforms"]
        ProviderMDM["Credentialing and provider sources"]
        CRM["CRM and contact center"]
        PBM["Pharmacy benefit platform"]
        ClinicalSources["Clinical repositories and document stores"]
    end

    subgraph DC2["Secondary data center / disaster recovery"]
        DR["Selected database replication and VM recovery<br/>manual failover and runbooks"]
    end

    Channels --> Connectivity
    Connectivity --> F5
    F5 --> Rest
    Connectivity --> SFTP
    Rest --> LIG
    SFTP --> Workers
    LIG --> Engine
    LIG --> ESB
    Engine --> ESB
    Workers --> ESB
    ESB <--> WCF

    ProviderPortal --> WCF
    CarePortal --> WCF
    OpsApps --> WCF
    WCF --> Member
    WCF --> Eligibility
    WCF --> Claims
    WCF --> Provider
    WCF --> PriorAuth
    WCF --> Care
    ESB --> Clinical
    ESB --> Rx

    Member --> SQL
    Eligibility --> SQL
    Claims --> Oracle
    Provider --> SQL
    PriorAuth --> SQL
    PriorAuth --> Files
    Care --> SQL
    Clinical --> Files
    Rx --> Oracle
    Batch <--> SQL
    Batch <--> Oracle
    Batch <--> Files
    SQL --> Reports
    Oracle --> Reports

    Enrollment <--> ESB
    ClaimsCore <--> ESB
    ProviderMDM <--> ESB
    CRM <--> Batch
    PBM <--> Engine
    ClinicalSources <--> Engine

    AD -. authenticates .-> ProviderPortal
    AD -. authenticates .-> CarePortal
    AD -. service identity .-> WCF
    Config -. runtime dependency .-> WCF
    Config -. runtime dependency .-> Workers
    Monitoring -. partial visibility .-> ProviderPortal
    Monitoring -. partial visibility .-> WCF
    Monitoring -. partial visibility .-> ESB
    Release -. deploys .-> ProviderPortal
    Release -. deploys .-> WCF
    Release -. deploys .-> Workers
    SQL -. backup / replication .-> DR
    Oracle -. backup / replication .-> DR

    PointToPoint["High point-to-point coupling<br/>and duplicated mappings"]:::risk
    SharedDB["Shared schemas and stored procedures<br/>couple releases to databases"]:::risk
    StaleData["6–24 hour synchronization lag<br/>from batch-heavy processing"]:::risk
    ManualDR["Recovery depends on manual<br/>coordination and validation"]:::risk
    PointToPoint -.-> ESB
    SharedDB -.-> SQL
    StaleData -.-> Batch
    ManualDR -.-> DR

    class Providers,Labs,Pharmacy,Clearing,Channels external
    class Connectivity,F5,SFTP,Rest,ProviderPortal,CarePortal,OpsApps,Reports,LIG,Engine,ESB,WCF,Workers,Batch,Member,Eligibility,Claims,Provider,PriorAuth,Care,Clinical,Rx legacy
    class SQL,Oracle,Files data
    class Enrollment,ClaimsCore,ProviderMDM,CRM,PBM,ClinicalSources enterprise
    class AD,Config,Monitoring,Release,DR ops
```

The current state was not a simple monolith. It was a tightly coupled ecosystem in which portals, WCF services, the ESB, stored procedures, interface-engine mappings, and batch jobs all participated in business logic. That coupling explains why a seemingly small schema or interface change could require coordinated testing and a long release window.

## 2.2 Existing technology stack

### Application stack

- .NET Framework 4.6.2 and 4.8
- WCF SOAP services
- ASP.NET MVC applications
- AngularJS front-end modules
- Windows Services for scheduling and file processing
- SSIS packages and database stored procedures
- SSRS operational reporting

### Integration stack

- HL7 v2 ADT, ORU, and selected SIU messages
- X12 270/271, 276/277, 278, 834, 835, and 837 transactions
- SOAP and WCF endpoints
- SFTP and fixed-width files
- Enterprise service bus and interface engine
- Limited REST APIs and a partial FHIR facade

### Infrastructure

- Two on-premises data centers
- VMware-hosted Windows servers
- SQL Server Always On for selected workloads
- Oracle RAC for selected claims workloads
- F5 load balancers
- Active Directory
- VPN and leased-line partner connectivity
- Secondary data-center disaster recovery with manual failover procedures

## 2.3 Existing business modules

### Member management

- Member demographics
- Subscriber and dependent relationships
- Group and plan association
- Primary-care provider assignment
- Contact preferences
- Member search

Main issues:

- Four systems stored overlapping member profiles.
- No enterprise master patient/member index.
- Updates were synchronized every 6 to 24 hours.
- Different domains used different identifiers.
- Duplicate and conflicting demographic records were common.

### Eligibility and benefits

- X12 270/271 processing
- Active coverage validation
- Deductible, copay, and coinsurance inquiry
- Benefit summary and plan limits
- Provider-facing eligibility responses

Main issues:

- Peak response time reached 8 to 10 seconds.
- Some downstream data was up to 24 hours old.
- Provider portal and EDI channels used separate logic.
- Benefit rules were embedded in stored procedures.

### Claims inquiry

- Claim lookup and status
- Denial reason display
- Payment status
- Explanation of Benefits access
- Provider call-center support

Main issues:

- Data was distributed across multiple claims platforms.
- SOAP calls and stored procedures coupled consumers to legacy schemas.
- High-volume searches caused database lock and CPU problems.
- No event-driven claim status notification existed.

### Provider directory

- Practitioner and facility search
- Specialty, location, network, and credentialing information
- Provider organization hierarchy

Main issues:

- Duplicate providers and inconsistent addresses
- Delayed network updates
- Fragmented Practitioner, Organization, Location, and role relationships
- Poor external directory experience

### Clinical exchange

- ADT event ingestion
- Lab-result ingestion
- Clinical document exchange
- Encounter and care-gap feeds

Main issues:

- Mostly message and document oriented
- No governed FHIR repository
- No consistent longitudinal view
- Difficult reuse by digital applications and analytics

### Prior authorization

- Portal and fax intake
- Attachment handling
- Manual review queues
- Status and notification
- Policy and benefit verification

Main issues:

- High manual effort
- Incomplete submissions
- Multiple document formats
- Limited workflow automation
- No standard FHIR-based exchange path

### Care management

- Care plans
- Chronic-condition programs
- Case notes and tasks
- Outreach tracking
- Risk and care-gap indicators

Main issues:

- Care managers used four to six screens per member.
- Case preparation commonly took 15 to 20 minutes.
- Notes were unstructured.
- No trusted, cited AI summary was available.

### Pharmacy

- Pharmacy claims
- Medication history
- Specialty medication tracking
- Refill and adherence signals

Main issues:

- Medical and pharmacy data were separated.
- Adherence indicators were delayed.
- No real-time event model was available to care management.

## 2.4 Existing FHIR maturity

The organization supported selected FHIR R4 resources through a facade, including Patient, Coverage, Claim, Practitioner, Organization, Encounter, and Observation. However:

- The APIs invoked WCF and stored procedures in real time.
- Mappings differed among teams.
- Custom extensions were created without central approval.
- Search performance was inconsistent.
- Bulk export was limited.
- Consent enforcement was not centralized.
- No authoritative resource ownership model existed.

## 2.5 Existing operational metrics

| Metric | Existing baseline |
|---|---:|
| Planned release frequency | Monthly |
| Typical production deployment | 12 to 16 hours including validation |
| Monthly incidents | 180 to 220 |
| P1 incidents | 5 to 8 per quarter |
| Mean time to restore | 4.5 hours |
| Provider onboarding time | 8 to 12 weeks |
| Eligibility average latency | 3.2 seconds |
| Eligibility p95 latency at peak | 8.6 seconds |
| Batch-related incidents | Approximately 34% of incidents |
| Failed-interface incidents | Approximately 29% of incidents |

---

# 3. Current-State Assessment and Discovery

## 3.1 Assessment objective

The assessment answered five questions:

1. What business capabilities exist and who owns them?
2. What applications, interfaces, data stores, and infrastructure support those capabilities?
3. What are the actual production volumes, failure patterns, and nonfunctional needs?
4. Which workloads should be retained, rehosted, refactored, replaced, or retired?
5. What should the modernization sequence be, and what risks affect effort and budget?

## 3.2 Eight-week assessment plan

### Weeks 1 and 2: Business discovery

Stakeholders:

- VP of healthcare operations
- Claims and payment integrity leaders
- Care-management leaders
- Provider operations
- Prior authorization and utilization management
- Pharmacy operations
- Compliance, privacy, and legal
- Product owners and call-center representatives

Outputs:

- Business capability map
- Critical user journeys
- Regulatory and operational pain points
- Business KPIs and SLAs

### Weeks 2 through 4: Application and dependency discovery

Activities:

- Application inventory
- Source-code and framework analysis
- Runtime communication tracing
- Database and stored-procedure inventory
- Batch schedule analysis
- Vendor and licensing review
- Environment and release-process review

Outputs:

- Application dependency map
- Technology-obsolescence heat map
- 6R classification: retain, retire, rehost, replatform, refactor, replace

### Week 5: Data assessment

Activities:

- Data profiling
- Identifier analysis
- Duplicate-member analysis
- Completeness and quality rules
- Data-retention classification
- Transaction-volume and growth analysis

Illustrative findings:

- Approximately 3.7% of member records required identity-review rules.
- Approximately 1.2% were likely duplicates requiring probabilistic or manual resolution.
- Provider location records had an estimated 8% address-quality exception rate.
- Roughly 11% of prior authorization submissions were missing at least one required attachment or data element.

### Week 6: Integration assessment

The 220 interfaces were classified as:

| Interface type | Count |
|---|---:|
| HL7 v2 | 68 |
| X12 EDI | 52 |
| SOAP/WCF | 41 |
| REST | 19 |
| Batch/SFTP/database exchange | 40 |
| **Total** | **220** |

Approximately 60% were materially point-to-point and had no reusable canonical contract.

### Week 7: Security, compliance, and operations

Reviewed:

- Authentication and authorization
- PHI handling
- Audit coverage
- Certificate and secret management
- Privileged access
- Network zones and ingress/egress
- Incident response
- Backup and disaster recovery
- Deployment governance
- Vulnerability and patch management

### Week 8: Findings, prioritization, and roadmap

Produced:

- Current-state architecture
- Capability and application heat maps
- FHIR maturity scorecard
- Cloud-readiness assessment
- Risk register
- Target-state architecture vision
- Migration waves
- ROM estimate with confidence band

## 3.3 Assessment methods

- Stakeholder interviews and process walkthroughs
- Architecture and source-code review
- Production telemetry analysis
- Database profiling
- Network-flow inspection
- Incident and problem-ticket analysis
- Batch and scheduler review
- API and interface cataloging
- Business continuity and DR review
- Security threat-model workshops

## 3.4 Key assessment conclusion

The correct architecture could not be selected merely from technology preferences. The assessment showed that the platform needed:

- Domain separation because business capabilities had different ownership and scaling patterns
- A governed FHIR canonical model
- Hybrid coexistence because immediate retirement was unsafe
- Event-driven integration to reduce synchronous cascades
- Stronger API governance and identity controls
- Data-quality remediation before migration
- A staged AI program after trusted data foundations were available

---

# 4. From Assessment to Estimation and Fixed-Bid Budget

## 4.1 Phase sequence

```text
Pre-sales / RFP
    -> Discovery and assessment
    -> Target-state solution blueprint
    -> Work breakdown and estimation
    -> Commercials and fixed-bid approval
    -> Mobilization and detailed planning
    -> Incremental execution
    -> Migration and go-live
    -> Hypercare and optimization
```

A defendable fixed-bid estimate was prepared only after a sufficiently stable high-level architecture and migration scope existed.

## 4.2 Estimation method

The estimate used a layered approach:

1. Capability and epic decomposition
2. Interface-complexity classification
3. Data-migration sizing
4. Nonfunctional and compliance work
5. Environment and DevSecOps effort
6. Testing effort by risk class
7. Team productivity and learning curve
8. Risk contingency and management reserve

### Interface complexity model

- **Simple:** One-way REST or file integration, stable schema, low transformation
- **Medium:** Bidirectional integration, moderate mapping, retry and reconciliation
- **Complex:** HL7/X12, legacy codes, high volume, stateful workflow, partner certification
- **Very complex:** Claims/eligibility migration, multiple systems of record, regulatory SLA, extensive reconciliation

### Story-point conversion caution

The program did not treat one story point as a universal fixed number of hours. Historical velocity by team was used after mobilization. For initial fixed-bid planning, epics were estimated in person-weeks, then checked against analogous components, interface counts, testing ratios, and team throughput.

## 4.3 Work breakdown structure

Major work packages:

1. Azure landing zone and network foundation
2. DevSecOps platform and templates
3. API and identity foundation
4. FHIR platform and canonical model
5. Member and identity domain
6. Eligibility domain
7. Claims inquiry domain
8. Provider directory domain
9. Prior authorization domain
10. Care-management domain
11. Pharmacy integration
12. Documents and notifications
13. AI platform and initial use cases
14. Data migration and reconciliation
15. Security, privacy, and compliance
16. Testing, performance, and resilience
17. Training, operating model, cutover, and hypercare

## 4.4 Fixed-bid baseline

| Cost area | Baseline |
|---|---:|
| Engineering and architecture labor | USD 6.55M |
| QA, performance, and test automation | USD 1.25M |
| Data migration and reconciliation | USD 0.95M |
| DevSecOps, cloud foundation, and SRE enablement | USD 0.78M |
| Security, compliance, and independent testing | USD 0.46M |
| Program management, training, and change enablement | USD 0.62M |
| Pre-production Azure and tooling during implementation | USD 0.34M |
| Risk contingency, approximately 7.8% | USD 0.85M |
| **Fixed-bid implementation total** | **USD 11.80M** |

### Commercial assumptions

- 24-month program
- Peak 52-person blended team
- Approximately 70% offshore, 20% nearshore, and 10% client-site or US-based leadership/SME coverage
- Third-party product license changes excluded unless explicitly listed
- Long-term production cloud consumption excluded from the implementation fixed bid
- Regulatory scope changes handled through formal change control
- Claims adjudication engine replacement excluded; claims inquiry and interoperability were in scope

## 4.5 Estimation risks

The largest risk premiums were assigned to:

- Claims data volume and query behavior
- Member identity resolution
- X12 partner certification
- Legacy dependency discovery
- FHIR mapping and extension governance
- Data-quality remediation
- Performance under peak eligibility load
- AI document-processing volume
- Security approval and private-network dependencies

---

# 5. Target-State High-Level Architecture

```mermaid
flowchart TB
    classDef consumer fill:#E8F1FB,stroke:#3973AC,color:#102A43
    classDef edge fill:#E6FFFA,stroke:#2C7A7B,color:#173F3F
    classDef compute fill:#EBF8FF,stroke:#3182CE,color:#1A365D
    classDef integration fill:#FFF4E5,stroke:#C77800,color:#4A2A00
    classDef data fill:#F3E8FF,stroke:#805AD5,color:#2D1B4E
    classDef ai fill:#FFF5F7,stroke:#D53F8C,color:#702459
    classDef platform fill:#EDF2F7,stroke:#4A5568,color:#1A202C
    classDef legacy fill:#FDECEC,stroke:#C53030,color:#742A2A

    subgraph CONSUMERS["Users, applications, and trading partners"]
        Members["Members"]
        Providers["Providers and facilities"]
        Workforce["Care managers, operations<br/>and contact-center users"]
        ClinicalPartners["Hospitals and labs"]
        TradingPartners["Clearinghouses, PBMs<br/>and vendors"]
        ConsumerApps["Partner applications<br/>and SMART-on-FHIR apps"]
    end

    subgraph EDGE["Public edge, identity, and API control plane"]
        FrontDoor["Azure Front Door<br/>WAF, TLS, routing, DDoS protection"]
        Identity["Microsoft Entra ID / External ID<br/>MFA, Conditional Access, OAuth2/OIDC"]
        APIM["Azure API Management<br/>JWT validation, quotas, versioning,<br/>transformation and strangler routing"]
    end

    subgraph EXPERIENCE["Digital experience layer"]
        MemberPortal["Angular member portal"]
        ProviderPortal["Angular provider portal"]
        CarePortal["Angular care-management portal"]
        OpsPortal["Operations portal"]
    end

    subgraph AZURE["Azure private application landing zone"]
        subgraph COMPUTE["Domain application and workflow layer"]
            AKSIngress["Private AKS ingress<br/>internal service routing"]
            MemberSvc["Member and identity"]
            EligibilitySvc["Eligibility and benefits"]
            ClaimsSvc["Claims inquiry"]
            ProviderSvc["Provider directory"]
            PriorAuthSvc["Prior authorization"]
            CareSvc["Care management"]
            PharmacySvc["Pharmacy"]
            ClinicalSvc["Clinical exchange"]
            SupportSvc["Consent • audit • notification<br/>document • terminology services"]
            SmallWorkloads["App Service / Functions<br/>small APIs and event handlers"]
            Workers["AKS workers<br/>long-running and scaled consumers"]
        end

        subgraph MESSAGING["Event-driven backbone"]
            ServiceBus["Azure Service Bus<br/>commands, workflow events,<br/>topics, retries and dead-letter queues"]
            EventGrid["Azure Event Grid<br/>lightweight broadcast and<br/>Azure resource notifications"]
        end

        subgraph STORES["Domain-owned and interoperability data"]
            MemberDB["Member SQL database"]
            EligibilityDB["Eligibility SQL database<br/>and optimized read model"]
            ClaimsDB["Claims inquiry SQL database<br/>recent/searchable projection"]
            ProviderDB["Provider SQL database"]
            PriorAuthDB["Prior-auth SQL database<br/>workflow state"]
            CareDB["Care SQL database"]
            Cosmos["Cosmos DB<br/>selected document/high-scale use cases"]
            Blob["Blob Storage<br/>documents and attachments"]
            FHIR["Azure Health Data Services<br/>FHIR R4 service"]
        end

        subgraph INTEROP["Interoperability and anti-corruption layer"]
            ACL["Canonical contract adapters<br/>legacy model isolation"]
            Translators["HL7 v2 • X12 • SOAP<br/>FHIR and code-set transformations"]
            Logic["Logic Apps / Functions<br/>partner workflows and file processing"]
            Reconcile["Idempotency, replay,<br/>reconciliation and exception queues"]
        end

        subgraph AIAN["Governed AI and analytics"]
            AIGateway["AI Gateway<br/>policy, redaction, budgets and audit"]
            Agent["Agent orchestration<br/>human approval checkpoints"]
            RAG["RAG retrieval service<br/>permission-aware grounding"]
            Search["Azure AI Search<br/>approved document indexes"]
            Models["Azure AI Foundry / Azure OpenAI<br/>approved model deployments"]
            MCP["Curated MCP tools<br/>read-only by default"]
            Lake["Azure Data Lake<br/>history and analytical data"]
            Analytics["Analytics / reporting<br/>de-identified secondary use"]
        end
    end

    subgraph HYBRID["Brownfield coexistence boundary"]
        HybridNet["ExpressRoute primary<br/>site-to-site VPN fallback"]
        LegacyGateway["Legacy integration gateway<br/>WCF, ESB, interface engine and SFTP"]
        LegacySystems["Retained systems of record<br/>claims, enrollment, CRM, PBM and clinical"]
        LegacyData["SQL Server / Oracle<br/>legacy schemas and batch estate"]
    end

    subgraph PLATFORM["Cross-cutting platform controls"]
        Network["Hub-spoke network • Azure Firewall<br/>private DNS • private endpoints • controlled egress"]
        Secrets["Key Vault • managed identities<br/>certificates and key rotation"]
        Observe["Azure Monitor • Application Insights<br/>Log Analytics • dashboards • correlation IDs"]
        Security["Defender for Cloud • Sentinel<br/>central audit and incident response"]
        Delivery["Azure DevOps • IaC • policy as code<br/>ACR • SAST/SCA/DAST • signed artifacts"]
        Resilience["Availability zones • backups<br/>paired-region recovery and tested runbooks"]
    end

    Members --> FrontDoor
    Providers --> FrontDoor
    Workforce --> FrontDoor
    ClinicalPartners --> FrontDoor
    TradingPartners --> FrontDoor
    ConsumerApps --> FrontDoor
    Identity -. issues tokens .-> Members
    Identity -. issues tokens .-> Providers
    Identity -. workforce tokens .-> Workforce

    FrontDoor --> MemberPortal
    FrontDoor --> ProviderPortal
    FrontDoor --> CarePortal
    FrontDoor --> OpsPortal
    FrontDoor --> APIM
    MemberPortal --> APIM
    ProviderPortal --> APIM
    CarePortal --> APIM
    OpsPortal --> APIM
    Identity -. validates identity and claims .-> APIM

    APIM --> AKSIngress
    APIM --> SmallWorkloads
    AKSIngress --> MemberSvc
    AKSIngress --> EligibilitySvc
    AKSIngress --> ClaimsSvc
    AKSIngress --> ProviderSvc
    AKSIngress --> PriorAuthSvc
    AKSIngress --> CareSvc
    AKSIngress --> PharmacySvc
    AKSIngress --> ClinicalSvc
    AKSIngress --> SupportSvc

    MemberSvc --> MemberDB
    EligibilitySvc --> EligibilityDB
    ClaimsSvc --> ClaimsDB
    ProviderSvc --> ProviderDB
    PriorAuthSvc --> PriorAuthDB
    PriorAuthSvc --> Blob
    CareSvc --> CareDB
    CareSvc --> Cosmos
    ClinicalSvc --> FHIR
    PharmacySvc --> FHIR
    SupportSvc --> Blob

    MemberSvc <--> ServiceBus
    EligibilitySvc <--> ServiceBus
    ClaimsSvc <--> ServiceBus
    ProviderSvc <--> ServiceBus
    PriorAuthSvc <--> ServiceBus
    CareSvc <--> ServiceBus
    PharmacySvc <--> ServiceBus
    ClinicalSvc <--> ServiceBus
    ServiceBus --> Workers
    SmallWorkloads <--> ServiceBus
    EventGrid --> SmallWorkloads
    Workers --> FHIR
    Workers --> EligibilityDB
    Workers --> ClaimsDB

    APIM -. legacy fallback during migration .-> ACL
    ServiceBus <--> ACL
    ACL --> Translators
    Translators --> Logic
    Logic --> Reconcile
    Reconcile <--> HybridNet
    HybridNet <--> LegacyGateway
    LegacyGateway <--> LegacySystems
    LegacyGateway <--> LegacyData
    LegacySystems <--> LegacyData

    APIM --> AIGateway
    AIGateway --> Agent
    Agent --> RAG
    RAG --> Search
    Agent --> Models
    Agent --> MCP
    MCP -. authorized API/tool calls only .-> APIM
    ServiceBus -. governed ingestion .-> Lake
    FHIR -. approved export .-> Lake
    Blob -. document ingestion .-> Search
    Lake --> Analytics

    Network -. isolates .-> AKSIngress
    Network -. private access .-> FHIR
    Network -. private access .-> ServiceBus
    Secrets -. supplies secrets and identity .-> MemberSvc
    Secrets -. supplies secrets and identity .-> Workers
    Observe -. traces .-> APIM
    Observe -. traces .-> AKSIngress
    Observe -. traces .-> ServiceBus
    Observe -. traces .-> ACL
    Observe -. traces .-> AIGateway
    Security -. correlates security events .-> Observe
    Delivery -. builds and deploys .-> AKSIngress
    Delivery -. builds and deploys .-> SmallWorkloads
    Resilience -. protects .-> FHIR
    Resilience -. protects .-> MemberDB
    Resilience -. recovers .-> AKSIngress

    class Members,Providers,Workforce,ClinicalPartners,TradingPartners,ConsumerApps consumer
    class FrontDoor,Identity,APIM edge
    class MemberPortal,ProviderPortal,CarePortal,OpsPortal,AKSIngress,MemberSvc,EligibilitySvc,ClaimsSvc,ProviderSvc,PriorAuthSvc,CareSvc,PharmacySvc,ClinicalSvc,SupportSvc,SmallWorkloads,Workers compute
    class ServiceBus,EventGrid,ACL,Translators,Logic,Reconcile integration
    class MemberDB,EligibilityDB,ClaimsDB,ProviderDB,PriorAuthDB,CareDB,Cosmos,Blob,FHIR data
    class AIGateway,Agent,RAG,Search,Models,MCP,Lake,Analytics ai
    class HybridNet,LegacyGateway,LegacySystems,LegacyData legacy
    class Network,Secrets,Observe,Security,Delivery,Resilience platform
```

The target is deliberately hybrid during migration. APIM routes capabilities already strangled to the new domain services and sends unresolved legacy operations through the anti-corruption layer. Domain services own their transactional data; FHIR provides the governed interoperability representation; Service Bus carries reliable business messages; and analytical or AI workloads consume approved projections rather than querying operational databases directly.

**Primary request path:** user or partner → Front Door/WAF → APIM → domain API → domain-owned store or FHIR service.

**Coexistence path:** APIM or domain event → anti-corruption layer → ExpressRoute → legacy gateway/system, with idempotency, reconciliation, and exception handling.

**AI path:** portal → APIM → AI Gateway → agent/RAG/model/MCP, with permission-aware retrieval, source citations, full audit, and human approval for consequential actions.

## 5.1 Architecture principles

- Business-domain ownership rather than technical-layer ownership
- APIs for synchronous user interactions
- Events and queues for decoupled workflows
- Database per bounded context, avoiding shared transactional tables
- FHIR as the enterprise healthcare exchange model, not the database for every application concern
- Incremental strangler migration
- Private-by-default Azure networking
- Automation, observability, and security built into the platform
- Human accountability for AI-assisted decisions

## 5.2 Nonfunctional requirements

| Attribute | Target |
|---|---|
| Availability | 99.95% for member/provider inquiry APIs; 99.9% for internal back-office workflows |
| Eligibility latency | p95 below 1.2 seconds for cached/read-model path; p99 below 2.5 seconds |
| Claims inquiry latency | p95 below 2 seconds for recent claims |
| API error rate | Below 0.5% excluding client validation errors |
| Recovery time objective | 60 minutes for tier-1 inquiry services; 4 hours for tier-2 workflows |
| Recovery point objective | 15 minutes for tier-1 domain data; 4 hours for selected analytical data |
| Security | MFA, least privilege, private endpoints, encryption, complete audit trail |
| Release frequency | Weekly scheduled production train; on-demand urgent fix with approval |
| Scalability | Eligibility burst capability to approximately 700 requests/second |
| Observability | Correlation ID across APIM, services, messaging, legacy adapters, and AI workflows |

---

# 6. Why Azure Services Were Selected

## 6.1 Azure platform

Selected because the organization already had a Microsoft-heavy estate, including Active Directory, .NET, SQL Server, and Azure enterprise agreements. Azure reduced retraining and integration risk and provided managed healthcare, identity, API, security, analytics, and AI services.

## 6.2 Azure API Management

Responsibilities:

- OAuth2 and JWT validation
- API versioning and revisions
- Rate limits and quotas
- Partner subscriptions
- Request and response transformation
- Developer portal
- Central analytics and audit integration
- Exposure and governance of selected APIs as MCP tools

Why not expose AKS ingress directly:

- Partner governance and throttling would be fragmented.
- Token, contract, and versioning policies would be duplicated.
- External onboarding and analytics would be weaker.

## 6.3 Angular

Selected for large enterprise portals requiring:

- Strong TypeScript conventions
- Modular feature organization
- Complex workflow screens
- Shared component libraries
- Testability and accessibility standards
- Existing organizational skills

## 6.4 .NET 8

Selected because it provided:

- A lower-risk modernization path from .NET Framework
- Strong performance and container support
- Existing team capability
- Modern authentication, telemetry, API, and asynchronous programming support
- Long-term support planning appropriate to enterprise workloads

## 6.5 AKS and App Service split

AKS hosted core independently deployable microservices and workers. App Service or Azure Functions hosted selected low-complexity APIs and event handlers.

AKS was justified by:

- More than 20 deployable application and worker components at target state
- Independent scaling
- Canary deployments
- Standard sidecar and observability needs
- Container portability
- Dedicated node pools for general services and selected compute-intensive processing

AKS was not used merely because it was fashionable. Small stateless services with no Kubernetes-specific requirement remained eligible for App Service or Functions.

## 6.6 Azure Health Data Services FHIR service

Used as the managed enterprise FHIR repository and exchange endpoint. It reduced the burden of operating a custom FHIR server and supported a standards-oriented interoperability layer.

It did not replace:

- The claims adjudication engine
- Benefit configuration
- Prior authorization workflow state
- Domain-specific transactional stores
- Analytical warehouse structures

## 6.7 Azure SQL and Cosmos DB

### Azure SQL

Used for:

- Workflow state
- Relational rules and referential integrity
- Prior authorization cases
- Care tasks
- Partner and configuration metadata
- Domain transactional data requiring ACID behavior

### Cosmos DB

Used selectively for:

- Flexible AI session metadata
- Agent execution state where document shape evolved
- Selected provider or configuration documents
- High-scale document-style read models where relational joins were not required

The project did not use Cosmos DB for every service.

## 6.8 Service Bus and Event Grid

### Service Bus

Used for reliable commands, workflow events, retries, ordering where needed, dead-letter handling, and transactional processing.

Examples:

- ProcessPriorAuthorizationDocument
- ReconcileMemberUpdate
- GenerateCareSummary
- SynchronizeClaimStatus

### Event Grid

Used for lightweight broadcast notifications and Azure resource events.

Examples:

- DocumentUploaded
- BlobCreated
- DataExportCompleted

## 6.9 Azure Data Lake and analytics

Used for:

- Historical claims and FHIR exports
- Analytical and AI-ready data
- Reporting isolation from transactional services
- Curated and de-identified datasets
- Model-training and evaluation datasets

## 6.10 AI service choices

- Azure OpenAI or Microsoft Foundry-hosted models for summarization and reasoning
- Azure AI Search for hybrid and vector retrieval
- Azure AI Document Intelligence for document OCR and extraction
- Azure Machine Learning for traditional risk models and model lifecycle
- Semantic Kernel or a managed agent framework for orchestration
- API Management for governed MCP exposure

---

# 7. Microservices and Domain Decomposition

## 7.1 Decomposition method

```text
Business capability
    -> Bounded context
    -> Domain ownership
    -> API and event contract
    -> Data ownership
    -> Deployable service boundary
    -> Team ownership
```

The team deliberately avoided creating dozens of tiny services. The initial target included eight core domains and five supporting domains.

## 7.2 Core domains

### Member domain

Responsibilities:

- Member profile
- Demographics
- Subscriber/dependent relationships
- Identity resolution
- Member search
- Identifier cross-reference

FHIR ownership:

- Patient
- RelatedPerson

Data:

- Member transactional store
- Identifier cross-reference and match results

Events:

- MemberCreated
- MemberUpdated
- MemberMerged
- MemberIdentifierLinked

### Eligibility domain

Responsibilities:

- Coverage validation
- Benefit inquiry
- Deductible and copay summary
- X12 270/271 orchestration
- Active-coverage read model

FHIR ownership:

- Coverage
- InsurancePlan, where appropriate for exchange

Events:

- CoverageActivated
- CoverageTerminated
- BenefitConfigurationChanged

### Claims inquiry domain

Responsibilities:

- Claim search
- Claim status
- Denial reason translation
- Payment summary
- Explanation of Benefits retrieval

FHIR ownership:

- Claim
- ExplanationOfBenefit

The claims adjudication engine remained a legacy system initially. The modern service owned the inquiry experience, canonical mapping, caching/read model, and outward-facing contracts.

### Provider domain

Responsibilities:

- Practitioner and facility search
- Network participation
- Specialty and location
- Credentialing status
- Organization relationships

FHIR ownership:

- Practitioner
- PractitionerRole
- Organization
- Location

### Prior authorization domain

Responsibilities:

- Intake
- Case workflow
- Required-data validation
- Document association
- Reviewer assignment
- Status and communication

FHIR mappings:

- ServiceRequest
- Task
- Claim or ClaimResponse where appropriate to the payer workflow
- DocumentReference

### Care-management domain

Responsibilities:

- Care plans
- Case notes
- Goals and tasks
- Outreach
- Risk indicators
- Care-gap worklists

FHIR ownership:

- CarePlan
- Goal
- Task

### Pharmacy domain

Responsibilities:

- Medication history
- Pharmacy claims views
- Refill and adherence signals
- Specialty medication integration

FHIR mappings:

- MedicationRequest
- MedicationStatement
- MedicationDispense where source data supports it

### Clinical exchange domain

Responsibilities:

- HL7-to-FHIR transformation
- Validation
- Routing
- Canonical transformation
- Partner-specific mapping
- Terminology mediation

It owned exchange logic, not every clinical record.

## 7.3 Supporting domains

- Notification service
- Document service
- Consent service
- Audit service
- Partner-management service

## 7.4 Communication rules

### Synchronous calls

Used where the caller needed an immediate answer:

- Eligibility inquiry
- Member search
- Claim status
- Provider search

### Asynchronous processing

Used where work could continue independently:

- Document processing
- Data synchronization
- Notification
- AI summary generation
- Analytics export
- Reconciliation

### Data ownership rule

No service directly read or wrote another service's transactional tables. Cross-domain needs were met through:

- Published APIs
- Domain events
- Locally maintained read models
- Curated analytical views

## 7.5 Avoiding a distributed monolith

Controls:

- Domain-owned deployment pipeline
- No shared transactional database
- Versioned API and event contracts
- Consumer-driven contract tests
- Asynchronous integration where possible
- Dependency dashboard
- Architecture fitness checks
- Limited shared libraries, primarily for technical cross-cutting concerns

---

# 8. FHIR Architecture and Canonical Data Model

## 8.1 Strategic position

FHIR was the enterprise canonical healthcare exchange model. It was not imposed as the internal persistence model for every domain.

```text
Source-specific model
    -> Anti-corruption and mapping layer
    -> FHIR canonical representation
    -> Portal, partner, analytics, and AI consumers
```

## 8.2 Resource ownership matrix

| Domain | Primary resources |
|---|---|
| Member | Patient, RelatedPerson |
| Eligibility | Coverage, InsurancePlan |
| Claims | Claim, ExplanationOfBenefit |
| Provider | Practitioner, PractitionerRole, Organization, Location |
| Clinical exchange | Encounter, Observation, Condition, Procedure |
| Pharmacy | MedicationRequest, MedicationStatement, MedicationDispense |
| Care management | CarePlan, Goal, Task |
| Consent | Consent |
| Document | DocumentReference, Binary metadata association |

## 8.3 Identity strategy

A member might have:

- Enrollment member ID
- Claims customer ID
- CRM contact ID
- Care-management patient ID
- Provider-facing member identifier

The Member domain maintained an enterprise identifier cross-reference and matching service. It used deterministic rules first and probabilistic matching only where appropriate.

Matching attributes included:

- Plan and member identifier
- Name normalization
- Date of birth
- Address and phone
- Subscriber/dependent relationship
- Source-system confidence

High-risk ambiguous matches entered a manual review queue. The FHIR Patient resource retained source identifiers in `identifier[]` while the enterprise ID served as the stable internal correlation key.

## 8.4 Terminology governance

The canonical model standardized use of:

- ICD-10-CM for diagnoses
- CPT and HCPCS for procedures and services
- SNOMED CT for selected clinical concepts
- LOINC for observations and laboratory tests
- RxNorm for medication normalization
- NPI and internal identifiers for providers

A terminology service or controlled terminology layer managed:

- Code-system validation
- Value-set validation
- Local-code mapping
- Version tracking
- Effective dates
- Mapping exceptions

## 8.5 Extensions and profiles

FHIR extensions were allowed only when a standard element or an approved implementation guide did not represent the business requirement.

Approval process:

1. Domain proposes requirement.
2. FHIR architect checks standard resource and implementation guides.
3. Data and clinical SMEs review semantics.
4. Security reviews sensitivity.
5. Governance board approves or rejects.
6. Profile, extension, version, and migration rule are documented.

## 8.6 FHIR APIs and business APIs

### FHIR APIs

Used for standard healthcare interoperability and partner exchange.

Examples:

```text
GET /Patient/{id}
GET /Coverage?beneficiary=Patient/{id}
GET /Claim?patient=Patient/{id}
GET /Practitioner?identifier=...
```

### Business APIs

Used for task-oriented portal experiences.

Examples:

```text
GET /api/members/{id}/summary
POST /api/eligibility/check
GET /api/prior-authorizations/{id}/workbench
GET /api/providers/search
```

A business dashboard did not make ten FHIR calls from the browser. A backend-for-frontend or task-oriented API aggregated the required data.

## 8.7 FHIR synchronization

Example member update:

```text
Legacy member change
    -> CDC or adapter event
    -> Service Bus
    -> Member service validation
    -> Member store update
    -> FHIR Patient upsert
    -> MemberUpdated domain event
    -> Read models and analytics updated
```

Idempotency keys and source event IDs prevented duplicate processing.

## 8.8 Bulk and analytical access

Operational AI and analytics did not repeatedly scan the FHIR API. Scheduled or event-triggered exports populated Data Lake zones:

- Raw
- Standardized
- Curated
- De-identified or tokenized

This protected operational latency and enabled reproducible analytics.

---

# 9. Legacy Coexistence and Migration

## 9.1 Chosen strategy

**Strangler Fig modernization with hybrid coexistence and selective parallel validation**

Big-bang migration was rejected because eligibility, claims, member, and authorization functions were too operationally critical.

## 9.2 Anti-corruption layer

Legacy field names, tables, and codes were not exposed to new domains.

Example:

```text
Legacy CLM_STS_CD = "P"
    -> Claims adapter
    -> Canonical status = "processed"
    -> FHIR/business response
```

## 9.3 Migration waves

### Wave 0: Foundation, months 1 to 4

- Landing zone
- Network and private connectivity
- Identity
- APIM
- AKS and ACR
- Key Vault
- Logging and CI/CD

### Wave 1: FHIR and interoperability, months 3 to 7

- FHIR service
- Canonical profiles
- Terminology
- Integration framework
- Audit and consent foundations

### Wave 2: Provider, months 6 to 10

Chosen as the first major domain because it delivered visible value with lower transactional risk.

- Provider search
- FHIR Practitioner/Organization/Location
- Directory quality remediation
- Partner API pilot

### Wave 3: Member and identity, months 8 to 13

- Member master and identifier cross-reference
- Patient and RelatedPerson resources
- Initial and delta synchronization
- Duplicate-resolution workflow

### Wave 4: Eligibility, months 11 to 16

Initial flow used a modern API facade over the legacy engine. A read model and event sync reduced repeated synchronous calls.

### Wave 5: Claims inquiry, months 13 to 20

- Recent three years migrated to optimized inquiry storage
- Older claims remained in archive and were available through an adapter
- Claim and EOB canonical mapping
- Read-only parallel validation

### Wave 6: Prior authorization, months 14 to 21

- Digital intake
- Documents
- Workflow
- FHIR mapping
- AI-assisted summarization

### Wave 7: Care management and AI, months 17 to 24

Started after member, claims, pharmacy, and FHIR data reached sufficient quality.

## 9.4 Data-migration method

```text
Profile
 -> Cleanse
 -> Map
 -> Initial load
 -> Reconcile
 -> Delta synchronization
 -> Business validation
 -> Cutover rehearsal
 -> Final delta
 -> Cutover
 -> Post-cutover reconciliation
```

### Reconciliation controls

- Record counts by source and target
- Financial total checks for claim summaries
- Coverage status distribution
- Identifier match rates
- FHIR validation pass rates
- Sampling by product line and state
- Business-user validation
- Exception queues with ownership and SLA

## 9.5 Cutover model

Each domain had a separate cutover plan.

Example provider rollout:

- Week 1: Shadow/read-only validation
- Week 2: Internal users only
- Week 3: 5% external traffic
- Week 4: 25% traffic
- Week 5: 100% traffic after KPI approval

High-risk services used canary or weighted routing. Backout was based on routing to the last stable path, not rebuilding an old version.

## 9.6 Retirement criteria

A legacy component was retired only after:

- 90 days of stable operation for critical domains
- Reconciliation completion
- Audit and retention requirements satisfied
- Support runbook accepted
- No unresolved P1/P2 migration defects
- Executive and business-owner approval
- Data archive and legal-hold requirements implemented

---

# 10. AI Architecture: RAG, MCP, Agents, and Cost

## 10.1 AI principles

- AI assists and summarizes; authorized humans decide.
- Retrieval occurs before generation.
- Trusted source citations are shown to reviewers.
- Access is permission-aware.
- Tool use is allow-listed and audited.
- Agents have execution budgets, timeouts, and approval gates.
- No agent can autonomously deny a claim, approve authorization, diagnose, or prescribe.

## 10.2 AI platform components

### AI Gateway

.NET 8 API behind APIM.

Responsibilities:

- Authentication and authorization
- Use-case routing
- Rate limits
- Prompt and model version selection
- PHI policy enforcement
- Token and cost accounting
- Correlation IDs
- Safety checks
- Audit-event publication

### RAG retrieval service

Responsibilities:

- Hybrid keyword and vector retrieval
- Metadata and member-level filters
- Source authorization
- Top-k and relevance threshold
- Context deduplication
- Citation metadata
- Prompt-context assembly

### AI Search indexes

Example indexes:

- `clinical-documents-index`
- `medical-policy-index`
- `care-notes-index`
- `claims-summary-index`

Metadata:

- enterpriseMemberId
- claimId
- authorizationId
- providerId
- documentType
- serviceDate
- sourceSystem
- lineOfBusiness
- sensitivity classification
- effective and expiration dates

### Document pipeline

```text
Blob upload
 -> Malware scan
 -> Document service metadata
 -> Document Intelligence extraction
 -> Classification and page selection
 -> Chunking
 -> Embeddings
 -> AI Search indexing
 -> Prior Authorization event
```

### Agent orchestration

Could be implemented using Microsoft Foundry agents, Semantic Kernel, or a controlled custom orchestration service.

Responsibilities:

- Intent classification
- Agent selection
- Tool-call planning
- State tracking
- Retry policy
- Human approval
- Output schema validation
- Audit and cost collection

## 10.3 MCP implementation

Selected REST operations were exposed as governed MCP tools through API Management or dedicated private MCP servers.

### FHIR MCP tools

- `get_patient`
- `get_conditions`
- `get_recent_observations`
- `get_care_plan`
- `get_medication_history`

### Claims MCP tools

- `get_claim_status`
- `get_recent_claims`
- `get_denial_reason`
- `get_eob_summary`

### Prior authorization MCP tools

- `get_authorization`
- `get_authorization_documents`
- `get_required_evidence`
- `get_relevant_policy`

### MCP controls

- Private network access
- Managed identity or tightly scoped application identity
- Tool-level authorization
- JSON schema validation
- Read-only tools by default
- Rate limits
- Maximum call count
- Correlation and audit logs
- Explicit approval for any future mutating tool

## 10.4 Main AI use cases

### Care Summary Assistant

Flow:

```text
Care manager requests summary
 -> AI Gateway validates assignment and PHI access
 -> Agent calls FHIR, claims, pharmacy, and care tools
 -> RAG retrieves relevant notes and policies
 -> Model produces structured draft with citations
 -> Guardrail checks unsupported language
 -> Care manager accepts, edits, or rejects
 -> Feedback and audit metadata stored
```

Output sections:

- Member overview
- Recent utilization
- Chronic conditions
- Medication adherence signals
- Open care gaps
- Pending authorizations
- Suggested topics for human follow-up

### Prior Authorization Review Assistant

Sub-agents or steps:

1. Document extraction
2. Document classification
3. Case-data retrieval
4. Policy retrieval
5. Completeness check
6. Evidence summary
7. Compliance-language validation
8. Human review

The system reports missing information and relevant policy text. It does not approve or deny.

### Claims Investigation Assistant

- Retrieves claim status
- Checks eligibility at the date of service
- Retrieves authorization association
- Maps denial codes to plain language
- Produces a cited support summary

### Operations Agent

- Reads telemetry and incident context
- Correlates APIM, AKS, Service Bus, and database signals
- Suggests likely causes and runbook steps
- Requires human approval for remediation

## 10.5 Example agent execution record

```text
ExecutionId: AGT-2026-0045821
User: caremanager-874
UseCase: CareSummary
Member: enterprise-tokenized-id
PromptVersion: care-summary-v5
ModelDeployment: summary-large-v2
ToolsCalled: 7
RetrievedChunks: 8
InputTokens: 4,420
OutputTokens: 760
ExecutionTime: 8.7 seconds
HumanResult: EditedAndAccepted
CostCenter: CareManagement
```

## 10.6 AI cost model

The earlier conceptual value of 60,000 AI calls per day represented full-scale potential demand. For realistic initial production planning, adoption was ramped rather than assuming every possible interaction immediately invoked a large model.

### Target-year daily volume

| Use case | Requests/day | Average input tokens | Average output tokens |
|---|---:|---:|---:|
| Care summaries | 7,500 | 4,500 | 900 |
| Provider/claims assistant | 14,000 | 2,000 | 450 |
| Prior authorization summaries | 6,000 | 5,500 | 1,000 |
| Operations and other internal use | 2,500 | 2,200 | 500 |
| **Total** | **30,000** | Mixed | Mixed |

At 30,000 requests per day and 30 days, the platform handles about 900,000 model interactions monthly. Weighted consumption is approximately:

- 3.0 billion input tokens per month
- 0.61 billion output tokens per month

These are planning volumes, not a quoted cloud price. Actual spend depends on model, deployment type, region, contract, caching, batch processing, and price changes.

### Cost formula

```text
Monthly inference cost
= sum(requests by model x average input tokens x input price)
+ sum(requests by model x average output tokens x output price)
```

### Document-processing volume

A realistic scope adjustment was important. The enterprise might receive approximately 128,000 document items on a busy day, but the AI MVP did not process all of them with premium extraction and a large model.

Initial AI-eligible volume:

- Approximately 6,000 prior authorization cases per business day
- Average 2.4 AI-relevant documents per case
- Average 7.6 pages per document
- Approximately 109,000 pages per business day before filtering
- Page classification and deduplication reduced premium extraction to roughly 62,000 pages per business day

### Monthly AI run-cost envelope

| Cost component | Expected monthly range at target adoption |
|---|---:|
| Model inference and embeddings | USD 110K to 185K |
| AI Search | USD 18K to 30K |
| Document Intelligence/OCR | USD 32K to 58K |
| Orchestration, cache, and application compute | USD 16K to 25K |
| Storage, telemetry, and security logging | USD 9K to 15K |
| **AI platform total** | **USD 185K to 313K/month** |

This range is intentionally expressed as an estimate, not a precise vendor quote.

### Cost controls

- Small model for classification and routing
- Larger model only for multi-document reasoning and complex summarization
- 24-hour summary cache unless source data changes
- Retrieval filtering before model call
- Top-k limits
- Maximum input and output tokens
- Maximum MCP tool calls
- Per-use-case budget and cost center
- Batch embedding and incremental indexing
- Page filtering and document deduplication
- Cost per accepted summary and per completed case on dashboards

## 10.7 AI quality metrics

- Citation coverage
- Unsupported-claim rate
- Reviewer acceptance rate
- Reviewer edit rate
- Missing-critical-fact rate
- Average time saved
- Cost per accepted output
- Tool-call failure rate
- Prompt-injection detection rate

Initial pilot gates:

- More than 90% source citation coverage
- Less than 2% material unsupported-statement rate in reviewed sample
- At least 70% reviewer acceptance with minor or no edits
- No autonomous decision language

---

# 11. Security and Compliance Architecture

## 11.1 Security model

The platform used Zero Trust, least privilege, defense in depth, private networking, and continuous verification.

```text
Front Door/WAF
 -> API Management
 -> Entra authentication and token validation
 -> Domain authorization
 -> Consent and relationship checks
 -> Private service and data access
 -> Central audit and monitoring
```

## 11.2 Identity

- Entra ID for workforce users
- Entra External ID or approved external identity pattern for providers and partners
- MFA and Conditional Access
- Privileged Identity Management for elevated roles
- Managed identities for service-to-service access
- Short-lived credentials and certificate-based partner authentication where needed

## 11.3 Layered authorization

1. APIM validates issuer, audience, signature, expiry, scope, and token claims.
2. Service validates application role and domain permission.
3. Business authorization validates provider-member relationship or assigned case.
4. Consent and minimum-necessary rules filter data.
5. Data access is logged with user, purpose, resource, and outcome.

## 11.4 Network

- Hub-spoke topology
- Azure Firewall and controlled egress
- Private endpoints for SQL, Storage, Key Vault, Service Bus, and supported platform services
- Private AKS cluster design
- ExpressRoute as primary on-premises connectivity and VPN as controlled fallback
- No direct public endpoint for domain databases or FHIR access from internal workloads

## 11.5 Data protection

- TLS 1.2 or later in transit
- Platform encryption at rest
- Customer-managed keys for selected data categories where required by policy
- Encrypted backups
- Key Vault and managed identities
- No PHI in ordinary application error messages
- Redaction and tokenization in lower environments
- De-identification or limited datasets for analytical secondary use

## 11.6 FHIR security

- APIM and Entra-based access
- Private access where practical
- Role-based FHIR service permissions
- Consent checks in domain workflow
- Audit of read, create, update, and export operations
- SMART-on-FHIR pattern for authorized app scenarios

## 11.7 AI security

- No browser-to-model call
- Permission-aware retrieval
- PHI allowed only for approved use cases and protected endpoints
- Curated MCP tools
- Read-only tools by default
- Prompt-injection checks
- Source-based response validation
- Human approval
- Model, prompt, source, token, and tool-call audit

## 11.8 Compliance operating model

The architecture supported HIPAA and HITECH obligations, HITRUST-aligned controls, NIST-based security practices, SOC control evidence, and organizational privacy policies.

Important interview position:

> Using an eligible Azure service does not make the application automatically compliant. The customer remains responsible for configuration, access governance, application behavior, operational procedures, evidence, employee training, risk analysis, and incident response.

## 11.9 Audit events

- Authentication and failed access
- PHI read and export
- FHIR resource create/update/read
- Privileged role activation
- API policy violation
- Partner certificate or subscription change
- AI request, retrieved sources, tool calls, and reviewer action
- Deployment and infrastructure changes

## 11.10 Incident response

```text
Alert
 -> Triage
 -> Containment
 -> Evidence preservation
 -> Impact analysis
 -> Privacy/legal/compliance assessment
 -> Recovery
 -> Required notification process
 -> Root-cause and corrective action
```

---

# 12. Deployment and DevSecOps

## 12.1 Environment model

- Development
- System integration test
- UAT
- Performance
- Security validation
- Pre-production
- Production
- Disaster recovery

Production-like data was not copied to lower environments without masking or tokenization.

## 12.2 Repository strategy

- Domain-oriented application repositories
- Infrastructure repository
- Helm chart/release repository
- Shared API and event contract repository
- Limited shared technical libraries

## 12.3 Branching model

Trunk-based development with short-lived feature branches, protected main branch, pull-request policies, release tags, and hotfix path.

## 12.4 CI pipeline

```text
PR validation
 -> restore/build
 -> unit tests
 -> linting
 -> SAST/CodeQL
 -> secret scan
 -> dependency scan
 -> Docker build
 -> container smoke test
 -> image vulnerability scan
 -> SBOM generation
 -> push immutable image to ACR
 -> sign/attest artifact
```

## 12.5 CD pipeline

```text
Immutable image
 -> DEV deployment
 -> smoke tests
 -> SIT and contract tests
 -> UAT
 -> pre-production rehearsal
 -> approval and change record
 -> canary/blue-green production deployment
 -> automated business and technical validation
 -> promote or rollback
 -> hypercare monitoring
```

## 12.6 Tools

| Area | Tools |
|---|---|
| Source and work management | Azure Repos, Azure Boards |
| CI/CD | Azure Pipelines YAML templates |
| Build | .NET SDK, Node.js, npm, Angular CLI |
| Quality | SonarQube, Roslyn analyzers, ESLint |
| Security | GitHub Advanced Security for Azure DevOps, CodeQL, dependency and secret scanning, Defender |
| Containers | Docker, ACR, AKS |
| Deployment | Helm, Kubernetes manifests, APIM revisions |
| Infrastructure | Terraform and selected Bicep modules |
| Secrets | Key Vault, managed identity, CSI driver |
| Testing | xUnit, Jest/Jasmine, Playwright, Postman/Newman, Pact-style contract tests, JMeter or k6 |
| Observability | Application Insights, Azure Monitor, Log Analytics, Container Insights, dashboards |

## 12.7 Deployment approach

- Rolling updates for low-risk internal services
- Canary for eligibility, claims, and FHIR facades
- Blue-green for major portal releases and selected cluster/platform upgrades
- Feature flags for incomplete or progressively released capabilities
- APIM revisions and versions for external API safety

## 12.8 Database change strategy

- Versioned scripts
- Expand and contract pattern
- Backward compatibility across at least one application version
- Batch backfill
- Production-like rehearsal
- Lock-duration measurement
- Forward-fix preferred for safe additive changes
- Explicit rollback or restore strategy for destructive changes

## 12.9 Production readiness checklist

- Health, readiness, startup, and liveness probes
- Dashboard and alerts
- Runbook
- On-call owner
- Capacity test
- Security gates
- Backup and restore validation
- Rollback test
- API contract approval
- Audit verification
- DR impact
- Support training

## 12.10 Real deployment issues and resolutions

### Secret committed to test configuration

**Impact:** Pull request blocked; credential considered compromised.  
**Resolution:** Rotated credential, removed secret from history as appropriate, enabled push protection, moved values to Key Vault, and added developer training.

### Container ran locally but failed on AKS

**Cause:** Missing native dependency in minimal runtime image.  
**Resolution:** Golden base images, container-level smoke tests, image vulnerability scan, and documented approved dependencies.

### Pods in CrashLoopBackOff after apparently successful deployment

**Cause:** Configuration was not ready when application started.  
**Resolution:** Startup probe, readiness probe, configuration preflight, Key Vault CSI validation, and rollout-status gate.

### Canary exposed provider payload incompatibility

**Cause:** One provider sent an older optional-field representation accepted by legacy code.  
**Resolution:** Paused canary, restored stable routing, added backward-compatible deserialization, provider-specific contract tests, and deprecation communication.

### Claims migration locked a large table

**Cause:** One transaction attempted schema change and backfill.  
**Resolution:** Expand-contract, batched update, online operations where supported, rehearsal, and lock monitoring.

### Pipeline reached 50 minutes

**Cause:** All deep tests ran on every PR.  
**Resolution:** Fast PR pipeline, full main build, nightly deep scan/regression, release compliance pipeline. PR median reduced to approximately 14 minutes.

### Configuration drift between QA and UAT

**Cause:** APIM and environment configuration were partly manual.  
**Resolution:** IaC-managed APIM routes, Helm values, App Configuration, Key Vault references, and drift detection.

### Rollback initially required rebuild

**Cause:** Previous stable image and release values were not preserved as a release unit.  
**Resolution:** Immutable tags, signed artifacts, release-manifest versioning, Helm rollback, and last-known-good retention.

---

# 13. Engineering Manager Execution Plan

## 13.1 Delivery organization

Peak program team: approximately 52 people.

| Workstream | Typical size |
|---|---:|
| Platform, cloud, and DevSecOps | 7 |
| FHIR and integration | 7 |
| Member and eligibility | 8 |
| Claims | 7 |
| Provider and prior authorization | 8 |
| Care management and Angular experience | 6 |
| AI and data | 5 |
| Shared QA, performance, security, program support | 4 |

The structure changed by phase. Data migration and hypercare staffing increased near cutover.

## 13.2 Operating cadence

- Two-week sprints
- Quarterly program increment planning
- Daily team stand-ups
- Scrum of Scrums three times per week during active integration
- Weekly architecture forum
- Weekly RAID review
- Bi-weekly security and privacy review
- Monthly steering committee
- Release readiness review before production

## 13.3 Definition of Ready

- Business outcome and user identified
- Acceptance criteria
- Dependencies
- API/event/data impact
- Security and privacy classification
- Test approach
- Observability requirement
- UX and accessibility requirement where relevant

## 13.4 Definition of Done

- Code reviewed and merged
- Tests passed
- Security gates passed
- API and event contract updated
- Telemetry and audit added
- Documentation and runbook updated
- Deployed to lower environment
- Product acceptance completed
- No unresolved critical vulnerability

## 13.5 Delivery metrics

### Delivery

- Sprint predictability
- Carryover percentage
- Dependency aging
- Release burndown
- Change-failure rate
- Lead time for change

### Quality

- Escaped defects
- Automation coverage
- Contract-test pass rate
- Vulnerability aging
- Performance SLO adherence

### Operations

- Availability
- Latency
- Error rate
- Mean time to detect and restore
- Dead-letter count
- Reconciliation exceptions

### Business

- Provider onboarding time
- Eligibility response time
- Prior authorization preparation/review time
- Care-manager preparation time
- Call-center handle time

## 13.6 Leadership and execution issues

### Inconsistent service implementation

**Problem:** Teams used different logging, error, health-check, API, and Helm patterns.  
**Action:** Created an engineering standards group, reference service template, reusable pipeline, and conformance checklist.  
**Outcome:** Faster onboarding, consistent observability, fewer deployment defects.

### Repeated architecture debates

**Problem:** Teams reopened decisions about FHIR ownership, messaging, and persistence.  
**Action:** Established Architecture Decision Records with context, options, trade-offs, owner, and review date.  
**Outcome:** Faster decisions and less design churn.

### Limited business SME availability

**Problem:** Claims and authorization rules were concentrated among busy SMEs.  
**Action:** Created office hours, scenario catalogs, decision logs, recorded walkthroughs, and BA proxies.  
**Outcome:** Reduced UAT rework and assumption-driven development.

### Cross-team blockers

**Problem:** Eligibility, claims, care, and AI depended on Member APIs.  
**Action:** Contract-first design, mocks, stubs, consumer tests, and dependency board with owners and dates.  
**Outcome:** Parallel team progress.

### FHIR ownership conflict

**Problem:** Member and Eligibility disputed Coverage ownership; multiple teams wanted custom Patient extensions.  
**Action:** Resource ownership matrix and FHIR governance board.  
**Outcome:** Stable mappings and clearer accountability.

### Legacy-team resistance

**Problem:** Legacy owners felt threatened and were reluctant to share undocumented behavior.  
**Action:** Positioned them as modernization partners, assigned adapter/runbook ownership, and included them in cutover decisions.  
**Outcome:** Better discovery and safer migration.

### Fixed-bid scope creep

**Problem:** Successful demos generated requests for dashboards, AI features, and workflow variants.  
**Action:** Change-control board, MVP criteria, value/risk/effort scoring, and transparent cost/schedule impact.  
**Outcome:** Baseline protected while valuable ideas entered later releases.

### AI overreach

**Problem:** AI team proposed six agents before core data was ready.  
**Action:** Prioritized care summary, prior authorization document summary, and operations summary based on value, data readiness, and risk.  
**Outcome:** Safer MVP and measurable adoption.

### Eligibility performance failure

**Problem:** p95 reached 4.1 seconds under load due to synchronous legacy calls.  
**Action:** Introduced active-coverage read model, short TTL caching, event synchronization, query optimization, and autoscaling.  
**Outcome:** p95 reduced to approximately 920 milliseconds for the common path in performance testing.

### Migration quality failure

**Problem:** Initial member load had duplicate and incomplete identifiers.  
**Action:** Data-quality gate, match rules, manual review queue, exception dashboard, and business ownership.  
**Outcome:** FHIR validation exceeded 99.3% for accepted records before cutover.

### QA involved too late

**Problem:** Defects found near sprint end created spillover.  
**Action:** Embedded QA in refinement, test-first acceptance, service virtualization, contract tests, and early performance scenarios.  
**Outcome:** Reduced late defect discovery.

### Support readiness gap

**Problem:** L2 support lacked AKS, Service Bus, FHIR, and AI Gateway skills.  
**Action:** Runbooks, shadow support, incident simulations, dashboards, and L1/L2/L3 matrix.  
**Outcome:** More issues resolved without engineering escalation during hypercare.

### Team burnout near UAT

**Problem:** Environment and defect work caused sustained late hours.  
**Action:** Stopped noncritical scope, prioritized defects, rotated coverage, protected weekends, and introduced release buffer.  
**Outcome:** Stabilized throughput and retained key team members.

### Leadership reporting overload

**Problem:** Leads spent too much time producing custom status reports.  
**Action:** Single program dashboard and audience-specific reporting cadence.  
**Outcome:** Better visibility with less administrative load.

### Late security findings

**Problem:** Over-permissioned identity, missing audit, and image vulnerability delayed UAT.  
**Action:** Security champions, security Definition of Done, CI gates, threat-model checkpoints, and exception expiry.  
**Outcome:** Security moved left and critical findings declined over subsequent releases.

## 13.7 Risk management

The RAID register contained:

- Risk or issue
- Business and technical impact
- Probability
- Owner
- Mitigation
- Contingency
- Trigger
- Due date
- Executive attention level

High risks were escalated early. A risk was not considered managed merely because it appeared in a spreadsheet.

---

# 14. Testing Strategy

## 14.1 Test pyramid

- Unit tests for business rules and mapping logic
- Component tests with isolated dependencies
- API and event contract tests
- Integration tests against test instances
- End-to-end tests for critical journeys
- Performance, resilience, security, and accessibility tests

## 14.2 Critical journeys

- Provider eligibility inquiry
- Claim status and EOB retrieval
- Prior authorization submission with documents
- Member profile and coverage view
- Provider search
- Care summary generation and review
- Consent-restricted FHIR access
- Partner X12 and FHIR exchange

## 14.3 Performance testing

Scenarios included:

- Normal, peak, burst, and soak tests
- Legacy timeout simulation
- Service Bus backlog
- Database failover
- Pod restart and node drain
- Large FHIR search
- AI rate and token-limit behavior

## 14.4 Resilience testing

- Retry and circuit-breaker behavior
- Dead-letter processing
- Idempotency
- Duplicate events
- Partial dependency failure
- Region or zone failure exercises
- Backup and restore rehearsal

---

# 15. Operations, SRE, DR, and Hypercare

## 15.1 SLOs and alerting

Alerts focused on user and business impact, not only infrastructure utilization.

Examples:

- Eligibility p95 latency
- Claim inquiry success rate
- Prior authorization queue age
- FHIR write failures
- Service Bus dead letters
- AI tool-call and citation failures
- Data synchronization lag

## 15.2 Disaster recovery

Tier-1 services targeted:

- RTO: 60 minutes
- RPO: 15 minutes

Patterns:

- Zone-redundant deployment where supported
- Geo-redundant backups
- Secondary regional deployment for selected stateless services
- Infrastructure recreated through IaC
- Tested DNS/routing and credential procedures
- Quarterly tabletop exercise and semiannual technical failover rehearsal

## 15.3 Hypercare

First major production wave used 30 days of intensive hypercare, followed by up to 90 days of enhanced monitoring for critical migration domains.

War-room roles:

- Incident commander
- Domain technical lead
- Business operations lead
- Data reconciliation lead
- Security representative
- Communications lead

---

# 16. Outcomes to Present Carefully

Because this is a portfolio case study, frame outcomes as **target outcomes**, **pilot results**, or **expected measurable outcomes**, unless you have actually delivered them.

| KPI | Baseline | Target/pilot result |
|---|---:|---:|
| Eligibility p95 | 8.6 sec peak | 0.92 sec common path in performance test |
| Provider onboarding | 8 to 12 weeks | Target 2 to 3 weeks |
| Deployment duration | 12 to 16 hours | Target under 90 minutes including validation |
| Release frequency | Monthly | Weekly release train |
| MTTR | 4.5 hours | Target below 90 minutes for common incidents |
| Care-manager preparation | 15 to 20 min | Pilot target 7 to 10 min |
| Prior-auth document preparation | Highly manual | Target 35% to 45% effort reduction |
| FHIR accepted-record validation | Inconsistent | Above 99.3% before migration cutover |

---

# 17. Resume and Interview Narrative

## 17.1 Resume project entry

**CareBridge FHIR Modernization Program | Lead Solution Architect / Engineering Manager Portfolio Case Study**

- Designed an Azure-based FHIR modernization program for a representative large US healthcare payer serving 15.2 million members, migrating an on-premises .NET/WCF and batch integration estate to domain-aligned .NET 8 microservices, Angular portals, Azure API Management, Azure Health Data Services, Service Bus, and AKS.
- Defined business-domain decomposition, FHIR R4 canonical architecture, legacy coexistence, data migration, Zero Trust security, DevSecOps, disaster recovery, and AI architecture using RAG, governed MCP tools, and human-reviewed agents.
- Built a 24-month execution and fixed-bid plan for a peak 52-person cross-functional team, including delivery governance, risk pricing, release strategy, data-quality gates, production readiness, and measurable business and operational outcomes.

## 17.2 Two-minute interview introduction

> CareBridge is a representative modernization program for a large US payer and care-services organization supporting approximately 15.2 million members. The legacy platform was an on-premises integration gateway built over many years using .NET Framework, WCF, SQL Server, Oracle, HL7, X12, SOAP, SFTP, and batch ETL. It supported member, eligibility, claims inquiry, provider, prior authorization, care-management, pharmacy, and clinical exchange workflows, but its FHIR implementation was only a thin facade and the organization had fragmented data, slow partner onboarding, high deployment risk, and limited AI readiness.
>
> I approached the program first as a Solution Architect and then from an Engineering Manager execution perspective. We performed an eight-week assessment, decomposed the platform into business domains, positioned FHIR R4 as the canonical healthcare exchange model, and designed an Azure target architecture using .NET 8, Angular, AKS, API Management, Azure Health Data Services, Azure SQL, Cosmos DB selectively, Service Bus, Data Lake, and private networking. We used a Strangler Fig migration so critical healthcare operations continued during modernization.
>
> For AI, we introduced a governed platform with an AI Gateway, permission-aware RAG, MCP tools, and human-reviewed agents for care summaries and prior authorization document analysis. For execution, I organized cross-functional teams around domains, established architecture and FHIR governance, standardized DevSecOps, managed fixed-bid scope and dependencies, and drove production readiness through canary deployment, migration reconciliation, security gates, and support enablement.

---

# 18. Interview Questions and Model Answers

## 18.1 Discovery and architecture

### Q1. Why did you not start directly with Azure architecture?

**Answer:** Because cloud service selection without understanding business capabilities, transaction volumes, dependencies, data quality, security obligations, and operational pain points would be guesswork. We first built a capability map, application inventory, interface catalog, runtime profile, data-quality report, FHIR maturity score, and cloud-readiness assessment. That evidence drove the target architecture and migration order.

### Q2. How did you discover undocumented dependencies?

**Answer:** We combined workshops with runtime evidence. We reviewed logs, firewall flows, database connections, service endpoints, batch schedules, job-control dependencies, incident tickets, and source code. We then validated the dependency map with application owners. This was especially important because some critical dependencies existed only in stored procedures or overnight file jobs.

### Q3. How did you decide what to migrate, retain, or retire?

**Answer:** Each application was scored on business criticality, technical health, compliance risk, change frequency, operating cost, dependency complexity, and strategic fit. Low-value duplicated applications were retired. Stable core engines such as claims adjudication were retained initially and wrapped through adapters. High-change digital and interoperability capabilities were refactored.

### Q4. Why microservices instead of a modular monolith?

**Answer:** Several domains had clear ownership, different scaling patterns, and independent release needs. Eligibility peaked much higher than care-management workflows, while prior authorization had document and workflow complexity. We still avoided excessive decomposition. We began with eight core domains and five supporting domains, which balanced autonomy with operational manageability.

### Q5. How did you prevent a distributed monolith?

**Answer:** Each domain owned its data and pipeline. Services used versioned APIs and events rather than shared tables. We used contract tests, local read models, dependency dashboards, and asynchronous integration. We also limited shared libraries so business logic did not become centrally coupled.

## 18.2 Estimation and fixed bid

### Q6. When did you estimate the fixed bid?

**Answer:** We produced a rough-order estimate during assessment, but the defendable fixed-bid baseline came after the high-level solution blueprint, domain decomposition, migration strategy, nonfunctional requirements, and interface complexity were understood. Estimating before those inputs would have created unacceptable commercial risk.

### Q7. How did you estimate data migration?

**Answer:** We estimated profiling, mapping, cleansing rules, tooling, initial loads, delta synchronization, reconciliation, exception handling, business validation, cutover rehearsals, and hypercare separately. Record count alone was not enough. Identity ambiguity, financial reconciliation, historical retention, and source-system availability were major drivers.

### Q8. How did you handle contingency?

**Answer:** We used explicit risk-based contingency rather than uniformly adding a percentage to every task. Claims migration, member matching, X12 partner certification, private networking, and AI document volume carried higher uncertainty. The final program contingency was approximately USD 850,000, about 7.8% of the pre-contingency baseline.

### Q9. How did you protect a fixed bid from scope creep?

**Answer:** We baselined assumptions, exclusions, volumes, interfaces, environments, and acceptance criteria. New requests were scored by regulatory necessity, business value, delivery risk, cost, and schedule impact. Mandatory changes entered formal change control; lower-priority enhancements moved to the roadmap.

## 18.3 Azure and platform choices

### Q10. Why AKS instead of App Service for everything?

**Answer:** Core services required independent scaling, canary release patterns, worker processes, standardized sidecars and policies, and more than 20 deployable components. AKS made sense for that platform. We did not force all workloads onto AKS; small APIs and event handlers could use App Service or Functions where simpler operations were more valuable.

### Q11. Why both SQL and Cosmos DB?

**Answer:** Azure SQL was the default for transactional workflows requiring ACID consistency and relational integrity. Cosmos DB was used only for flexible documents and selected high-scale read models. Polyglot persistence was driven by access patterns, not fashion.

### Q12. Why Service Bus and Event Grid?

**Answer:** Service Bus handled reliable business commands and workflow events requiring retries, dead-lettering, and controlled processing. Event Grid handled lightweight broadcast and Azure resource notifications. Treating them as interchangeable would have weakened semantics and operational behavior.

### Q13. Why not build your own FHIR server?

**Answer:** Building a production-grade FHIR server adds conformance, search, security, audit, operations, scaling, and upgrade responsibilities that were not strategic differentiators. A managed FHIR service shortened time to value. We invested engineering effort in canonical governance, mappings, workflow, consent, partner experience, and data quality.

## 18.4 FHIR deep dive

### Q14. Is FHIR your system of record?

**Answer:** Not universally. Domain services remained systems of record for their transactional responsibilities. FHIR was the enterprise exchange and canonical healthcare representation. For selected normalized resources the managed FHIR store was authoritative for exchange, but it did not replace benefit rules, claims adjudication, or workflow databases.

### Q15. Who owns Patient and Coverage?

**Answer:** Member owns Patient and RelatedPerson. Eligibility owns Coverage and plan-related exchange representations. Ownership includes mapping, validation, API behavior, event publication, and data-quality accountability.

### Q16. How did you handle custom extensions?

**Answer:** Through a governance process. Teams first demonstrated that standard elements or approved implementation guides were insufficient. The FHIR board reviewed semantics, privacy, search implications, naming, versioning, and backward compatibility. Uncontrolled extensions were rejected.

### Q17. How did you handle one person with multiple identifiers?

**Answer:** The Member domain maintained an enterprise identifier cross-reference. Deterministic matching used stable member and enrollment attributes. Probabilistic rules handled demographic variation. Ambiguous cases entered manual review. Source identifiers were retained in the FHIR Patient resource for traceability.

### Q18. How did you ensure terminology consistency?

**Answer:** We governed code systems and value sets, tracked versions and effective dates, validated inbound codes, mapped local codes, and created exception workflows. ICD-10-CM, CPT/HCPCS, SNOMED CT, LOINC, and RxNorm were used according to their semantic purpose.

### Q19. Why expose business APIs when FHIR already provides APIs?

**Answer:** FHIR is ideal for standardized healthcare exchange, but task-oriented portals often require aggregation and optimized contracts. A provider dashboard should not make many independent browser calls and reproduce business logic. Business APIs offered stable, efficient experiences while FHIR remained the canonical exchange model.

## 18.5 Migration

### Q20. Why not a big-bang migration?

**Answer:** Eligibility, claims, and authorization are operationally critical. A big bang would have combined software, data, integration, partner, and process risk into one event. Strangler migration reduced blast radius and allowed domain-level validation and rollback.

### Q21. How did new services read data still in legacy systems?

**Answer:** Through adapters in an anti-corruption layer. The new domain used canonical contracts while the adapter handled legacy SOAP, database, file, and code translations. This prevented legacy concepts from leaking into the target architecture.

### Q22. How did you synchronize old and new systems?

**Answer:** Initial load established the baseline. Change-data capture, source events, or scheduled deltas updated the new domain. Updates were idempotent and reconciled. Bidirectional sync was used only where unavoidable and was explicitly temporary because it increases conflict complexity.

### Q23. How did you validate claims migration?

**Answer:** We checked record counts, status distribution, financial aggregates, sample claims by product and state, denial-code mapping, date ranges, and source-to-target traceability. Recent claims were migrated to the new inquiry store; older claims remained archived behind an adapter.

### Q24. What was your rollback plan?

**Answer:** For stateless APIs, route traffic back to the last stable service or legacy adapter. For data changes, use backward-compatible schema patterns and preserve old processing until reconciliation completes. We did not call a deployment reversible if its data mutation could not be safely handled.

## 18.6 AI, RAG, MCP, and agents

### Q25. Why RAG instead of fine-tuning first?

**Answer:** Most required knowledge was current, private, and source-specific: member records, policies, claims, notes, and authorization documents. RAG provided fresh, permission-aware context and citations. Fine-tuning would not replace retrieval and would create additional governance and refresh complexity.

### Q26. Describe the care-summary implementation.

**Answer:** The portal called the AI Gateway. After assignment and PHI authorization, the orchestrator called FHIR, claims, pharmacy, and care tools, then retrieved relevant notes through AI Search. It assembled a controlled prompt, generated a structured summary, checked it for unsupported or decision-making language, returned citations, and recorded the user's accept/edit/reject action.

### Q27. What does MCP add?

**Answer:** MCP provides a standardized tool interface between agents and approved enterprise capabilities. Instead of embedding custom connectors in every agent, we exposed curated tools such as get_claim_status and get_care_plan. APIM enforced identity, authorization, schema, rate, and observability policies. MCP did not bypass domain APIs.

### Q28. How did you secure MCP tools?

**Answer:** Private endpoints, managed identity, tool-level scopes, read-only defaults, schema validation, allow-listed tools, rate limits, execution budgets, and complete call logging. The agent never received broad database access.

### Q29. Why use multiple agents?

**Answer:** Only where separate responsibilities improved control and observability. In prior authorization, extraction, policy retrieval, completeness checking, and summary validation had distinct tools and evaluation criteria. We avoided agents for simple deterministic workflows.

### Q30. How did you control hallucinations?

**Answer:** Permission-aware retrieval, trusted-source filters, structured outputs, citations, low-temperature settings where appropriate, explicit instruction not to infer missing facts, post-generation checks, human review, and quality sampling. High-risk autonomous decisions were prohibited.

### Q31. How did you calculate AI cost?

**Answer:** By use case: request volume, weighted input/output tokens, model route, embeddings, AI Search capacity, document pages, orchestration compute, cache, storage, and telemetry. We tracked cost per accepted summary or completed case, not only total tokens.

### Q32. How did you reduce AI cost?

**Answer:** Small models for routing and classification, cache invalidated by source changes, metadata filtering, top-k limits, page selection, batch embeddings, token caps, and no LLM call when a deterministic API could answer the question.

### Q33. Can the agent approve prior authorization?

**Answer:** No. It extracts, retrieves policy, checks completeness, summarizes evidence, and highlights missing information. An authorized human reviewer makes the coverage decision.

## 18.7 Security and compliance

### Q34. Does using Azure make the platform HIPAA compliant?

**Answer:** No. Azure can provide eligible services, contractual and control capabilities, but the organization remains responsible for configuration, access, application logic, operations, risk analysis, training, evidence, and incident procedures.

### Q35. How did you enforce provider access to a member?

**Answer:** APIM first validated the token. The domain service checked provider role and organization. A relationship or authorized-treatment check and consent/minimum-necessary policy were applied before data was retrieved. The access and result were audited.

### Q36. How were secrets managed?

**Answer:** Key Vault and managed identities. No secrets in repositories, images, Helm values, or ordinary pipeline variables. Partner certificates and any unavoidable client credentials had ownership, rotation, expiry alerting, and audit.

### Q37. How did you protect PHI in logs?

**Answer:** Structured logging used identifiers or tokens instead of names and clinical text. Payload logging was disabled by default. Sensitive diagnostic access required approval. Redaction was applied before central ingestion, and retention was defined by log category.

### Q38. How did you secure AI prompts containing PHI?

**Answer:** Only approved use cases could send PHI, and calls remained inside the governed Azure architecture. Retrieval was authorization-aware; model calls went through the AI Gateway; prompts, sources, and responses had controlled audit; and broad prompt logging was restricted to appropriate secured stores.

## 18.8 DevOps and operations

### Q39. What happened when a canary failed?

**Answer:** Promotion stopped automatically or by release owner. Weighted routing returned to the stable version. We preserved canary telemetry and correlation IDs, diagnosed the contract incompatibility, added backward-compatible handling and consumer tests, and repeated the canary only after lower-environment validation.

### Q40. What is the difference between deployment success and release success?

**Answer:** Deployment success means artifacts reached the platform. Release success means health checks, business transactions, error rate, latency, data integrity, audit, and user acceptance remain within thresholds. Our pipeline checked both.

### Q41. How did you handle database changes safely?

**Answer:** Expand and contract, additive changes first, application compatibility across versions, batched backfill, production-scale rehearsal, lock measurement, and delayed cleanup. Destructive changes occurred only after all consumers migrated.

### Q42. How did you reduce pipeline time without weakening controls?

**Answer:** We separated fast PR checks from full main, nightly, and release validation. Critical secret, build, test, and high-severity security gates remained in PR. Long-running regression and deep scans moved to appropriate stages.

### Q43. What operational dashboards did you use?

**Answer:** User-facing SLOs such as eligibility latency and success, claim inquiry success, PA queue age, FHIR failure, synchronization lag, dead letters, dependency availability, deployment version, and AI quality/cost. CPU alone was not considered sufficient.

### Q44. How did you prepare L2 support?

**Answer:** Runbooks, topology and dependency maps, dashboards, known-error catalog, incident simulations, shadow rotation, escalation matrix, and hypercare pairing with engineering.

## 18.9 Engineering management and leadership

### Q45. How did you organize the teams?

**Answer:** Around domains and platform responsibilities. Member and Eligibility, Claims, Provider/Prior Authorization, Care Experience, FHIR/Integration, Platform/DevSecOps, and AI/Data had clear ownership. Shared QA, security, and architecture were embedded through champions and governance rather than acting only as end-stage gates.

### Q46. How did you manage cross-team dependencies?

**Answer:** Contract-first design, dependency board, named owner and target date, mocks, consumer tests, and escalation based on aging and critical path. The Scrum of Scrums focused on dependencies and risks rather than repeating team status.

### Q47. How did you deal with an underperforming engineer?

**Answer:** I would first separate skill, clarity, capacity, and behavior issues. I would give specific feedback, agree on measurable short-term objectives, provide mentoring or pairing, remove ambiguity, and review progress frequently. If performance still did not improve, I would follow formal performance-management policy while protecting the team and delivery.

### Q48. How did you handle legacy-team resistance?

**Answer:** I avoided language that blamed people for legacy constraints. I involved legacy owners in discovery, adapter design, runbooks, cutover, and risk decisions. Their knowledge became part of the solution, which improved trust and reduced migration surprises.

### Q49. How did you handle conflict between architects and delivery teams?

**Answer:** I brought the discussion back to requirements, measurable trade-offs, and decision rights. For material decisions, we used an ADR. For reversible decisions, the team could experiment within guardrails. For irreversible or cross-domain decisions, architecture governance made the call with a documented rationale.

### Q50. How did you prevent burnout?

**Answer:** Realistic capacity planning, no hidden overtime assumption, release buffers, support rotation, defect prioritization, removal of low-value scope, and active monitoring of workload. During critical releases, I protected weekends except for genuine production needs and ensured recovery time.

### Q51. How did you communicate bad news to executives?

**Answer:** Early, factually, and with options. I explained impact, root cause known or unknown, immediate containment, decision needed, recovery plan, and next update time. I avoided presenting a red issue without ownership or a mitigation path.

### Q52. What did you do when security blocked a release?

**Answer:** Critical issues remained blocking. We triaged severity with Security, assigned owners, communicated impact, and fixed the gaps. Lower-risk exceptions required documented compensating controls, an accountable approver, and an expiry date. Afterward, we moved those checks earlier into CI and Definition of Done.

### Q53. How did you measure team success?

**Answer:** A balanced scorecard: delivery predictability, lead time, quality, security, reliability, business outcomes, and team health. Velocity alone could be gamed and did not prove value.

### Q54. What was your biggest leadership lesson?

**Answer:** Modernization succeeds when legacy, business, security, operations, and new engineering teams share ownership. The architecture diagram is necessary, but clarity of responsibility, decision-making, and incremental risk reduction determines execution success.

### Q55. What would you do differently?

**Answer:** Involve production support, security, and data governance more deeply from sprint zero; establish data-quality ownership earlier; and create contract-test infrastructure before the first cross-domain integrations. Those changes would reduce late UAT and readiness findings.

## 18.10 Scenario questions

### Q56. Eligibility latency suddenly doubles after a release. What do you do?

**Answer:** Stop promotion or route to stable version if thresholds breach. Compare canary and baseline by correlation ID. Check APIM latency, pod saturation, cache hit ratio, database query time, legacy dependency latency, and Service Bus lag. Protect users first, then diagnose. If the new path is responsible, roll back and preserve telemetry for root cause.

### Q57. Service Bus dead-letter queue grows continuously. How do you respond?

**Answer:** Alert on queue age and count, stop indiscriminate retries, inspect reason codes, identify poison messages or schema mismatch, and decide whether to correct and replay or quarantine. Ensure processing is idempotent before replay. Fix the producer/consumer contract and add a regression test.

### Q58. A business stakeholder asks the AI agent to automate denials to save cost. What do you do?

**Answer:** Reject direct autonomous denial because of clinical, regulatory, fairness, and accountability risk. Offer an assistive design that checks completeness, retrieves policy, summarizes evidence, and routes to an authorized reviewer. Escalate the use case through AI governance and legal/compliance review.

### Q59. A partner cannot migrate to the new API version on time. What do you do?

**Answer:** Assess volume and risk, maintain the supported version through APIM for a time-bound window, add telemetry, agree on a migration date, and avoid breaking all partners. Use a compatibility adapter only if the cost and risk are justified. Record the exception and retirement plan.

### Q60. A production migration has 0.7% unmatched member records. Do you proceed?

**Answer:** It depends on predefined thresholds and affected use cases, not intuition. If unmatched records could cause incorrect eligibility or PHI association, they are blocking. Isolate exceptions, assess member and financial impact, correct match rules, rerun reconciliation, and obtain business/data-owner approval. Safety is more important than schedule.

---

# 19. Final Memorization Sheet

## Architecture

```text
Front Door/WAF
 -> APIM
 -> Angular and partner clients
 -> .NET domain microservices on AKS
 -> FHIR + domain stores
 -> Service Bus/Event Grid
 -> legacy adapters over ExpressRoute
 -> AI/RAG/MCP/agents
 -> Entra, Key Vault, Monitor, Sentinel
```

## Core domains

```text
Member
Eligibility
Claims
Provider
Prior Authorization
Care Management
Pharmacy
Clinical Exchange
```

## Key patterns

```text
DDD bounded contexts
Database per domain
Strangler Fig migration
Anti-corruption layer
Contract-first APIs
Event-driven integration
FHIR canonical model
RAG before generation
Curated MCP tools
Human-in-the-loop AI
Zero Trust
DevSecOps
Canary and blue-green release
```

## Key numbers

```text
15.2M members
940K providers/facilities
510M historical claims
4.2M claims/month
9.5M eligibility transactions/month
420 TPS peak eligibility, 700 TPS burst target
315K prior authorizations/month
25 applications
220 interfaces
120 VMs
52-person peak team
24-month implementation
USD 11.8M fixed-bid baseline
```

## Most important interview message

> I did not treat modernization as a technology replacement. I treated it as a controlled business transformation involving capability ownership, data quality, interoperability, hybrid migration, healthcare security, operational resilience, AI governance, and cross-functional execution.

---

# 20. Personal Credibility Checklist

Before using the project in an interview, make sure you can explain without reading:

- The business problem and client profile
- Existing architecture and why it was failing
- Assessment approach and outputs
- Fixed-bid estimation assumptions
- Target architecture data flow
- Why each Azure service was chosen
- Domain and FHIR resource ownership
- One detailed eligibility flow
- One detailed prior authorization flow
- One detailed AI agent flow
- Migration and rollback strategy
- Security authorization flow
- CI/CD pipeline and two real incidents
- Team structure and three leadership challenges
- Risks, metrics, and what you would do differently

If asked whether every number is from a real confidential client, answer truthfully:

> This is a representative portfolio case study built from realistic enterprise healthcare patterns. The architecture, estimates, and execution decisions are designed to demonstrate how I would lead such a modernization program.
