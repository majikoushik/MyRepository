# SentinelPay Banking Payments Modernization Program

## Brownfield AWS Architecture and Engineering Manager Interview Study Guide

**Prepared for:** Koushik Chandra Maji  
**Target roles:** Engineering Manager, Senior Engineering Manager, Solution Architect, Payments Modernization Architect  
**Project type:** Brownfield banking modernization with greenfield AI capabilities  
**Primary domain:** US banking, payments, financial crime, instant payments, payment operations  
**Technology stack:** AWS, Java 21, Spring Boot 3, React, Amazon EKS, Amazon MSK, Aurora PostgreSQL, DynamoDB, ElastiCache, Amazon Bedrock, SageMaker, Neptune, OpenSearch, DevSecOps

---

> **Portfolio disclosure:** SentinelPay is a representative banking portfolio case study created for interview preparation. The bank, volumes, budgets, incidents, outcomes, and internal names are realistic planning assumptions, not claims about a named institution. Present it as an anonymized or representative program unless you performed substantially equivalent work and can truthfully describe it.

---

# 1. Executive Summary

## 1.1 Project name

**SentinelPay: Real-Time Payments and Intelligent Financial Crime Modernization Platform**

Resume-friendly title:

**Modernization of a legacy US banking payment hub into an AWS-based, event-driven, real-time payments platform using Spring Boot, React, Amazon EKS, Amazon MSK, ISO 20022, SageMaker, Neptune, and Amazon Bedrock.**

## 1.2 Representative client

A top-20 US regional bank with:

- USD 180 billion in assets
- 6.8 million retail customers
- 420,000 small-business customers
- 46,000 commercial and treasury customers
- 580 branches
- Operations across 14 states
- Retail, commercial, wealth, mortgage, card, and treasury lines of business

## 1.3 Program classification

```text
80% Brownfield modernization
15% platform re-engineering
5% greenfield AI and fraud innovation
```

Brownfield scope:

- COBOL payment modules
- CICS and DB2 payment state
- Java EE payment gateway
- IBM MQ integrations
- Oracle operations database
- ACH, wire, book transfer, and bill-payment processing
- Existing fraud and sanctions systems
- Batch settlement, reconciliation, and general-ledger posting
- Historical payment and investigation data

Greenfield scope:

- FedNow instant-payment support
- ISO 20022 canonical payment model
- Event-driven fraud decisioning
- Graph-based mule-account detection
- Payment Operations Command Center
- AI investigation copilot
- Agent-assisted payment exception resolution

FedNow went live on July 20, 2023 and enables participating US financial institutions to offer instant payments with near-real-time interbank clearing and settlement on a 24x7x365 basis. citeturn20search142turn20search144

## 1.4 Existing platform

The bank's **Enterprise Payment Processing Gateway**, or **EPPG**, had evolved over 16 years. It handled ACH, domestic wires, internal book transfers, bill payments, and corporate bulk payments through a combination of mainframe processing, Java EE services, IBM MQ, Oracle, SOAP, SFTP, and scheduled batches.

The platform was reliable for traditional batch processing but was not designed for:

- Continuous 24x7x365 processing
- Instant payment irrevocability and response times
- ISO 20022-rich messages
- Real-time fraud scoring
- Elastic scaling
- Unified payment status
- Modern digital-channel APIs
- Rapid release cycles

## 1.5 Modernization objective

Build a modern payment orchestration layer on AWS while retaining the core deposit ledger initially. The target platform had to:

- Support FedNow and future instant payment rails
- Modernize ACH, wire, and book-transfer orchestration incrementally
- Standardize payment messages using ISO 20022 concepts
- Perform fraud, sanctions, limits, and account checks before release
- Operate 24x7x365
- Provide consistent payment status across channels
- Give operations and investigators one React-based command center
- Use AI to assist investigations without autonomously releasing suspicious payments
- Maintain financial integrity, nonrepudiation, reconciliation, and complete audit trails

## 1.6 My representative role

**Lead Solution Architect and Engineering Manager for Payments Modernization**

Responsibilities:

- Led current-state assessment and payment-flow discovery
- Defined domain decomposition and AWS target architecture
- Established ISO 20022 canonical model and payment state machine
- Designed hybrid mainframe coexistence and migration waves
- Led fixed-bid estimation and nonfunctional sizing
- Organized cross-functional teams by domain
- Governed fraud/AML integration, AI safety, security, DevSecOps, and production readiness
- Managed dependencies among digital channels, core banking, operations, fraud, compliance, and payment networks
- Led cutover, certification, hypercare, and executive reporting

## 1.7 Consistent program baseline

| Measure | Assumption |
|---|---:|
| Retail customers | 6.8 million |
| Small-business customers | 420,000 |
| Commercial/treasury customers | 46,000 |
| Daily payment instructions | 3.2 million |
| Average daily value | USD 28 billion |
| Peak all-rail traffic | 1,800 transactions/second |
| Initial instant-payment peak target | 650 transactions/second |
| Historical payment records | 7.5 billion |
| Applications in scope | 22 |
| Interfaces in scope | 185 |
| COBOL code assessed | Approximately 5.5 million lines |
| Payment operations users | 2,100 |
| Fraud investigators | 480 |
| Peak delivery team | 72 people |
| Program duration | 28 months plus 90-day enhanced support |
| Fixed-bid implementation baseline | USD 22.6 million |
| Target availability | 99.99% for instant-payment initiation and status |
| Payment decision latency | p95 below 1.5 seconds for internal decisioning |
| End-to-end FedNow target | Under network and bank-defined SLA, with bank processing budget below 2 seconds |

---

# 2. Business Context and Payment Domain

## 2.1 Payment rails in scope

### ACH

- Consumer credits and debits
- Payroll and direct deposit
- Bill payments
- Corporate batch origination
- Returns and notices of change

### Domestic wires

- High-value customer transfers
- Treasury and corporate instructions
- Time-sensitive settlement

### Internal book transfers

- Transfers between accounts held at the bank
- Immediate internal posting

### Bill payments

- Retail online bill payment
- Scheduled and recurring payments

### Instant payments

- FedNow credit transfer
- Request for Payment
- Payment status inquiry
- Returns and return requests
- Liquidity-management transfer support

FedNow uses ISO 20022 and supports messages including `pacs.008` customer credit transfer, `pacs.002` payment status report, `pacs.028` payment status request, `pacs.004` payment return, `pain.013` request for payment, and selected `camt` return messages. citeturn21search190turn21search191

## 2.2 Why the program mattered

The bank faced competition from fintechs and larger banks offering faster, always-available payments. It also faced increasing fraud pressure. The Federal Reserve's 2026 risk report described rising fraud attempts across payment types and highlighted account takeover, business-email compromise, social engineering, wire fraud, ACH scams, and money-mule activity. citeturn20search170

Business goals:

- Launch instant payments safely
- Reduce payment status calls
- Reduce manual investigation time
- Improve straight-through processing
- Reduce duplicate and misrouted payments
- Increase product-release speed
- Improve audit and regulatory evidence
- Reduce mainframe change burden

## 2.3 Scope boundaries

### In scope

- Payment initiation and validation
- Payment orchestration
- Routing and rail selection
- Fraud and sanctions integration
- Limits and velocity checks
- Payment status
- Exceptions and repairs
- Returns and inquiries
- Reconciliation
- Channel APIs
- Operations and investigator UI
- FedNow connectivity
- Mainframe adapters

### Out of scope

- Replacement of the core deposit ledger
- Replacement of the enterprise AML case-management platform
- Card authorization network replacement
- International SWIFT cross-border payments in the first release
- Loan servicing
- Full general-ledger replacement

This boundary made the project credible. It modernized the payment hub without claiming to replace the entire bank.

---

# 3. Existing System Assessment

## 3.1 Existing architecture

```mermaid
flowchart TB
    classDef actor fill:#E8F1FB,stroke:#3973AC,color:#102A43
    classDef channel fill:#E6FFFA,stroke:#2C7A7B,color:#173F3F
    classDef legacy fill:#FFF4E5,stroke:#C77800,color:#4A2A00
    classDef data fill:#F3E8FF,stroke:#805AD5,color:#2D1B4E
    classDef enterprise fill:#EBF8FF,stroke:#3182CE,color:#1A365D
    classDef rail fill:#E9F5E9,stroke:#2F855A,color:#173F2A
    classDef ops fill:#EDF2F7,stroke:#4A5568,color:#1A202C
    classDef risk fill:#FDECEC,stroke:#C53030,color:#742A2A

    subgraph USERS["Customers, bankers, and payment operations"]
        Retail["Retail and small-business customers"]
        Corporate["Commercial and treasury customers"]
        Bankers["Branch and call-center bankers"]
        Operations["Payment operations and repair analysts"]
        Investigators["Fraud and AML investigators"]
    end

    subgraph CHANNELS["Payment initiation and inquiry channels"]
        Mobile["Mobile banking"]
        Online["Online banking"]
        Branch["Branch / call-center desktop"]
        Treasury["Corporate and treasury portal"]
        Bulk["Corporate bulk files<br/>SFTP and fixed-width formats"]
    end

    subgraph EPPG["Enterprise Payment Processing Gateway — distributed data-center estate"]
        subgraph EDGE["Channel and presentation tier"]
            DMZ["Bank DMZ and channel gateways<br/>SOAP • proprietary XML • MQ • SFTP • files"]
            JavaGateway["Java EE Payment Gateway<br/>authentication context, validation,<br/>routing and channel-specific mapping"]
            OpsUI["JSP / older JavaScript operations screens<br/>status, repair and investigation views"]
            StatusMap["Channel-specific status translation<br/>host codes mapped independently"]
        end

        subgraph HOST["Mainframe payment-processing tier"]
            CICS["CICS transactions<br/>synchronous payment control"]
            COBOL["COBOL payment modules<br/>ACH • wire • book transfer • bill pay"]
            MQ["IBM MQ<br/>commands, replies and file triggers"]
            HostRules["Embedded business rules<br/>routing, cut-off and exception logic"]
        end

        subgraph STORES["Shared operational state"]
            DB2["DB2 payment state<br/>host codes and posting references"]
            Oracle["Oracle operations database<br/>exceptions, repair and inquiry data"]
            Files["Shared files and archives<br/>network files, reports and extracts"]
        end

        subgraph BATCH["Cut-off, settlement, and accounting cycle"]
            ControlM["Control-M scheduler"]
            ETL["Informatica / custom ETL<br/>and batch interfaces"]
            Recon["Batch reconciliation<br/>control totals and exception reports"]
            GLFeed["General-ledger posting files<br/>and settlement accounting"]
        end

        subgraph SUPPORT["Operations, security, and delivery"]
            HSM["On-premises HSM<br/>payment keys and cryptographic operations"]
            Access["Bank IAM and mainframe access<br/>privileged roles and service identities"]
            Logs["Server-specific logs<br/>incomplete end-to-end correlation"]
            Deploy["8–10 week release cycle<br/>10–14 hour production deployment"]
        end
    end

    subgraph BANK["Existing bank systems and control services"]
        Customer["Customer and account master"]
        Core["Core deposit ledger<br/>balance, hold and posting"]
        Fraud["Legacy fraud rules engine"]
        Sanctions["Sanctions / AML screening"]
        CaseMgmt["Fraud / AML case management"]
        GeneralLedger["Enterprise general ledger"]
    end

    subgraph NETWORKS["Payment networks and counterparties"]
        ACH["ACH operator"]
        Fedwire["Fedwire gateway"]
        BillPay["Bill-pay network"]
        Correspondents["Correspondent banks"]
    end

    Retail --> Mobile
    Retail --> Online
    Corporate --> Treasury
    Corporate --> Bulk
    Bankers --> Branch
    Operations --> OpsUI
    Investigators --> OpsUI

    Mobile --> DMZ
    Online --> DMZ
    Branch --> DMZ
    Treasury --> DMZ
    Bulk --> DMZ
    DMZ --> JavaGateway
    JavaGateway --> StatusMap
    StatusMap --> CICS
    JavaGateway <--> MQ
    OpsUI --> Oracle
    OpsUI --> JavaGateway

    CICS --> COBOL
    MQ <--> COBOL
    COBOL --> HostRules
    COBOL <--> DB2
    JavaGateway <--> Oracle
    MQ <--> Oracle
    COBOL <--> Files

    COBOL <--> Customer
    COBOL <--> Core
    COBOL --> Fraud
    COBOL --> Sanctions
    Fraud --> CaseMgmt
    Sanctions --> CaseMgmt
    COBOL -. cryptographic request .-> HSM

    COBOL <--> ACH
    COBOL <--> Fedwire
    COBOL <--> BillPay
    COBOL <--> Correspondents

    ControlM --> ETL
    ControlM --> COBOL
    DB2 --> ETL
    Oracle --> ETL
    Files --> ETL
    ETL --> Recon
    ACH --> Recon
    Fedwire --> Recon
    BillPay --> Recon
    Recon --> GLFeed
    GLFeed --> GeneralLedger

    Access -. authenticates and authorizes .-> JavaGateway
    Access -. privileged access .-> CICS
    Logs -. partial visibility .-> JavaGateway
    Logs -. partial visibility .-> CICS
    Logs -. partial visibility .-> MQ
    Deploy -. deploys .-> JavaGateway
    Deploy -. coordinated change .-> COBOL

    SyncRisk["Synchronous cascade<br/>one slow control can time out the payment"]:::risk
    BatchRisk["Batch and cut-off coupling<br/>state may remain stale until cycle completion"]:::risk
    StatusRisk["Inconsistent customer status<br/>same host code translated differently"]:::risk
    RetryRisk["Weak cross-system idempotency<br/>retries can create duplicate work/messages"]:::risk
    InvestigationRisk["Fragmented investigation<br/>six or seven screens per payment"]:::risk
    ObservabilityRisk["No consistent correlation ID<br/>across Java, MQ, COBOL, DB and rail"]:::risk

    SyncRisk -.-> CICS
    BatchRisk -.-> ControlM
    StatusRisk -.-> StatusMap
    RetryRisk -.-> MQ
    InvestigationRisk -.-> OpsUI
    ObservabilityRisk -.-> Logs

    class Retail,Corporate,Bankers,Operations,Investigators actor
    class Mobile,Online,Branch,Treasury,Bulk channel
    class DMZ,JavaGateway,OpsUI,StatusMap,CICS,COBOL,MQ,HostRules,ControlM,ETL,Recon,GLFeed legacy
    class DB2,Oracle,Files data
    class Customer,Core,Fraud,Sanctions,CaseMgmt,GeneralLedger enterprise
    class ACH,Fedwire,BillPay,Correspondents rail
    class HSM,Access,Logs,Deploy ops
```

The legacy estate was not merely a mainframe application. It was a distributed transaction chain spanning channels, Java EE, synchronous CICS/COBOL processing, IBM MQ, shared DB2 and Oracle state, control services, network gateways, and cut-off-driven reconciliation. Financial posting protection existed, but customer status, operational work, and downstream messages could still diverge or remain ambiguous during timeouts and retries.

## 3.2 Existing technology

- IBM z/OS
- COBOL and CICS
- DB2
- IBM MQ
- Java EE application servers
- Oracle
- JSP and older JavaScript operations screens
- Control-M scheduling
- Informatica and custom ETL
- SOAP and proprietary XML
- SFTP and fixed-width files
- Hardware Security Modules in bank data centers

## 3.3 Existing operational profile

| Metric | Baseline |
|---|---:|
| Release frequency | Every 8 to 10 weeks |
| Regression cycle | Approximately 3 weeks |
| Production deployment | 10 to 14 hours |
| Change lead time | 10 to 16 weeks |
| Monthly payment incidents | 130 to 170 |
| P1/P2 incidents | 9 to 13 per quarter |
| Mean time to restore | 3.8 hours |
| Manual payment exceptions | Approximately 31,000/day |
| Investigator average case time | 28 minutes |
| Payment status calls | Approximately 210,000/month |

## 3.4 Existing problems

### Batch coupling

ACH and reconciliation were tightly coupled to cut-off schedules and end-of-day cycles. Some state transitions were only visible after batch completion.

### Inconsistent status model

Channels translated internal host codes independently, producing different customer messages for the same payment.

### Synchronous cascade

A payment request could synchronously call:

```text
Customer validation
 -> Account validation
 -> Limits
 -> Fraud
 -> Sanctions
 -> Core hold/posting
 -> Rail adapter
```

One slow dependency caused the entire chain to time out.

### Weak idempotency

Some retries created duplicate work items or duplicate downstream messages, even when financial posting protection prevented duplicate settlement.

### Fragmented investigations

Investigators switched among six or seven tools to understand one payment.

### Limited fraud context

The rules engine evaluated a transaction mostly in isolation and struggled with device, beneficiary, account-network, and cross-channel relationships.

### Poor observability

Logs were server-specific and correlation IDs were not propagated consistently across MQ, COBOL, Java, database, and rail adapters.

## 3.5 Assessment approach

The assessment lasted ten weeks.

### Weeks 1 to 2: Business and operations

- Payment-product workshops
- Operations shadowing
- Fraud-investigator journey mapping
- Return and exception analysis
- Cut-off and holiday process review

### Weeks 3 to 5: Application and code discovery

- COBOL module inventory
- CICS transaction map
- Java service inventory
- MQ queue and topic catalog
- Database and stored-procedure assessment
- Scheduler and batch dependency analysis

### Weeks 6 to 7: Data and integration

- Payment message profiling
- State-code mapping
- Duplicate and repair analysis
- Interface catalog
- Payment-volume and peak analysis

### Week 8: Security and controls

- IAM and privileged access
- HSM and key usage
- Nonrepudiation
- Audit evidence
- PCI scope
- Data-retention and masking

### Weeks 9 to 10: Target options and roadmap

- Retain/refactor/replace decisions
- Domain boundaries
- Migration waves
- Target NFRs
- Estimate and risk register

## 3.6 Assessment outputs

- Current-state payment architecture
- Payment life-cycle and state map
- 185-interface catalog
- COBOL business-rule inventory
- Batch dependency graph
- Fraud and sanctions decision-flow map
- Data lineage and reconciliation map
- PCI and security scope map
- AWS cloud-readiness score
- Target architecture and migration roadmap
- ROM and fixed-bid estimate

---

# 4. Fixed-Bid Estimation and Budget

## 4.1 Estimation sequence

```text
Assessment
 -> target blueprint
 -> domain and interface decomposition
 -> NFR and certification plan
 -> work breakdown
 -> team and schedule model
 -> risk pricing
 -> fixed-bid baseline
```

## 4.2 Work breakdown

1. AWS landing zone and regulated workload foundation
2. Shared DevSecOps and observability platform
3. Payment API and channel integration
4. Canonical ISO 20022 payment model
5. Payment initiation and orchestration
6. Account, limits, and beneficiary validation
7. Fraud and sanctions decisioning
8. FedNow adapter and certification
9. ACH/wire adapters
10. Posting and mainframe anti-corruption layer
11. Payment status and notifications
12. Operations and investigator portals
13. Reconciliation and settlement
14. AI/ML and graph fraud capabilities
15. Data migration and history access
16. Performance, resilience, security, and DR
17. Cutover, training, hypercare, and retirement

## 4.3 Fixed-bid baseline

| Cost area | Baseline |
|---|---:|
| Assessment, architecture, and product design | USD 1.35M |
| AWS foundation, network, DevSecOps, SRE | USD 1.85M |
| Spring Boot payment services | USD 5.10M |
| React portals and channel experience | USD 1.65M |
| Integration and rail adapters | USD 2.55M |
| Mainframe adapters and coexistence | USD 1.65M |
| Fraud/AML integration and AI/ML | USD 2.20M |
| Data, reconciliation, and reporting | USD 1.35M |
| Testing, certification, performance, and security | USD 2.10M |
| Rollout, training, and hypercare | USD 1.10M |
| Program management and governance | USD 0.95M |
| Contingency approximately 12% | USD 2.65M |
| **Total** | **USD 22.50M** |

Rounded commercial baseline: **USD 22.6 million**.

## 4.4 Estimation risks

- Undocumented COBOL rules
- Payment network certification windows
- Mainframe posting latency
- Fraud-model false positives
- ISO 20022 mapping complexity
- Reconciliation differences
- 24x7 operating model
- HSM and key-management integration
- Cross-channel idempotency
- Performance under payroll and holiday bursts

## 4.5 Team model

Peak 72-person team:

- 4 engineering managers/delivery leads
- 5 architects
- 24 Java/Spring Boot engineers
- 7 React engineers
- 7 integration/mainframe engineers
- 6 data/ML engineers
- 5 DevOps/SRE engineers
- 10 QA/performance engineers
- 2 security specialists
- 2 business analysts/product specialists

---

# 5. Target Architecture

```mermaid
flowchart TB
    classDef actor fill:#E8F1FB,stroke:#3973AC,color:#102A43
    classDef edge fill:#E6FFFA,stroke:#2C7A7B,color:#173F3F
    classDef domain fill:#E9F5E9,stroke:#2F855A,color:#173F2A
    classDef event fill:#FFF4E5,stroke:#C77800,color:#4A2A00
    classDef data fill:#F3E8FF,stroke:#805AD5,color:#2D1B4E
    classDef fraud fill:#FFF5F7,stroke:#D53F8C,color:#702459
    classDef hybrid fill:#FDECEC,stroke:#C53030,color:#742A2A
    classDef rail fill:#EBF8FF,stroke:#3182CE,color:#1A365D
    classDef platform fill:#EDF2F7,stroke:#4A5568,color:#1A202C

    subgraph CONSUMERS["Customers, bank users, channels, and partners"]
        Retail["Retail / small-business<br/>mobile and online banking"]
        Corporate["Commercial / treasury<br/>portal and bulk origination"]
        Bankers["Branch and call-center channels"]
        OpsUsers["Payment operations<br/>repair and reconciliation users"]
        Investigators["Fraud / AML investigators"]
        PartnerAPIs["Approved partner and channel APIs"]
    end

    subgraph EDGE["Digital edge, identity, and API control plane"]
        CloudFront["Amazon CloudFront<br/>React asset delivery and edge caching"]
        WAF["AWS WAF + Shield<br/>DDoS and application-layer protection"]
        Identity["Bank identity platform + IAM Identity Center<br/>customer token context, workforce MFA and SoD"]
        APIGW["Amazon API Gateway<br/>authentication context, schema validation,<br/>throttling, versioning and strangler routing"]
        OpsPortal["React Payment Operations<br/>and Investigator Command Center"]
    end

    subgraph AWSPLATFORM["AWS regulated payment workload boundary"]
        subgraph CONTROL["Payment control plane — Java 21 / Spring Boot 3 on Amazon EKS"]
            Initiation["Payment Initiation<br/>canonical command, payment ID,<br/>request fingerprint and idempotency"]
            Orchestration["Payment Orchestration<br/>explicit state machine, saga,<br/>state guards and outcome-unknown handling"]
            Validation["Account and Funds Validation"]
            Limits["Limits, Entitlements<br/>and Beneficiary controls"]
            FraudDecision["Fraud Decisioning<br/>rules, behavioral and graph signals"]
            SanctionsDecision["Sanctions / AML orchestration<br/>fail-safe policy and evidence"]
            RailRouting["Rail Routing<br/>product, cut-off, value and availability"]
            Posting["Posting Adapter<br/>hold, debit, credit and reference correlation"]
            Status["Payment Status<br/>canonical customer-safe state"]
            Returns["Returns, Investigations<br/>exceptions and four-eyes repair"]
            Reconciliation["Reconciliation and Settlement<br/>six-layer matching and control totals"]
            Notification["Notification Service<br/>idempotent customer/operations messaging"]
            Audit["Audit and Evidence<br/>decision, rule/model, override and message hash"]
        end

        subgraph EVENTS["Event and durable-work backbone"]
            MSK["Amazon MSK<br/>ordered payment lifecycle events,<br/>replay and schema compatibility"]
            SQS["Amazon SQS<br/>bounded work queues, retries and DLQs"]
            EventBridge["Amazon EventBridge<br/>platform and low-volume integration events"]
            Outbox["Transactional Outbox Publisher<br/>state and event committed atomically"]
            EventWorkers["AWS Lambda / ECS Fargate<br/>bounded transformations and isolated workers"]
        end

        subgraph STORES["Domain-owned operational and evidence stores"]
            Aurora["Aurora PostgreSQL<br/>domain-owned payment state, exceptions,<br/>reconciliation and outbox records"]
            Dynamo["Amazon DynamoDB<br/>idempotency, status read model,<br/>velocity counters and channel metadata"]
            Redis["ElastiCache for Redis<br/>limits/reference cache and command-center acceleration"]
            OpenSearch["Amazon OpenSearch<br/>payment and case search projections"]
            S3["Amazon S3 data lake / archive<br/>history, analytics and Object Lock evidence"]
        end

        subgraph FINCRIME["Financial crime, AI, and analytical intelligence"]
            Rules["Deterministic fraud and velocity rules"]
            SageMaker["Amazon SageMaker<br/>real-time models, registry,<br/>explainability and drift monitoring"]
            Neptune["Amazon Neptune<br/>account, device and beneficiary graph"]
            AIGateway["AI Gateway<br/>role policy, redaction, budget,<br/>prompt/tool audit and safety filters"]
            Bedrock["Amazon Bedrock<br/>approved investigator-assistance models"]
            RAG["RAG retrieval<br/>procedures, ISO guidance, cases and runbooks"]
            MCP["Curated MCP tools<br/>payment, fraud and operations<br/>read-only by default"]
        end

        subgraph RAILSERVICES["Canonical ISO 20022 and rail adapters"]
            Mapper["ISO 20022 canonical model<br/>validation, versioning and rail mapping"]
            FedNowAdapter["FedNow adapter<br/>pacs / pain / camt messages"]
            ACHAdapter["ACH adapter<br/>batch, same-day, returns and NOC"]
            WireAdapter["Domestic wire adapter<br/>high-value and dual-control flow"]
            BillPayAdapter["Bill-pay adapter"]
        end
    end

    subgraph HYBRID["Brownfield coexistence and retained bank core"]
        DX["Redundant AWS Direct Connect<br/>site-to-site VPN fallback"]
        ACL["Mainframe Anti-Corruption Layer<br/>canonical contracts, code translation,<br/>deduplication and correlation"]
        LegacyGateway["IBM MQ / CICS adapters<br/>COBOL and Java EE legacy payment functions"]
        Core["Retained core deposit ledger<br/>account, balance, hold and posting"]
        Customer["Customer / account master"]
        DB2["DB2 payment history and host state"]
        GL["Enterprise general ledger"]
        BankHSM["Bank HSM<br/>retained payment-key operations"]
        ExistingCrime["Existing sanctions, AML case<br/>and control services"]
    end

    subgraph NETWORKS["Payment networks and settlement ecosystem"]
        FedNow["FedNow service / bank gateway"]
        ACH["ACH operator"]
        Fedwire["Fedwire gateway"]
        BillPay["Bill-pay network and correspondents"]
        Settlement["Rail acknowledgments,<br/>returns and settlement reports"]
    end

    subgraph PLATFORM["Cross-cutting AWS foundation"]
        Accounts["AWS Organizations + Control Tower<br/>network, security, log archive,<br/>payment, fraud/data and DR accounts"]
        Network["Multi-AZ VPC • private subnets • Network Firewall<br/>VPC endpoints • controlled egress • segmented PCI/payment zones"]
        Crypto["IAM roles / EKS Pod Identity • KMS<br/>CloudHSM • Secrets Manager • certificate rotation"]
        Observe["CloudWatch • X-Ray / OpenTelemetry<br/>Prometheus / Grafana • payment-state-age and rail-SLA dashboards"]
        Security["CloudTrail • GuardDuty • Security Hub<br/>Config • Inspector • Macie • SIEM integration"]
        Delivery["GitOps • ECR • Terraform/CDK • signed images<br/>SAST/SCA/DAST • SBOM • contract/certification gates"]
        Resilience["Three-AZ runtime • warm standby region<br/>replicated critical state • pretested rail connectivity<br/>split-brain prevention and reconciliation gates"]
    end

    Retail --> WAF
    Corporate --> WAF
    Bankers --> WAF
    PartnerAPIs --> WAF
    OpsUsers --> WAF
    Investigators --> WAF
    WAF --> CloudFront
    CloudFront --> OpsPortal
    WAF --> APIGW
    OpsPortal --> APIGW
    Identity -. tokens, claims and workforce roles .-> APIGW
    Identity -. workforce session .-> OpsPortal

    APIGW --> Initiation
    APIGW --> Status
    APIGW --> Returns
    APIGW --> Reconciliation
    APIGW --> Audit
    Initiation --> Dynamo
    Initiation --> Orchestration
    Orchestration --> Validation
    Orchestration --> Limits
    Orchestration --> FraudDecision
    Orchestration --> SanctionsDecision
    Validation -. decision .-> Orchestration
    Limits -. decision .-> Orchestration
    FraudDecision -. decision .-> Orchestration
    SanctionsDecision -. decision .-> Orchestration
    Orchestration --> Aurora
    Aurora --> Outbox
    Outbox --> MSK

    MSK -->|decision, posting and rail outcomes| Orchestration
    MSK -->|payment-posting-requested| Posting
    MSK -->|payment-posted| RailRouting
    MSK --> Status
    MSK --> Returns
    MSK --> Reconciliation
    MSK --> Notification
    MSK --> Audit
    SQS --> Notification
    SQS --> Returns
    SQS --> EventWorkers
    EventBridge --> EventWorkers
    EventWorkers --> MSK
    EventBridge --> Audit
    Status --> Dynamo
    Status --> OpenSearch
    Returns --> Aurora
    Returns --> OpenSearch
    Reconciliation --> Aurora
    Notification --> Dynamo
    Audit --> S3
    Limits <--> Redis
    Posting --> Aurora

    FraudDecision --> Rules
    FraudDecision --> SageMaker
    SageMaker --> Neptune
    SanctionsDecision <--> DX
    MSK --> Neptune
    MSK --> S3

    APIGW --> AIGateway
    AIGateway --> Bedrock
    AIGateway --> RAG
    RAG --> OpenSearch
    RAG --> S3
    AIGateway --> MCP
    MCP -. allow-listed API/tool calls only .-> APIGW
    AIGateway --> Audit
    Investigators -. human review and approval .-> OpsPortal

    RailRouting --> Mapper
    Mapper --> FedNowAdapter
    Mapper --> ACHAdapter
    Mapper --> WireAdapter
    Mapper --> BillPayAdapter
    FedNowAdapter <--> FedNow
    ACHAdapter <--> ACH
    WireAdapter <--> Fedwire
    BillPayAdapter <--> BillPay
    FedNow --> Settlement
    ACH --> Settlement
    Fedwire --> Settlement
    BillPay --> Settlement
    Settlement --> Reconciliation
    FedNowAdapter --> MSK
    ACHAdapter --> MSK
    WireAdapter --> MSK
    BillPayAdapter --> MSK

    APIGW -. legacy route for capabilities not yet strangled .-> ACL
    Posting <--> ACL
    MSK <--> ACL
    ACL <--> DX
    DX <--> LegacyGateway
    LegacyGateway <--> Core
    LegacyGateway <--> Customer
    LegacyGateway <--> DB2
    LegacyGateway <--> GL
    LegacyGateway -. cryptographic operation .-> BankHSM
    DX <--> ExistingCrime

    Accounts -. governance boundary .-> Network
    Network -. private integration .-> Initiation
    Network -. isolates .-> MSK
    Network -. private access .-> Aurora
    Crypto -. workload identity and keys .-> Initiation
    Crypto -. workload identity and keys .-> Posting
    Observe -. traces .-> APIGW
    Observe -. traces .-> Orchestration
    Observe -. traces .-> MSK
    Observe -. traces .-> ACL
    Observe -. traces .-> FedNowAdapter
    Security -. correlates security evidence .-> Observe
    Delivery -. builds and deploys .-> Initiation
    Delivery -. builds and deploys .-> FedNowAdapter
    Resilience -. protects .-> MSK
    Resilience -. protects .-> Aurora
    Resilience -. recovers .-> APIGW

    class Retail,Corporate,Bankers,OpsUsers,Investigators,PartnerAPIs actor
    class CloudFront,WAF,Identity,APIGW,OpsPortal edge
    class Initiation,Orchestration,Validation,Limits,FraudDecision,SanctionsDecision,RailRouting,Posting,Status,Returns,Reconciliation,Notification,Audit,Mapper,FedNowAdapter,ACHAdapter,WireAdapter,BillPayAdapter domain
    class MSK,SQS,EventBridge,Outbox,EventWorkers event
    class Aurora,Dynamo,Redis,OpenSearch,S3 data
    class Rules,SageMaker,Neptune,AIGateway,Bedrock,RAG,MCP fraud
    class DX,ACL,LegacyGateway,Core,Customer,DB2,GL,BankHSM,ExistingCrime hybrid
    class FedNow,ACH,Fedwire,BillPay,Settlement rail
    class Accounts,Network,Crypto,Observe,Security,Delivery,Resilience platform
```

The target deliberately separates the customer request path, the durable payment lifecycle, the retained core-posting boundary, and the external rail outcome. A successful API response is never used as a substitute for committed payment state, core-posting evidence, or rail acknowledgment.

**Initiation path:** channel → WAF/API Gateway → Payment Initiation → idempotency check → explicit orchestration state → transactional outbox → ordered MSK event.

**Decision and posting path:** orchestration → account/funds, limits, fraud, and sanctions decisions → mainframe anti-corruption layer → retained core ledger posting → correlated posting event.

**Rail path:** payment event → rail routing → ISO 20022 mapping → rail-specific adapter → network acknowledgment/status → state update, customer-safe status, notification, and reconciliation.

**Brownfield coexistence path:** API Gateway or MSK → anti-corruption layer → Direct Connect → IBM MQ/CICS/COBOL. Capabilities not yet migrated remain behind the same canonical API and status model.

**Investigation path:** operations portal → API Gateway → payment timeline, fraud/sanctions evidence, rail messages, reconciliation status, and governed Bedrock/RAG/MCP assistance. High-risk release and repair remain human-authorized, audited domain commands.

AWS publishes a payment-system modernization pattern using WAF, API Gateway, EKS, RDS, ElastiCache, MSK, ECR, IAM, KMS, Secrets Manager, CloudWatch, OpenSearch, and Direct Connect, which supports the broad credibility of this target design. citeturn21search176

## 5.1 Architecture principles

- Financial integrity before throughput
- Idempotency at every external boundary
- Event-driven orchestration with explicit state
- No shared transactional database across domains
- Canonical message model with rail-specific adapters
- Core ledger retained until a separate modernization decision
- Immutable audit and traceability
- Human approval for high-risk overrides
- Multi-AZ operation and tested regional recovery
- Security and compliance as platform capabilities

## 5.2 Nonfunctional requirements

| Attribute | Target |
|---|---|
| Availability | 99.99% for instant-payment initiation/status |
| Internal decision latency | p95 under 1.5 sec, p99 under 2.5 sec |
| Payment state write durability | No acknowledged payment lost |
| Peak throughput | 1,800 TPS all rails, 650 TPS instant initial |
| Duplicate settlement | Zero tolerance |
| RTO | 30 minutes for instant payment control plane |
| RPO | Near zero for committed payment state through synchronous/multi-AZ design and replicated event log |
| Audit | Every decision, model, rule, override, and outbound message traceable |
| Release | Weekly train; emergency controlled hotfix path |
| Security | Encryption, least privilege, mTLS at selected boundaries, HSM-backed keys |

---

# 6. AWS Service Selection

## 6.1 Amazon EKS

Used for core Spring Boot payment services because the program had more than 25 independently deployable APIs and workers, required controlled canary releases, workload isolation, autoscaling, and standardized sidecars/policies.

Not everything ran on EKS. Lambda handled short event transformations; ECS/Fargate remained an option for isolated workers.

## 6.2 Amazon MSK

Used for durable payment events, partition-based ordering, replay, and independently scalable consumers.

AWS describes financial transaction architectures using EKS and MSK to process variable, high-volume asynchronous workloads and scale consumers based on Kafka lag. citeturn21search172

Partition key:

```text
paymentId for payment lifecycle ordering
accountId for selected account-centric events
```

Core topics:

```text
payment-initiated
payment-validated
fraud-decisioned
sanctions-decisioned
payment-posting-requested
payment-posted
rail-submission-requested
rail-status-received
payment-completed
payment-failed
payment-returned
```

## 6.3 Aurora PostgreSQL

Used for:

- Payment orchestration state
- Exceptions and repairs
- Reconciliation
- Network reference data
- Strong relational constraints
- Operational transactions requiring ACID semantics

## 6.4 DynamoDB

Used selectively for:

- Idempotency records
- Low-latency payment status read model
- Beneficiary/device velocity counters
- Session-independent channel metadata

## 6.5 ElastiCache Redis

Used for:

- Short-lived limits cache
- Reference-data cache
- Session-independent command-center acceleration
- Distributed locks only where strictly controlled

Redis was not the financial system of record.

## 6.6 API Gateway, WAF, CloudFront

- API security and throttling
- Channel routing
- Schema and token controls
- Customer-facing DDoS protection
- Static React asset delivery

## 6.7 Direct Connect

Primary private connectivity to mainframe, core banking, HSM, and selected on-premises payment network gateways. Redundant circuits and VPN fallback were included.

## 6.8 SageMaker, Neptune, and Bedrock

- SageMaker for fraud models and MLOps
- Neptune for account/device/beneficiary relationship graph
- Bedrock for investigator copilot and operations assistance
- OpenSearch for case and payment search

AWS provides reference guidance for near-real-time fraud detection using Neptune graph data and SageMaker-hosted GNN models, illustrating why graph relationships can help identify collusive or connected fraud patterns. citeturn21search184turn21search185

---

# 7. Domain Decomposition

## 7.1 Core domains

### Payment Initiation

- Accept payment commands
- Validate channel schema
- Generate payment ID
- Apply idempotency
- Normalize into canonical command

### Payment Orchestration

- Own payment state machine
- Coordinate validations and decisions
- Handle timeouts and compensation
- Publish state changes

### Account and Funds Validation

- Account status
- Available balance
- Holds
- Debit eligibility
- Account-owner relationship

### Limits and Entitlements

- Customer limits
- Channel limits
- Velocity limits
- Product and role entitlements
- Override workflow

### Beneficiary Management

- Beneficiary creation
- Cooling period
- Verification state
- Risk metadata
- Payee history

### Fraud Decisioning

- Rule evaluation
- ML score
- Graph risk
- Step-up or review decision
- Reason codes

### Sanctions and AML Screening

- Name screening integration
- Watchlist response
- Hold/release workflow
- Case reference

### Rail Routing

- Select payment rail
- Check cutoffs and availability
- Evaluate cost, speed, limits, and customer choice

### Rail Adapters

- FedNow
- ACH
- Wire
- Bill pay
- Internal book transfer

### Payment Status

- Canonical status
- Customer-safe status
- Operations status
- Inquiry API

### Returns and Investigations

- Return request
- Payment return
- Recall/inquiry
- Error resolution

### Reconciliation and Settlement

- Internal-to-network comparison
- Posting-to-payment comparison
- Suspense handling
- GL feed

## 7.2 Supporting domains

- Notification
- Audit and evidence
- Operations case management
- Reference data
- Partner/network configuration
- Document/evidence management
- AI investigator assistant

## 7.3 Data ownership

Each domain owned its tables/read models. No service read another service's database directly.

Cross-domain access used:

- APIs
- Events
- Materialized read models
- Controlled analytical datasets

---

# 8. Payment State Machine and Financial Integrity

## 8.1 Canonical state model

```text
RECEIVED
 -> VALIDATING
 -> VALIDATED
 -> FRAUD_REVIEW / SANCTIONS_REVIEW / READY_TO_POST
 -> POSTING_REQUESTED
 -> POSTED
 -> SUBMISSION_REQUESTED
 -> SUBMITTED_TO_RAIL
 -> RAIL_ACCEPTED
 -> SETTLED
```

Terminal or exception states:

```text
REJECTED
CANCELLED
FAILED
RETURN_REQUESTED
RETURNED
MANUAL_REPAIR
```

## 8.2 Why explicit state mattered

- Prevented ambiguous host codes
- Supported customer status
- Enabled replay and recovery
- Made SLA measurement possible
- Supported complete audit
- Reduced duplicate settlement risk

## 8.3 Idempotency

Each payment command included:

```text
channelRequestId
customerId
sourceAccountId
amount
currency
requestTimestamp
idempotencyKey
```

The Idempotency Service stored:

- Key
- Request fingerprint
- Original payment ID
- Result
- Expiry

Same key and same fingerprint returned the existing result. Same key with different payload was rejected as a conflict.

## 8.4 Transactional Outbox

To avoid database/event inconsistency:

```text
Payment state update + outbox record committed in one DB transaction
 -> outbox publisher sends to MSK
 -> published flag/checkpoint updated
```

Consumers were idempotent.

## 8.5 Saga orchestration

Payment orchestration used an explicit saga, not distributed transactions.

Example:

```text
Validate account
 -> check limits
 -> fraud decision
 -> sanctions decision
 -> place hold/post debit
 -> submit to rail
```

Compensation depended on rail and state. Once an instant payment was accepted and settled, it was not treated as a simple reversible database action. Returns followed network rules.

## 8.6 Exactly-once discussion

Interview answer:

> We did not rely on a magical end-to-end exactly-once guarantee across databases, Kafka, mainframe, and external networks. We achieved effectively-once financial behavior through idempotency, unique constraints, state guards, transactional outbox, deduplication, and reconciliation.

---

# 9. ISO 20022 Canonical Model

ISO 20022 provides a structured, data-rich common language for financial messages and supports straight-through processing and richer remittance information. citeturn21search190turn21search193

## 9.1 Canonical payment fields

- Payment ID
- End-to-end ID
- Message ID
- Debtor and debtor account
- Creditor and creditor account
- Agent/institution identifiers
- Amount and currency
- Requested execution time
- Remittance information
- Purpose code
- Channel
- Risk and compliance references
- Rail-specific extension

## 9.2 Mapping pattern

```text
Channel command
 -> canonical payment object
 -> validation
 -> rail routing
 -> rail-specific mapper
 -> ISO 20022/network message
```

## 9.3 FedNow examples

- `pacs.008`: customer credit transfer
- `pacs.002`: status report
- `pacs.028`: status request
- `pacs.004`: return
- `pain.013`: request for payment
- `camt.056`: return request
- `camt.029`: return request response

## 9.4 Governance

A Payments Message Governance Board approved:

- Canonical field semantics
- Mandatory/optional mapping
- Code values
- Rail extensions
- Versioning
- Backward compatibility
- Personally identifiable information classification

---

# 10. FedNow Processing Flow

## 10.1 Outbound payment

```text
Customer submits instant payment
 -> API authentication and entitlement
 -> idempotency check
 -> account and beneficiary validation
 -> limits
 -> fraud and sanctions
 -> posting/hold decision
 -> construct pacs.008
 -> send through FedNow gateway
 -> receive pacs.002
 -> update payment state
 -> notify customer
 -> reconcile settlement
```

## 10.2 Inbound payment

```text
Receive pacs.008
 -> message and participant validation
 -> fraud/sanctions checks
 -> account validation
 -> credit posting
 -> send pacs.002 response
 -> update customer status
 -> notification
 -> reconciliation
```

## 10.3 Timeout handling

- Do not assume failure from timeout.
- Query status using network-supported inquiry flow.
- Keep state as outcome unknown.
- Prevent customer retry from causing duplicate payment.
- Escalate unresolved items to operations.

## 10.4 24x7x365 implications

- No nightly shutdown
- Rolling maintenance
- Online reference-data updates
- Continuous reconciliation
- Shift-based operations
- Active fraud and sanctions services at all times
- Liquidity monitoring weekends and holidays
- Tested regional failover

---

# 11. Legacy Coexistence and Migration

## 11.1 Strategy

Strangler Fig plus rail-by-rail and capability-by-capability migration.

## 11.2 Anti-corruption layer

```text
Spring Boot domain service
 -> canonical contract
 -> mainframe adapter
 -> MQ/CICS/COBOL
```

Legacy status and error codes were translated at the adapter boundary.

## 11.3 Migration waves

### Wave 0: AWS foundation, months 1 to 4

- Control Tower and accounts
- Network and Direct Connect
- EKS/MSK/Aurora foundation
- IAM/KMS/CloudHSM integration
- CI/CD and observability

### Wave 1: Payment status and operations, months 4 to 8

- Unified read-only payment status
- React Operations Command Center
- Correlation and audit

Low-risk first wave created value without changing settlement.

### Wave 2: Internal book transfers, months 7 to 12

- New orchestration
- Core posting adapter
- Fraud and limits integration

### Wave 3: FedNow, months 9 to 16

- New rail adapter
- 24x7 operations
- Certification
- Receive-only pilot, then send capability

### Wave 4: ACH origination, months 14 to 21

- Channel APIs
- Batch and same-day ACH orchestration
- Returns and reconciliation

### Wave 5: Domestic wires, months 18 to 25

- High-value controls
- Four-eyes approval
- Wire adapter
- Enhanced operations

### Wave 6: Legacy retirement, months 23 to 28

- Route remaining flows
- Archive history
- Retire duplicate Java EE modules and selected COBOL payment functions

## 11.4 Data migration

Not all 7.5 billion records moved to Aurora.

- Recent 24 months of searchable payment and case metadata moved to operational/search stores.
- Older history remained in compliant archive and S3 analytical zones.
- Mainframe history remained accessible through controlled history APIs during transition.

## 11.5 Parallel validation

For selected rails:

- New engine processed shadow copy
- No financial posting from shadow
- Compare routing, status, fraud reasons, sanctions outcome, and fees
- Investigate differences
- Promote only after thresholds met

## 11.6 Cutover

- Channel-level routing percentage
- Staff/customer cohort pilot
- Receive-only FedNow first where appropriate
- Canary by payment type and limit
- Last-known-good route retained
- Financial reconciliation before expanding traffic

---

# 12. Fraud and Financial Crime Architecture

## 12.1 Layered decision model

```text
Deterministic controls
 + velocity rules
 + behavioral ML
 + graph risk
 + sanctions/AML screening
 + human review
```

## 12.2 Fraud features

- Amount deviation from customer baseline
- New beneficiary
- Beneficiary age
- Device novelty
- IP and geolocation anomaly
- Session-risk score
- Recent password reset
- Velocity by account, device, beneficiary, and IP
- Time-of-day anomaly
- Account tenure
- Failed-login pattern
- Shared device or address relationships
- Prior fraud association

## 12.3 Decision outcomes

```text
ALLOW
STEP_UP_AUTHENTICATION
HOLD_FOR_REVIEW
REJECT
```

Final release of a held high-risk payment required authorized review.

## 12.4 Graph fraud

Neptune graph nodes:

- Customer
- Account
- Beneficiary
- Device
- IP address
- Phone
- Email
- Address
- Payment

Edges:

- owns
- paid
- logged_in_from
- shares_device
- shares_address
- beneficiary_of
- linked_to_case

A GNN or graph-feature model identified mule networks and hidden relationships. AWS guidance shows how Neptune and SageMaker can support near-real-time GNN fraud detection from transaction relationships. citeturn21search184turn21search185

## 12.5 MLOps

```text
Feature definitions
 -> training dataset
 -> model training
 -> model registry
 -> validation and bias checks
 -> shadow deployment
 -> champion/challenger
 -> controlled production endpoint
 -> drift and outcome monitoring
```

Metrics:

- Precision
- Recall
- Fraud loss prevented
- False-positive rate
- Customer step-up rate
- Manual review rate
- Model latency
- Subgroup performance
- Investigator-overturn rate

---

# 13. Generative AI, RAG, MCP, and Agents

## 13.1 AI use cases

### Investigator Copilot

Summarizes:

- Payment details
- Customer history
- Device and session risk
- Beneficiary history
- Fraud rules and model factors
- Graph relationships
- Prior cases

### Payment Exception Copilot

- Explains payment state
- Retrieves rail response
- Finds reconciliation mismatch
- Suggests runbook
- Drafts operations note

### Customer Support Assistant

- Generates plain-language payment status
- Uses only approved customer-safe data
- Does not reveal fraud rules

### Engineering Operations Agent

- Correlates logs, traces, Kafka lag, and network failures
- Suggests diagnostic steps
- Cannot independently change production

## 13.2 RAG sources

- Payment network procedures
- Internal operations manuals
- Fraud investigation playbooks
- Payment status and event timeline
- Customer and beneficiary risk summary
- Prior investigation notes
- Sanctions response metadata

## 13.3 AI gateway

Responsibilities:

- User authorization
- Data minimization
- Prompt versioning
- Model routing
- Guardrails
- Token budgets
- Audit
- Redaction
- Source citations

## 13.4 MCP tools

### Payment MCP

```text
get_payment_timeline(paymentId)
get_payment_status(paymentId)
get_rail_messages(paymentId)
get_reconciliation_status(paymentId)
```

### Fraud MCP

```text
get_fraud_decision(paymentId)
get_risk_factors(paymentId)
get_beneficiary_history(beneficiaryId)
get_graph_relationships(entityId)
```

### Operations MCP

```text
create_investigation_note(caseId, text)  # human-approved
assign_case(caseId, userId)              # human-approved
get_runbook(errorCode)
```

## 13.5 Agent flow: payment investigation

```text
1. Investigator opens case
2. AI Gateway checks case assignment
3. Agent retrieves payment timeline
4. Retrieves fraud and sanctions decisions
5. Retrieves beneficiary and device relationships
6. Retrieves relevant investigation playbook
7. Produces cited summary and outstanding questions
8. Investigator reviews
9. Any note or action requires confirmation
10. Audit stores model, prompt, sources, tools, and human outcome
```

## 13.6 AI restrictions

AI cannot:

- Release suspicious payment
- Override sanctions hold
- Change customer limit
- Block account autonomously
- File a regulatory report without authorized review
- Reveal fraud rules to customer-facing users

## 13.7 AI cost model

Target adoption:

- 480 investigators
- 1,100 operations users with limited copilot access
- 18,000 copilot sessions/day
- Average 3,000 input tokens and 650 output tokens
- 540,000 sessions/month

Monthly planning envelope:

| Component | Range |
|---|---:|
| Bedrock model inference | USD 70K to 145K |
| OpenSearch/vector retrieval | USD 18K to 35K |
| SageMaker endpoints/training | USD 45K to 90K |
| Neptune | USD 20K to 42K |
| Orchestration, cache, audit | USD 15K to 28K |
| **Total AI/fraud platform** | **USD 168K to 340K/month** |

Cost controls:

- Small model for classification
- Cached case summary
- Structured retrieval
- Top-k and token limits
- No LLM call for deterministic status
- Model and tool budgets per role
- Offline batch graph feature generation where appropriate

---

# 14. Security and Compliance

## 14.1 Control frameworks

- GLBA safeguards and privacy obligations
- FFIEC-aligned security and resilience expectations
- PCI DSS where cardholder-data environment is in scope
- OFAC/sanctions controls
- Bank Secrecy Act and AML operating controls
- SOC evidence
- NIST-based cybersecurity practices
- Internal model-risk management

PCI DSS provides baseline technical and operational requirements for entities that store, process, transmit, or can affect cardholder data, and the PCI SSC document library lists PCI DSS v4.0.1. citeturn21search178turn21search179

## 14.2 AWS account structure

- Security account
- Log archive account
- Network account
- Shared services account
- Nonproduction workload accounts
- Production payment account
- Production fraud/data account
- DR account/region

## 14.3 Identity

- IAM Identity Center for workforce
- MFA and conditional corporate controls
- IAM roles for workloads
- EKS Pod Identity/IRSA-style workload permissions
- Just-in-time privileged access
- Strong segregation of duties
- Break-glass with enhanced audit

## 14.4 Cryptography

- TLS/mTLS in transit
- KMS encryption at rest
- CloudHSM or bank HSM for specific payment keys
- Secrets Manager for credentials
- Automated certificate rotation
- PAN/token isolation where card data touches the platform

## 14.5 Network

- Private subnets
- No public EKS nodes or databases
- WAF and Shield at ingress
- VPC endpoints
- Controlled egress
- Direct Connect redundancy
- Network Firewall
- Segmented PCI and payment zones

## 14.6 Audit and evidence

- CloudTrail organization trail
- Application decision audit
- Payment state transitions
- Model/rule version
- User override
- HSM/key event
- Rail message hash and identifier
- Configuration changes
- Deployment and approval record

## 14.7 Security services

- GuardDuty
- Security Hub
- AWS Config
- Inspector
- Macie
- CloudWatch
- OpenSearch/SIEM integration
- Detective where appropriate

## 14.8 Fraud model governance

- Model inventory
- Data lineage
- Validation approval
- Explainability
- Performance limits
- Drift monitoring
- Champion/challenger
- Emergency rollback
- Human override review

---

# 15. DevSecOps and Deployment

## 15.1 Environments

```text
DEV
SIT
Payment Network Certification
UAT
Performance
Security Validation
Pre-Production
Production
DR
```

## 15.2 Toolchain

- GitHub Enterprise or Bitbucket
- Jenkins/AWS CodePipeline depending enterprise standard
- Maven and Gradle where standardized
- JUnit, Mockito, Testcontainers
- React Testing Library, Jest, Playwright
- SonarQube
- Snyk/Dependabot or enterprise dependency scanner
- Checkmarx/CodeQL
- Trivy or ECR scanning
- Terraform and AWS CDK selectively
- Helm and Argo CD
- ECR
- CloudWatch, X-Ray/OpenTelemetry, Prometheus/Grafana
- Pact contract testing
- WireMock and payment-network simulators

## 15.3 CI flow

```text
PR
 -> compile/lint
 -> unit tests
 -> SAST
 -> dependency/secret scan
 -> contract tests
 -> container build
 -> image scan
 -> SBOM
 -> sign image
 -> push immutable artifact to ECR
```

## 15.4 CD flow

```text
GitOps manifest promotion
 -> DEV
 -> SIT
 -> certification/UAT
 -> performance and resilience
 -> pre-prod rehearsal
 -> change approval
 -> canary/blue-green production
 -> synthetic payment tests
 -> reconciliation validation
 -> promote or rollback
```

## 15.5 Release strategies

- Canary by channel, rail, payment limit, or customer cohort
- Blue-green for React portal and selected APIs
- Feature flags for rail capabilities
- Shadow fraud model
- Receive-only FedNow pilot before send where business chose

## 15.6 Testing

- Unit tests
- API contract tests
- Event-schema tests
- Mainframe adapter tests
- Network message validation
- Golden payment flows
- Duplicate/retry tests
- Chaos tests
- Performance and soak tests
- Reconciliation tests
- Penetration tests
- DR exercises

## 15.7 Realistic DevOps incidents

### Consumer rebalance caused payment lag

Cause: aggressive autoscaling and Kafka consumer-group rebalancing.  
Resolution: lag-based scaling with stabilization windows, cooperative sticky assignment, min replicas for critical consumers, and partition-capacity review.

### Database pool exhaustion

Cause: each pod had oversized connection pool; autoscaling multiplied connections.  
Resolution: right-sized pools, RDS Proxy where suitable, concurrency limit, and load test tied to maximum pod count.

### Schema change broke an older consumer

Cause: incompatible Kafka event evolution.  
Resolution: schema registry compatibility controls, additive changes, consumer contract tests, and versioned topics only when necessary.

### Certificate expired in certification environment

Cause: manual partner certificate tracking.  
Resolution: certificate inventory, expiry alarms, Secrets Manager/ACM integration where applicable, named owner, and rotation rehearsal.

### Canary showed duplicate customer notifications

Cause: notification consumer retried after timeout but lacked idempotent send key.  
Resolution: notification idempotency table keyed by payment/event/template/channel and vendor response reconciliation.

---

# 16. Reconciliation, Settlement, and Accounting Controls

## 16.1 Reconciliation layers

1. Channel request to payment record
2. Payment record to core posting
3. Payment record to rail message
4. Rail acknowledgment to internal state
5. Settlement report to payment totals
6. General-ledger totals to settlement

## 16.2 Exception categories

- Missing posting
- Duplicate rail response
- Amount mismatch
- Unknown network status
- Unmatched return
- Settlement total mismatch
- Orphaned payment state
- Delayed GL feed

## 16.3 Control totals

For each rail and business date:

```text
count
sum of debit amounts
sum of credit amounts
fees
returns
rejections
suspense
```

## 16.4 Repair controls

- Four-eyes approval for high-value manual repair
- No direct database updates
- Repair command through audited service
- Before/after state captured
- Reason code and evidence required

---

# 17. Resilience, DR, and 24x7 Operations

## 17.1 Multi-AZ design

- EKS across three AZs
- MSK multi-AZ brokers
- Aurora Multi-AZ
- DynamoDB regional managed resilience
- Redundant Direct Connect
- Multiple NAT/egress paths where required

## 17.2 Regional recovery

Selected warm-standby design:

- Infrastructure preprovisioned in secondary region
- Replicated critical configuration and encrypted data
- Cross-region event/data strategy based on service
- DNS/API failover procedures
- Payment-network connectivity pretested
- Explicit split-brain prevention

## 17.3 Failure scenarios

- Mainframe unavailable
- Fraud endpoint slow
- Sanctions provider unavailable
- MSK partition lag
- Aurora failover
- Direct Connect failure
- FedNow gateway timeout
- Region impairment

## 17.4 Degraded-mode principles

- Never bypass sanctions screening merely for availability
- Do not guess payment outcome after network timeout
- Queue eligible non-instant work if policy allows
- Hold/reject based on approved policy
- Show customer truthful pending status
- Preserve audit and reconciliation

---

# 18. Engineering Manager Execution Plan

## 18.1 Workstreams

```text
Cloud Platform and SRE
Payment Core Services
Instant Payments/FedNow
ACH and Wire Integration
Mainframe Coexistence
Fraud, AML, and AI
React Channels and Operations
Data and Reconciliation
Security and Compliance
QA, Certification, and Performance
```

## 18.2 Cadence

- Two-week sprints
- Quarterly program increment planning
- Daily team standups
- Scrum of Scrums three times weekly
- Weekly architecture and payment-control review
- Weekly RAID review
- Biweekly security/model-risk review
- Monthly steering committee
- Release readiness board

## 18.3 Definition of Ready

- Business scenario
- Payment rail
- State transition
- Idempotency behavior
- Failure and retry behavior
- Audit requirement
- Fraud/sanctions impact
- Reconciliation impact
- Test data and acceptance criteria

## 18.4 Definition of Done

- Code and tests
- Contract and event schema
- Security scan
- Audit and telemetry
- Payment state and failure tests
- Reconciliation tests
- Runbook
- Performance baseline
- Product/control owner approval

## 18.5 Leadership issues and resolutions

### Mainframe team resistance

Included mainframe leads as domain experts, not blockers. Assigned ownership of adapter validation, business-rule extraction, and cutover runbooks.

### Digital team wanted bypass around payment orchestration

Rejected channel-specific shortcuts. Established one payment API and canonical state model to prevent inconsistent controls.

### Fraud team optimized only for catch rate

Balanced fraud loss with false positives, customer friction, investigation capacity, and latency. Created joint scorecard.

### Product requested unsafe instant-payment retry

Explained that timeout did not equal failure. Implemented status inquiry and idempotent customer retry rather than resubmission.

### Teams disagreed on Kafka versus REST

Established decision rules: immediate query response used REST; lifecycle events and decoupled processing used MSK; durable task/command queues could use SQS.

### Scope creep

Separated mandatory network/certification work from product enhancements and AI experiments. Used formal change control for the fixed bid.

### Burnout during certification

Created rotating certification support, froze noncritical scope, scheduled rehearsal, and preserved recovery time.

---

# 19. Realistic Technical and Delivery Issues

## Issue 1: Duplicate payment after customer retry

The mobile app retried after a gateway timeout. The first request had succeeded, but the response was lost.

Resolution:

- Channel idempotency key
- Request fingerprint
- Existing payment result returned
- Duplicate metrics and test scenario added

## Issue 2: Fraud service latency threatened FedNow SLA

Fraud p99 increased during payroll burst.

Resolution:

- Feature cache
- Precomputed behavioral features
- Strict model timeout
- Parallel independent checks
- Capacity scaling
- Safe decision policy when model unavailable

## Issue 3: Mainframe posting response arrived after API timeout

Resolution:

- Payment remained `POSTING_OUTCOME_UNKNOWN`
- Reconciliation/status query checked host
- No duplicate post command
- Operations queue for unresolved cases

## Issue 4: Kafka hot partition

Cause: partition by source account created extreme traffic for payroll account.

Resolution:

- Payment lifecycle topic partitioned by payment ID
- Account-level controls moved to purpose-built counter store
- Partition monitoring and load test added

## Issue 5: ISO 20022 mapping lost remittance text

Cause: legacy model truncated structured remittance.

Resolution:

- Canonical model expanded
- Rail adapter preserved structured and unstructured forms
- Contract test with maximum field lengths
- Customer UI updated

## Issue 6: Reconciliation totals differed by USD 0.01

Cause: inconsistent decimal rounding in fee calculation.

Resolution:

- `BigDecimal` with explicit scale/rounding
- Central money library
- Golden financial test cases
- No floating-point for money

## Issue 7: Investigator copilot exposed internal rule detail

Resolution:

- Role-specific prompt and retrieval policies
- Customer-facing and investigator contexts separated
- Sensitive fraud logic excluded from customer assistant
- Regression test and audit review

## Issue 8: Operations portal query overloaded Aurora

Resolution:

- Dedicated read model in OpenSearch/DynamoDB
- CQRS pattern
- Pagination and filters
- Prevent broad unbounded queries

## Issue 9: FedNow certification defect

Cause: incorrect use of status reason code in a negative scenario.

Resolution:

- Corrected mapping
- Message-level golden tests
- Certification scenario library
- Governance review for code-value changes

## Issue 10: Production cutover discovered undocumented MQ consumer

Resolution:

- Paused retirement
- Restored legacy event publication
- Added runtime queue monitoring and consumer inventory
- Extended coexistence window

## Issue 11: Fraud false positives increased for small businesses

Resolution:

- Segment-specific model analysis
- Business-account features
- Champion/challenger retraining
- Adjusted review threshold with model-risk approval

## Issue 12: Team velocity fell due to compliance reviews

Resolution:

- Embedded control champions
- Evidence-as-code templates
- Earlier threat models
- Standard control library
- Automated evidence collection

---

# 20. Metrics and Outcomes

Present as targets or pilot results unless you actually delivered them.

| KPI | Baseline | Target/pilot |
|---|---:|---:|
| Payment status calls | 210K/month | Target 35% reduction |
| Manual exceptions | 31K/day | Target 45% reduction |
| Investigator case time | 28 min | Pilot target 16 to 18 min |
| Release frequency | 8 to 10 weeks | Weekly release train |
| Deployment duration | 10 to 14 hours | Under 90 minutes for standard release |
| Internal instant decision p95 | Not available | Under 1.5 sec |
| Duplicate financial settlement | Zero tolerance | Zero tolerance |
| Straight-through processing | Rail-dependent | Target 15-point improvement for selected flows |
| MTTR | 3.8 hours | Target under 75 minutes |

---

# 21. Resume and Interview Narrative

## 21.1 Resume bullets

- Architected SentinelPay, a brownfield modernization of a legacy US banking payment hub serving 6.8 million retail customers and 3.2 million daily payment instructions, using Java 21, Spring Boot, React, Amazon EKS, Amazon MSK, Aurora PostgreSQL, DynamoDB, and ISO 20022.
- Designed payment orchestration, idempotency, transactional outbox, reconciliation, FedNow integration, mainframe coexistence, real-time fraud decisioning, and graph-based mule-account detection using SageMaker and Neptune.
- Led a 28-month, USD 22.6M engineering program with a peak 72-person cross-functional team, establishing DevSecOps, security, payment network certification, AI governance, cutover, 24x7 operations, and production readiness.

## 21.2 Two-minute answer

> SentinelPay was a brownfield modernization of a 16-year-old enterprise payment gateway at a representative regional US bank. The old platform used COBOL, CICS, DB2, IBM MQ, Java EE, Oracle, SOAP, SFTP, and batch reconciliation. It handled ACH, domestic wires, book transfers, bill payments, and corporate bulk payments, but it was not designed for 24x7 instant payments, ISO 20022, or real-time fraud decisioning.
>
> We retained the core deposit ledger but built a modern payment orchestration layer on AWS using Spring Boot and React. Core services ran on EKS, payment events on MSK, orchestration state in Aurora, low-latency status and idempotency in DynamoDB, and private connectivity through Direct Connect. We introduced FedNow, a canonical payment state model, transactional outbox, reconciliation controls, and rail-specific adapters.
>
> For AI, we used SageMaker for fraud scoring, Neptune for graph relationships and mule detection, and Bedrock with RAG and governed MCP tools for investigator assistance. As Engineering Manager, I organized domain teams, controlled fixed-bid scope, resolved mainframe and digital-team dependencies, led network certification, embedded compliance in CI/CD, and managed phased cutover and 24x7 support readiness.

---

# 22. Deep-Dive Interview Questions and Model Answers

### Q1. Why is this brownfield?

Because existing payment processing, data, interfaces, operations, fraud controls, and mainframe posting remained in production. We modernized incrementally and coexisted with legacy systems.

### Q2. Why not replace the entire core banking platform?

That would multiply scope and financial risk. The business priority was payments. We retained the ledger and modernized orchestration, channels, fraud, status, and rail connectivity.

### Q3. Why Spring Boot?

Existing Java skills, mature ecosystem, strong security/data/messaging support, container readiness, and suitability for domain-driven services.

### Q4. Why React?

Component-driven UI, strong TypeScript ecosystem, independent frontend deployment, and good fit for operations workbenches and digital channels.

### Q5. Why EKS?

The platform had many independently scaled services and workers, needed canary deployments, workload isolation, and standardized Kubernetes operations. Simpler tasks used Lambda or other managed options.

### Q6. Why MSK?

Durable event log, partition ordering, replay, decoupled consumers, and high throughput. It supported payment lifecycle, fraud, status, audit, and downstream consumers.

### Q7. How did you guarantee no duplicate payment?

Idempotency key, fingerprint, unique constraints, state guards, transactional outbox, consumer deduplication, rail-message identifiers, and reconciliation.

### Q8. Did you achieve exactly once?

Not as a universal distributed guarantee. We achieved effectively-once financial outcomes through engineering controls and reconciliation.

### Q9. How did you handle payment timeout?

Unknown outcome state, status inquiry, no blind retry, idempotent customer retry, and operations escalation if unresolved.

### Q10. How did you model payment state?

Explicit canonical state machine with guarded transitions, terminal states, exception states, event history, and channel-safe status mapping.

### Q11. Why saga rather than distributed transaction?

Mainframe, Kafka, databases, and external networks cannot share one ACID transaction. Saga orchestration made steps, failures, timeouts, and compensation explicit.

### Q12. What is transactional outbox?

Payment state and outbox event are committed in one database transaction, then a publisher sends the event. This avoids state committed without event or event sent without state.

### Q13. How did you partition Kafka topics?

Payment lifecycle by payment ID for ordering. We avoided source-account partitioning for the main lifecycle because payroll accounts could create hot partitions.

### Q14. How did you evolve schemas?

Schema registry, backward compatibility, additive changes, defaults, consumer contract tests, and versioned topics only when necessary.

### Q15. Why Aurora and DynamoDB together?

Aurora for relational orchestration, reconciliation, and strong constraints. DynamoDB for idempotency, high-scale status reads, and velocity counters.

### Q16. How did you handle money?

Java `BigDecimal`, explicit scale and rounding, currency-aware rules, no floating point, and golden accounting test cases.

### Q17. What is ISO 20022's role?

Canonical structured payment language and rail message basis. It improved data richness, interoperability, remittance, and mapping governance.

### Q18. How was FedNow different from ACH?

FedNow is instant and 24x7x365 with near-real-time clearing/settlement behavior; ACH includes batch and same-day models with different windows, returns, and operating processes.

### Q19. How did you run 24x7 maintenance?

Rolling deployments, multi-AZ, no nightly shutdown, continuous reconciliation, online config changes, shift operations, and tested failover.

### Q20. How did you route payments?

Based on customer choice, amount, speed, rail availability, account eligibility, beneficiary capability, cost, cutoffs, and regulatory controls.

### Q21. What if fraud service is unavailable?

Follow approved fail-safe policy. High-risk instant payments may be held or rejected; do not silently bypass. Deterministic controls may continue if policy allows.

### Q22. How did graph fraud work?

Neptune modeled customer-account-device-beneficiary-IP relationships. Graph features/GNN recognized connected mule patterns not visible in isolated transactions.

### Q23. How did you control false positives?

Segment-specific models, threshold governance, champion/challenger, investigator feedback, outcome labels, and joint fraud/customer-friction scorecard.

### Q24. What did GenAI do?

Summarized investigations, payment timelines, network responses, and playbooks. It did not release payments, override sanctions, or file regulatory reports autonomously.

### Q25. Why RAG?

Investigations require current private payment and policy context. RAG retrieved authorized, cited information rather than relying on model memory.

### Q26. What did MCP add?

Standardized, governed agent tools for payment, fraud, graph, and operations data. Tools still enforced domain authorization.

### Q27. How did you prevent fraud-rule leakage?

Role-specific retrieval, separate customer/investigator assistants, sensitive-content classification, and no detailed fraud logic in customer responses.

### Q28. How did you secure EKS-to-AWS access?

Workload-specific IAM roles, no static credentials, least privilege, private endpoints, security groups, and audited role changes.

### Q29. How did you handle keys?

KMS for data encryption, CloudHSM/bank HSM for selected payment cryptography, controlled rotation, dual control, and audit.

### Q30. Was PCI DSS applicable?

Only where the platform stored, processed, transmitted, or could affect cardholder-data environments. Scope was deliberately segmented and tokenized.

### Q31. How did you reconcile payments?

Channel-to-payment, payment-to-posting, payment-to-rail, rail-to-settlement, and settlement-to-GL comparisons with counts, values, returns, and suspense.

### Q32. How did you repair exceptions?

Audited repair API, permissions, four-eyes approval for high-risk cases, no direct DB edit, reason and evidence captured.

### Q33. How did you migrate 7.5B records?

We did not put all into the operational database. Recent searchable metadata moved; older history went to archive/data lake with controlled access.

### Q34. How did you validate shadow processing?

Compared routing, state, fraud reasons, sanctions outcomes, fees, and network messages without allowing shadow financial posting.

### Q35. How did you cut over?

By rail, channel, cohort, value limit, and traffic percentage, with reconciliation checkpoints and last-known-good routing.

### Q36. What was your rollback plan?

Route stateless traffic to stable service, revert rule/model version, preserve old adapter, and use backward-compatible data changes. Settled payments are handled through returns, not database rollback.

### Q37. How did you test payment networks?

Network simulators, certification environment, positive/negative scenarios, malformed messages, timeouts, duplicates, returns, status inquiries, and golden ISO messages.

### Q38. How did you performance test?

Normal, payroll burst, holiday burst, soak, dependency slowdown, Kafka lag, Aurora failover, and mainframe latency scenarios.

### Q39. How did you monitor?

Payment success, state age, p95/p99 latency, Kafka lag, fraud latency, sanctions latency, posting unknowns, reconciliation breaks, and customer status errors.

### Q40. What was the biggest technical challenge?

Maintaining financial integrity across asynchronous cloud services, mainframe posting, and external rails while meeting instant-payment latency.

### Q41. What was the biggest leadership challenge?

Aligning mainframe, digital, fraud, compliance, operations, and cloud teams around one canonical payment flow and ownership model.

### Q42. How did you handle mainframe resistance?

Made mainframe experts co-owners of rule extraction, adapters, and cutover. We did not frame modernization as blaming legacy teams.

### Q43. How did you control fixed-bid scope?

Baseline interfaces, rails, volumes, NFRs, certification, exclusions, and assumptions. New asks used value/risk/cost/schedule change control.

### Q44. How did you avoid team burnout?

Certification rotation, release freeze, rehearsal, realistic on-call, scope protection, and recovery time.

### Q45. How did you manage model risk?

Inventory, documented features/labels, independent validation, explainability, shadow rollout, thresholds, drift monitoring, and rollback.

### Q46. What if an AI answer is wrong?

Hide/correct it, preserve evidence, assess impacted cases, fix retrieval/prompt/tool, add regression test, inform governance, and retain human accountability.

### Q47. What if Kafka is unavailable?

Multi-AZ MSK and retry buffering reduce likelihood. APIs do not acknowledge irreversible progression without durable state. Critical flows use approved degraded behavior and reconciliation.

### Q48. What if Direct Connect fails?

Redundant circuits and VPN fallback; clear capacity limits; hold or queue flows according to rail and risk policy; no unsafe bypass.

### Q49. What if mainframe is slow?

Circuit breaker, timeout, unknown-outcome state, asynchronous reconciliation, and truthful customer status. Do not issue duplicate posting commands.

### Q50. How did you handle high-value wire controls?

Entitlements, transaction limits, dual approval, device/session risk, sanctions, fraud, callback rules where applicable, and immutable audit.

### Q51. Why not use Lambda for all services?

Long-lived orchestration, predictable latency, complex connectivity, and high sustained throughput made containers suitable for core services. Lambda remained useful for bounded event tasks.

### Q52. Why not one database?

It would couple teams, deployments, scaling, and schema. Domains owned data, while events/read models supported cross-domain views.

### Q53. How did operations search billions of payments?

Recent operational state in Aurora/DynamoDB; searchable projections in OpenSearch; older history in S3/Athena-style analytical access with permission controls.

### Q54. How did you ensure audit immutability?

Append-only event/audit records, restricted write roles, CloudTrail, S3 Object Lock where policy required, hashes/identifiers for rail messages, and separated audit account.

### Q55. What if reconciliation finds missing rail acknowledgment?

Create exception, query network status, compare internal posting, prevent resubmission, and repair through controlled workflow.

### Q56. How did you prioritize domains?

Status/read-only first, then internal book transfer, FedNow, ACH, wires, and retirement. Risk and learning influenced order.

### Q57. How did you handle beneficiary cooling period?

Beneficiary domain recorded creation and verification; limits/fraud policy used age and channel risk; exceptions required approved workflow.

### Q58. What is the AI cost driver?

Use volume, input/output tokens, model tier, retrieval capacity, Neptune, SageMaker endpoints/training, and audit storage.

### Q59. What operational metrics did executives see?

Volume/value, success, fraud hold and loss, straight-through rate, exception backlog, status-call reduction, availability, release health, and budget.

### Q60. What would you do differently?

Build payment simulators and reconciliation harness earlier, formalize schema governance sooner, and involve 24x7 operations in sprint zero.

---

# 23. Scenario Q&A

### Q61. Customer clicks Pay twice during a timeout.

Use same idempotency key for retry; return original payment. If payload differs, reject conflict.

### Q62. FedNow returns timeout after debit posting.

Mark outcome unknown, query status, block duplicate submission, reconcile, and notify customer with pending status.

### Q63. Fraud model says allow but rule says hold.

Decision policy determines precedence. High-severity deterministic rule typically holds; model does not override mandatory control.

### Q64. Sanctions service is down.

Do not bypass. Hold or reject according to policy, surface operational incident, and process after service recovery if permitted.

### Q65. MSK consumer lag rises rapidly.

Check partition skew, consumer health, downstream database latency, rebalance, and autoscaling. Protect critical consumers and pause nonessential ones if necessary.

### Q66. Reconciliation differs by USD 500K.

Stop expansion/cutover, isolate rail and time window, compare counts and values, inspect duplicate/missing posting, preserve evidence, and escalate as financial incident.

### Q67. New release triples false-positive fraud holds.

Rollback model/rule, monitor affected payments, expand investigators, analyze segment drift, and require model-risk review before repromotion.

### Q68. Corporate customer requests 5,000 instant payments in one file.

Apply product and rail rules, validate each item, use controlled parallelism, aggregate status, enforce limits/fraud, and avoid one failed item corrupting the whole batch unless contract requires atomicity.

### Q69. Operations asks for direct database update.

Reject. Provide audited repair command with validation and approval.

### Q70. Executive asks to bypass certification to meet launch date.

Explain regulatory, financial, and network risk. Certification and control exit criteria remain nonnegotiable.

---

# 24. Final Memorization Sheet

## Project summary

```text
SentinelPay modernized a 16-year-old US bank payment hub from COBOL/CICS/DB2/IBM MQ/Java EE into AWS-based Spring Boot and React services while retaining the core ledger initially.
```

## Core architecture

```text
CloudFront/WAF
 -> API Gateway
 -> React/channel APIs
 -> Spring Boot on EKS
 -> MSK event backbone
 -> Aurora/DynamoDB/Redis/OpenSearch
 -> mainframe anti-corruption layer
 -> ACH/Wire/FedNow
 -> SageMaker/Neptune/Bedrock fraud and copilot
```

## Key patterns

```text
Strangler Fig
Domain-driven design
Explicit payment state machine
Idempotency
Transactional outbox
Saga orchestration
ISO 20022 canonical model
CQRS/read models
Layered fraud decisioning
Graph fraud
RAG and MCP
Human-in-the-loop AI
Financial reconciliation
Canary and shadow deployment
```

## Key numbers

```text
USD 180B assets
6.8M retail customers
3.2M payment instructions/day
USD 28B average daily value
1,800 TPS peak
650 TPS initial instant target
7.5B historical payment records
185 interfaces
5.5M COBOL lines assessed
72-person peak team
28-month program
USD 22.6M fixed-bid baseline
```

## Strongest interview statement

> The hardest part was not moving Java services to AWS. It was preserving financial integrity, control evidence, fraud protection, and customer trust while introducing asynchronous cloud architecture and instant-payment operations around a live mainframe core.

---

# 25. Personal Credibility Checklist

Before using the case study, be able to explain:

- Existing payment architecture
- ACH versus wire versus instant payment differences
- FedNow flow and ISO messages
- Payment state machine
- Idempotency and outbox
- Saga and unknown outcomes
- Reconciliation layers
- Why EKS, MSK, Aurora, and DynamoDB
- Fraud rules, ML, and graph
- Bedrock/RAG/MCP restrictions
- Mainframe coexistence
- Network certification
- Security and HSM
- DevSecOps incidents
- Team structure and fixed-bid controls
- Cutover and rollback
- 24x7 support model

If asked whether this exact program was a real named-bank engagement, answer honestly:

> This is an anonymized representative portfolio case study built from realistic banking payment-modernization patterns. It demonstrates how I would architect and lead such a program end to end.
