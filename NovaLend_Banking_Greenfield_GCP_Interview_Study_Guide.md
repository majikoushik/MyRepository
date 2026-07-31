# NovaLend Digital Business Lending Platform

## Greenfield GCP Architecture and Engineering Manager Interview Study Guide

**Prepared for:** Koushik Chandra Maji  
**Target roles:** Engineering Manager, Senior Engineering Manager, Solution Architect, Digital Banking Architect  
**Project type:** Greenfield banking product and platform implementation  
**Primary domain:** US banking, small-business lending, digital account onboarding, credit decisioning, loan origination, servicing integration, fraud and AML  
**Technology stack:** Google Cloud, .NET 8, ASP.NET Core, React, TypeScript, Google Kubernetes Engine, Apigee, Pub/Sub, Spanner, Cloud SQL, BigQuery, Dataflow, Vertex AI, Document AI, AML AI, AlloyDB/Redis where appropriate, DevSecOps

---

> **Portfolio disclosure:** NovaLend is a representative greenfield banking case study created for interview preparation. The institution, numbers, costs, incidents, schedules, and outcomes are realistic and internally consistent planning assumptions. Do not represent this as confidential work for a named bank unless that is factually true. Present it as an anonymized or representative program that demonstrates how you would architect and lead the implementation.

---

# 1. Executive Summary

## 1.1 Project name

**NovaLend: AI-Enabled Digital Small-Business Lending and Credit Decisioning Platform**

Resume-friendly title:

**Architected and led a greenfield cloud-native digital lending platform on Google Cloud using .NET, React, GKE, Spanner, BigQuery, Document AI, Vertex AI, and governed agentic AI.**

## 1.2 Representative client

A top-25 US regional bank with:

- USD 125 billion in assets
- 4.9 million retail customers
- 310,000 small-business customers
- 31,000 mid-market commercial customers
- 410 branches across 11 states
- Existing deposit, card, mortgage, and commercial-lending businesses
- Strong branch-originated lending but limited end-to-end digital small-business lending

## 1.3 Why this is greenfield

NovaLend created a **new digital small-business lending product line and origination platform**. The bank did not have an existing end-to-end digital lending application to modernize.

The following were designed and built from scratch:

- React applicant portal
- Relationship-manager and underwriter workbench
- Digital application and co-applicant workflow
- Business identity and beneficial-owner workflow
- Document collection and extraction
- Cash-flow and bank-statement analysis
- Credit-policy decision engine
- ML-assisted risk scoring
- Fraud and synthetic-identity checks
- Offer generation and e-signing
- Loan booking orchestration
- AI underwriter copilot
- Cloud-native operating, security, and DevSecOps model

Existing enterprise systems were integrated but not replaced:

- Core deposit system
- Customer master
- Existing loan servicing system
- General ledger
- Enterprise KYC/OFAC providers
- Credit bureaus
- E-signature provider
- ACH funding platform
- Enterprise document archive

Interview answer:

> NovaLend was greenfield because the bank was launching a new digital small-business lending capability rather than replacing an existing digital platform. We designed the product, workflows, cloud architecture, data model, risk controls, AI capabilities, and operating model from scratch, while integrating with existing systems of record such as core deposits, customer master, servicing, and general ledger.

## 1.4 Business problem

The bank originated small-business loans mainly through branches and relationship managers. A typical application required:

- Multiple branch visits or email exchanges
- Manual entry of business and owner details
- PDF bank statements and tax documents
- Repeated document follow-up
- Manual cash-flow calculations
- Separate credit-bureau and KYC screens
- Email-based underwriter collaboration
- Manual offer-letter preparation
- Manual booking into loan servicing

Baseline customer journey:

```text
Initial inquiry
 -> relationship-manager call
 -> emailed application/PDF forms
 -> document collection
 -> manual spreading
 -> KYC and fraud checks
 -> underwriting
 -> committee approval when required
 -> offer generation
 -> e-signature
 -> booking and funding
```

Average time from complete application to decision was 7.8 business days for lower-risk loans and 14 to 21 days for complex applications. Approximately 42% of started applications were abandoned before completion.

## 1.5 Product vision

Build a secure digital platform that allows eligible small businesses to:

- Apply online in 20 to 30 minutes
- Save and resume an application
- Verify business and beneficial owners
- Connect bank accounts or upload documents
- Receive real-time validation and document feedback
- Obtain straight-through or assisted credit decisions
- Review personalized offers
- Complete e-signature
- Receive approved funds rapidly

For internal users, NovaLend provides:

- Relationship-manager pipeline view
- Underwriter workbench
- Fraud and identity review
- Credit-policy exception routing
- Approval committee workflow
- Offer and condition management
- Booking and funding orchestration
- Portfolio and operational analytics

## 1.6 Products in scope

MVP products:

1. Unsecured business term loan, USD 10,000 to USD 250,000
2. Business line of credit, USD 10,000 to USD 150,000
3. Equipment loan, USD 25,000 to USD 500,000

Later roadmap:

1. SBA-supported products through specialized workflow
2. Commercial cards
3. Merchant cash-flow based offers
4. Secured working-capital lines
5. Relationship-based preapproved offers

## 1.7 Consistent project scale

| Measure | Planning assumption |
|---|---:|
| Existing small-business customers | 310,000 |
| Year-1 applications | 180,000 |
| Year-2 applications | 420,000 |
| Concurrent application users at peak | 6,500 |
| Peak API load | 1,400 requests/second |
| Documents per application | 12 average, 28 p95 |
| Document pages per application | 74 average |
| Year-1 document pages | Approximately 13.3 million |
| Straight-through decision target | 35% of eligible lower-complexity applications |
| Assisted decision target | 50% |
| Manual/specialty review | 15% |
| Relationship managers | 1,250 |
| Underwriters and credit analysts | 460 |
| Fraud/KYC reviewers | 190 |
| Operations and booking users | 280 |
| Peak delivery team | 66 people |
| Program duration | 24 months plus 90-day enhanced support |
| Fixed-bid implementation baseline | USD 17.9 million |
| Target availability | 99.95% applicant portal and decision APIs |
| Decision SLA | Under 90 seconds for straight-through eligible cases after all data is available |

## 1.8 Business targets

| KPI | Baseline | Target |
|---|---:|---:|
| Application abandonment | 42% | Below 25% |
| Time to decision, simple case | 7.8 business days | Under 15 minutes when straight-through eligible |
| Time to decision, assisted case | 7.8 business days | Under 2 business days |
| Manual data-entry effort | 100% baseline | 55% reduction |
| Document follow-up cycles | 3.1 average | Below 1.5 |
| Cost per booked loan | Baseline indexed to 100 | 30% reduction target |
| Booking errors | 2.4% | Below 0.5% |
| Underwriter case preparation | 45 to 70 minutes | 20 to 30 minutes |

## 1.9 My representative role

**Lead Solution Architect and Engineering Manager for NovaLend**

Responsibilities:

- Defined product and domain architecture
- Led GCP service selection and nonfunctional design
- Established credit-decisioning, fraud, KYC, explainability, and human-review controls
- Led fixed-bid estimation and delivery planning
- Organized teams around domains and product journeys
- Governed .NET and React engineering standards
- Managed integrations with bureaus, KYC, servicing, e-signature, and core systems
- Established AI/ML governance and underwriter copilot architecture
- Led security, DevSecOps, performance, rollout, and production readiness
- Managed executive stakeholders, scope, risks, vendor dependencies, and team health

---

# 2. Why This Is a Strong Banking Interview Case Study

## 2.1 Technologies and skills demonstrated

- Greenfield product discovery
- Digital customer onboarding
- Small-business lending domain
- Credit underwriting and policy design
- Fraud and synthetic-identity controls
- KYC, beneficial ownership, OFAC, and AML integration
- Cloud-native .NET architecture
- React micro-frontend or modular SPA design
- Event-driven workflows
- Document processing
- Data and ML platform
- Generative and agentic AI
- Model-risk governance
- Financial reconciliation
- Engineering management and fixed-bid execution

## 2.2 Difference from SentinelPay

| Dimension | SentinelPay | NovaLend |
|---|---|---|
| Project type | Brownfield payments modernization | Greenfield digital lending platform |
| Cloud | AWS | Google Cloud |
| Backend | Spring Boot | .NET 8 / ASP.NET Core |
| Frontend | React | React |
| Main focus | Payments, FedNow, financial integrity | Lending, underwriting, onboarding, credit decisioning |
| Primary data | Payment events | Applications, owners, cash flow, documents, credit features |
| AI focus | Fraud graph and investigator copilot | Credit-assist models, Document AI, AML AI, underwriter copilot |
| Main risk | Duplicate/failed financial movement | Fair, explainable, compliant credit decision and fraud prevention |

## 2.3 Why GCP is credible

Google Cloud positions its financial-services offerings around banking customer engagement, operational automation, risk management, secure data platforms, and enterprise AI. citeturn22search214turn22search215

GCP offers strong services aligned to this project:

- GKE for containerized .NET domain services
- Apigee for governed APIs
- Pub/Sub for events
- Spanner for scalable transactional state
- BigQuery for analytical and feature data
- Dataflow for pipelines
- Document AI for extraction
- Vertex AI for ML and Gemini models
- AML AI for explainable customer AML-risk scoring
- Confidential Computing for selected data-in-use protections

Google Cloud's AML AI produces customer risk scores and explainability, uses customer-provided banking and investigation data, and is designed to support model-governance needs. citeturn22search196turn22search197

---

# 3. Discovery, Product Design, and Business Requirements

## 3.1 Discovery phase

Duration: 10 weeks

### Weeks 1 to 2: Customer and product discovery

- Applicant interviews
- Relationship-manager shadowing
- Underwriter workshops
- Abandonment-funnel analysis
- Product eligibility and pricing review
- Competitor-journey review

### Weeks 3 to 4: Credit and risk discovery

- Credit policy catalog
- Existing scorecard review
- Fraud typology workshop
- KYC and beneficial-owner workflow
- Adverse-action and explanation requirements
- Model-risk and compliance expectations

### Weeks 5 to 6: Integration discovery

- Core customer/account APIs
- Credit bureaus
- Business verification
- Identity vendors
- Tax and bank-statement data providers
- E-signature
- Loan servicing
- General ledger and funding

### Weeks 7 to 8: Architecture and nonfunctional discovery

- Data sensitivity
- Performance and availability
- DR
- Security boundaries
- Audit and retention
- Cloud landing zone
- CI/CD and support operating model

### Weeks 9 to 10: MVP, roadmap, estimate

- Product scope
- Domain map
- High-level architecture
- Vendor decisions
- Delivery waves
- Fixed-bid estimate
- RAID register

## 3.2 Personas

### Applicant/business owner

Needs:

- Simple application
- Clear document requirements
- Transparent status
- Fast decision
- Secure data handling

### Relationship manager

Needs:

- Pipeline
- Customer context
- Application assistance
- Visibility into blockers
- Offer comparison

### Underwriter

Needs:

- Complete case package
- Cash-flow analysis
- Credit-bureau summary
- Policy exceptions
- Explainable recommendations
- Approval workflow

### Fraud/KYC analyst

Needs:

- Identity evidence
- Device and session signals
- Business verification
- Ownership relationships
- Clear reason codes

### Credit approver

Needs:

- Decision summary
- Exceptions
- exposure and concentration
- Approval history
- Conditions

### Booking operations

Needs:

- Approved terms
- Signed documents
- Funding instruction
- Servicing-booking confirmation
- Reconciliation

## 3.3 Customer journey

```text
Discover product
 -> eligibility pre-check
 -> account/login
 -> business information
 -> beneficial owners and guarantors
 -> financial data connection/upload
 -> document verification
 -> fraud/KYC checks
 -> credit decision
 -> conditional review if needed
 -> offer selection
 -> e-signature
 -> booking and funding
 -> servicing handoff
```

## 3.4 Functional requirements

### Application

- Save/resume
- Multi-owner collaboration
- Applicant and guarantor invitation
- Dynamic forms
- Product-specific questions
- Validation and completeness score

### Identity and business verification

- Customer identity
- Business registration
- EIN verification
- beneficial-owner capture
- OFAC/KYC screening
- document authenticity
- device and session risk

### Financial-data acquisition

- Account aggregation with consent
- Bank-statement upload
- Tax-document upload
- Accounting-platform integration in later phase
- Existing bank relationship data

### Credit decisioning

- Policy eligibility
- Affordability/cash flow
- bureau score and tradelines
- exposure and concentration
- fraud/KYC outcome
- model score
- exception workflow
- pricing and terms

### Closing and booking

- Conditions
- e-signature
- disbursement account
- servicing booking
- GL/funding confirmation
- customer notification

## 3.5 Nonfunctional requirements

| Requirement | Target |
|---|---|
| Portal availability | 99.95% |
| Internal workbench availability | 99.9% |
| Straight-through decision | p95 under 90 seconds after data complete |
| Page response | p95 under 2 seconds for standard portal interactions |
| Peak API load | 1,400 RPS |
| Document intake | 250 pages/second burst |
| RTO | 60 minutes for origination, 4 hours for analytics |
| RPO | 15 minutes for application state; near-zero acknowledged event loss |
| Audit | Every decision, rule, model, document, override, and approval traceable |
| Security | Encryption, least privilege, strong identity, private service access |
| Accessibility | WCAG-aligned customer and employee experiences |

---

# 4. Product Scope and Delivery Roadmap

## 4.1 MVP

- Unsecured term loan
- Line of credit
- Existing and new-to-bank applicants
- Up to four beneficial owners
- Bank-statement and tax-document extraction
- Credit-bureau integration
- KYC, OFAC, and fraud decisioning
- Rule-based decision plus ML recommendation
- Human approval for exceptions
- Offer, e-sign, booking, and funding

## 4.2 Out of scope for MVP

- Fully autonomous approval for every segment
- Complex commercial real estate
- Syndicated lending
- International businesses
- Cryptocurrency-based assets
- Full loan servicing replacement
- Autonomous adverse-action generation without reviewed reason mapping

## 4.3 Release roadmap

### Release 0: Foundation, months 1 to 4

- Landing zone
- GKE, Apigee, Pub/Sub, Spanner foundation
- Identity
- CI/CD
- Audit and observability
- Design system

### Release 1: Digital application, months 3 to 8

- Applicant portal
- Application service
- owner/guarantor workflow
- document intake
- status tracking

### Release 2: Decisioning MVP, months 6 to 12

- KYC/fraud
- bureaus
- cash-flow analysis
- credit rules
- underwriter workbench

### Release 3: Closing and pilot, months 10 to 15

- Offer
- e-signature
- booking/funding
- 5-state pilot
- enhanced support

### Release 4: AI-assisted scale, months 13 to 20

- Vertex AI risk models
- Document AI expansion
- underwriter copilot
- agentic case preparation
- portfolio analytics

### Release 5: Enterprise rollout, months 18 to 24

- 11 states
- 420,000 annual application capacity
- advanced line-of-credit workflow
- prequalified offers
- operating-model optimization

---

# 5. High-Level GCP Architecture

```mermaid
flowchart TB
    classDef actor fill:#E8F1FB,stroke:#3973AC,color:#102A43
    classDef experience fill:#E6FFFA,stroke:#2C7A7B,color:#173F3F
    classDef edge fill:#EBF8FF,stroke:#3182CE,color:#1A365D
    classDef domain fill:#E9F5E9,stroke:#2F855A,color:#173F2A
    classDef event fill:#FFF4E5,stroke:#C77800,color:#4A2A00
    classDef data fill:#F3E8FF,stroke:#805AD5,color:#2D1B4E
    classDef risk fill:#FFF5F7,stroke:#D53F8C,color:#702459
    classDef external fill:#FDECEC,stroke:#C53030,color:#742A2A
    classDef platform fill:#EDF2F7,stroke:#4A5568,color:#1A202C

    subgraph PEOPLE["Applicants, bank users, and control functions"]
        Applicant["Business applicant"]
        Owners["Beneficial owners<br/>guarantors and authorized signers"]
        RM["Relationship manager"]
        Underwriter["Underwriter / credit analyst"]
        Approver["Credit approver / committee"]
        FraudAnalyst["Fraud / KYC analyst"]
        BookingOps["Closing and booking operations"]
        Auditor["Compliance, model-risk<br/>and security auditor"]
    end

    subgraph EXPERIENCE["Digital lending experience"]
        ApplicantPortal["React Applicant Portal<br/>eligibility, save/resume, owners,<br/>documents, offer and status"]
        EmployeeWorkbench["React Employee Workbench<br/>RM pipeline, underwriting, fraud/KYC,<br/>approval, closing and operations"]
        AdminPortal["Product and Policy Administration<br/>versioned configuration and approval"]
    end

    subgraph EDGE["Global edge, identity, and API governance"]
        GLB["Google Cloud Load Balancing<br/>Cloud CDN + Cloud Armor"]
        Identity["Bank customer identity + enterprise federation<br/>MFA, session/device context and workforce SoD"]
        Apigee["Apigee API Management<br/>OAuth/JWT, quotas, schema policy,<br/>versioning, analytics and tool exposure"]
    end

    subgraph GCP["NovaLend production boundary on Google Cloud"]
        subgraph DOMAINS["Domain services — .NET 8 / ASP.NET Core on regional GKE"]
            Application["Application Service<br/>draft, autosave, completeness,<br/>submission and lifecycle status"]
            Party["Party and Ownership<br/>business, owners, guarantors,<br/>invitations, consent and relationships"]
            Eligibility["Eligibility Service<br/>product, state, industry, age,<br/>amount and preliminary rules"]
            Documents["Document Service<br/>checklist, upload authorization,<br/>verification, version and retention"]
            KYCFraud["Identity, KYC and Fraud<br/>CIP, beneficial ownership, OFAC,<br/>device/session and synthetic identity"]
            Financial["Financial Analysis<br/>cash flow, balances, revenue,<br/>obligations, volatility and DSCR"]
            Decision["Credit Decision Service<br/>policy rules, model recommendation,<br/>reason codes, exceptions and evidence"]
            Offer["Pricing and Offer<br/>amount, term, rate, fees,<br/>conditions, version and expiry"]
            CaseTask["Case and Task Service<br/>queues, SLA, assignment, approval,<br/>committee and exception workflow"]
            Closing["Closing Service<br/>conditions, final verification,<br/>document package and e-signature"]
            Booking["Booking and Funding<br/>servicing creation, funding instruction,<br/>correlation and reconciliation"]
            Notification["Notification Service<br/>consent-aware, templated and idempotent"]
            Evidence["Audit and Evidence Service<br/>access, decisions, overrides,<br/>vendor calls, AI and configuration"]
            ProductConfig["Product and Policy Configuration<br/>versioned products, thresholds,<br/>reason mappings and approval history"]
        end

        subgraph WORKFLOW["Long-running workflow and reliable messaging"]
            PubSub["Cloud Pub/Sub<br/>versioned domain events,<br/>at-least-once delivery and DLQs"]
            Workflows["Google Cloud Workflows<br/>selected cross-service coordination<br/>without owning domain state"]
            Tasks["Cloud Tasks<br/>rate-limited vendor calls,<br/>retries and scheduled work"]
            Outbox["Transactional Outbox Publisher<br/>domain state and event committed together"]
            Serverless["Cloud Run / Cloud Functions<br/>short-lived transforms and bounded workers"]
        end

        subgraph DOCUMENTS["Secure document-processing pipeline"]
            Upload["Cloud Storage landing bucket<br/>short-lived signed upload URL"]
            Malware["Malware and file-policy scan<br/>type, size and integrity validation"]
            ImmutableDocs["Cloud Storage immutable source<br/>versioning, retention and CMEK as required"]
            DocAI["Document AI<br/>classification, OCR, fields and tables"]
            Confidence["Confidence and reconciliation<br/>critical-field and statement-total checks"]
            HumanDocReview["Human document review queue<br/>medium/low-confidence exceptions"]
            Extracted["Normalized extraction<br/>verified financial/document facts"]
        end

        subgraph STORES["Transactional, operational, and evidence data"]
            Spanner["Cloud Spanner<br/>application, party, decision, offer,<br/>workflow checkpoint and booking correlation"]
            CloudSQL["Cloud SQL PostgreSQL<br/>selected reference, vendor<br/>and lower-scale supporting services"]
            Memorystore["Memorystore / Redis<br/>reference cache and short-lived read models"]
            Search["Governed case/document search<br/>metadata and permission-filtered indexes"]
            AuditStore["Dedicated append-oriented evidence store<br/>decision snapshot, rule/model versions and artifacts"]
        end

        subgraph DECISIONING["Credit, fraud, AML, and model intelligence"]
            Rules["Deterministic policy engine<br/>eligibility, hard stops and exception rules"]
            Vertex["Vertex AI<br/>credit/fraud models, feature management,<br/>registry, explainability and drift monitoring"]
            Graph["Relationship and synthetic-identity signals<br/>Spanner Graph / governed BigQuery features"]
            AMLAI["Google Cloud AML AI<br/>customer-risk score and explainability context"]
            Adverse["Approved adverse-action mapping<br/>actual decision reasons to reviewed language"]
        end

        subgraph AI["Governed underwriter and operations assistance"]
            AIGateway["AI Gateway<br/>role/application authorization, PII minimization,<br/>model routing, safety, cost and audit"]
            Copilot["Underwriter / Fraud / Operations Copilots<br/>cited summaries and draft notes"]
            RAG["Permission-aware RAG<br/>current policy, playbooks, application<br/>evidence, cases and runbooks"]
            Gemini["Vertex AI Gemini<br/>approved model endpoints"]
            MCP["Curated MCP tools<br/>application, financial, policy and case<br/>read-only by default"]
        end

        subgraph DATAAI["Governed data and analytics platform"]
            Dataflow["Dataflow<br/>stream/batch normalization,<br/>quality and feature pipelines"]
            BigQuery["BigQuery<br/>raw, validated, curated,<br/>feature and analytics datasets"]
            Dataplex["Dataplex / data governance<br/>catalog, lineage, quality, classification,<br/>retention and policy tags"]
            Dashboards["Funnel, portfolio, operations,<br/>fairness, fraud and cost dashboards"]
        end
    end

    subgraph ADAPTERS["Canonical integration and vendor isolation"]
        Integration["Integration Services and Adapters<br/>canonical contracts, idempotency,<br/>timeouts, circuit breakers and audit"]
        ManualPath["Controlled manual / alternate path<br/>for approved vendor outages"]
        Reconcile["Unknown-outcome reconciliation<br/>query before retry or repair"]
    end

    subgraph BANK["Existing bank systems of record"]
        CustomerMaster["Customer master"]
        CoreDeposits["Core deposits and exposure"]
        Servicing["Loan servicing system"]
        Funding["ACH funding platform"]
        GL["General ledger"]
        Archive["Enterprise document archive"]
        EnterpriseData["Enterprise data platform"]
    end

    subgraph VENDORS["Third-party decision and closing providers"]
        Bureau["Credit bureaus"]
        Verify["Business and identity verification"]
        KYCProvider["KYC / OFAC provider"]
        Aggregation["Account aggregation,<br/>tax and financial-data providers"]
        ESign["E-signature provider"]
        Communications["Email, SMS and notification providers"]
    end

    subgraph PLATFORM["Cross-cutting cloud foundation and controls"]
        Org["GCP Organization / folders / projects<br/>security, shared, nonprod, prod, data and DR"]
        Network["Shared VPC • private GKE • Private Service Connect<br/>Cloud NAT/controlled egress • Interconnect/VPN<br/>VPC Service Controls and hierarchical firewalls"]
        IAM["Cloud Identity / IAM • GKE Workload Identity<br/>privileged access • segregation of duties • break-glass review"]
        Crypto["Cloud KMS / HSM-backed keys<br/>Secret Manager • CMEK • rotation<br/>Confidential Computing where justified"]
        Observe["Cloud Monitoring + Cloud Logging<br/>distributed tracing, SLOs, vendor SLAs<br/>workflow age and business journey metrics"]
        Security["Cloud Audit Logs • Security Command Center<br/>central findings, posture, threat and incident workflow"]
        Delivery["Cloud Build / CI • Artifact Registry • Cloud Deploy<br/>Terraform • Argo CD • Binary Authorization<br/>Policy Controller • signed artifacts and test gates"]
        Resilience["Global load balancing • regional GKE<br/>approved Spanner topology • dual/multi-region storage<br/>secondary-region recovery and tested failover"]
    end

    Applicant --> GLB
    Owners --> GLB
    RM --> GLB
    Underwriter --> GLB
    Approver --> GLB
    FraudAnalyst --> GLB
    BookingOps --> GLB
    Auditor --> GLB
    GLB --> ApplicantPortal
    GLB --> EmployeeWorkbench
    GLB --> AdminPortal
    ApplicantPortal --> Apigee
    EmployeeWorkbench --> Apigee
    AdminPortal --> Apigee
    Identity -. authenticates and supplies claims .-> Apigee
    Identity -. workforce session and SoD .-> EmployeeWorkbench

    Apigee --> Application
    Apigee --> Party
    Apigee --> Eligibility
    Apigee --> Documents
    Apigee --> CaseTask
    Apigee --> Decision
    Apigee --> Offer
    Apigee --> Closing
    Apigee --> Booking
    Apigee --> ProductConfig

    Application --> Spanner
    Party --> Spanner
    Eligibility --> Spanner
    KYCFraud --> Spanner
    Financial --> Spanner
    Decision --> Spanner
    Offer --> Spanner
    CaseTask --> Spanner
    Closing --> Spanner
    Booking --> Spanner
    ProductConfig --> CloudSQL
    Application <--> Memorystore
    Evidence --> AuditStore

    Application --> Outbox
    Party --> Outbox
    Documents --> Outbox
    KYCFraud --> Outbox
    Financial --> Outbox
    Decision --> Outbox
    Offer --> Outbox
    Closing --> Outbox
    Booking --> Outbox
    ProductConfig --> Outbox
    Outbox --> PubSub
    PubSub --> Workflows
    Workflows --> Tasks
    Tasks --> Serverless
    PubSub --> CaseTask
    PubSub --> Notification
    PubSub --> Evidence
    PubSub --> Dataflow

    Documents --> Upload
    ApplicantPortal -. signed upload .-> Upload
    Upload --> Malware
    Malware --> ImmutableDocs
    Malware -. rejected file .-> CaseTask
    ImmutableDocs --> DocAI
    DocAI --> Confidence
    Confidence --> Extracted
    Confidence --> HumanDocReview
    HumanDocReview --> Extracted
    Extracted --> Financial
    Extracted --> Search
    Extracted --> PubSub
    Closing --> Documents

    Workflows --> KYCFraud
    Workflows --> Financial
    Workflows --> Decision
    Workflows --> Offer
    Workflows --> Closing
    Workflows --> Booking
    Eligibility --> Decision
    KYCFraud --> Decision
    Financial --> Decision
    ProductConfig --> Rules
    Decision <--> Rules
    Vertex -. approved recommendation and factors .-> Decision
    Graph --> KYCFraud
    AMLAI -. customer-risk context only .-> KYCFraud
    Decision --> Adverse
    Decision --> Offer
    Decision -. exception / human authority .-> CaseTask
    CaseTask -. human-approved command with authority .-> Decision
    Offer --> Closing
    Closing --> Booking
    Booking --> Reconcile

    Application --> Integration
    KYCFraud --> Integration
    Financial --> Integration
    Decision --> Integration
    Closing --> Integration
    Booking --> Integration
    Integration <--> CustomerMaster
    Integration <--> CoreDeposits
    Integration <--> Servicing
    Integration <--> Funding
    Integration <--> GL
    Integration --> Archive
    Integration <--> Bureau
    Integration <--> Verify
    Integration <--> KYCProvider
    Integration <--> Aggregation
    Integration <--> ESign
    Notification --> Communications
    Integration --> ManualPath
    Integration --> Reconcile
    Reconcile --> Booking

    BigQuery --> AMLAI
    Spanner --> Graph
    Dataflow --> BigQuery
    BigQuery --> Vertex
    Vertex --> BigQuery
    Dataplex -. governs .-> BigQuery
    Dataplex -. governs .-> ImmutableDocs
    BigQuery --> Dashboards
    BigQuery --> EnterpriseData
    ImmutableDocs -. governed extraction metadata .-> Dataflow

    Apigee --> AIGateway
    AIGateway --> Copilot
    Copilot --> RAG
    Copilot --> Gemini
    Copilot --> MCP
    RAG --> Search
    MCP -. authorized API/tool calls only .-> Apigee
    AIGateway --> Evidence

    Org -. governance boundary .-> Network
    Network -. private southbound integration .-> Apigee
    Network -. isolates .-> Application
    Network -. private access .-> Spanner
    Network -. service perimeter .-> BigQuery
    IAM -. workload identity .-> Application
    IAM -. workload identity .-> Dataflow
    Crypto -. keys and secrets .-> Documents
    Crypto -. keys and secrets .-> Integration
    Observe -. traces .-> Apigee
    Observe -. traces .-> Workflows
    Observe -. traces .-> Decision
    Observe -. traces .-> Integration
    Observe -. traces .-> AIGateway
    Security -. correlates findings and audit .-> Observe
    Delivery -. builds and deploys .-> Application
    Delivery -. promotes approved models .-> Vertex
    Resilience -. protects .-> Spanner
    Resilience -. protects .-> PubSub
    Resilience -. recovers .-> Application

    class Applicant,Owners,RM,Underwriter,Approver,FraudAnalyst,BookingOps,Auditor actor
    class ApplicantPortal,EmployeeWorkbench,AdminPortal experience
    class GLB,Identity,Apigee edge
    class Application,Party,Eligibility,Documents,KYCFraud,Financial,Decision,Offer,CaseTask,Closing,Booking,Notification,Evidence,ProductConfig domain
    class PubSub,Workflows,Tasks,Outbox,Serverless event
    class Upload,ImmutableDocs,Spanner,CloudSQL,Memorystore,Search,AuditStore data
    class Malware,DocAI,Confidence,HumanDocReview,Extracted,Rules,Vertex,Graph,AMLAI,Adverse,AIGateway,Copilot,RAG,Gemini,MCP,Dataflow,BigQuery,Dataplex,Dashboards risk
    class Integration,ManualPath,Reconcile,CustomerMaster,CoreDeposits,Servicing,Funding,GL,Archive,EnterpriseData,Bureau,Verify,KYCProvider,Aggregation,ESign,Communications external
    class Org,Network,IAM,Crypto,Observe,Security,Delivery,Resilience platform
```

The architecture follows the lending journey rather than grouping services only by technology. The applicant experience remains simple, while identity, document, credit, fraud, fair-lending, approval, booking, and audit controls remain independently enforceable.

**Application path:** applicant or owner → Cloud Armor/load balancer → Apigee → Application and Party services → strongly consistent Spanner state → transactional outbox → Pub/Sub workflow events.

**Document and financial path:** signed upload → quarantined Cloud Storage object → malware scan → immutable source → Document AI extraction → confidence/reconciliation checks → human verification when required → normalized financial facts.

**Decision path:** deterministic eligibility + verified KYC/OFAC/fraud + bureau and cash-flow data + existing exposure + approved Vertex AI recommendation → Credit Decision Service → reproducible evidence and reason codes → straight-through result or human case workflow.

**Closing and funding path:** accepted versioned offer → conditions and e-signature → idempotent servicing booking → funding/core/GL response → unknown-outcome reconciliation before retry → funded status.

**AI-assistance path:** employee workbench → Apigee → AI Gateway → permission-aware RAG/Gemini/MCP → cited draft → underwriter or analyst review. Generative AI cannot invent adverse-action reasons, override KYC/OFAC, approve outside delegated policy, or book/fund a loan.

## 5.1 Architecture principles

- Product-domain ownership
- API-first contracts
- Event-driven long-running workflows
- No shared transactional schema across domains
- Immutable decision evidence
- Human accountability for lending decisions
- Explainable model and rule outcomes
- Private-by-default networking
- Reliability through managed services and multi-zone architecture
- Security and compliance built into delivery
- Cloud cost linked to business unit economics

## 5.2 Regional design

Primary deployment used a US multi-region or carefully selected regional topology subject to bank data-residency policy.

- GKE regional cluster
- Spanner regional or multi-region configuration based on latency and availability decision
- Cloud Storage dual-region/multi-region as approved
- BigQuery US location with governed datasets
- Secondary-region application recovery
- Global load balancing with controlled failover

---

# 6. GCP Service Selection

## 6.1 GKE

Used for core .NET services because:

- More than 20 APIs and workers
- Independent scaling
- Event consumers
- Canary releases
- workload identity
- standardized service mesh/telemetry where justified
- regulated deployment controls

Simpler short-lived tasks could use Cloud Run or Cloud Functions. The architecture did not force everything onto Kubernetes.

## 6.2 Apigee

Responsibilities:

- API lifecycle
- OAuth/JWT validation
- rate limits and quotas
- request transformation
- developer/partner APIs
- analytics
- policy enforcement
- versioning
- approved API exposure to AI tools

## 6.3 Pub/Sub

Used for domain events and asynchronous processing:

```text
ApplicationSubmitted
DocumentUploaded
DocumentClassified
IdentityCheckCompleted
FinancialDataReady
CreditDecisionRequested
CreditDecisionCompleted
OfferAccepted
LoanBooked
FundingCompleted
```

Delivery was treated as at-least-once. Consumers were idempotent.

## 6.4 Spanner

Used for scalable application and decision state requiring relational integrity, high availability, and consistent transactions. Google describes Spanner as a managed, mission-critical database with strong transactional consistency, automatic synchronous replication, and relational, key-value, graph, and search capabilities. citeturn22search208turn22search209

Used for:

- Application aggregate
- Party/application association
- Decision state
- Offer version
- Workflow checkpoint
- Booking correlation

Not used for:

- Raw documents
- Large analytical feature tables
- audit logs
- every search workload

## 6.5 Cloud SQL PostgreSQL

Used for selected lower-scale supporting services and vendor/reference administration where Spanner's scale was not required.

## 6.6 Cloud Storage

Used for:

- Documents
- immutable source artifacts
- extracted document payloads
- model and evaluation artifacts
- compliance exports

Controls:

- customer-managed encryption where required
- retention policies
- object versioning
- malware scanning workflow
- signed URLs with short expiry

## 6.7 BigQuery

Used for:

- application funnel analytics
- credit and fraud features
- portfolio analysis
- operational dashboards
- model training datasets
- fairness and drift analysis
- audit analytics

## 6.8 Dataflow

Used for streaming and batch pipelines:

- Pub/Sub to BigQuery
- application feature generation
- document-extraction normalization
- change-stream/read-model updates
- data-quality processing

## 6.9 Vertex AI

Used for:

- credit-assist models
- fraud models
- feature management
- model registry
- prediction endpoints
- evaluation and monitoring
- Gemini-based underwriter copilot

## 6.10 Document AI

Used to classify and extract:

- Bank statements
- Tax returns
- Business licenses
- Articles of incorporation
- Driver licenses/passports via approved identity process
- Equipment invoices
- Financial statements

Human review remained available for low-confidence extraction.

## 6.11 AML AI

Considered for customer-level AML risk scoring and explainability. Google Cloud states that AML AI can complement or replace legacy transaction monitoring, generates monthly risk scores for retail and commercial customers, and uses only the data supplied by the bank. citeturn22search196turn22search197

NovaLend used AML AI as an input to customer-risk context, not as a substitute for onboarding KYC, OFAC, or legally required controls.

## 6.12 Confidential Computing

Selected for especially sensitive analytical or AI workloads where data-in-use protection was justified. Google Cloud's Confidential VMs and Confidential GKE Nodes are designed to encrypt data while it is being processed. citeturn22search220

## 6.13 Security Command Center

Used for cloud security posture, vulnerability and threat findings, integrated into security operations and remediation workflow.

---

# 7. Domain and Microservice Decomposition

## 7.1 Domain map

```text
Core Domains
- Application
- Party and Ownership
- Eligibility
- Documents
- Identity/KYC/Fraud
- Financial Analysis
- Credit Decisioning
- Pricing and Offer
- Closing
- Booking and Funding

Supporting Domains
- Notifications
- Tasks and Workflows
- Consent
- Audit and Evidence
- Product Configuration
- Case Management
- AI Assistant

Platform Domains
- Identity
- API Management
- Data Platform
- Observability
- DevSecOps
```

## 7.2 Application Service

Responsibilities:

- Create application
- Save/resume
- product selection
- application status
- completeness
- submission
- abandonment tracking

State:

```text
DRAFT
IN_PROGRESS
WAITING_FOR_APPLICANT
SUBMITTED
UNDER_VERIFICATION
UNDER_REVIEW
DECIDED
OFFERED
ACCEPTED
CLOSING
BOOKED
FUNDED
WITHDRAWN
DECLINED
```

## 7.3 Party and Ownership Service

Responsibilities:

- Business applicant
- beneficial owners
- guarantors
- authorized signers
- applicant invitations
- ownership percentages
- relationship validation

Rules:

- Ownership percentages validated
- Duplicate people detected
- Consent captured per party
- Identity workflow tracked independently

## 7.4 Eligibility Service

Responsibilities:

- Product/state eligibility
- industry restrictions
- business age
- revenue range
- loan amount range
- existing exposure
- preliminary disqualifiers

Eligibility was deterministic and explainable.

## 7.5 Document Service

Responsibilities:

- Required-document checklist
- upload
- malware scan
- classification
- OCR/extraction
- confidence score
- human verification
- versioning
- retention

## 7.6 Identity, KYC, and Fraud Service

Responsibilities:

- CIP/KYC orchestration
- business verification
- owner identity
- OFAC result
- device/session risk
- synthetic identity signals
- duplicate application patterns
- manual review routing

The Federal Reserve reported that digital account openings create fraud opportunities involving stolen and synthetic identities; reported US new-account fraud losses reached USD 6.2 billion in 2024. citeturn22search202

## 7.7 Financial Analysis Service

Responsibilities:

- Bank-statement transaction categorization
- inflow/outflow analysis
- average daily balance
- revenue consistency
- debt-service obligations
- overdraft/NSF frequency
- cash-flow volatility
- debt-service coverage ratio
- existing relationship analysis

## 7.8 Credit Decision Service

Responsibilities:

- Policy rules
- scorecard/model invocation
- affordability
- exposure
- product fit
- reason codes
- exception detection
- decision evidence

Decision outcomes:

```text
AUTO_APPROVE
CONDITIONAL_APPROVE
REFER_TO_UNDERWRITER
DECLINE
INCOMPLETE
```

## 7.9 Pricing and Offer Service

Responsibilities:

- Approved amount
- term
- rate/price
- fees
- conditions
- offer versions
- expiration
- customer selection

## 7.10 Closing Service

Responsibilities:

- Conditions precedent
- document package
- e-signature
- final verification
- closing checklist

## 7.11 Booking and Funding Service

Responsibilities:

- Convert approved offer to booking instruction
- Validate signed documents and conditions
- Create loan in servicing system
- Confirm account numbers
- Initiate funding
- Reconcile servicing and GL response

## 7.12 Case and Task Service

Responsibilities:

- Underwriter queues
- fraud/KYC review
- SLA
- assignment
- escalation
- committee approval
- notes
- approvals

## 7.13 AI Assistant Service

Responsibilities:

- Case-summary orchestration
- RAG
- model routing
- agent/tool calls
- guardrails
- citations
- cost accounting
- feedback

---

# 8. Application State and Workflow Design

## 8.1 Long-running workflow

Loan origination may last minutes, days, or weeks. It cannot be one database transaction.

```text
Application submitted
 -> identity/KYC
 -> documents
 -> financial analysis
 -> bureau
 -> fraud
 -> decision
 -> conditions
 -> offer
 -> e-sign
 -> booking
 -> funding
```

## 8.2 Orchestration

A workflow coordinator or Google Cloud Workflows handled selected service orchestration. Domain services remained authoritative for their state.

## 8.3 Idempotency

Idempotency applied to:

- Application submission
- Bureau request
- KYC request
- document processing
- decision request
- offer generation
- booking
- funding

## 8.4 Transactional outbox

Domain state and outbox event were committed together in Spanner/appropriate database. A publisher sent events to Pub/Sub. Consumers deduplicated using event ID and business key.

## 8.5 Compensation

Examples:

- If booking fails after signatures, application remains `BOOKING_FAILED`, not reverted to draft.
- If funding fails, booking is reconciled and funding retried through controlled workflow.
- If an offer expires, a new decision/pricing check may be required.
- External bureau inquiry cannot be “rolled back”; it is logged and managed.

---

# 9. Document Processing Architecture

## 9.1 Pipeline

```text
Upload through signed URL
 -> malware scan
 -> immutable Cloud Storage object
 -> DocumentUploaded event
 -> classify document
 -> extract fields/tables
 -> validate confidence and totals
 -> human review if needed
 -> normalize to financial model
 -> publish DocumentVerified
```

## 9.2 Bank statement extraction

Extracted:

- Account owner
- Account number masked representation
- Statement period
- Opening/closing balance
- Credits/debits
- deposits
- fees
- overdrafts
- returned items
- recurring obligations

## 9.3 Confidence thresholds

- High confidence: auto-accept field after validation
- Medium confidence: sample or targeted human review
- Low confidence: mandatory review/re-upload
- Critical fields such as business name, tax ID, and totals followed stricter thresholds

## 9.4 Fraud controls

- PDF metadata anomaly
- page/image manipulation signal
- duplicate document reuse
- statement-total reconciliation
- account ownership mismatch
- suspicious font/layout inconsistency through vendor/tool capabilities
- cross-check with connected-account data where consented

## 9.5 Document cost assumptions

Year 1:

```text
180,000 applications
x 74 pages average
= 13.32 million pages
```

Not every page required premium extraction. Classification and page selection reduced advanced extraction volume.

---

# 10. Credit Decisioning Architecture

## 10.1 Layered decision

```text
Eligibility rules
 + KYC/OFAC/fraud outcome
 + bureau data
 + cash-flow analysis
 + existing bank exposure
 + policy rules
 + ML recommendation
 + human review when required
```

## 10.2 Deterministic rules examples

- Prohibited industry
- Business age below minimum
- Unresolved OFAC match
- Requested amount above product maximum
- Debt-service coverage below hard floor
- Recent material delinquency according to policy
- Ownership verification incomplete

## 10.3 ML recommendation

The model estimated probability of default or risk band using approved features.

Features might include:

- Revenue stability
- deposit trends
- average daily balance
- NSF frequency
- debt obligations
- bureau tradelines
- utilization
- business age
- industry risk band
- existing relationship tenure

Protected attributes were excluded from credit features. Proxy risk was assessed through governance and fairness testing.

## 10.4 Decision evidence

Every decision stored:

- Application and product version
- Data snapshot identifiers
- rule-set version
- model version
- model score
- approved feature references
- reason codes
- underwriter overrides
- approver and timestamp
- adverse-action reason mapping when applicable

## 10.5 Adverse-action controls

- Reasons derived from actual decision logic and approved mappings
- No generative model invents reasons
- Compliance-approved language templates
- Human review for ambiguous exceptions
- Reproducible decision snapshot

## 10.6 Explainability

Underwriter sees:

```text
Risk band: Medium
Primary drivers:
- High revenue volatility over 12 months
- Two recent overdraft periods
- Short operating history
Positive factors:
- Strong existing deposit relationship
- Low current bank exposure
```

The system did not expose internal model detail beyond role and policy requirements.

---

# 11. Fraud, KYC, AML, and Synthetic Identity

## 11.1 Risk layers

- Device and session intelligence
- identity verification
- business verification
- owner/guarantor verification
- document authenticity
- bureau identity consistency
- duplicate application detection
- network/relationship risk
- AML customer risk
- manual review

## 11.2 Fraud scenarios

- Stolen identity
- Synthetic identity
- fabricated business
- altered bank statements
- mule business account
- first-party misrepresentation
- repeated applications with variations
- bot-driven applications
- account takeover of existing customer

## 11.3 Graph relationships

Spanner Graph or BigQuery graph-style analysis could model:

- Applicant
- Business
- Beneficial owner
- Device
- IP
- phone
- email
- address
- bank account
- prior application

Relationships revealed:

- Shared device across many businesses
- Same phone/address across unrelated applications
- beneficiary-owner networks
- repeated document/account reuse

Spanner now supports relational, graph, key-value, search, and vector capabilities, but the architecture still evaluated operational fit, latency, and cost rather than using every feature automatically. citeturn22search208turn22search209

## 11.4 AML AI workflow

```text
Curated customer, account, transaction, KYC, and investigation data in BigQuery
 -> AML AI dataset validation
 -> engine/model training and backtest
 -> registered parties
 -> risk scores and explainability
 -> investigator/case workflow
 -> feedback into governance cycle
```

Google documents AML AI operations covering dataset preparation, engine configuration, model training, backtesting, party registration, prediction, and explainability. citeturn22search197

## 11.5 Decision outcomes

```text
PASS
STEP_UP_VERIFICATION
MANUAL_REVIEW
BLOCK
```

An unresolved OFAC match or critical identity failure was not overridden by a credit score.

---

# 12. AI, RAG, MCP, and Agentic Workflows

## 12.1 AI use cases

### Underwriter Copilot

- Summarizes application
- Highlights missing/contradictory data
- Summarizes cash flow
- Explains rule/model factors
- Retrieves credit policy
- Drafts case note

### Document Review Agent

- Classifies documents
- identifies low-confidence fields
- reconciles totals
- requests human verification

### Application Completion Assistant

- Explains missing fields to applicant
- Answers product questions from approved content
- Does not provide guaranteed approval language

### Fraud Case Assistant

- Summarizes identity/device/document signals
- correlates duplicate applications
- retrieves playbook
- drafts investigator notes

### Operations Agent

- Investigates booking and funding exceptions
- retrieves integration timeline
- suggests runbook steps
- cannot alter loan terms or book loans autonomously

## 12.2 RAG sources

- Credit policy
- product guidelines
- risk procedures
- underwriting playbooks
- application data
- document extractions
- case notes
- booking runbooks

## 12.3 AI gateway

Responsibilities:

- Role authorization
- application-level data authorization
- prompt templates
- PII minimization
- grounding
- model routing
- safety filters
- source citations
- token/cost limits
- audit

## 12.4 MCP tools

### Application MCP server

```text
get_application_summary(applicationId)
get_application_status(applicationId)
get_missing_items(applicationId)
get_parties(applicationId)
```

### Financial Analysis MCP server

```text
get_cash_flow_summary(applicationId)
get_statement_anomalies(applicationId)
get_existing_exposure(customerId)
```

### Credit Policy MCP server

```text
get_product_policy(productCode, version)
get_exception_rules(productCode)
get_adverse_action_reason_catalog()
```

### Case MCP server

```text
get_case_timeline(caseId)
create_draft_note(caseId, text)  # confirmation required
assign_task(caseId, userId)      # confirmation and authorization required
```

## 12.5 Agent flow: underwriter case preparation

```text
1. Underwriter opens assigned case
2. AI gateway validates assignment
3. Agent retrieves application and parties
4. Retrieves verified documents
5. Retrieves cash-flow summary
6. Retrieves bureau and policy outcomes
7. Retrieves exceptions and prior notes
8. Produces cited case summary
9. Guardrails check unsupported recommendation
10. Underwriter reviews and records decision
11. Decision service independently validates rules and authority
```

## 12.6 Agent restrictions

AI cannot:

- Approve or decline outside deterministic authority and policy
- Invent adverse-action reasons
- Change model features
- override KYC/OFAC
- alter approved pricing
- book or fund a loan without confirmed workflow
- display one applicant's data to another user

## 12.7 AI evaluation

Metrics:

- Citation coverage
- unsupported-statement rate
- missing-critical-fact rate
- underwriter acceptance/edit/rejection
- time saved
- policy retrieval accuracy
- data leakage tests
- cost per accepted case summary

---

# 13. Data Architecture

## 13.1 Data categories

| Category | Examples | Store |
|---|---|---|
| Transactional | Application, offer, decision state | Spanner |
| Supporting configuration | Products, reference data | Cloud SQL/Spanner |
| Documents | PDFs, images, signed packages | Cloud Storage |
| Events | Domain events | Pub/Sub, archived to Storage/BigQuery |
| Analytics | Funnel, portfolio, features | BigQuery |
| Cache | Session-independent reference/read cache | Memorystore |
| Audit | Access, decisions, admin, AI | Cloud Audit Logs plus dedicated evidence store |
| Search | Cases and document metadata | Governed search index or BigQuery/search capability |

## 13.2 Lakehouse/data zones

```text
Raw
- Source copies and events

Validated
- Schema and quality checked

Curated
- Applicant, financial, risk, and operational facts

Feature
- Approved model features

Analytics
- BI-ready, de-identified, or access-controlled datasets
```

## 13.3 Data governance

- Dataplex/catalog
- classification
- ownership
- lineage
- quality rules
- retention
- masking/tokenization
- policy tags
- access reviews

## 13.4 BigQuery controls

- Dataset/project isolation
- row and column access policies
- authorized views
- policy tags for sensitive data
- logging
- cost controls and reservations
- no uncontrolled analyst export

## 13.5 Search and operational reads

Applicant portal did not query BigQuery for transactional status. Domain APIs used Spanner/read models. BigQuery served analytics and model workflows.

---

# 14. React Experience Architecture

## 14.1 Applications

- Applicant portal
- Relationship-manager portal
- Underwriter workbench
- Fraud/KYC workbench
- Operations and booking console
- Product administration

## 14.2 Frontend structure

Preferred initial model:

- Modular React application with independently owned feature modules
- Shared design system
- React Query or equivalent server-state management
- TypeScript contracts generated/validated from OpenAPI
- Feature flags
- accessibility testing

Micro-frontends were considered but not used initially unless organizational autonomy justified the operational complexity.

## 14.3 Applicant UX

- Progressive disclosure
- dynamic checklist
- autosave
- clear status
- mobile-responsive
- owner invitations
- secure document upload
- accessible error messages
- no dark patterns

## 14.4 Security

- OIDC/OAuth
- secure cookies/tokens according to architecture
- no sensitive data in local storage
- CSP
- XSS/CSRF controls
- session timeout
- device/session risk
- PII masking

## 14.5 Underwriter workbench

Panels:

- Application summary
- ownership and guarantors
- financial analysis
- documents
- bureau and KYC
- model/rule decision
- policy exceptions
- AI summary
- approval history
- conditions and offer

---

# 15. Integration Architecture

## 15.1 External integrations

- Credit bureaus
- business verification
- identity verification
- OFAC/KYC provider
- account aggregation
- tax/document providers
- e-signature
- loan servicing
- ACH funding
- general ledger
- customer master
- core deposits

## 15.2 Adapter principle

```text
Domain service
 -> canonical internal contract
 -> vendor adapter
 -> third-party API
```

No vendor-specific field names leaked throughout the platform.

## 15.3 Reliability patterns

- Timeouts
- retries with jitter
- circuit breakers
- idempotency
- bulkheads
- request/response audit
- vendor SLA dashboards
- alternative/manual path

## 15.4 Credit-bureau controls

- Permissible purpose recorded
- one inquiry per valid decision window when policy allows
- idempotent request
- response stored with reference and retention controls
- no unnecessary repeated pull

## 15.5 Booking integration

```text
Closing complete
 -> booking command
 -> servicing adapter
 -> create loan
 -> receive servicing loan ID
 -> funding instruction
 -> core/ACH response
 -> GL/reconciliation event
 -> application marked funded
```

Unknown outcomes were reconciled before retry to avoid duplicate loan creation or funding.

---

# 16. Security, Privacy, Compliance, and Model Risk

## 16.1 Control landscape

- GLBA safeguards and privacy
- BSA/AML
- OFAC
- Fair lending and Equal Credit Opportunity considerations
- adverse-action notification controls
- FCRA/permissible-purpose controls
- SOC and SOX IT controls where applicable
- PCI scope only for any card-related extension
- State privacy and lending requirements
- Bank model-risk management

## 16.2 GCP organization structure

```text
Organization
 -> folders: security, shared, nonprod, prod, data, DR
 -> projects per environment/domain
 -> centralized logging/security projects
 -> billing and quota controls
```

## 16.3 Identity

- Cloud Identity/enterprise federation
- IAM groups and roles
- workload identity federation
- GKE Workload Identity
- MFA
- privileged access management
- segregation of duties
- break-glass with review

## 16.4 Network

- Shared VPC
- private GKE nodes
- Private Service Connect
- Cloud NAT with controlled egress
- Cloud Armor
- hierarchical firewalls
- Cloud VPN/Interconnect to bank data centers
- VPC Service Controls around sensitive data services

## 16.5 Encryption

- TLS/mTLS
- Cloud KMS
- CMEK for selected services
- Secret Manager
- key rotation
- HSM-backed keys where required
- Confidential Computing for selected workloads

## 16.6 Audit

Logged:

- Applicant and employee access
- document view/download
- decision
- rule/model version
- override
- KYC/OFAC outcome
- bureau pull
- offer change
- signature
- booking/funding
- AI request/tool/source
- admin/configuration change
- deployment

## 16.7 Fair lending and model governance

Controls:

- Approved feature inventory
- Protected attribute exclusion
- Proxy analysis
- subgroup testing
- explainability
- independent validation
- adverse-action mapping
- model documentation
- drift monitoring
- champion/challenger
- manual override review

## 16.8 Confidential Computing

Sensitive model inference or multi-party analytical workloads could use Confidential VMs or Confidential GKE Nodes to protect data in use. Google states that those services encrypt data while it is being processed. citeturn22search220

---

# 17. DevSecOps, MLOps, and Deployment

## 17.1 Toolchain

- GitHub Enterprise or GitLab
- GitHub Actions/GitLab CI or Cloud Build according to bank standard
- Artifact Registry
- Terraform
- Helm
- Argo CD
- SonarQube
- SAST, SCA, secret scanning
- Container Analysis
- Binary Authorization
- Policy Controller
- Cloud Deploy
- xUnit, NUnit, FluentAssertions
- Testcontainers
- Pact contract tests
- React Testing Library, Jest, Playwright
- k6/JMeter

## 17.2 CI pipeline

```text
PR
 -> restore/build
 -> unit tests
 -> lint
 -> SAST/SCA/secret scan
 -> contract tests
 -> container build
 -> vulnerability scan
 -> SBOM
 -> sign/attest image
 -> Artifact Registry
```

## 17.3 CD pipeline

```text
GitOps/environment promotion
 -> DEV
 -> SIT
 -> vendor integration
 -> UAT
 -> model/risk validation
 -> performance/security
 -> preproduction rehearsal
 -> approval
 -> canary production
 -> business smoke tests
 -> promote or rollback
```

## 17.4 Deployment strategies

- Rolling for low-risk workers
- Canary for APIs and decision services
- Blue-green for major React releases
- Feature flags for products/states
- Shadow mode for model versions
- Champion/challenger for credit/fraud models

## 17.5 Database evolution

- Additive schema changes
- backward compatibility
- online migration where supported
- data backfill in bounded jobs
- change verification
- no destructive change until consumers migrated

## 17.6 MLOps

```text
Dataset version
 -> feature validation
 -> training
 -> evaluation
 -> model registry
 -> independent approval
 -> shadow endpoint
 -> production endpoint
 -> monitoring
 -> retraining or rollback
```

## 17.7 Production readiness

- SLO/dashboard
- alerts
- runbook
- ownership
- on-call
- security approvals
- model approval
- synthetic application flow
- booking reconciliation test
- rollback
- DR impact
- support training

---

# 18. Cost Estimation and Budget

## 18.1 Fixed-bid baseline

| Cost area | Baseline |
|---|---:|
| Discovery, product design, architecture | USD 1.10M |
| GCP foundation, network, DevSecOps | USD 1.30M |
| .NET domain services | USD 3.80M |
| React portals/design system | USD 1.75M |
| Integration and vendor adapters | USD 2.00M |
| Document processing and data platform | USD 1.40M |
| Credit, fraud, AML, AI/ML | USD 2.10M |
| Security, compliance, and model-risk evidence | USD 0.80M |
| QA, performance, and test automation | USD 1.45M |
| Rollout, training, and hypercare | USD 0.75M |
| Program management | USD 0.65M |
| Contingency approximately 11% | USD 1.80M |
| **Total** | **USD 17.90M** |

## 18.2 Team model

Peak 66 people:

- 4 engineering managers/delivery leads
- 4 solution/cloud/data architects
- 18 .NET engineers
- 8 React engineers
- 5 integration engineers
- 6 data engineers
- 6 AI/ML engineers
- 5 DevOps/SRE engineers
- 8 QA/performance engineers
- 2 security/model-risk specialists

## 18.3 Monthly GCP run-cost range

| Component | Monthly estimate |
|---|---:|
| GKE/Cloud Run/compute | USD 45K to 75K |
| Spanner and Cloud SQL | USD 55K to 95K |
| Pub/Sub/Dataflow | USD 25K to 55K |
| BigQuery/Dataplex/analytics | USD 45K to 90K |
| Document AI | USD 40K to 85K |
| Vertex AI/Gemini/AML capabilities | USD 60K to 145K |
| Storage/network/security/logging | USD 35K to 70K |
| DR and backup overhead | USD 25K to 50K |
| **Total** | **USD 330K to 665K/month** |

Pricing was treated as an estimate because service region, commitments, model, volume, and negotiated terms affect actual cost. AML AI pricing is based on registered parties and experimentation/training dimensions, with full pricing requiring engagement with Google Cloud. citeturn22search199

## 18.4 Cost drivers

- Applications/month
- document pages
- model calls
- Spanner compute and storage
- BigQuery scanned bytes/reservations
- Dataflow worker time
- log retention
- third-party bureau/KYC fees
- e-sign transactions
- DR topology

## 18.5 Unit economics

Tracked:

- Cost per started application
- cost per submitted application
- cost per decision
- cost per booked loan
- document cost per application
- AI cost per underwriter case
- vendor fee per funded loan

---

# 19. Engineering Manager Execution Plan

## 19.1 Workstreams

```text
Product and Customer Journey
Cloud Platform and DevSecOps
Applicant Experience
Credit and Decisioning
Fraud/KYC/AML
Documents and Data
Closing/Booking/Funding
AI and Model Governance
QA/Performance/SRE
Rollout and Change Management
```

## 19.2 Cadence

- Two-week sprints
- Quarterly program increment planning
- Daily team standups
- Scrum of Scrums three times weekly
- Weekly architecture forum
- Weekly credit/risk policy meeting
- Weekly RAID review
- Biweekly security/model-risk review
- Monthly steering committee
- Release readiness board

## 19.3 Definition of Ready

- User/business outcome
- product and state applicability
- policy impact
- data and integration needs
- fraud/KYC impact
- decision/reason impact
- security classification
- audit requirement
- test scenarios

## 19.4 Definition of Done

- Code and review
- automated tests
- API/event contract
- security gates
- audit and telemetry
- policy/model evidence
- accessibility
- support runbook
- product/risk acceptance

## 19.5 Program risks

- Vendor integration delays
- credit-policy ambiguity
- model validation delay
- document-extraction accuracy
- fair-lending concerns
- booking reconciliation
- customer abandonment
- cloud approval and data residency
- third-party outage
- team burnout during pilot

---

# 20. Realistic Issues and Resolutions

## Issue 1: Application abandonment remained high

### Situation

Pilot abandonment was 36%, better than 42% baseline but above target.

### Root cause

The platform requested financial documents too early and did not clearly explain why.

### Resolution

- Progressive disclosure
- eligibility pre-check before lengthy details
- contextual reason for each document
- save/resume reminders
- account-connection alternative
- relationship-manager assistance

### Result

Abandonment fell to 27% in the next wave.

## Issue 2: Document AI extraction failed on scanned statements

### Situation

Low-resolution, rotated, and photographed statements produced confidence below threshold.

### Resolution

- Image preprocessing
- quality check at upload
- applicant guidance
- page rotation/cropping
- human review queue
- vendor-specific templates only where reusable
- confidence threshold by field criticality

## Issue 3: Spanner hotspot during application creation

### Cause

Sequential application IDs produced concentrated writes.

### Resolution

- UUID/hash-distributed primary key
- separate business-friendly display number
- load test and Key Visualizer review

## Issue 4: Underwriters distrusted model recommendation

### Resolution

- Contributing factors
- policy context
- shadow-mode comparison
- underwriter feedback
- independent model validation
- explicit statement that model was decision support where required

## Issue 5: Adverse-action reason mismatch

### Situation

A decline rule and generated customer reason did not align.

### Resolution

- Central reason-code catalog
- deterministic mapping
- compliance-approved language
- regression tests
- no GenAI-generated reason

## Issue 6: Credit bureau duplicate pull

### Cause

Retry after timeout invoked bureau twice.

### Resolution

- Idempotency key
- inquiry window
- bureau reference reconciliation
- permissible-purpose audit
- retry status check

## Issue 7: Booking succeeded but response timed out

### Risk

Retry could create duplicate servicing loan.

### Resolution

- `BOOKING_OUTCOME_UNKNOWN`
- query by external correlation ID
- controlled reconciliation
- no blind retry

## Issue 8: React teams produced inconsistent experiences

### Resolution

- Shared design system
- UX governance
- accessibility gates
- common validation patterns
- frontend architecture working group

## Issue 9: Vendor KYC outage blocked all applications

### Resolution

- Circuit breaker
- queue pending cases
- customer-safe message
- manual path for approved segments
- secondary vendor strategy evaluated
- SLA dashboard and vendor escalation

## Issue 10: AI copilot retrieved expired credit policy

### Resolution

- Effective/expiry metadata filter
- approved-content flag
- policy version citation
- regression tests
- content-owner workflow

## Issue 11: BigQuery cost spiked

### Cause

Unbounded analyst queries and duplicate pipeline loads.

### Resolution

- partitioning/clustering
- reservations/budgets
- authorized views
- query limits
- pipeline idempotency
- cost attribution labels

## Issue 12: Fraud model penalized a legitimate new-business segment

### Resolution

- subgroup analysis
- proxy review
- policy threshold adjustment
- retraining
- model-risk approval
- additional human review during transition

## Issue 13: Product team pushed autonomous approvals too quickly

### Resolution

- Defined low-risk eligibility envelope
- shadow mode
- performance and fairness gates
- human-review fallback
- gradual expansion by amount/product/state

## Issue 14: Team burnout before pilot

### Resolution

- Scope freeze
- defect triage
- rotating hypercare
- release buffer
- no simultaneous launch of all products
- leadership communication of trade-offs

## Issue 15: Security found PII in logs

### Resolution

- Incident review
- log purge according to policy
- structured logging library
- redaction middleware
- static checks/test cases
- prohibited-field catalog

---

# 21. Testing Strategy

## 21.1 Test pyramid

- Unit tests
- component tests
- API/event contract tests
- integration tests
- end-to-end journeys
- security tests
- fairness/model tests
- performance and resilience
- accessibility

## 21.2 Golden journeys

- Existing customer simple term loan
- New-to-bank multi-owner line of credit
- Equipment loan with invoice
- KYC review
- fraud review
- conditional approval
- decline/adverse action
- booking timeout and reconciliation
- applicant withdrawal

## 21.3 Synthetic data

Non-production used synthetic applicants, documents, bureau responses, and account histories. Production PII was not casually copied.

## 21.4 Performance tests

- Marketing-campaign burst
- Month-end business demand
- document upload burst
- bureau/KYC slowdown
- Pub/Sub backlog
- Spanner failover/reconfiguration considerations
- BigQuery/Dataflow load isolation

## 21.5 AI tests

- Grounding
- citation
- expired policy exclusion
- prompt injection
- cross-applicant leakage
- unsupported statement
- tool authorization
- sensitive-data output

---

# 22. Rollout, Cutover, and Hypercare

## 22.1 Pilot

- 5 states
- Existing bank customers first
- Unsecured term loan up to USD 100,000
- 12,000 applications over 90 days
- 70 relationship managers
- 45 underwriters

## 22.2 Pilot exit criteria

- Availability and latency met
- No critical security defect
- booking reconciliation above 99.9%
- abandonment below 30%
- decision evidence reproducible
- model and fairness gates passed
- support readiness
- no unresolved critical customer-impact defect

## 22.3 Rollout waves

1. Existing customers, 5 states, term loan
2. New-to-bank applicants and line of credit
3. All 11 states
4. Equipment loan and larger limits
5. Prequalified relationship offers

## 22.4 Hypercare

- 24x7 technical coverage for launch windows
- daily product/risk/technology war room
- vendor bridge
- twice-daily defect triage
- application funnel dashboard
- decision/booking reconciliation
- weekly executive outcome report

---

# 23. Resume and Interview Narrative

## 23.1 Resume bullets

- Architected NovaLend, a greenfield AI-enabled digital small-business lending platform on Google Cloud using .NET 8, React, GKE, Apigee, Pub/Sub, Spanner, BigQuery, Dataflow, Document AI, and Vertex AI.
- Designed end-to-end digital application, beneficial-owner workflow, document extraction, cash-flow analysis, credit decisioning, fraud/KYC, explainability, offer, e-signature, booking, funding, and reconciliation capabilities for up to 420,000 annual applications.
- Led a 24-month, USD 17.9M program with a peak 66-person team, establishing model-risk governance, fair-lending controls, DevSecOps, vendor integration, pilot rollout, operational readiness, and AI underwriter copilot with RAG and governed MCP tools.

## 23.2 Two-minute interview answer

> NovaLend was a greenfield digital small-business lending program for a representative US regional bank. The bank had branch-based lending and a servicing platform, but no end-to-end digital origination capability. We created the applicant journey, underwriter workbench, credit decisioning, document processing, fraud/KYC workflow, offer, e-signature, booking, and funding platform from scratch.
>
> The backend was .NET 8 on GKE, the frontend was React, and Apigee governed APIs. We used Pub/Sub for domain events, Spanner for scalable transactional application and decision state, Cloud Storage for documents, BigQuery and Dataflow for analytical and feature pipelines, Document AI for bank statements and tax documents, Vertex AI for credit-assist and fraud models, and Gemini-based RAG with governed MCP tools for the underwriter copilot. Existing customer master, core deposits, bureau, KYC, servicing, GL, and funding systems were integrated through adapters.
>
> As Engineering Manager, I organized teams around product domains, controlled the USD 17.9M fixed-bid scope, managed model-risk and fair-lending governance, resolved vendor and booking dependencies, established DevSecOps and MLOps, and led a phased five-state pilot followed by enterprise rollout.

---

# 24. Deep-Dive Interview Questions and Answers

### Q1. Why is NovaLend greenfield?

There was no existing end-to-end digital lending platform. We built the product journey, domain services, workflow, decisioning, AI, and cloud operating model from scratch while integrating existing systems of record.

### Q2. Why small-business lending?

It has meaningful customer value and enough complexity to demonstrate identity, beneficial owners, documents, cash flow, credit policy, fraud, underwriting, closing, and booking without claiming replacement of the bank's full commercial-lending estate.

### Q3. Why .NET?

The bank had strong enterprise .NET skills. ASP.NET Core offered performance, security, container support, async programming, OpenTelemetry, and mature integration libraries.

### Q4. Why React?

React and TypeScript supported modular customer and employee experiences, reusable design systems, responsive UX, and independent frontend delivery.

### Q5. Why GKE instead of Cloud Run for everything?

Core services and event workers required standardized networking, policy, canary release, workload isolation, and sustained processing. Cloud Run remained appropriate for bounded services and burst workers.

### Q6. Why Spanner?

High availability, strong transaction consistency, horizontal scale, and relational modeling for application and decision state. We still evaluated schema and latency carefully.

### Q7. Why not put documents in Spanner?

Cloud Storage is more appropriate for large immutable objects. Spanner stored metadata and business state.

### Q8. Why Pub/Sub?

Event-driven long-running workflows, service decoupling, retries, multiple consumers, and scalable delivery. Consumers were idempotent because delivery is at least once.

### Q9. How did you prevent duplicate bureau pulls?

Idempotency, request reference, valid inquiry window, timeout-status reconciliation, and permissible-purpose audit.

### Q10. How did you handle long-running applications?

Explicit application state, persisted workflow checkpoints, domain events, timeout/reminder tasks, and no distributed transaction across days.

### Q11. How did you make booking safe?

Idempotent external correlation ID, outcome-unknown state, servicing status query, reconciliation, and no blind retry.

### Q12. How did Document AI work?

Cloud Storage upload, malware scan, classification, extraction, confidence validation, human review, normalized financial model, and lineage to source page/field.

### Q13. How did you validate extraction?

Field confidence, cross-field totals, account/owner consistency, sample QA, human review, and source-page evidence.

### Q14. How was cash flow calculated?

Normalized transaction categories, revenue deposits, recurring obligations, average balances, volatility, overdrafts, and debt-service coverage using governed formulas.

### Q15. Was AI making credit decisions?

AI supplied risk recommendations and summaries. Deterministic policy, approved models, authority rules, and human review controlled final decisions according to product and risk envelope.

### Q16. How did you ensure explainability?

Stored rule, model, data snapshot, reason codes, contributing factors, and human overrides. Decisions were reproducible.

### Q17. Could GenAI produce adverse-action reasons?

No. Reasons came from actual decision rules/model mappings and compliance-approved language.

### Q18. How did you address fair lending?

Feature review, protected-attribute exclusion, proxy testing, subgroup metrics, independent validation, override analysis, drift monitoring, and governance approval.

### Q19. What is model risk management?

Inventory, ownership, purpose, data, methodology, validation, limitations, approvals, monitoring, change control, and retirement for each model.

### Q20. How did fraud differ from credit risk?

Credit risk estimates repayment risk. Fraud determines whether applicant, business, documents, or intent may be deceptive. Both influence workflow but have different data, controls, and owners.

### Q21. How did you identify synthetic identity?

Identity-vendor signals, bureau consistency, device/phone/email/address relationships, duplicate applications, document checks, and graph/network analysis.

### Q22. What does AML AI do?

It produces customer AML-risk scores and explainability from bank-provided core, transaction, KYC, and investigation data. It complements onboarding controls rather than replacing KYC/OFAC.

### Q23. Why RAG for underwriters?

Credit policies change and case data is private/current. RAG provides authorized, versioned, cited context.

### Q24. What does MCP add?

Standardized and governed tools for agents to retrieve application, cash-flow, policy, and case data. Tool services still enforce authorization.

### Q25. Could an agent approve a loan?

Not independently. It can prepare the case and draft notes. The Credit Decision Service validates policy and authority, and required humans approve exceptions.

### Q26. How did you prevent cross-customer data leakage?

Application-scoped authorization, tool-level checks, metadata-filtered retrieval, prompt isolation, tests, and audit.

### Q27. How did you handle PII in prompts?

Minimize fields, use approved model endpoints, role-based retrieval, audit, restricted retention, and redaction where identity is not needed.

### Q28. How did you secure GCP?

IAM federation, MFA, GKE Workload Identity, Shared VPC, private clusters, VPC Service Controls, KMS, Secret Manager, Cloud Armor, Security Command Center, and centralized audit.

### Q29. Why Confidential Computing?

For selected high-sensitivity inference or analytics, it protected data in use through Confidential VMs/GKE Nodes. It was an additional control, not a replacement for IAM and encryption.

### Q30. How did you separate prod/nonprod data?

Separate projects/networks, synthetic data, masking/tokenization, controlled test fixtures, and no casual production copy.

### Q31. How did you govern API partners?

Apigee authentication, quotas, versioning, schemas, certificate/key rotation, analytics, developer onboarding, and contractual SLA.

### Q32. How did you handle vendor outage?

Circuit breaker, pending state, customer-safe message, retry, manual path, SLA escalation, and no false success.

### Q33. How did you test?

Unit, component, contract, integration, golden journeys, security, accessibility, performance, resilience, model/fairness, and booking reconciliation.

### Q34. How did you test AI?

Citation, grounding, leakage, prompt injection, expired policy, unsupported statement, tool authorization, and human acceptance.

### Q35. How did you deploy models?

Registry, independent approval, shadow mode, champion/challenger, canary, monitoring, and rollback.

### Q36. How did you roll out the product?

Existing customers and lower limits in five states first, then new-to-bank, additional products, all states, and larger limits.

### Q37. What was the biggest technical challenge?

Creating a reproducible and explainable decision across documents, external vendors, models, policies, human review, and booking systems.

### Q38. What was the biggest leadership challenge?

Aligning product speed with Credit Risk, Compliance, Fraud, Model Risk, Legal, Operations, and Engineering controls.

### Q39. How did you control fixed-bid scope?

Baselined products, states, application volumes, vendors, documents, NFRs, and model responsibilities. Changes used impact-based governance.

### Q40. How did you manage underwriter resistance?

Involved them in workflow design, shadow mode, explainability, feedback loops, and positioned AI as case preparation rather than replacement.

### Q41. How did you handle policy disagreement?

Documented the issue, assigned Credit Risk decision rights, versioned the approved policy, and prevented engineering teams from inventing rules.

### Q42. How did you measure success?

Abandonment, decision time, straight-through rate, approval quality, fraud, adverse-action accuracy, cost per booked loan, booking errors, reliability, and team health.

### Q43. How did you prevent team burnout?

Scope freeze before pilot, realistic test windows, rotating hypercare, staged products/states, defect triage, and leadership escalation.

### Q44. What would you do differently?

Build the booking simulator earlier, establish adverse-action reason governance in sprint zero, and involve model validation before feature development.

### Q45. How did you calculate cloud cost?

Applications, documents/pages, API load, Spanner compute/storage, Pub/Sub/Dataflow volume, BigQuery, model calls, logging, network, and DR.

### Q46. Why not one large underwriting service?

Application, documents, fraud, financial analysis, decisioning, offer, and booking have different owners, rates, release cycles, and controls.

### Q47. How did you avoid distributed monolith?

Domain ownership, database boundaries, APIs/events, idempotency, contract tests, and limited shared business libraries.

### Q48. How did you audit decisions?

Immutable evidence snapshot with input references, rules/models, reasons, overrides, approvals, and timestamps.

### Q49. How did you handle offer changes?

Versioned offers. Changing material terms required recalculation/reapproval; accepted offers were immutable except through formal re-offer.

### Q50. How did you support multiple owners?

Invite workflow, independent identity/consent, ownership validation, completion status, and role-specific signing.

---

# 25. Scenario-Based Questions

### Q51. Applicant submits twice after timeout.

Idempotency returns existing application/submission result. Different payload with same key is rejected.

### Q52. Bureau call times out.

Mark outcome unknown, query/reference reconcile, do not automatically pull again, and preserve permissible-purpose evidence.

### Q53. Model approves but policy rule declines.

Mandatory deterministic policy takes precedence. Model cannot override a hard policy rule.

### Q54. Document extraction says revenue is USD 5M but source says USD 500K.

Confidence/validation should detect inconsistency. Hold for human verification, correct normalized data, and retain source lineage.

### Q55. Booking response times out after loan creation.

Use external correlation ID to query servicing. Do not send new create command until outcome resolved.

### Q56. A user asks AI why another applicant was declined.

Authorization denies access. The event is logged and investigated if suspicious.

### Q57. Compliance stops release due to adverse-action mismatch.

Release remains blocked. Correct mapping, assess affected cases, add regression tests, and obtain compliance sign-off.

### Q58. Straight-through rate is only 12%, not 35%.

Analyze incomplete data, KYC referrals, rule exceptions, model eligibility, vendor failures, and product segmentation. Do not lower controls merely to hit target.

### Q59. Fraud false positives rise for immigrant-owned businesses.

Pause/limit model use, perform subgroup and proxy analysis, involve model risk/compliance, correct features or threshold, add human review, and assess affected decisions.

### Q60. BigQuery analyst exports sensitive applicant data.

Revoke access, preserve audit, start incident process, assess impact, strengthen policy tags/DLP/export controls, and apply least privilege.

### Q61. Pub/Sub delivers duplicate event.

Consumer checks event ID/business version and processes idempotently.

### Q62. Product asks to launch in all states simultaneously.

Present pilot evidence and operational risk. Recommend wave rollout unless all compliance, support, vendor, and performance criteria are met.

### Q63. Relationship manager requests manual rate override.

Use authorized pricing exception workflow with limits, reason, approval, and audit. Never direct database edit.

### Q64. Vertex AI endpoint is unavailable.

Use approved fallback: rules/manual review. Do not produce unsupported automated decision. Queue model recommendation if business allows.

### Q65. Document vendor cost doubles.

Evaluate page filtering, negotiated tier, lower-cost OCR for classification, extraction reuse, alternate vendor, and unit economics without reducing control quality.

---

# 26. Final Memorization Sheet

## Project statement

```text
NovaLend is a greenfield digital small-business lending platform on GCP using .NET and React, covering application, ownership, documents, KYC/fraud, cash flow, credit decisioning, offer, e-signature, booking, funding, and AI-assisted underwriting.
```

## Core architecture

```text
Cloud CDN/Armor
 -> Apigee
 -> React apps
 -> .NET services on GKE
 -> Pub/Sub
 -> Spanner/Cloud SQL/Storage
 -> BigQuery/Dataflow
 -> Document AI/Vertex AI/AML AI
 -> existing core, bureau, KYC, servicing, GL, funding
```

## Key patterns

```text
Greenfield product architecture
DDD and domain ownership
Long-running workflow
Idempotency
Transactional outbox
Event-driven processing
Decision evidence snapshot
Document confidence and human review
Explainable credit decisioning
Fair-lending/model-risk governance
RAG and MCP
Human-in-the-loop agentic AI
Canary and shadow model rollout
Booking reconciliation
```

## Key numbers

```text
USD 125B bank assets
310K small-business customers
180K year-1 applications
420K year-2 applications
13.3M document pages year 1
1,400 RPS peak
460 underwriters/analysts
66-person peak team
24-month program
USD 17.9M fixed-bid baseline
USD 330K-665K monthly GCP run-cost range
```

## Best interview statement

> The hardest part was not building a form and calling a credit bureau. It was creating a secure, explainable, reproducible lending decision across identity, ownership, documents, cash flow, policy, models, human authority, closing, and booking while delivering a simple customer experience.

---

# 27. Personal Credibility Checklist

Before interview, be ready to explain:

- Why the project is greenfield
- Product and customer journey
- Small-business lending workflow
- Beneficial owners and guarantors
- Document AI pipeline
- Cash-flow analysis
- Credit rules versus ML
- adverse-action controls
- fraud/KYC/AML distinctions
- model risk and fair lending
- .NET/GKE/Apigee/Pub/Sub/Spanner choices
- React architecture
- BigQuery/Dataflow/Vertex AI
- RAG/MCP/agent restrictions
- booking and funding idempotency
- cost and team model
- pilot and rollout
- realistic issues and leadership responses

If asked whether the exact program was implemented for a named bank, answer truthfully:

> This is a representative greenfield banking portfolio case study based on realistic digital-lending patterns. It demonstrates how I would architect and lead the platform end to end.
