# CarePulse Remote Care Command Center

## Greenfield Healthcare Architecture and Engineering Manager Interview Study Guide

**Prepared for:** Koushik Chandra Maji  
**Target roles:** Engineering Manager, Senior Engineering Manager, Solution Architect, Digital Health Architect, Cloud Modernization Leader  
**Project type:** Greenfield healthcare platform build  
**Primary domain:** US healthcare, remote patient monitoring, hospital-at-home, chronic care, virtual care operations  
**Technology stack:** Azure, .NET 8, Angular, mobile app, IoT/Event Hubs, Cosmos DB, Azure SQL, Data Lake, Azure ML, Azure OpenAI, RAG, MCP, agentic AI, DevSecOps

---

> **Important portfolio disclosure:** CarePulse is a representative greenfield healthcare portfolio case study created for interview preparation. It is based on realistic US healthcare product, architecture, and engineering patterns, but it should not be represented as confidential work for any specific company unless that is factually true. In an interview, describe it as an anonymized or representative project for a large US integrated healthcare organization.

---

# 1. Executive Summary

## 1.1 Project name

**CarePulse Remote Care Command Center**

Full title:

**CarePulse: AI-Enabled Remote Patient Monitoring and Hospital-at-Home Command Center on Azure**

Resume-friendly title:

**Architected and led a greenfield Azure-based Remote Patient Monitoring and Hospital-at-Home platform using .NET, Angular, event streaming, AI-based risk scoring, and nurse command-center workflows.**

## 1.2 Project classification

This is a **greenfield healthcare product/platform implementation**.

It is greenfield because:

- There was no existing remote patient monitoring platform to migrate.
- There was no existing nurse command-center workflow application.
- There was no existing device ingestion platform.
- There was no existing alert prioritization engine.
- There was no existing AI nurse-assistant workflow.
- The product, domain model, user experience, integration model, and cloud platform were designed from scratch.

However, like all enterprise healthcare greenfield programs, it still integrated with existing systems:

- EHR and ADT feeds
- Patient identity systems
- Scheduling and telehealth platforms
- Claims or membership systems
- Notification vendors
- Device vendors
- Enterprise identity and security platforms

Interview-safe explanation:

> This was a greenfield digital health platform because we were creating a new remote-care capability from scratch. It was not a legacy replacement. But it still had enterprise integrations with existing EHR, identity, billing, scheduling, and device-vendor ecosystems.

## 1.3 Healthcare business context

The representative client was a large US integrated healthcare delivery and payer organization operating:

- 22 hospitals
- 150 outpatient and specialty clinics
- 4 regional nurse command centers
- Medicare Advantage and value-based care programs
- Chronic care-management programs
- Home health partnerships
- Telehealth services

The organization wanted to launch a new digital remote-care business capability to monitor high-risk patients at home and reduce avoidable adverse events, readmissions, and emergency utilization.

Remote patient monitoring uses digital technologies to collect patient health data outside traditional care settings and transmit that data to care teams for assessment; HHS describes RPM as including physiological metrics such as oxygen saturation, blood pressure, blood sugar, weight loss or gain, and blood oxygen levels. citeturn19search114

Hospital-at-home models provide hospital-level care in a patient's home for selected patients who are stable enough to be safely monitored outside a brick-and-mortar hospital; CMS describes the Acute Hospital Care at Home initiative as allowing certain Medicare-certified hospitals to treat patients with inpatient-level care at home. citeturn19search108

## 1.4 Business problem

The organization had multiple chronic-care and post-discharge programs, but operating them at scale was difficult.

### Before CarePulse

- Nurses called patients manually after discharge.
- Remote devices were managed through vendor-specific portals.
- Each device vendor had a different dashboard and export format.
- Vitals were not centrally prioritized.
- High-risk trends were discovered late.
- Alert volume was unmanageable.
- Nurses spent time reviewing low-value alerts.
- Patient adherence varied significantly by age, program, and device type.
- Leadership lacked real-time visibility into remote-care outcomes.
- The organization had no scalable digital foundation for hospital-at-home expansion.

## 1.5 Product vision

Create a cloud-native remote-care command center that can:

- Enroll patients into remote monitoring programs
- Connect patient devices and mobile apps
- Ingest high-volume vitals and symptom data
- Detect clinical threshold breaches
- Prioritize alerts using AI risk scoring
- Give nurses a single command-center view
- Enable care tasks, outreach, escalation, and telehealth
- Support hospital-at-home and chronic disease workflows
- Track documentation and operational SLAs
- Provide analytics for clinical and financial outcomes

## 1.6 Representative scale and assumptions

These realistic planning numbers are used consistently throughout this guide.

| Measure | Planning assumption |
|---|---:|
| Hospitals in first enterprise rollout | 18 |
| Outpatient and specialty clinics | 120 |
| Initial pilot patients | 8,000 |
| Year-1 target enrolled patients | 75,000 |
| Year-2 target enrolled patients | 250,000 |
| Active monitored patients at steady state | 110,000 to 140,000 daily active |
| Command-center nurses | 220 |
| Total clinical users | 1,500 |
| Patient support users | 300 |
| Device types supported in MVP | 8 |
| Device types supported by year 2 | 14 |
| Average readings per active patient/day | 35 to 45 |
| Year-1 vitals/symptom events/day | 2.8 million |
| Year-2 events/day | 8 to 10 million |
| Peak ingestion target | 1,200 events/second year 1, 3,500 events/second year 2 |
| Raw alert candidates before suppression | 95,000/day year 1 |
| Clinically actionable alerts after filtering | 8,000 to 12,000/day |
| Critical-alert nurse SLA | 15 minutes |
| High-alert nurse SLA | 60 minutes |
| Daily reading adherence target | 78% or higher |
| Device onboarding success target | 92% |
| Target false-positive alert reduction | 40% |
| Target nurse alert-review time reduction | 35% to 45% |

## 1.7 Target clinical programs

MVP programs:

1. Congestive heart failure post-discharge monitoring
2. COPD monitoring
3. Hypertension monitoring
4. Diabetes monitoring
5. Post-surgical recovery monitoring

Year-2 expansions:

1. High-risk pregnancy monitoring
2. Sepsis recovery monitoring
3. Oncology symptom monitoring
4. Hospital-at-home medium-acuity monitoring
5. Medication-adherence programs

CDC's chronic disease data resources emphasize the broad public-health importance of chronic disease surveillance, and a 2024 CDC Preventing Chronic Disease study notes that an estimated 129 million people in the US have at least one major chronic disease. citeturn19search125turn19search126

---

# 2. Why This Case Study Is Strong for Engineering Manager Interviews

## 2.1 What it demonstrates

This case study demonstrates that you can handle:

- Greenfield product architecture
- Healthcare domain thinking
- Event-driven architecture
- IoT and device ingestion
- Clinical alerting
- AI risk scoring
- Nurse command-center workflow
- Patient mobile engagement
- Security and compliance
- Release and DevSecOps planning
- Cross-functional team leadership
- Cost and capacity planning
- Operational readiness

## 2.2 Difference from the CareBridge brownfield case study

| Dimension | CareBridge | CarePulse |
|---|---|---|
| Type | Brownfield modernization | Greenfield digital health platform |
| Main domain | FHIR interoperability and legacy modernization | Remote care, RPM, hospital-at-home |
| Primary risk | Migration without disruption | Building scalable and safe new clinical operations |
| Main data | Claims, eligibility, member, provider | Vitals, symptoms, device metadata, care tasks |
| Architecture pattern | Strangler Fig, anti-corruption layer | Product platform, event streaming, command center |
| AI use | RAG, care summary, PA document review | Risk scoring, alert prioritization, nurse copilot |
| Integration style | Legacy coexistence | Device vendor, EHR, telehealth, notification integration |
| Interview value | Modernization leadership | Product/platform build leadership |

## 2.3 How to introduce it in interview

> One greenfield healthcare program I can discuss is CarePulse, an AI-enabled Remote Patient Monitoring and Hospital-at-Home command center. The goal was to launch a new digital care capability for high-risk chronic disease and post-discharge patients. Unlike a modernization program, there was no existing RPM platform to migrate. We designed the product, architecture, data model, ingestion platform, nurse command-center workflow, AI risk model, integration ecosystem, DevSecOps process, and production operating model from scratch on Azure.

---

# 3. Business Problem and Product Requirements

## 3.1 Problem statement

The organization needed to manage high-risk patients outside the hospital while maintaining safety, clinical accountability, and operational scalability.

The old operating model relied on:

- Manual phone calls
- Spreadsheet-based follow-ups
- Vendor-specific dashboards
- Delayed data review
- Nurse judgment without sufficient trend visibility
- Low patient adherence visibility
- Poor leadership-level operational data

This reduced the ability to intervene early for chronic and post-discharge patients.

## 3.2 Business goals

| Goal | Description |
|---|---|
| Reduce preventable readmissions | Identify deterioration early for CHF, COPD, and post-discharge cohorts |
| Improve nurse productivity | Reduce low-value alert review and manual data gathering |
| Improve patient adherence | Reminders, mobile engagement, device status monitoring |
| Launch hospital-at-home capability | Enable selected patients to receive higher-acuity monitoring at home |
| Standardize remote-care operations | Single command center across programs and regions |
| Improve outcome visibility | Executive dashboards, cohort analytics, SLA tracking |
| Support value-based care | Reduce avoidable utilization and improve chronic care management |

## 3.3 Functional requirements

### Patient enrollment

- Identify eligible patients from discharge, referral, or care-management lists
- Capture patient consent
- Assign program type and monitoring protocol
- Assign care team
- Assign device kit
- Ship or hand over device kit
- Verify device activation
- Start monitoring episode

### Device onboarding

- Register device
- Associate device with patient and program
- Validate device type and firmware
- Verify first reading
- Track connectivity and battery health
- Support device replacement

### Data ingestion

- Ingest device telemetry
- Ingest mobile symptom survey
- Deduplicate readings
- Handle late events
- Validate device-patient relationship
- Normalize units
- Score data quality
- Store raw and curated readings

### Clinical alerting

- Threshold-based alerts
- Trend-based alerts
- Missing-reading alerts
- Composite risk alerts
- Escalation and SLA handling
- Alert suppression and deduplication
- Alert disposition tracking

### Care workflow

- Nurse task queue
- Assignment and reassignment
- Escalation to physician or paramedic
- Telehealth visit launch
- Patient message and call workflow
- Care note documentation
- Closure reason codes

### AI-assisted operations

- Alert prioritization
- Deterioration risk score
- Nurse copilot summary
- Outreach script draft
- Post-call note draft
- Operational anomaly detection

## 3.4 Nonfunctional requirements

| Requirement | Target |
|---|---|
| Availability | 99.95% for command center and ingestion core |
| Ingestion latency | 95% readings processed within 30 seconds |
| Critical alert latency | Critical alert visible in queue within 60 seconds |
| Peak ingestion | 1,200 events/sec year 1, 3,500 events/sec year 2 |
| Alert queue freshness | Under 2 minutes for high/critical alerts |
| Mobile uptime | 99.9% for patient app APIs |
| Audit logging | 100% clinical actions and PHI access logged |
| Data retention | Configurable by program and regulatory category |
| RTO | 60 minutes for command center, 30 minutes for ingestion failover path |
| RPO | 15 minutes for operational stores, near-real-time for raw events |
| Security | HIPAA-aligned PHI protection, least privilege, encryption, auditability |
| Accessibility | WCAG-aligned command center UI for supported workflows |

---

# 4. Product Scope and MVP Boundaries

## 4.1 MVP scope

The MVP focused on three program types:

1. CHF post-discharge 30-day monitoring
2. COPD 60-day monitoring
3. Hypertension and diabetes chronic monitoring

## 4.2 MVP device types

- Blood pressure cuff
- Pulse oximeter
- Weight scale
- Glucometer
- Thermometer
- Activity tracker
- Medication reminder device
- Patient mobile symptom survey

## 4.3 MVP users

- Command-center nurse
- Nurse supervisor
- Physician reviewer
- Patient support agent
- Patient program coordinator
- Clinical operations manager
- Platform support engineer
- Security/compliance auditor

## 4.4 Out of scope for MVP

- Autonomous clinical decision-making
- Diagnosis or prescription recommendation
- Fully automated escalation to emergency services without human review
- Device manufacturing
- Full EHR replacement
- Full claims billing platform
- Direct consumer wellness marketplace
- Real-time continuous ICU-level monitoring

## 4.5 Product roadmap

### Release 1: Pilot foundation

- Patient enrollment
- Device integration with two vendors
- Basic vitals ingestion
- Basic alert thresholds
- Nurse dashboard
- Notifications
- Audit and reporting

### Release 2: Enterprise MVP

- Multi-program support
- Workflow engine
- SLA monitoring
- Data lake
- Risk scoring v1
- Better command center UX
- Telehealth launch

### Release 3: AI-enabled clinical operations

- Nurse copilot
- Alert prioritization
- Trend summaries
- Adherence intelligence
- Operational forecasting

### Release 4: Hospital-at-home expansion

- Higher-acuity monitoring profiles
- Paramedic dispatch workflows
- Medication and infusion coordination
- More frequent rounding
- Escalation playbooks

CMS has described hospital-at-home programs as including patient selection criteria, inpatient-level home services, and comparison of quality, utilization, patient experience, and spending between home-based and brick-and-mortar inpatient care. citeturn19search108

---

# 5. High-Level Architecture

## 5.1 Architecture diagram

```mermaid
flowchart TB
    classDef actor fill:#E8F1FB,stroke:#3973AC,color:#102A43
    classDef channel fill:#E6FFFA,stroke:#2C7A7B,color:#173F3F
    classDef edge fill:#EBF8FF,stroke:#3182CE,color:#1A365D
    classDef stream fill:#FFF4E5,stroke:#C77800,color:#4A2A00
    classDef domain fill:#E9F5E9,stroke:#2F855A,color:#173F2A
    classDef data fill:#F3E8FF,stroke:#805AD5,color:#2D1B4E
    classDef ai fill:#FFF5F7,stroke:#D53F8C,color:#702459
    classDef external fill:#FDECEC,stroke:#C53030,color:#742A2A
    classDef platform fill:#EDF2F7,stroke:#4A5568,color:#1A202C

    subgraph PEOPLE["Care delivery participants"]
        Patient["Patient / caregiver at home"]
        CareTeam["Command-center nurse<br/>supervisor and physician reviewer"]
        Support["Patient and device<br/>support agent"]
        ProgramOps["Program coordinator<br/>clinical operations and administrator"]
        Auditor["Security, privacy<br/>and compliance auditor"]
    end

    subgraph HOME["Patient devices and digital channels"]
        BLE["Bluetooth devices<br/>BP cuff • scale • pulse oximeter<br/>glucometer • thermometer • wearable"]
        Cellular["Cellular RPM devices<br/>and home gateway"]
        Managed["CarePulse-managed device<br/>or enterprise gateway"]
        Mobile["Patient mobile app<br/>pairing, surveys, reminders and messages"]
        CommandCenter["Angular command center<br/>alert queue, patient snapshot and timeline"]
        SupportPortal["Support / administration portal<br/>device status and program configuration"]
    end

    subgraph PARTNERS["Device and enterprise ecosystem"]
        VendorCloud["Device vendor clouds<br/>webhooks, streaming APIs and batch export"]
        EHR["Enterprise EHR / ADT / MPI<br/>demographics, encounter, discharge and results"]
        CareMgmt["Care-management, membership<br/>and billing/documentation systems"]
        Telehealth["Enterprise scheduling<br/>and telehealth platform"]
        NotifyVendor["SMS • email • push<br/>voice / IVR vendors"]
        EnterpriseIdP["Enterprise identity provider"]
    end

    subgraph EDGE["Azure edge, identity, and API control plane"]
        FrontDoor["Azure Front Door + WAF<br/>TLS, routing and threat protection"]
        Identity["Microsoft Entra ID / External ID<br/>MFA, OAuth2/OIDC and Conditional Access"]
        APIM["Azure API Management<br/>JWT validation, throttling, versioning,<br/>vendor policies and API audit"]
    end

    subgraph INGEST["Device identity and ingestion plane"]
        DPS["Device Provisioning Service<br/>zero-touch enrollment"]
        IoTHub["Azure IoT Hub<br/>per-device identity, twin, telemetry<br/>and cloud-to-device commands"]
        IngestionAPI["Vitals ingestion API<br/>mobile and vendor contract"]
        EventHubs["Azure Event Hubs<br/>partitioned high-throughput event stream"]
        BatchLanding["Blob batch landing zone<br/>controlled fallback"]
    end

    subgraph PROCESS["Streaming normalization and safety pipeline"]
        RawCapture["Immutable raw-event capture<br/>before transformation"]
        Validate["Functions / AKS stream processors<br/>schema and assignment validation"]
        Normalize["Normalize units and timestamps<br/>deduplicate • order • quality score"]
        Quarantine["Quarantine and exception queue<br/>invalid, unknown or unsafe readings"]
        NormalizedTopic["VitalsNormalized stream<br/>versioned canonical telemetry event"]
        Replay["Checkpoint, replay and<br/>dead-letter operations"]
    end

    subgraph SERVICES["CarePulse domain and workflow services — .NET 8 on AKS / App Service"]
        Enrollment["Patient Enrollment<br/>consent and episode lifecycle"]
        Program["Patient Program<br/>protocol, thresholds and SLA configuration"]
        DeviceMgmt["Device Management<br/>registry, assignment, firmware and health"]
        Vitals["Vitals Service<br/>telemetry query and patient timeline"]
        AlertEngine["Clinical Alert Engine<br/>threshold, trend, missing-reading,<br/>suppression and grouping rules"]
        Risk["Risk Scoring Service<br/>deterioration score, priority<br/>and explainability factors"]
        Workflow["Care Workflow Service<br/>task assignment, SLA, escalation,<br/>disposition and closure"]
        Engagement["Patient Engagement<br/>survey, reminder and outreach orchestration"]
        Audit["Audit Service<br/>PHI access, clinical action and AI audit"]
        Integration["Enterprise Integration Service<br/>FHIR/HL7/API/file adapters and mapping"]
    end

    subgraph EVENTS["Reliable business messaging"]
        ServiceBus["Azure Service Bus<br/>commands, topics, retries,<br/>sessions and dead-letter queues"]
        EventGrid["Azure Event Grid<br/>lightweight platform notifications"]
    end

    subgraph DATA["Operational, telemetry, and analytical data"]
        SQL["Azure SQL<br/>enrollment, program, alert, task,<br/>consent and configuration data"]
        Cosmos["Cosmos DB<br/>normalized vitals and patient timeline"]
        Redis["Azure Cache for Redis<br/>queue counters and fast command-center views"]
        Lake["ADLS Gen2 lakehouse<br/>raw • validated • curated zones"]
        Search["Azure AI Search<br/>approved notes, protocols and playbooks"]
    end

    subgraph AIPLATFORM["Governed AI, clinical intelligence, and analytics"]
        ML["Azure Machine Learning<br/>risk models, registry, features,<br/>evaluation and drift monitoring"]
        AIGateway["AI Gateway<br/>authorization, PHI minimization,<br/>policy, budget and complete audit"]
        Copilot["Nurse Copilot / agent orchestration<br/>summary, outreach and note drafts"]
        RAG["Permission-aware RAG<br/>retrieval and citations"]
        OpenAI["Azure OpenAI<br/>approved model deployments"]
        MCP["Curated MCP tools<br/>patient, alert, workflow,<br/>protocol and telehealth tools"]
        Analytics["Fabric / Synapse / Databricks<br/>curation and analytical models"]
        PowerBI["Power BI<br/>clinical, program, technology,<br/>AI and executive dashboards"]
    end

    subgraph PLATFORM["Cross-cutting security, delivery, and operations"]
        Network["Hub-spoke network • Azure Firewall<br/>private AKS • private endpoints • controlled egress"]
        Secrets["Key Vault • managed identities<br/>certificate and key rotation"]
        Observe["Azure Monitor • Application Insights<br/>Log Analytics • correlation and business SLA dashboards"]
        SecOps["Defender for Cloud • Sentinel<br/>SIEM, threat detection and incident response"]
        DevSecOps["Azure DevOps • IaC • ACR<br/>SAST/SCA/DAST • policy and clinical release gates"]
        Resilience["Availability zones • autoscaling<br/>geo-recovery, backups and tested failover"]
    end

    Patient --> BLE
    Patient --> Cellular
    Patient --> Mobile
    BLE --> Mobile
    Cellular --> VendorCloud
    Managed --> DPS
    DPS --> IoTHub

    CareTeam --> FrontDoor
    Support --> FrontDoor
    ProgramOps --> FrontDoor
    Auditor --> FrontDoor
    FrontDoor --> CommandCenter
    FrontDoor --> SupportPortal
    CommandCenter --> APIM
    SupportPortal --> APIM
    Mobile --> FrontDoor
    FrontDoor --> APIM
    EnterpriseIdP --> Identity
    Identity -. authenticates and issues tokens .-> APIM
    Identity -. workforce session .-> CommandCenter

    APIM --> IngestionAPI
    VendorCloud --> FrontDoor
    VendorCloud -. scheduled fallback .-> BatchLanding
    IngestionAPI --> EventHubs
    IoTHub --> RawCapture
    EventHubs --> RawCapture
    BatchLanding --> Validate
    RawCapture --> Lake
    RawCapture --> Validate
    Validate --> Normalize
    Validate --> Quarantine
    Normalize --> NormalizedTopic
    Normalize --> Quarantine
    Quarantine --> Replay
    Replay --> Validate
    NormalizedTopic --> Cosmos
    NormalizedTopic --> ServiceBus

    APIM --> Enrollment
    APIM --> Program
    APIM --> DeviceMgmt
    APIM --> Vitals
    APIM --> Workflow
    APIM --> Engagement
    Enrollment --> SQL
    Program --> SQL
    DeviceMgmt --> SQL
    Vitals --> Cosmos
    Workflow --> SQL
    Workflow --> Redis
    Engagement --> SQL
    Audit --> SQL

    ServiceBus --> AlertEngine
    ServiceBus --> Risk
    Risk --> AlertEngine
    Program --> AlertEngine
    AlertEngine --> ServiceBus
    AlertEngine --> SQL
    ServiceBus --> Workflow
    Workflow --> Redis
    Workflow --> ServiceBus
    ServiceBus --> Engagement
    ServiceBus --> Audit
    EventGrid --> Audit

    EHR <--> Integration
    CareMgmt <--> Integration
    Integration <--> ServiceBus
    Workflow --> Integration
    Integration <--> Telehealth
    Engagement --> NotifyVendor
    Workflow --> NotifyVendor

    ServiceBus --> ML
    ML --> Risk
    APIM --> AIGateway
    AIGateway --> Copilot
    Copilot --> RAG
    RAG --> Search
    Copilot --> OpenAI
    Copilot --> MCP
    MCP -. authorized API calls only .-> APIM
    Copilot --> Audit

    Cosmos --> Lake
    SQL --> Lake
    Lake --> Analytics
    Analytics --> PowerBI
    ML --> Lake
    Search --> RAG

    Network -. isolates .-> IoTHub
    Network -. isolates .-> EventHubs
    Network -. private access .-> SQL
    Network -. private access .-> Cosmos
    Secrets -. workload identity .-> IngestionAPI
    Secrets -. workload identity .-> Workflow
    Observe -. traces .-> APIM
    Observe -. traces .-> Validate
    Observe -. traces .-> AlertEngine
    Observe -. traces .-> Workflow
    Observe -. traces .-> AIGateway
    SecOps -. correlates security events .-> Observe
    DevSecOps -. builds and deploys .-> IngestionAPI
    DevSecOps -. builds and deploys .-> Workflow
    Resilience -. protects .-> EventHubs
    Resilience -. protects .-> SQL
    Resilience -. protects .-> Cosmos

    class Patient,CareTeam,Support,ProgramOps,Auditor actor
    class BLE,Cellular,Managed,Mobile,CommandCenter,SupportPortal channel
    class FrontDoor,Identity,APIM edge
    class DPS,IoTHub,IngestionAPI,EventHubs,BatchLanding,RawCapture,Validate,Normalize,Quarantine,NormalizedTopic,Replay,ServiceBus,EventGrid stream
    class Enrollment,Program,DeviceMgmt,Vitals,AlertEngine,Risk,Workflow,Engagement,Audit,Integration domain
    class SQL,Cosmos,Redis,Lake,Search data
    class ML,AIGateway,Copilot,RAG,OpenAI,MCP,Analytics,PowerBI ai
    class VendorCloud,EHR,CareMgmt,Telehealth,NotifyVendor,EnterpriseIdP external
    class Network,Secrets,Observe,SecOps,DevSecOps,Resilience platform
```

The architecture makes the clinically important path explicit rather than treating telemetry ingestion as an isolated IoT problem.

**Device-to-alert path:** device or mobile app → IoT Hub/Event Hubs → immutable raw capture → validation and normalization → canonical vitals event → clinical rules and risk scoring → prioritized alert.

**Nurse-action path:** prioritized alert → durable workflow message → nurse queue → patient context and timeline → disposition, outreach, telehealth, or escalation → complete clinical audit.

**Enterprise-integration path:** EHR, care-management, telehealth, and notification systems communicate through governed adapters and durable messaging; they do not write directly to CarePulse databases.

**AI-assistance path:** command center → APIM → AI Gateway → RAG/model/MCP tools → cited draft → nurse review. The copilot cannot bypass domain authorization or autonomously make clinical decisions.

## 5.2 Core architecture layers

### Experience layer

- Angular Nurse Command Center
- Patient mobile app
- Operations admin portal
- Physician reviewer console
- Patient support portal

### API and security layer

- Azure API Management
- Entra ID and Entra External ID
- OAuth2/OIDC
- JWT validation
- Rate limiting
- API versioning
- Developer portal for device vendors where applicable

### Ingestion layer

- Azure IoT Hub for managed device identities and device telemetry where devices connect directly or through managed gateway patterns
- Azure Event Hubs for high-throughput event streaming from vendor clouds and mobile APIs
- Azure Functions and AKS workers for validation and routing
- Service Bus for durable workflow commands

Azure IoT Hub is designed to collect large volumes of telemetry from IoT devices for storage or processing in the cloud, and Microsoft describes IoT Hub as providing device-to-cloud telemetry, cloud-to-device messaging, per-device authentication, device management, and scaled provisioning capabilities. citeturn19search102turn19search104

### Domain services layer

- Enrollment Service
- Patient Program Service
- Device Management Service
- Vitals Service
- Alert Engine Service
- Risk Scoring Service
- Care Workflow Service
- Notification Service
- Telehealth Integration Service
- AI Assistant Service
- Audit Service
- Reporting Service

### Data layer

- Cosmos DB for high-volume semi-structured telemetry and patient timelines
- Azure SQL for workflow state, enrollment, tasks, and program configuration
- ADLS Gen2 for raw and curated events
- Redis cache for command-center fast views
- Search index for notes, policies, and playbooks

### AI and analytics layer

- Azure Machine Learning for risk models
- Azure OpenAI or model service for summarization and copilot
- Azure AI Search for RAG
- Databricks/Synapse/Fabric for analytics
- Model registry, feature store, drift monitoring, and reviewer feedback loop

### Operations layer

- Azure Monitor
- Application Insights
- Log Analytics
- Microsoft Sentinel
- Defender for Cloud
- Cost management dashboards
- Business SLA dashboards

## 5.3 Why not FHIR-centered?

This case study intentionally does **not** make FHIR the core architecture theme.

The core of this platform is:

- Device ingestion
- Time-series vitals processing
- Alert generation
- Operational care workflow
- Patient engagement
- AI risk scoring
- Command center execution

FHIR or HL7 may still be used for selected EHR interoperability, but the platform is not an enterprise FHIR modernization project.

Interview answer:

> FHIR was not the main architectural center because the primary problem was high-volume remote-monitoring operations, not enterprise healthcare record exchange. We designed the platform around streaming, device identity, clinical alerting, workflow, and command-center needs. EHR integration remained an integration capability, not the core domain model.

## 5.4 C4 architecture model

The C4 views complement the detailed Azure diagram by separating the business context from the deployable software containers.

### 5.4.1 C4 Level 1 — System Context

```mermaid
C4Context
    title System Context — CarePulse Remote Care Command Center

    Person(patient, "Patient / Caregiver", "Takes readings, completes symptom surveys, receives reminders, and joins virtual visits.")
    Person(clinician, "Remote Care Clinical Team", "Nurses, supervisors, and physicians monitor prioritized alerts and coordinate interventions.")
    Person(support, "Program and Device Operations", "Enrolls patients, configures programs, resolves device issues, and monitors service levels.")
    Person(auditor, "Security / Compliance Auditor", "Reviews PHI access, clinical actions, administrative changes, and AI activity.")

    System(carepulse, "CarePulse Platform", "Collects home-health data, detects deterioration, creates prioritized clinical work, supports patient engagement, and provides governed AI assistance.")

    System_Ext(devices, "Devices and Vendor Platforms", "Bluetooth, cellular, wearable, gateway, and vendor-cloud ecosystems that provide vitals and device-health events.")
    System_Ext(ehr, "Enterprise Clinical and Administrative Systems", "EHR, ADT, master patient identity, care management, membership, and documentation systems.")
    System_Ext(identity, "Enterprise Identity Platform", "Authenticates workforce, patients, caregivers, partners, and service workloads.")
    System_Ext(telehealth, "Telehealth and Scheduling Platform", "Creates and hosts virtual visits and returns visit status.")
    System_Ext(notifications, "Communication Providers", "Deliver push, SMS, email, and voice/IVR messages.")
    System_Ext(analytics, "Enterprise Analytics Consumers", "Clinical, operational, value-based-care, finance, and executive reporting consumers.")

    Rel(patient, carepulse, "Submits readings/surveys and receives engagement", "Mobile app / device telemetry")
    Rel(clinician, carepulse, "Reviews alerts, documents interventions, and escalates care", "HTTPS")
    Rel(support, carepulse, "Manages enrollment, devices, programs, and operations", "HTTPS")
    Rel(auditor, carepulse, "Reviews immutable audit evidence", "HTTPS")
    Rel(devices, carepulse, "Sends telemetry, device status, and delayed batch data", "MQTT / HTTPS / events / files")
    Rel(carepulse, ehr, "Receives clinical context and publishes workflow outcomes", "FHIR / HL7 v2 / API / files")
    Rel(carepulse, identity, "Delegates authentication and consumes identity claims", "OIDC / OAuth2")
    Rel(carepulse, telehealth, "Schedules virtual visits and receives visit status", "API / events")
    Rel(carepulse, notifications, "Sends consent-aware patient and staff communications", "API")
    Rel(carepulse, analytics, "Publishes governed clinical and operational data products", "Lakehouse / semantic models")
```

### 5.4.2 C4 Level 2 — Container View

```mermaid
C4Container
    title Container View — CarePulse Remote Care Command Center

    Person(patient, "Patient / Caregiver", "Uses connected devices and the patient app.")
    Person(careteam, "Clinical and Operations Users", "Use the command center and administration capabilities.")

    System_Ext(deviceEcosystem, "Device Ecosystem", "Bluetooth/cellular devices, managed gateways, and vendor clouds.")
    System_Ext(enterpriseSystems, "Enterprise Systems", "EHR, ADT, MPI, care management, membership, and billing/documentation.")
    System_Ext(identityPlatform, "Identity Platform", "Entra ID and approved external identity.")
    System_Ext(telehealthNotify, "Engagement Ecosystem", "Telehealth, scheduling, push, SMS, email, and voice providers.")

    Container_Boundary(carepulseBoundary, "CarePulse Platform") {
        Container(patientApp, "Patient Mobile App", "iOS / Android", "Pairs supported devices, captures surveys, displays reminders, and supports secure messaging.")
        Container(commandCenter, "Command Center Web App", "Angular", "Provides prioritized alert queues, patient snapshots, timelines, workflow, supervision, and administration.")
        Container(apiGateway, "API and Identity Edge", "Front Door, WAF, API Management", "Secures, throttles, versions, audits, and routes user and partner API traffic.")

        Container(ingestion, "Device Ingestion Gateway", ".NET 8 / Azure Functions", "Accepts mobile and vendor payloads and applies source-specific contract validation.")
        Container(eventBackbone, "Telemetry and Messaging Backbone", "IoT Hub, Event Hubs, Service Bus", "Authenticates managed devices, streams telemetry, and carries durable business commands and events.")
        Container(streamProcessors, "Telemetry Processing", "AKS workers / Functions / Stream Analytics", "Captures raw events, validates device assignment, normalizes units, deduplicates, orders, quality-scores, quarantines, and replays.")

        Container(domainApis, "Care Domain APIs", ".NET 8 on AKS / App Service", "Own enrollment, patient programs, devices, vitals queries, engagement, consent, and audit capabilities.")
        Container(clinicalOps, "Clinical Decision and Workflow Services", ".NET 8 on AKS", "Apply governed alert rules and risk scores, suppress noise, prioritize work, enforce SLAs, and coordinate disposition and escalation.")
        Container(integration, "Enterprise Integration Workers", "Functions / Logic Apps / .NET workers", "Translate FHIR, HL7, API, and file contracts and isolate external-system behavior.")

        Container(aiPlatform, "AI and ML Platform", "Azure ML, AI Gateway, Azure OpenAI, AI Search, MCP", "Runs governed risk models and produces permission-aware, cited, human-reviewed nurse-assistance drafts.")
        Container(analyticsPlatform, "Analytics Platform", "ADLS Gen2 and Fabric/Synapse/Databricks", "Maintains raw, validated, and curated zones and publishes governed analytical data products.")

        ContainerDb(operationalDb, "Operational Databases", "Azure SQL", "Store enrollment, program configuration, consent, alerts, care tasks, dispositions, and audit metadata.")
        ContainerDb(telemetryDb, "Telemetry and Timeline Store", "Cosmos DB", "Stores normalized vitals and query-optimized patient timelines.")
        ContainerDb(cache, "Operational Cache", "Azure Cache for Redis", "Stores queue counters and short-lived command-center read models.")
        ContainerDb(searchIndex, "Knowledge Index", "Azure AI Search", "Indexes approved protocols, notes, policies, and playbooks for permission-aware retrieval.")
        Container(observability, "Operations and Security Telemetry", "Azure Monitor, App Insights, Log Analytics, Sentinel", "Correlates technical, security, clinical-SLA, and AI operational signals.")
    }

    Rel(patient, patientApp, "Uses")
    Rel(careteam, commandCenter, "Uses")
    Rel(patientApp, apiGateway, "Calls secured APIs", "HTTPS / OAuth2")
    Rel(commandCenter, apiGateway, "Calls secured APIs", "HTTPS / OAuth2")
    Rel(apiGateway, identityPlatform, "Validates users and claims", "OIDC / OAuth2")

    Rel(deviceEcosystem, ingestion, "Sends vendor/mobile telemetry", "HTTPS / events / files")
    Rel(deviceEcosystem, eventBackbone, "Sends managed-device telemetry", "MQTT / AMQP")
    Rel(apiGateway, ingestion, "Routes telemetry API calls", "HTTPS")
    Rel(ingestion, eventBackbone, "Publishes accepted source events", "Events")
    Rel(eventBackbone, streamProcessors, "Delivers partitioned telemetry", "Event stream")
    Rel(streamProcessors, telemetryDb, "Writes normalized readings and timelines")
    Rel(streamProcessors, analyticsPlatform, "Archives original and curated events")
    Rel(streamProcessors, eventBackbone, "Publishes normalized or quarantined outcomes", "Events")

    Rel(apiGateway, domainApis, "Routes enrollment, device, vitals, and engagement requests", "HTTPS")
    Rel(apiGateway, clinicalOps, "Routes clinical workflow requests", "HTTPS")
    Rel(domainApis, operationalDb, "Reads/writes owned operational data", "TDS")
    Rel(domainApis, telemetryDb, "Reads patient vitals and timeline")
    Rel(clinicalOps, eventBackbone, "Consumes readings and publishes alerts/tasks", "Events / messages")
    Rel(clinicalOps, operationalDb, "Stores alerts, tasks, SLA, and disposition state", "TDS")
    Rel(clinicalOps, cache, "Maintains fast queue views")

    Rel(integration, enterpriseSystems, "Exchanges clinical and administrative context", "FHIR / HL7 / API / files")
    Rel(integration, eventBackbone, "Consumes and publishes integration events", "Messages")
    Rel(clinicalOps, telehealthNotify, "Schedules visits and triggers communications", "API")
    Rel(domainApis, telehealthNotify, "Sends reminders and patient messages", "API")

    Rel(apiGateway, aiPlatform, "Routes authorized copilot requests", "HTTPS")
    Rel(aiPlatform, searchIndex, "Retrieves approved grounded context")
    Rel(aiPlatform, apiGateway, "Invokes allow-listed MCP/domain tools", "HTTPS")
    Rel(aiPlatform, analyticsPlatform, "Reads approved features and writes evaluation data")
    Rel(analyticsPlatform, operationalDb, "Ingests governed operational changes")
    Rel(analyticsPlatform, telemetryDb, "Ingests governed telemetry projections")

    Rel(apiGateway, observability, "Emits access and policy telemetry")
    Rel(streamProcessors, observability, "Emits lag, rejection, replay, and latency telemetry")
    Rel(clinicalOps, observability, "Emits alert-SLA and workflow telemetry")
    Rel(aiPlatform, observability, "Emits model, prompt, tool, safety, and cost telemetry")

    UpdateLayoutConfig($c4ShapeInRow="4", $c4BoundaryInRow="1")
```

### 5.4.3 C4 responsibility summary

| C4 scope | Primary business responsibility | Most important safety boundary |
|---|---|---|
| Patient Mobile App | Patient onboarding, readings, surveys, reminders, messaging | A mobile action is not treated as a validated clinical observation until server-side identity, assignment, schema, and quality checks pass |
| Device Ingestion and Processing | Reliable acquisition and normalization of multi-vendor telemetry | Invalid or ambiguous patient-device data is quarantined instead of entering the clinical alert path |
| Care Domain APIs | Enrollment, programs, devices, vitals access, engagement, consent, and audit | Each service enforces minimum-necessary access and owns its operational data |
| Clinical Decision and Workflow | Alert detection, prioritization, assignment, SLA, escalation, and disposition | Configured clinical rules are governed; AI scores prioritize but do not independently diagnose or close clinical work |
| AI and ML Platform | Risk scoring and nurse-assistance drafts | Models and MCP tools are permission-scoped, cited, audited, and subject to human review |
| Integration Workers | EHR, telehealth, notification, and enterprise exchange | External systems cannot directly write CarePulse operational stores |
| Analytics Platform | Outcome, capacity, quality, cost, and model monitoring | Secondary-use access is governed, minimized, and separated from transactional workloads |

---

# 6. Domain and Microservice Decomposition

## 6.1 Decomposition principle

We decomposed by business capabilities and operational ownership, not by technical layers.

Bad decomposition:

```text
Controller Service
Database Service
Utility Service
Alert Utility
Common API
```

Good decomposition:

```text
Enrollment Service
Device Management Service
Vitals Service
Alert Engine Service
Risk Scoring Service
Care Workflow Service
Notification Service
Telehealth Integration Service
```

## 6.2 Domain map

```text
CarePulse Platform

Core Domains
- Patient Enrollment
- Patient Program Management
- Device Management
- Vitals and Telemetry
- Clinical Alerting
- Risk Scoring
- Care Workflow
- Patient Engagement

Supporting Domains
- Notification
- Telehealth Integration
- Consent
- Audit
- Reporting
- AI Assistant

Platform Domains
- Identity
- API Gateway
- Monitoring
- DevSecOps
- Data Platform
```

## 6.3 Service details

### 6.3.1 Patient Enrollment Service

Responsibilities:

- Manage referral and enrollment lifecycle
- Capture patient consent
- Assign monitoring program
- Validate eligibility rules
- Assign nurse/care team
- Create monitoring episode
- Trigger device-kit workflow

APIs:

```text
POST /enrollments
GET /enrollments/{id}
POST /enrollments/{id}/consent
POST /enrollments/{id}/activate
POST /enrollments/{id}/discharge
```

Data owned:

- Enrollment case
- Consent reference
- Program assignment
- Monitoring episode
- Patient contact preferences

Events:

- EnrollmentCreated
- ConsentCaptured
- MonitoringEpisodeStarted
- MonitoringEpisodeEnded

### 6.3.2 Patient Program Service

Responsibilities:

- Define program protocols
- Manage disease-specific thresholds
- Manage monitoring frequency
- Manage escalation rules
- Manage SLA rules
- Manage program eligibility criteria

Examples:

```text
CHF 30-day post-discharge protocol
COPD 60-day monitoring protocol
Hypertension long-term protocol
Diabetes monitoring protocol
Hospital-at-home medium-acuity protocol
```

### 6.3.3 Device Management Service

Responsibilities:

- Register devices
- Associate device to patient and episode
- Track device status
- Validate incoming data source
- Manage device replacement
- Manage vendor-device mapping
- Track firmware and battery status

APIs:

```text
POST /devices/register
POST /devices/{id}/assign
POST /devices/{id}/unassign
GET /patients/{id}/devices
POST /devices/{id}/status
```

Events:

- DeviceRegistered
- DeviceAssigned
- DeviceDisconnected
- DeviceBatteryLow
- DeviceReplaced

### 6.3.4 Vitals Ingestion Service

Responsibilities:

- Accept incoming telemetry
- Validate schema
- Normalize units
- Detect duplicates
- Handle out-of-order readings
- Apply data-quality scoring
- Store raw and normalized readings
- Publish telemetry events for alerting and analytics

Sample normalized reading:

```json
{
  "readingId": "rdg-982374",
  "enterprisePatientId": "pt-78921",
  "episodeId": "ep-44820",
  "deviceId": "dev-bp-99382",
  "readingType": "blood_pressure",
  "systolic": 168,
  "diastolic": 96,
  "unit": "mmHg",
  "deviceTimestamp": "2026-07-31T08:15:22Z",
  "receivedTimestamp": "2026-07-31T08:15:33Z",
  "source": "vendor-a",
  "qualityScore": 0.94
}
```

### 6.3.5 Clinical Alert Engine Service

Responsibilities:

- Apply threshold rules
- Apply trend rules
- Apply missing-reading rules
- Suppress duplicate alerts
- Group related alerts
- Assign severity
- Open alert tasks
- Track SLA and escalation

Alert example:

```json
{
  "alertId": "alt-33290",
  "patientId": "pt-78921",
  "episodeId": "ep-44820",
  "program": "CHF_30_DAY",
  "category": "weight_gain_trend",
  "severity": "HIGH",
  "reason": "Weight increased by 4.2 lbs in 48 hours",
  "createdAt": "2026-07-31T08:17:10Z",
  "slaDueAt": "2026-07-31T09:17:10Z",
  "riskScore": 82,
  "status": "OPEN"
}
```

### 6.3.6 Risk Scoring Service

Responsibilities:

- Calculate deterioration risk
- Calculate readmission risk
- Prioritize alerts
- Support model versioning
- Provide explainability factors
- Monitor drift
- Capture reviewer feedback

Inputs:

- Vitals trends
- Symptom surveys
- Medication adherence
- Missed readings
- Prior admissions
- Comorbidity group
- Recent emergency visit
- Age band
- Program type
- Social risk indicators where governed and available

Outputs:

- Risk score 0 to 100
- Score band: low, medium, high, critical
- Contributing factors
- Confidence level
- Model version

### 6.3.7 Care Workflow Service

Responsibilities:

- Create nurse tasks
- Assign tasks
- Track task SLA
- Escalate to supervisor or physician
- Record disposition
- Trigger telehealth or call workflow
- Close alert

Task statuses:

```text
Open
Assigned
In Review
Patient Contact Attempted
Escalated
Resolved
Closed as Duplicate
Closed as Non-Actionable
```

### 6.3.8 Patient Engagement Service

Responsibilities:

- Daily reminders
- Symptom survey delivery
- Educational content
- Medication reminders
- Missed-reading nudges
- Patient messages
- Preference management

Channels:

- Mobile push
- SMS
- Email
- IVR/voice through vendor

### 6.3.9 Telehealth Integration Service

Responsibilities:

- Create virtual visit session
- Launch video visit
- Link visit to alert/task
- Capture visit metadata
- Notify patient
- Push visit summary to appropriate downstream system

### 6.3.10 AI Assistant Service

Responsibilities:

- Nurse copilot orchestration
- RAG retrieval
- Prompt templates
- MCP tool execution
- AI audit
- Token and cost tracking
- Guardrails

### 6.3.11 Audit Service

Responsibilities:

- Clinical access logs
- Alert action logs
- Consent and enrollment logs
- Device assignment logs
- AI interaction logs
- Admin action logs

## 6.4 Service communication patterns

### Synchronous APIs

Used for:

- Command center screen loading
- Patient enrollment
- Device assignment
- Nurse task update
- Supervisor dashboards

### Streaming/event processing

Used for:

- Device readings
- Alert generation
- Risk scoring
- Data lake ingestion
- Notification triggers
- Model feature computation

### Durable messaging

Used for:

- Notification send
- Device replacement workflow
- Telehealth scheduling
- Escalation workflows
- AI summary generation

## 6.5 Event catalog

Important events:

```text
PatientEnrolled
ConsentCaptured
DeviceAssigned
DeviceTelemetryReceived
VitalsNormalized
VitalsRejected
AlertCandidateDetected
ClinicalAlertCreated
RiskScoreCalculated
AlertAssigned
AlertEscalated
TelehealthVisitScheduled
PatientMessageSent
MonitoringEpisodeCompleted
AIResponseGenerated
```

---

# 7. Device Ingestion and Streaming Architecture

## 7.1 Ingestion challenge

Device data is messy.

Challenges:

- Multiple vendors
- Different payload formats
- Intermittent connectivity
- Duplicate readings
- Out-of-order events
- Device clock drift
- Unit differences
- Patient-device reassignment
- Battery and firmware issues
- Patients sharing or misusing devices
- Vendor downtime

## 7.2 Device connection patterns

### Pattern 1: Device to mobile app to cloud

```text
Bluetooth device
 -> Patient mobile app
 -> API Gateway
 -> Event Hub
 -> Processing pipeline
```

Used for consumer-grade or Bluetooth devices.

### Pattern 2: Cellular device to vendor cloud to CarePulse

```text
Cellular device
 -> Vendor cloud
 -> Vendor webhook/API
 -> APIM
 -> Event Hub
 -> Processing pipeline
```

Used for managed RPM device vendors.

### Pattern 3: Direct IoT Hub device connection

```text
Device/gateway
 -> IoT Hub
 -> Routing
 -> Processing pipeline
```

Used for CarePulse-managed gateways or selected enterprise device kits.

### Pattern 4: Batch fallback

```text
Vendor batch file
 -> Secure storage landing
 -> Validation
 -> Event replay
 -> Processing pipeline
```

Only used as fallback or for low-acuity vendors. Not preferred for critical alerts.

## 7.3 Why both IoT Hub and Event Hubs?

### IoT Hub

Used when CarePulse needed device identity, device management, device twin, command/control, provisioning, and direct device telemetry.

### Event Hubs

Used for high-throughput event ingestion from vendor integration APIs and mobile backend telemetry.

Interview answer:

> IoT Hub was selected where we managed or directly authenticated devices. Event Hubs was selected where vendor platforms or mobile APIs pushed high-volume normalized events. We did not force every vendor through IoT Hub because many RPM vendors already had cloud platforms, APIs, and device fleets.

## 7.4 Ingestion pipeline

```text
Raw event received
 -> Schema validation
 -> Vendor authentication
 -> Patient-device validation
 -> Duplicate detection
 -> Timestamp correction
 -> Unit normalization
 -> Data quality score
 -> Write raw event to Data Lake
 -> Write operational reading to Cosmos DB
 -> Publish VitalsNormalized event
 -> Alert evaluation
```

## 7.5 Duplicate detection

Duplicate keys:

```text
vendorId + deviceId + patientId + readingType + deviceTimestamp + value hash
```

Handling:

- Same reading within 5-minute duplicate window is ignored.
- Same timestamp but changed value enters review if clinically significant.
- Late reading is stored but may not trigger alert if beyond clinical window.

## 7.6 Out-of-order events

Windowing strategy:

- 15-minute normal late-arrival tolerance
- 2-hour extended tolerance for low-acuity readings
- 24-hour storage acceptance but no immediate critical alert unless program rule allows

Example:

A weight reading from yesterday should update the patient timeline but should not fire a new critical alert unless it changes a trend window that is still clinically valid.

## 7.7 Unit normalization

Examples:

- Weight: kg to lbs or lbs to kg based on program setting
- Temperature: Celsius/Fahrenheit standardization
- Glucose: mg/dL standard in US context
- Oxygen saturation: percentage

## 7.8 Data validation

Validation categories:

- Schema validation
- Required-field validation
- Range validation
- Device-patient assignment validation
- Program relevance validation
- Timestamp validation
- Duplicate validation
- Clinical plausibility validation

Examples:

```text
Oxygen saturation > 100% => reject
Heart rate 0 => reject
Weight change 35 lbs in 4 hours => suspicious, hold for review or require confirmation
Reading from unassigned device => quarantine
```

## 7.9 Storage design for vitals

### Raw store

ADLS Gen2 raw zone stores original payloads for audit, replay, and vendor dispute resolution.

Partitioning:

```text
/raw/vendor={vendor}/eventDate=YYYY-MM-DD/hour=HH/
```

### Operational store

Cosmos DB stores normalized readings and patient timeline optimized for command-center access.

Partitioning strategy:

```text
partitionKey = enterprisePatientId or episodeId depending on container
```

Containers:

- `patient-readings`
- `patient-timeline`
- `alert-snapshots`
- `device-status`

### Workflow store

Azure SQL stores:

- Enrollment
- Episode
- Alert task
- Assignment
- SLA
- Disposition
- Program configuration

## 7.10 Backpressure and failure handling

The ingestion design supported failure isolation.

If risk scoring was unavailable:

- Store normalized readings
- Apply deterministic rule engine
- Mark score pending
- Queue risk calculation retry
- Do not block critical threshold alerts

If notification vendor was unavailable:

- Persist alert and task
- Retry through Service Bus
- Escalate to command-center dashboard
- Use alternate notification channel if configured

If vendor sends malformed data:

- Quarantine to invalid-event store
- Alert vendor operations dashboard
- Do not poison the main stream

---

# 8. Clinical Alert Engine Design

## 8.1 Alert problem

A naive RPM system creates too many alerts.

Example:

- Patient takes blood pressure three times in 10 minutes.
- All three are slightly high.
- Naive system creates three alerts.
- Nurse queue becomes noisy.

CarePulse needed clinically meaningful alert management.

## 8.2 Alert types

### Threshold alerts

Examples:

```text
Systolic BP > 180
Oxygen saturation < 90%
Glucose > 300 mg/dL
Temperature > 101.5°F
```

### Trend alerts

Examples:

```text
CHF weight gain > 3 lbs in 24 hours or > 5 lbs in 7 days
Oxygen saturation downward trend over 3 readings
Resting heart rate increasing across 48 hours
```

### Missing-reading alerts

Examples:

```text
No weight reading for CHF patient for 48 hours
No glucose reading for diabetic patient for 24 hours
Device disconnected for 12 hours
```

### Composite alerts

Examples:

```text
Oxygen saturation below threshold + worsening symptom survey
Weight gain + shortness of breath + missed diuretic medication question
High glucose + repeated missed medication reminders
```

## 8.3 Severity model

| Severity | Suggested SLA | Example |
|---|---:|---|
| Critical | 15 minutes | SpO2 < 88% with severe shortness of breath survey response |
| High | 60 minutes | CHF weight gain > 4 lbs in 48 hours |
| Medium | 4 hours | Repeated elevated BP without symptoms |
| Low | 24 hours | Missed reading or device connectivity issue |
| Informational | No nurse SLA | Reading stored for trend only |

## 8.4 Alert suppression

Suppression rules:

- Duplicate identical alert within suppression window
- Multiple threshold breaches grouped into one alert episode
- Informational reading does not generate nurse task
- Patient already under active escalation suppresses lower-severity duplicate
- Device-quality issue suppresses clinical alert but creates device support task

## 8.5 Alert grouping

Example:

```text
Reading 1: Weight +2.1 lbs
Reading 2: Weight +3.4 lbs
Reading 3: Symptom = mild shortness of breath

Grouped into:
CHF deterioration alert episode
```

## 8.6 Alert lifecycle

```text
Candidate
 -> Suppressed / Created
 -> Open
 -> Assigned
 -> In Review
 -> Contact Attempted
 -> Escalated / Resolved
 -> Closed
 -> Quality Review Sample
```

## 8.7 Rules engine implementation

Options considered:

1. Hard-coded rules in service
2. Database-configured rules
3. Business rules engine
4. Stream-processing rules engine

Chosen approach:

- Deterministic clinical thresholds and program rules stored as versioned configuration
- Rule evaluation executed by Alert Engine workers
- Rule versions linked to generated alerts
- High-risk changes required clinical governance approval

Rule example:

```json
{
  "ruleId": "CHF_WEIGHT_GAIN_48H",
  "program": "CHF_30_DAY",
  "readingType": "weight",
  "condition": "increase_in_48h >= 4.0 lbs",
  "severity": "HIGH",
  "suppressionWindowMinutes": 720,
  "effectiveFrom": "2026-04-01",
  "requiresNurseReview": true
}
```

## 8.8 Clinical governance for rules

Rule changes required:

- Clinical owner
- Evidence/reference rationale
- Expected alert-volume impact
- Test cases
- Backtesting on historical data
- Approval in clinical operations board
- Release note to command-center supervisors

---

# 9. AI Risk Scoring and Nurse Copilot Architecture

## 9.1 AI positioning

AI was used to reduce cognitive burden and prioritize review. It did not replace clinicians.

Allowed:

- Risk scoring
- Alert prioritization
- Summary generation
- Trend explanation
- Documentation assistance
- Outreach script suggestion

Not allowed:

- Diagnosis
- Prescription
- Autonomous emergency escalation
- Autonomous admission/discharge decisions
- Autonomous denial or approval of care

## 9.2 AI use cases

### Use case 1: Deterioration risk score

Predicts short-term risk of deterioration requiring clinical review.

Inputs:

- Latest vital readings
- 7-day trend features
- Symptom severity
- Missed readings
- Program type
- Age band
- Prior admission count
- Device adherence

Output:

```json
{
  "riskScore": 82,
  "riskBand": "HIGH",
  "topFactors": [
    "Weight increase 4.2 lbs in 48 hours",
    "SpO2 decline from 95% to 91%",
    "Shortness of breath symptom reported",
    "Recent discharge within 10 days"
  ],
  "modelVersion": "deterioration-v1.4",
  "confidence": 0.78
}
```

### Use case 2: Alert prioritization

Combines clinical severity, risk score, patient context, and SLA aging to rank nurse queue.

Queue ranking formula concept:

```text
Priority Score = clinical severity weight
               + risk score weight
               + SLA aging weight
               + recent hospitalization weight
               + symptom escalation weight
               - duplicate/suppression confidence
```

### Use case 3: Nurse copilot summary

Summarizes patient context.

Example output:

```text
Patient enrolled in CHF post-discharge monitoring for day 12 of 30.
In the last 48 hours, weight increased by 4.2 lbs and oxygen saturation trended down from 95% to 91%.
Patient reported mild shortness of breath on today's survey.
No blood pressure reading was received yesterday.
Suggested human-review focus: assess symptoms, medication adherence, fluid intake, and need for escalation according to CHF protocol.
```

### Use case 4: Outreach script suggestion

Generates a nurse-facing call script.

Guardrail:

- Must be reviewed by nurse
- Must not give direct medical orders
- Must not mention unverified diagnoses

### Use case 5: Post-call note draft

Creates draft note from structured call disposition and optional transcript if approved.

### Use case 6: Operational forecasting

Predicts:

- Alert load by shift
- Device support demand
- Nurse staffing gaps
- Program adherence trends

## 9.3 RAG architecture for nurse copilot

```text
Nurse request
 -> AI Gateway
 -> Role and patient assignment validation
 -> Retrieve patient timeline
 -> Retrieve recent vitals and alerts
 -> Retrieve program protocol
 -> Retrieve nurse notes and approved playbooks
 -> Assemble prompt
 -> Generate structured answer
 -> Validate response
 -> Show citations
 -> Store audit and feedback
```

## 9.4 RAG indexes

Indexes:

```text
clinical-program-protocol-index
patient-education-content-index
nurse-playbook-index
care-notes-index
alert-resolution-history-index
```

Metadata:

```text
programType
conditionGroup
effectiveDate
approvedBy
contentType
patientId or tokenizedPatientId
nurseRole
region
language
```

## 9.5 MCP tool layer

MCP tools exposed approved platform capabilities to agents.

Examples:

### Patient Context MCP Server

```text
get_patient_program(patientId)
get_active_episode(patientId)
get_recent_vitals(patientId, window)
get_recent_alerts(patientId, window)
get_adherence_summary(patientId)
```

### Alert MCP Server

```text
get_alert(alertId)
get_alert_history(patientId)
update_alert_disposition(alertId, disposition)  # restricted, human-approved only
```

### Workflow MCP Server

```text
create_followup_task(patientId, reason)
escalate_to_supervisor(alertId)
schedule_callback(patientId, timeWindow)
```

### Protocol MCP Server

```text
get_program_protocol(programType)
get_escalation_playbook(programType, severity)
```

### Telehealth MCP Server

```text
get_available_slots(patientId)
create_telehealth_visit(patientId, clinicianId)  # gated by user approval
```

## 9.6 MCP guardrails

- Read-only by default
- Mutating tools require explicit user confirmation
- Tools validate user authorization independently
- Tool calls are logged
- Tool inputs follow strict schema
- Max tool calls per request
- No free-text SQL or direct database tool
- No tool that bypasses clinical workflow

## 9.7 Agent flow: high-risk alert review

```text
1. Nurse opens high-risk alert
2. AI Gateway validates nurse assignment
3. Alert Review Agent starts
4. Agent retrieves alert details
5. Agent retrieves recent vitals trend
6. Agent retrieves symptom survey
7. Agent retrieves program protocol
8. Agent retrieves prior alert outcomes
9. Agent produces review summary
10. Guardrail service checks for diagnosis/prescription wording
11. Nurse reviews and chooses disposition
12. Workflow action is stored and audited
```

## 9.8 Agent flow: missed readings

```text
1. MissingReading event detected
2. Adherence Agent checks device status
3. Device MCP shows device online/offline
4. Patient Engagement MCP checks last reminder
5. Agent recommends next operational step
6. Low-risk automated reminder may be sent if consented
7. Nursing task created only if repeated misses or high-risk patient
```

## 9.9 Model development lifecycle

```text
Feature definition
 -> Historical cohort creation
 -> Label definition
 -> Train/test split
 -> Bias and subgroup analysis
 -> Clinical review
 -> Offline validation
 -> Silent-mode shadow deployment
 -> Pilot with human review
 -> Production rollout
 -> Drift monitoring
 -> Periodic recalibration
```

## 9.10 Model evaluation metrics

- Precision and recall for high-risk deterioration
- False-positive rate
- False-negative review of sampled cases
- Area under ROC and PR curves
- Calibration by program and demographic segment
- Alert burden reduction
- Nurse acceptance rate
- Time to review
- Subgroup performance

## 9.11 AI governance

AI governance board:

- Medical director
- Nursing operations lead
- Data science lead
- Engineering manager
- Security and privacy lead
- Legal/compliance representative
- Product owner

Responsibilities:

- Approve AI use cases
- Approve model-release criteria
- Review bias and safety metrics
- Review prompt and RAG content
- Review audit samples
- Approve mutating MCP tools
- Monitor cost and adoption

---

# 10. Data Architecture

## 10.1 Data categories

| Data category | Examples | Store |
|---|---|---|
| Raw telemetry | Original vendor payloads | Data Lake raw zone |
| Normalized vitals | Clean structured readings | Cosmos DB and curated Data Lake |
| Workflow data | Tasks, alerts, dispositions | Azure SQL |
| Patient episode data | Enrollment, program, episode | Azure SQL |
| Device metadata | Device status, assignment, firmware | Cosmos DB and SQL reference |
| Analytical data | Cohorts, trends, KPIs | Data Lake curated, Synapse/Fabric |
| AI data | Features, prediction logs, prompts metadata | Feature store, SQL/Cosmos/Audit store |
| Audit data | Access and clinical actions | Log Analytics/Audit store |

## 10.2 Lakehouse zones

```text
Raw Zone
- Original immutable ingestion events

Validated Zone
- Schema-validated and normalized events

Curated Zone
- Program-level patient timeline and aggregated facts

Feature Zone
- ML features by patient, episode, and alert

Analytics Zone
- BI-ready tables and de-identified extracts
```

## 10.3 Data retention

Retention depended on data category:

- Operational alert and task records: 7 to 10 years based on policy
- Raw device telemetry: 2 to 7 years depending on program and legal requirement
- Audit logs: defined by compliance and security policy
- AI prompt content: minimized and governed; metadata retained longer than full content
- De-identified analytics: retained as approved by governance

## 10.4 Data quality rules

Examples:

- Patient must have active monitoring episode
- Device must be assigned to patient
- Reading timestamp cannot be too far in the future
- Reading must be clinically plausible
- Unit must be known or mappable
- Duplicate event must not create duplicate alert
- Program must accept reading type

## 10.5 Analytics dashboards

### Clinical operations dashboard

- Open alerts by severity
- SLA breaches
- Nurse workload
- Escalation rate
- Top alert categories
- Patient adherence

### Program dashboard

- Enrollment count
- Completion rate
- Readmission trend
- ED utilization trend
- Device activation rate
- Patient engagement

### Technology dashboard

- Ingestion latency
- Event rejection rate
- Vendor API failures
- Device connectivity
- Function/worker failures
- Cosmos DB RU usage
- Event Hub lag

### AI dashboard

- Model version
- Score distribution
- Alert prioritization effectiveness
- Copilot usage
- Acceptance/edit/rejection rate
- Unsupported-response review findings
- Token cost

---

# 11. Patient Mobile App and Engagement Design

## 11.1 Mobile app scope

Patient app capabilities:

- Patient login
- Consent review
- Device pairing guidance
- Daily task list
- Vitals submission status
- Symptom survey
- Medication reminders
- Educational materials
- Secure messages
- Telehealth launch
- Emergency instruction page

## 11.2 Mobile architecture

```text
Mobile App
 -> Mobile API Gateway/APIM
 -> Patient Engagement APIs
 -> Notification Service
 -> Device Gateway APIs
 -> Telehealth Integration
 -> Content Service
```

## 11.3 Offline behavior

- Store unsent symptom survey locally encrypted
- Retry submission when network returns
- Show last successful sync time
- Do not allow stale critical guidance as if it were real-time
- Emergency instruction always available offline

## 11.4 Patient adherence design

Adherence tactics:

- Daily reminder schedule
- Device sync confirmation
- Simple task list
- Caregiver support option
- Escalation if repeated misses
- Multi-language content
- Accessibility-friendly UI
- Large fonts and low-friction navigation for older users

## 11.5 Patient safety messaging

The app clearly states:

- It is not for emergency use.
- If the patient feels severe symptoms, they should follow emergency-care instructions.
- Remote monitoring is reviewed by care teams based on program rules and does not replace urgent care.

---

# 12. Nurse Command Center UX and Workflow

## 12.1 UX design goals

- Reduce cognitive load
- Present most urgent patients first
- Avoid switching across vendor portals
- Show trend context, not just single reading
- Make disposition fast and auditable
- Support team-based operations
- Prevent missed critical alerts

## 12.2 Main screens

### Alert Queue

Fields:

- Severity
- Risk score
- SLA remaining
- Patient name and age band
- Program
- Alert reason
- Last reading
- Trend icon
- Assigned nurse
- Status

### Patient Snapshot

Shows:

- Active program
- Recent vitals
- Risk score
- Open alerts
- Adherence
- Device status
- Recent contact notes
- Care plan highlights

### Patient Timeline

Combines:

- Vitals
- Symptoms
- Alerts
- Nurse actions
- Telehealth visits
- Device issues
- Patient messages

### Supervisor Dashboard

Shows:

- Queue load
- SLA breach risk
- Nurse workload
- Escalations
- Staffing forecast

### AI Copilot Panel

Shows:

- Why this alert is high priority
- Last 7-day summary
- Suggested review questions
- Relevant protocol citations
- Draft note

## 12.3 Nurse workflow

```text
Login
 -> Select queue
 -> Open highest priority alert
 -> Review patient snapshot
 -> Review AI summary if needed
 -> Call/message patient
 -> Escalate or resolve
 -> Enter disposition
 -> Schedule follow-up if needed
 -> Close or keep alert open
```

## 12.4 Disposition codes

Examples:

- Patient contacted, no escalation needed
- Patient instructed to follow existing care plan
- Escalated to physician
- Telehealth visit scheduled
- Device issue, support task created
- Unable to contact patient
- False alert due to measurement error
- Emergency escalation recommended by clinical staff
- Duplicate alert closed

## 12.5 Command center staffing model

Assumptions:

- 220 command-center nurses
- Three regional shifts
- Critical-alert coverage 24/7 for selected programs
- Non-critical alerts routed by business hours
- Supervisor-to-nurse ratio approximately 1:12 per shift
- Patient support agents handle device and app issues

---

# 13. Integration Architecture

## 13.1 Integration types

- EHR ADT/discharge feed
- Patient demographics
- Scheduling and telehealth
- Device vendor APIs
- Notification vendors
- Care-management system
- Billing and claims documentation feed where needed
- Identity provider
- Data warehouse or enterprise reporting

## 13.2 EHR integration

Common events:

- Patient discharged
- Diagnosis or problem list available
- Admission notification
- Emergency visit notification
- Appointment scheduled
- Visit note completed

In this case study, FHIR is not the central theme, but EHR integration may use HL7 v2, flat files, APIs, or FHIR depending on the EHR capability.

## 13.3 Device vendor integration

Vendor onboarding checklist:

- API contract
- Authentication method
- Payload schema
- Retry behavior
- SLA
- Event timestamp handling
- Device identity mapping
- Patient matching
- Test data
- Security review
- Operational contact

## 13.4 Telehealth integration

Pattern:

```text
Nurse chooses telehealth escalation
 -> Telehealth service checks availability
 -> Visit created
 -> Patient notified
 -> Link stored against alert/task
 -> Visit outcome returned or manually documented
```

## 13.5 Notification integration

Channels:

- SMS
- Email
- Push notification
- Voice call/IVR

Requirements:

- Consent-aware sending
- Opt-out handling
- Retry and failure tracking
- Template versioning
- Audit logging
- No unnecessary PHI in SMS

---

# 14. Security, Privacy, and Compliance

## 14.1 Security goals

- Protect PHI and device health data
- Ensure only authorized care-team members access patient records
- Secure device and vendor integrations
- Prevent model misuse
- Audit all clinical actions
- Support HIPAA-aligned controls
- Protect patient mobile access
- Support incident response and breach analysis

## 14.2 Identity and access

User groups:

- Nurses
- Supervisors
- Physicians
- Patient support agents
- Administrators
- Security auditors
- Patients and caregivers
- Device vendor integrations
- Service workloads

Controls:

- Entra ID for workforce
- External identity for patients/caregivers
- MFA for workforce
- Conditional access
- RBAC and attribute-based checks
- Managed identities for Azure services
- Least privilege
- Privileged Identity Management

## 14.3 Authorization examples

### Nurse access

Nurse can access:

- Patients assigned to their queue
- Patients in their command center region
- Alerts assigned to their role

Nurse cannot access:

- Patients outside assignment without break-glass
- Security configuration
- Raw AI prompt logs
- System administration functions

### Patient support agent access

Can access:

- Device status
- App troubleshooting status
- Contact preferences

Cannot access:

- Detailed clinical notes unless specifically authorized
- AI clinical summaries
- Full vitals history beyond support need

### AI agent access

Can access:

- Approved patient context through tools
- Program protocols
- Alert history for current patient

Cannot access:

- Direct databases
- Bulk patient data
- Non-assigned patients
- Mutating actions without human approval

## 14.4 Device security

The FDA has emphasized that connected medical devices can introduce cybersecurity risks and that device manufacturers, hospitals, and facilities must work together to manage those risks; FDA cybersecurity guidance also addresses quality-system considerations and premarket-submission content for connected medical devices. citeturn19search119turn19search123

CarePulse controls:

- Vendor security assessment
- Device authentication where directly connected
- Certificate rotation where supported
- Device identity registry
- Device assignment validation
- Firmware tracking
- Vulnerability disclosure process
- Device deactivation and revocation
- Vendor incident notification SLA

## 14.5 Network security

- Private endpoints
- WAF and API gateway
- Hub-spoke networking
- Azure Firewall
- Controlled egress
- No public database access
- Private AKS cluster where applicable
- Separate non-production and production networks

## 14.6 Data protection

- TLS for data in transit
- Encryption at rest
- Key Vault for secrets and certificates
- Customer-managed keys for selected stores where required
- PHI redaction in logs
- Tokenization/masking in lower environments
- Data retention and purge process
- Minimum necessary access

## 14.7 Audit

Audit events:

- Patient record viewed
- Alert opened
- Alert disposition changed
- Patient contacted
- Telehealth visit scheduled
- Device assigned/unassigned
- Rule changed
- AI summary generated
- MCP tool called
- Administrator action
- Break-glass access

## 14.8 AI privacy

- AI requests go through AI Gateway
- Role-based RAG retrieval
- No direct model access from UI
- PHI minimization in prompts
- Prompt and response retention policy
- Human review
- Prompt-injection detection
- Source citation
- AI audit trail

## 14.9 Compliance controls

The program aligned to:

- HIPAA administrative, physical, and technical safeguards
- HITECH breach notification expectations
- SOC 2-style controls
- NIST-based security controls
- Medical-device vendor cybersecurity due diligence
- Organizational clinical safety policy
- Data-retention and legal-hold policy

---

# 15. DevSecOps and Deployment Architecture

## 15.1 Environments

```text
DEV
QA/SIT
Clinical Sandbox
UAT
Performance
Security Validation
Pre-Production
Production
DR
```

Clinical Sandbox was used for nurse workflow validation with synthetic patients and device simulators.

## 15.2 Source repositories

```text
carepulse-command-center-ui
carepulse-mobile-api
carepulse-enrollment-service
carepulse-device-service
carepulse-ingestion-service
carepulse-alert-engine
carepulse-risk-scoring
carepulse-workflow-service
carepulse-ai-assistant
carepulse-notification-service
carepulse-infra
carepulse-helm-charts
carepulse-test-simulators
```

## 15.3 CI pipeline

```text
Pull request
 -> build
 -> unit tests
 -> linting
 -> static analysis
 -> secret scanning
 -> dependency scanning
 -> container build
 -> container scan
 -> contract tests
 -> publish immutable image
```

## 15.4 CD pipeline

```text
DEV deploy
 -> integration tests
 -> device simulator tests
 -> QA deploy
 -> clinical workflow tests
 -> UAT deploy
 -> performance tests
 -> pre-prod release rehearsal
 -> production approval
 -> canary/blue-green rollout
 -> smoke tests
 -> business transaction checks
 -> production monitoring
```

## 15.5 Deployment patterns

- Rolling deployments for low-risk services
- Canary for ingestion, alert engine, and command-center APIs
- Blue-green for command-center UI and major workflow releases
- Feature flags for new programs and AI use cases
- Shadow-mode deployment for new ML models

## 15.6 Test automation

### Device simulator testing

Simulated:

- 10,000 devices
- Normal readings
- Duplicates
- Late readings
- Vendor outage
- Device disconnect
- Critical vitals spike
- Burst traffic

### Clinical rule testing

- Rule input-output test cases
- Backtesting on historical/synthetic data
- Severity mapping tests
- Suppression tests
- SLA tests

### AI testing

- Prompt regression tests
- RAG citation tests
- Unsafe-output tests
- Tool-call authorization tests
- Human feedback evaluation

## 15.7 Release safety gates

- No critical vulnerability
- No secret exposure
- Contract tests pass
- Device simulator pass
- Alert rules approved
- Synthetic patient workflows pass
- AI output safety tests pass
- Rollback plan ready
- Monitoring dashboard updated
- Support runbook approved

---

# 16. Cost Estimation and Budgeting

## 16.1 Implementation budget baseline

| Cost area | Estimate |
|---|---:|
| Product discovery and clinical workflow design | USD 0.75M |
| Cloud foundation and DevSecOps | USD 0.95M |
| Device ingestion and streaming platform | USD 1.65M |
| Domain microservices and APIs | USD 2.45M |
| Angular command center | USD 1.35M |
| Patient mobile and engagement APIs | USD 1.10M |
| AI/ML platform and nurse copilot MVP | USD 1.55M |
| Data lake, analytics, and dashboards | USD 0.95M |
| Security, compliance, and audit | USD 0.65M |
| Testing, performance, simulators, and UAT support | USD 1.15M |
| Program management, training, rollout, and hypercare | USD 0.95M |
| Contingency approximately 10% | USD 1.35M |
| **Total implementation baseline** | **USD 14.85M** |

## 16.2 Team size

Peak team: 62 people.

| Role group | Count |
|---|---:|
| Engineering managers / delivery leads | 4 |
| Solution and cloud architects | 4 |
| Backend engineers | 16 |
| Frontend engineers | 7 |
| Mobile engineers | 5 |
| Data engineers | 5 |
| AI/ML engineers | 6 |
| DevOps/SRE engineers | 5 |
| QA automation/performance engineers | 8 |
| Security/compliance specialists | 2 |

## 16.3 Cloud run-cost estimate

Year-1 monthly run-cost range:

| Component | Monthly range |
|---|---:|
| AKS/App Service/Functions | USD 35K to 55K |
| Event Hubs/IoT Hub/Service Bus | USD 28K to 48K |
| Cosmos DB | USD 45K to 75K |
| Azure SQL | USD 18K to 32K |
| Data Lake and analytics | USD 20K to 42K |
| AI/ML inference and search | USD 45K to 110K |
| Monitoring, logging, security | USD 22K to 38K |
| Network, backup, DR overhead | USD 18K to 35K |
| **Total** | **USD 231K to 435K/month** |

## 16.4 Cost drivers

- Active monitored patients
- Events per patient per day
- Cosmos DB RU/s and storage
- Event retention duration
- AI summary usage
- Data lake retention
- Logging volume
- Device vendor API costs
- SMS/voice notification usage
- DR architecture

## 16.5 Cost controls

- Tiered telemetry retention
- Cold storage for older raw data
- Cosmos DB autoscale and partition tuning
- Sampling for non-clinical debug logs
- AI call caching
- Small model for low-risk summarization
- Avoiding LLM calls for deterministic rules
- Batch analytics instead of operational queries
- Notification channel optimization

---

# 17. Engineering Manager Execution Plan

## 17.1 Delivery phases

### Phase 0: Product discovery and clinical workflow design

Duration: 8 weeks

Outputs:

- Personas
- User journeys
- MVP scope
- Clinical protocols
- Device-vendor shortlist
- Architecture runway
- Nonfunctional requirements
- Risk register
- Budget baseline

### Phase 1: Platform foundation

Duration: 10 weeks

Outputs:

- Azure landing zone
- Identity and APIM
- Event streaming foundation
- DevSecOps templates
- Observability
- Device simulator
- Synthetic patient data framework

### Phase 2: MVP build

Duration: 5 months

Outputs:

- Enrollment
- Device management
- Vitals ingestion
- Alert rules
- Nurse command center
- Notification
- Basic reporting

### Phase 3: Enterprise pilot

Duration: 3 months

Outputs:

- 8,000 patients
- 4 hospitals
- 2 command centers
- Device vendor integration
- SLA dashboards
- Clinical feedback loop

### Phase 4: AI and enterprise rollout

Duration: 6 months

Outputs:

- Risk scoring
- Nurse copilot
- Alert prioritization
- 18 hospitals
- 75,000 enrolled patients
- Operational dashboards

### Phase 5: Hospital-at-home expansion

Duration: 6 months

Outputs:

- Higher-acuity protocols
- Telehealth escalation
- Paramedic/field-care workflows
- Staffing forecast
- Advanced analytics

## 17.2 Workstream structure

```text
Product and Clinical Workflow
Cloud Platform and DevSecOps
Device Integration and Ingestion
Command Center Experience
Patient Mobile and Engagement
Alert and Workflow Engine
AI/ML and Data Platform
Security and Compliance
QA/Performance/SRE
Rollout and Change Management
```

## 17.3 Governance cadence

- Daily team standups
- Scrum of Scrums 3 times weekly
- Weekly clinical workflow review
- Weekly architecture review
- Weekly risk review
- Biweekly security/privacy review
- Monthly steering committee
- Release readiness review
- Model governance review for AI changes

## 17.4 Definition of Done

A feature was done only when:

- Code merged
- Unit and integration tests passed
- Contract tests passed
- Security scan passed
- Telemetry added
- Audit requirement implemented
- Clinical acceptance criteria met
- Synthetic patient workflow passed
- Support runbook updated
- Product owner accepted

---

# 18. Realistic Issues Faced and Resolutions

## Issue 1: Device vendor payloads were inconsistent

### Situation

Vendor A sent blood pressure as two fields. Vendor B sent one string field. Vendor C sent values in a nested structure with unit metadata.

### Impact

The ingestion pipeline became vendor-specific and difficult to maintain.

### Resolution

Created a vendor adapter pattern:

```text
Vendor-specific raw contract
 -> Vendor adapter
 -> Standard CarePulse telemetry contract
 -> Common validation pipeline
```

Added vendor contract tests and certification before production onboarding.

### Interview line

> I did not let every vendor format leak into our core platform. We isolated vendor differences in adapters and forced everything into a normalized telemetry contract.

## Issue 2: Alert volume overwhelmed pilot nurses

### Situation

During pilot, the first threshold rules produced 11,000 alert candidates per day for 8,000 patients, significantly above nurse capacity.

### Root cause

Rules were clinically safe but not operationally tuned. Duplicate and trend-related alerts were not grouped sufficiently.

### Resolution

- Added suppression windows
- Grouped related alerts into alert episodes
- Introduced risk-ranked queue
- Downgraded informational events
- Created device-quality alerts separately from clinical alerts
- Backtested rule changes before production

### Result

Daily actionable alerts reduced by approximately 46% without suppressing critical alerts in validation samples.

## Issue 3: Nurses did not trust the AI risk score

### Situation

Nurses saw a high-risk score but did not understand why it was high.

### Resolution

Added explainability factors:

```text
Top contributing trends
Recent symptom changes
Recent discharge window
Missed readings
Prior alert pattern
```

Also introduced silent-mode validation before using model score for queue ranking.

### Interview line

> We learned that a score alone is not enough in clinical operations. We had to show why the model prioritized a patient and keep the nurse in control.

## Issue 4: Patient mobile onboarding failed for older patients

### Situation

Initial mobile onboarding had too many steps. Older patients struggled to pair Bluetooth devices.

### Resolution

- Simplified onboarding wizard
- Added QR-code device pairing
- Created caregiver-assisted enrollment
- Added device kit printed instructions
- Added patient support call flow
- Added activation-status dashboard

### Result

Device activation success improved from 81% to 93% in the next pilot wave.

## Issue 5: Cosmos DB partition hot spots

### Situation

The first design partitioned some data by program type. CHF program generated much more traffic, causing hot partitions.

### Resolution

Changed partitioning to patient/episode-based design and used separate containers for high-volume readings and alert snapshots. Added RU autoscale and throughput monitoring.

### Interview line

> We corrected the partitioning strategy based on real access patterns, not theoretical entity modeling.

## Issue 6: Clinical rule changes were requested frequently

### Situation

Different hospitals wanted slightly different thresholds and escalation protocols.

### Risk

Hard-coding rules would slow delivery and increase defect risk.

### Resolution

- Created versioned program protocol configuration
- Added clinical governance approval
- Added rule simulation before activation
- Made thresholds configurable by program and region where approved

## Issue 7: Vendor outage caused delayed readings

### Situation

One device vendor had a two-hour API outage. Readings arrived late in a burst.

### Resolution

- Late-event handling window
- Vendor status dashboard
- Backpressure protection
- Prioritized critical current readings over older informational readings
- Vendor SLA escalation

## Issue 8: Security blocked SMS messages containing PHI

### Situation

Initial notification templates included too much detail.

### Resolution

Templates were redesigned:

- SMS contains generic reminder
- App notification leads patient to secure app
- No diagnosis or detailed vitals in unsecured SMS
- Template review became part of release governance

## Issue 9: Command center page was slow for high-volume patients

### Situation

Loading a patient's full timeline with all readings caused slow pages.

### Resolution

- Timeline summary API
- Precomputed daily aggregates
- Lazy loading of detailed readings
- Redis cache for active alerts
- Chart downsampling for long windows

## Issue 10: Production support was not ready for streaming failures

### Situation

L2 support understood APIs but not Event Hub lag, dead-letter queues, or stream replay.

### Resolution

- SRE runbooks
- Replay procedures
- Dashboard training
- Incident drills
- Ownership matrix
- Support simulation using device simulator

## Issue 11: Data science and engineering teams had different release cultures

### Situation

Data science wanted model iteration flexibility. Engineering needed release discipline and auditability.

### Resolution

Established MLOps governance:

- Model registry
- Model versioning
- Approval gates
- Shadow deployment
- Feature freeze before release
- Rollback model version
- Model performance dashboard

## Issue 12: Clinical stakeholders asked for too much in MVP

### Situation

Each specialty wanted custom dashboards and protocols.

### Resolution

Used MVP scoring:

```text
Patient safety impact
Regulatory need
Operational value
Reuse potential
Implementation complexity
Pilot dependency
```

Deferred non-MVP specialty customizations.

## Issue 13: Mobile app and command center teams were misaligned

### Situation

Mobile collected symptom survey values that command center did not display properly.

### Resolution

Created shared patient-event contract, joint design review, and end-to-end scenario testing.

## Issue 14: Alert SLA reporting disagreed with nurse perception

### Situation

Dashboard showed SLA breach, but nurses claimed they had already acted.

### Root cause

Calling a patient was not enough; disposition was not recorded, so the system still considered alert open.

### Resolution

Simplified disposition capture and allowed quick action buttons.

## Issue 15: Leadership wanted ROI too early

### Situation

Executives requested readmission reduction proof after only six weeks.

### Resolution

Explained that clinical outcome metrics require enough cohort size and follow-up period. Provided leading indicators first:

- Enrollment rate
- Activation rate
- Adherence
- Alert response time
- Escalation appropriateness
- Nurse productivity

Readmission outcomes were reported after statistically meaningful windows.

---

# 19. Testing, Pilot, Rollout, and Hypercare

## 19.1 Pilot design

Pilot scope:

- 4 hospitals
- 8,000 patients
- 2 programs initially: CHF and COPD
- 2 device vendors
- 60 nurses
- 90-day pilot

## 19.2 Pilot exit criteria

- Device activation above 90%
- Critical alert latency below 60 seconds
- Nurse SLA compliance above 95% for critical alerts
- No critical security issues
- No unresolved patient-safety defects
- Alert false-positive reduction above 30%
- Nurse satisfaction score above agreed threshold
- Support team ready for expanded volume

## 19.3 Rollout waves

### Wave 1

4 hospitals, 8,000 patients

### Wave 2

8 additional hospitals, 30,000 patients

### Wave 3

Remaining enterprise hospitals and 75,000 patients

### Wave 4

Hospital-at-home expansion and 250,000 year-2 enrollment capacity

## 19.4 Hypercare operating model

- 24/7 technical support during first 2 weeks of each wave
- Daily clinical/technical war room
- Device vendor bridge
- Command-center supervisor feedback
- Real-time dashboard review
- Defect triage twice daily
- Executive summary twice weekly

---

# 20. Resume Bullets

## 20.1 Resume version

- Architected a greenfield AI-enabled Remote Patient Monitoring and Hospital-at-Home command center on Azure for a representative large US integrated healthcare organization, supporting chronic disease monitoring, device telemetry ingestion, clinical alerting, nurse workflows, telehealth escalation, and patient engagement.
- Designed domain-aligned .NET 8 microservices, Angular command-center UI, event-driven ingestion using IoT Hub/Event Hubs, Cosmos DB high-volume telemetry stores, Azure SQL workflow stores, Data Lake analytics, Azure ML risk scoring, and Azure OpenAI-based nurse copilot with RAG and governed MCP tools.
- Led Engineering Manager execution planning for a 24-month, USD 14.85M greenfield platform program with a peak 62-person team, including DevSecOps, clinical governance, AI safety, release planning, performance testing, pilot rollout, hypercare, and production support readiness.

## 20.2 One-minute interview answer

> CarePulse was a greenfield digital healthcare platform designed to launch remote patient monitoring and hospital-at-home capabilities. The organization wanted to monitor CHF, COPD, diabetes, hypertension, and post-discharge patients at home. We built a cloud-native platform on Azure with device ingestion, event streaming, clinical alerting, AI risk scoring, an Angular nurse command center, patient mobile engagement, telehealth integration, and analytics. My role was to define the architecture, domain services, data platform, AI governance, security model, DevSecOps, team structure, rollout plan, and production operating model.

## 20.3 Two-minute interview answer

> The project was CarePulse, an AI-enabled Remote Patient Monitoring and Hospital-at-Home command center. It was a greenfield project because there was no existing RPM system to migrate. We were building a new digital health product line from scratch for a large integrated healthcare organization.
>
> The business goal was to reduce avoidable readmissions and emergency utilization for high-risk patients, especially CHF, COPD, diabetes, hypertension, and post-discharge cohorts. Architecturally, we designed patient mobile onboarding, device integration, telemetry ingestion, alerting, nurse command-center workflows, risk scoring, telehealth integration, and analytics. The platform used Azure API Management, IoT Hub/Event Hubs, .NET 8 microservices on AKS, Angular for the command center, Cosmos DB for high-volume readings, Azure SQL for workflow, Data Lake for analytics, Azure ML for risk models, and Azure OpenAI with RAG and MCP tools for nurse copilot capabilities.
>
> As Engineering Manager, I organized workstreams around product domains, created DevSecOps and security standards, managed clinical and AI governance, resolved device integration and alert fatigue issues, established production support readiness, and led a phased pilot-to-enterprise rollout.

---

# 21. Deep Dive Interview Q&A

## 21.1 Greenfield and business framing

### Q1. Why is this greenfield?

**Answer:** There was no existing RPM platform or command-center application to modernize. We created patient onboarding, device ingestion, alerting, workflow, AI scoring, command-center UI, and operating model from scratch. Enterprise integrations existed, but the core product was new.

### Q2. What was the business driver?

**Answer:** Reduce avoidable readmissions and emergency utilization, improve chronic-care monitoring, and scale hospital-at-home operations while giving nurses a single, prioritized view of remote patients.

### Q3. How did you define MVP?

**Answer:** MVP was based on patient-safety value, operational feasibility, device readiness, clinical protocol maturity, and measurable outcome potential. CHF, COPD, hypertension, and diabetes were prioritized because they had clear vitals, monitoring protocols, and high utilization impact.

### Q4. How did you avoid overbuilding?

**Answer:** We separated MVP, enterprise rollout, and future hospital-at-home expansion. Custom specialty dashboards, advanced automation, and autonomous actions were deferred. We shipped high-value workflows first.

## 21.2 Architecture

### Q5. Why event-driven architecture?

**Answer:** Device readings arrive continuously and asynchronously. Event-driven architecture decouples ingestion, validation, alerting, risk scoring, analytics, and notifications. It also provides buffering, replay, and failure isolation.

### Q6. Why IoT Hub and Event Hubs?

**Answer:** IoT Hub was used for direct device identity, provisioning, and device management. Event Hubs handled high-throughput events from vendor clouds and mobile APIs. Many vendors already had cloud platforms, so forcing all traffic through IoT Hub was unnecessary.

### Q7. Why Cosmos DB for vitals?

**Answer:** Vitals were high-volume, semi-structured, and frequently retrieved by patient timeline. Cosmos DB supported flexible JSON documents, low-latency reads, and scalable partitioning by patient or episode. Workflow data remained in Azure SQL.

### Q8. How did you choose partition keys?

**Answer:** We chose based on access patterns. Patient timeline and readings used patient or episode partitioning to avoid hot partitions and support query locality. Program-based partitioning was rejected after testing because CHF generated disproportionate traffic.

### Q9. Why not store everything in time-series database?

**Answer:** Time-series patterns were important for vitals, but command-center workflows also required patient timelines, alert context, device metadata, and operational state. We used Cosmos DB and analytical aggregations rather than forcing all operational access into a pure time-series store.

### Q10. How did you handle late events?

**Answer:** We accepted late readings, stored them, marked them with device and received timestamps, and updated trends only within clinically valid windows. Late events did not automatically fire critical alerts unless protocol rules allowed it.

## 21.3 Clinical alerting

### Q11. How did you avoid alert fatigue?

**Answer:** We used suppression windows, alert grouping, data-quality checks, risk ranking, severity tuning, and separation of device-support alerts from clinical alerts. We also backtested rule changes and reviewed alert outcomes with nurses.

### Q12. Who approved alert thresholds?

**Answer:** Clinical governance approved thresholds. Engineering implemented versioned rule configuration, simulation, testing, and deployment controls. Engineers did not independently define clinical thresholds.

### Q13. How did you handle false positives?

**Answer:** We tracked disposition codes, false-positive reason, device quality, repeated patterns, and rule triggers. Rules and AI prioritization were tuned based on reviewed outcomes, not anecdotes alone.

### Q14. What was your critical-alert SLA?

**Answer:** Critical alerts were targeted to appear in the nurse queue within 60 seconds of ingestion and be reviewed within 15 minutes. The exact SLA depended on clinical program and staffing policy.

## 21.4 AI and ML

### Q15. What AI models did you use?

**Answer:** Traditional ML models for risk scoring and prioritization, and generative AI for nurse copilot summaries, outreach drafts, and note drafts. Deterministic rules remained responsible for threshold alerting.

### Q16. Why not use generative AI for alert decisions?

**Answer:** Alert decisions require deterministic, auditable, clinically governed logic. Generative AI is better for summarization and assistance. We did not allow it to autonomously diagnose, prescribe, or escalate emergency actions.

### Q17. How did nurses trust the risk score?

**Answer:** We exposed contributing factors and model version, ran silent-mode validation, sampled outputs, and kept nurses in control. The model helped prioritize the queue but did not replace clinical judgment.

### Q18. How did you evaluate model safety?

**Answer:** We reviewed precision, recall, false positives, false negatives, calibration, subgroup performance, and clinical review samples. Model rollout required governance approval and shadow validation.

### Q19. How did RAG work in nurse copilot?

**Answer:** RAG retrieved patient vitals, alert history, program protocol, nurse notes, and approved playbooks before generation. The model produced structured summaries with citations and guardrails.

### Q20. What was MCP used for?

**Answer:** MCP exposed approved tools such as get_recent_vitals, get_alert_history, get_program_protocol, and create_followup_task. Tools were governed through authorization, schema validation, rate limits, and audit logs.

### Q21. Could the AI create tasks?

**Answer:** Only with human confirmation for sensitive workflows. Low-risk reminders could be automated if consented and policy-approved. Clinical escalation tasks required human review.

## 21.5 Security and compliance

### Q22. How did you secure device data?

**Answer:** Vendor due diligence, encrypted transport, device identity validation, patient-device assignment checks, API authentication, event validation, audit, and device revocation workflows.

### Q23. How did you protect PHI in SMS?

**Answer:** SMS contained generic reminders only. Detailed information required secure app login. Templates were reviewed by privacy and compliance.

### Q24. How did you manage patient consent?

**Answer:** Enrollment captured consent, stored consent version and timestamp, applied consent before engagement and monitoring actions, and audited consent changes.

### Q25. How did you handle break-glass access?

**Answer:** Break-glass required elevated role, reason code, time-bound access, enhanced audit, supervisor review, and compliance reporting.

## 21.6 DevOps and operations

### Q26. How did you test without real devices?

**Answer:** We built device simulators that generated normal, abnormal, duplicate, late, and burst events. Vendor certification testing was added before production onboarding.

### Q27. How did you do production rollout?

**Answer:** Started with 4 hospitals and 8,000 patients, then expanded by waves. Each wave had pilot exit criteria, hypercare, dashboards, support readiness, and clinical feedback review.

### Q28. What happened during vendor outage?

**Answer:** We monitored vendor latency and failures, buffered late readings, prioritized current critical readings, showed vendor status in operations dashboard, and triggered vendor SLA escalation.

### Q29. How did you handle rollback?

**Answer:** Stateless services used canary or blue-green rollback. Rules were versioned and could be reverted. ML models had version rollback. Database changes followed backward-compatible patterns.

### Q30. How did you monitor production?

**Answer:** We monitored ingestion latency, rejected events, Event Hub lag, alert creation latency, queue SLA, nurse actions, API health, Cosmos RU, AI usage, and vendor API status.

## 21.7 Engineering management

### Q31. How did you structure the teams?

**Answer:** Workstreams were organized around product capabilities: ingestion, command center, mobile engagement, alert/workflow, AI/data, platform, security, and QA/SRE. Clinical SMEs worked closely with product and QA.

### Q32. What was your biggest execution challenge?

**Answer:** Balancing clinical safety with speed. Product teams wanted rapid delivery, but clinical operations required rule governance, patient-safety review, secure data handling, and support readiness.

### Q33. How did you manage clinical stakeholders?

**Answer:** Weekly clinical workflow reviews, clear MVP criteria, protocol ownership, simulation demos, and clinical sign-off gates. We separated configurable program variation from one-off customization.

### Q34. How did you manage conflict between data science and engineering?

**Answer:** We introduced MLOps discipline: model registry, versioning, shadow deployment, approval gates, reproducible features, rollback, and model monitoring.

### Q35. How did you manage team burnout?

**Answer:** Release buffers, rotating hypercare, limiting pilot scope, preventing excessive simultaneous vendor onboarding, and using realistic capacity planning.

### Q36. What would you do differently?

**Answer:** Build device simulators and clinical rule simulation even earlier, involve patient support sooner, and create stronger vendor certification criteria before integration development.

## 21.8 Scenario questions

### Q37. Critical alerts are delayed by 5 minutes. What do you do?

**Answer:** Declare incident if SLA breached. Check ingestion, Event Hub lag, processing workers, rules engine, database writes, and command-center API. Prioritize restoring critical alert path. If risk scoring is slow, bypass it and use deterministic critical thresholds until recovered.

### Q38. AI summary says something not supported by data. What do you do?

**Answer:** Remove or hide output, log incident, identify prompt/retrieval failure, review source citations, update guardrails, add regression test, sample affected outputs, and communicate to clinical governance.

### Q39. A device sends readings for the wrong patient. What controls catch this?

**Answer:** Device-patient assignment validation, active episode check, vendor device registry, timestamp and assignment history, anomaly detection for unexpected device movement, quarantine flow, and support task.

### Q40. Nurses complain that dashboard ranking is wrong. What do you do?

**Answer:** Review ranking factors, compare with dispositions, collect qualitative feedback, analyze false-priority cases, adjust weights or model, expose explanation, and validate changes in shadow mode.

### Q41. Executives want to expand before pilot exit criteria are met. What do you do?

**Answer:** Present risk clearly with data. Separate technical readiness, clinical safety, support readiness, and business pressure. Recommend controlled expansion only if patient-safety and critical operational criteria are met.

### Q42. Vendor wants direct database access for troubleshooting. What do you do?

**Answer:** Reject direct database access. Provide governed support APIs, masked extracts, secure incident-specific data sharing, and audit-controlled access route if absolutely necessary.

### Q43. Cosmos cost spikes suddenly. What do you investigate?

**Answer:** RU consumption by container, hot partitions, query patterns, indexing policy, alert dashboard calls, timeline queries, TTL, autoscale settings, and recent release changes. Use caching, aggregates, partition tuning, and query optimization.

### Q44. A rule change increases alert volume 3x. What process failed?

**Answer:** Rule simulation or volume-impact review likely failed. Roll back rule version, analyze with clinical governance, add backtesting requirement, and improve change-approval checklist.

### Q45. Patient adherence drops below 60%. What do you do?

**Answer:** Segment by program, device, age band, vendor, region, onboarding method, and notification channel. Improve onboarding, reminders, caregiver support, device support, and nurse outreach for repeated misses.

---

# 22. Final Memorization Sheet

## Core project statement

```text
CarePulse is a greenfield Azure-based Remote Patient Monitoring and Hospital-at-Home command center for high-risk chronic and post-discharge patients.
```

## Core architecture

```text
Patient devices/mobile app
 -> APIM/device gateway
 -> IoT Hub/Event Hubs
 -> validation and normalization
 -> Cosmos DB/Data Lake
 -> rules and risk scoring
 -> alert engine
 -> care workflow
 -> Angular nurse command center
 -> telehealth/notifications
 -> AI nurse copilot
```

## Core domains

```text
Enrollment
Program Management
Device Management
Vitals Ingestion
Clinical Alerting
Risk Scoring
Care Workflow
Patient Engagement
Telehealth Integration
AI Assistant
Audit
Reporting
```

## Key numbers

```text
18 hospitals enterprise rollout
8,000 pilot patients
75,000 year-1 enrolled patients
250,000 year-2 enrolled patients
2.8M vitals events/day year 1
8-10M events/day year 2
1,200 events/sec year-1 peak
3,500 events/sec year-2 peak
95,000 raw alert candidates/day
8,000-12,000 actionable alerts/day
220 command-center nurses
USD 14.85M implementation baseline
USD 231K-435K monthly cloud run-cost range
```

## Strongest patterns to mention

```text
Greenfield product architecture
Event-driven device ingestion
Streaming validation
Clinical alert suppression
Risk-ranked nurse queue
RAG-based nurse copilot
Governed MCP tools
Human-in-the-loop AI
MLOps with shadow deployment
Clinical rule governance
DevSecOps and device simulator testing
Wave-based pilot rollout
```

## Most important leadership message

> This was not just an IoT pipeline or AI dashboard. It was a clinically governed digital-care operating platform. The success depended on product design, clinical workflow, event architecture, patient safety, AI governance, security, support readiness, and cross-functional execution.

---

# 23. How to Use This Case Study Honestly

Use language like:

> This is a representative greenfield healthcare platform case study based on realistic enterprise patterns. I use it to explain how I would architect and lead a remote patient monitoring and hospital-at-home platform end to end.

Avoid saying:

> I implemented this exact platform for a specific real company.

Unless that is literally true.

---

# 24. Last-Minute Interview Checklist

Before interview, be ready to explain:

- Why the project is greenfield
- Why it is not FHIR-centered
- Why IoT Hub and Event Hubs were both used
- How vitals ingestion works
- How duplicate and late events are handled
- How alert fatigue is reduced
- How AI risk scoring works
- How nurse copilot uses RAG and MCP
- How PHI and mobile data are secured
- How the command center workflow works
- How rollout was phased safely
- How you estimated cost and team size
- What issues occurred and how you resolved them
- What leadership decisions you made as Engineering Manager



---

# 25. Implementation Appendix A: Detailed API Design Examples

## 25.1 Enrollment API

### Create enrollment

```http
POST /api/enrollments
```

Request:

```json
{
  "patientId": "pt-78921",
  "source": "discharge_referral",
  "programType": "CHF_30_DAY",
  "referringFacilityId": "fac-1022",
  "dischargeDate": "2026-07-31",
  "primaryCondition": "congestive_heart_failure",
  "preferredLanguage": "en-US",
  "contactPreference": "mobile_push_sms",
  "caregiverContactAllowed": true
}
```

Response:

```json
{
  "enrollmentId": "enr-445901",
  "status": "PENDING_CONSENT",
  "requiredDevices": ["weight_scale", "blood_pressure", "pulse_oximeter"],
  "assignedCommandCenter": "central-region-a"
}
```

## 25.2 Device assignment API

```http
POST /api/devices/{deviceId}/assign
```

Request:

```json
{
  "patientId": "pt-78921",
  "episodeId": "ep-44820",
  "assignedBy": "coordinator-129",
  "expectedDeviceType": "weight_scale",
  "kitId": "kit-99012"
}
```

## 25.3 Alert disposition API

```http
POST /api/alerts/{alertId}/disposition
```

Request:

```json
{
  "dispositionCode": "PATIENT_CONTACTED_ESCALATED_TO_PHYSICIAN",
  "notes": "Patient reports worsening shortness of breath. Physician escalation requested.",
  "followUpRequired": true,
  "followUpTimeWindow": "4_HOURS"
}
```

Security rules:

- User must be assigned nurse, supervisor, or authorized physician.
- Alert must be open or in-review.
- Notes must not be empty for escalation.
- Disposition is immutable after closure except through supervisor correction workflow.

---

# 26. Implementation Appendix B: Data Model Details

## 26.1 Core relational tables

### PatientEpisode

Fields:

```text
EpisodeId
PatientId
ProgramType
StartDate
EndDate
Status
CommandCenterId
AssignedCareTeamId
RiskBandAtEnrollment
ConsentId
CreatedAt
UpdatedAt
```

### Alert

Fields:

```text
AlertId
PatientId
EpisodeId
ProgramType
AlertType
Severity
RiskScore
Status
CreatedAt
AssignedTo
SlaDueAt
ClosedAt
DispositionCode
RuleVersion
ModelVersion
```

### CareTask

Fields:

```text
TaskId
PatientId
AlertId
TaskType
AssignedTo
Priority
Status
DueAt
CompletedAt
OutcomeCode
```

## 26.2 Cosmos document examples

### Patient reading document

```json
{
  "id": "rdg-982374",
  "partitionKey": "pt-78921",
  "patientId": "pt-78921",
  "episodeId": "ep-44820",
  "readingType": "spo2",
  "value": 91,
  "unit": "%",
  "deviceId": "dev-ox-8820",
  "deviceTimestamp": "2026-07-31T08:15:22Z",
  "receivedTimestamp": "2026-07-31T08:15:33Z",
  "qualityScore": 0.97,
  "sourceVendor": "vendor-b"
}
```

### Patient timeline document

```json
{
  "id": "tl-20260731-pt-78921",
  "patientId": "pt-78921",
  "date": "2026-07-31",
  "summary": {
    "readingCount": 38,
    "openAlertCount": 2,
    "highestSeverity": "HIGH",
    "adherenceStatus": "PARTIAL"
  },
  "events": [
    {"type": "reading", "readingType": "weight", "value": 184.2, "time": "08:00"},
    {"type": "alert", "alertId": "alt-33290", "severity": "HIGH", "time": "08:17"}
  ]
}
```

---

# 27. Implementation Appendix C: Detailed Alert Rule Examples

## 27.1 CHF weight gain rule

```json
{
  "ruleId": "CHF_WEIGHT_GAIN_48H",
  "programType": "CHF_30_DAY",
  "description": "Detect significant weight gain over 48 hours for CHF post-discharge monitoring.",
  "inputs": ["weight"],
  "condition": {
    "type": "trend",
    "windowHours": 48,
    "operator": ">=",
    "threshold": 4.0,
    "unit": "lbs"
  },
  "severity": "HIGH",
  "suppressionWindowMinutes": 720,
  "requiresHumanReview": true,
  "clinicalOwner": "CHF Clinical Governance Board",
  "version": "1.3"
}
```

## 27.2 COPD oxygen rule

```json
{
  "ruleId": "COPD_SPO2_CRITICAL",
  "programType": "COPD_60_DAY",
  "condition": {
    "type": "threshold",
    "readingType": "spo2",
    "operator": "<",
    "threshold": 88,
    "unit": "%"
  },
  "severity": "CRITICAL",
  "suppressionWindowMinutes": 60,
  "requiresHumanReview": true,
  "version": "2.1"
}
```

## 27.3 Diabetes glucose rule

```json
{
  "ruleId": "DIABETES_GLUCOSE_HIGH_REPEAT",
  "programType": "DIABETES_MONITORING",
  "condition": {
    "type": "repeated_threshold",
    "readingType": "glucose",
    "operator": ">",
    "threshold": 300,
    "minOccurrences": 2,
    "windowHours": 12,
    "unit": "mg/dL"
  },
  "severity": "HIGH",
  "requiresHumanReview": true,
  "version": "1.0"
}
```

---

# 28. Implementation Appendix D: Operational Runbooks

## 28.1 Runbook: Event Hub lag rising

Symptoms:

- Ingestion latency exceeds 30 seconds.
- Event Hub consumer lag increases.
- Alerts are delayed.

Steps:

1. Check Event Hub incoming messages and outgoing processing rate.
2. Check consumer group lag by partition.
3. Check worker pod CPU and memory.
4. Check recent deployment version.
5. Scale processing workers if safe.
6. Check downstream Cosmos DB throttling.
7. If risk scoring is bottleneck, bypass noncritical scoring and preserve deterministic alerting.
8. Create incident timeline and post-recovery analysis.

## 28.2 Runbook: Critical alert path failure

Steps:

1. Declare clinical technology incident.
2. Confirm whether readings are being received.
3. Confirm whether deterministic critical rules are executing.
4. Route critical alerts to fallback queue if available.
5. Notify command-center supervisor.
6. Pause noncritical processing if needed.
7. Engage platform, alert-engine, and database owners.
8. Validate recovery with synthetic critical reading.

## 28.3 Runbook: Vendor data quality issue

Steps:

1. Identify vendor and payload pattern.
2. Quarantine invalid events.
3. Compare contractual schema.
4. Notify vendor operations contact.
5. Assess patient-safety impact.
6. Replay corrected events after validation.
7. Add contract regression test.

---

# 29. Implementation Appendix E: Deeper Cost Calculation

## 29.1 Event ingestion cost logic

Cost drivers:

```text
Events/day
Average event size
Retention period
Throughput units or processing units
Consumer groups
Capture to Data Lake
Replay volume
```

Example year-1:

```text
2.8M events/day
Average normalized message size: 1.2 KB
Raw vendor payload average: 2.4 KB
Raw daily volume: approximately 6.7 GB before storage overhead
Curated daily volume: approximately 3.3 GB before indexes/aggregates
```

## 29.2 Cosmos DB cost logic

Cost drivers:

```text
Writes per second
Reads per second
Query fan-out
Partition key design
Indexing policy
TTL
Autoscale max RU
Multi-region replication
```

Optimization:

- Separate hot operational containers from historical containers
- Avoid cross-partition command-center queries
- Precompute daily patient summaries
- Use TTL for short-lived alert snapshots
- Move older detailed readings to analytical store

## 29.3 AI cost logic

AI nurse copilot assumptions:

```text
Nurse users: 220 command-center nurses
Average copilot uses per nurse/shift: 18
Average input tokens: 2,300
Average output tokens: 500
Monthly interactions: about 118,800
```

AI cost optimization:

- Summaries generated only when alert opened or context changed
- Recent patient summary cached for 2 hours
- Protocol content retrieved by version and cached
- Small model used for classification
- Larger model used for complex multi-signal summaries

---

# 30. Implementation Appendix F: Additional Interview Questions

### Q46. Why not use only vendor dashboards?

**Answer:** Vendor dashboards solve device-specific monitoring but not enterprise clinical operations. CarePulse needed cross-vendor patient timeline, nurse workflow, unified alert prioritization, SLA management, AI summaries, enterprise security, and leadership analytics.

### Q47. How did you handle device replacement?

**Answer:** Device replacement was a workflow: mark old device inactive, assign new device, validate first reading, maintain episode continuity, prevent old device readings from being accepted, and audit the change.

### Q48. How did you handle caregiver access?

**Answer:** Caregiver access required patient consent, relationship capture, limited role permissions, separate authentication, and audit. Caregivers could help with reminders and device setup but did not get unrestricted clinical dashboard access.

### Q49. How did you handle accessibility?

**Answer:** Command-center UI followed accessibility standards for enterprise users. Patient mobile app used large-font modes, clear instructions, simple workflows, color plus text indicators, and reduced cognitive load for older adults.

### Q50. How did you support multi-language patients?

**Answer:** Patient content, reminders, and surveys were template-driven with language metadata. Clinical protocol text was governed separately from patient-facing educational content.

### Q51. What was the most difficult technical design decision?

**Answer:** Balancing real-time streaming with clinical workflow reliability. We had to process readings quickly, but also avoid noisy alerts, support replay, maintain auditability, and not make the queue dependent on a single scoring service.

### Q52. What was the most difficult product decision?

**Answer:** Limiting MVP scope. Every specialty had valid requests, but the first release needed to prove the operating model for high-value cohorts before expanding to every condition.

### Q53. How did you validate the command-center UI?

**Answer:** We conducted workflow simulations with nurses using synthetic patients and device events. We measured clicks, time to disposition, missed context, confusion points, and queue behavior.

### Q54. What if patient has no internet?

**Answer:** Cellular-enabled devices or hub gateway were preferred for high-risk programs. Mobile app stored noncritical survey data offline and synced later. Persistent connectivity failures generated device support tasks.

### Q55. What if a patient ignores alerts?

**Answer:** The system escalated through consented channels, caregiver contact where authorized, nurse outreach, and program-specific escalation. It documented contact attempts and did not assume patient response.

### Q56. How did you support hospital-at-home differently from chronic RPM?

**Answer:** Hospital-at-home required higher monitoring frequency, stricter SLAs, more escalation paths, daily or multiple daily clinical review, stronger backup communication, and integration with field-care logistics.

### Q57. How did you ensure AI did not introduce bias?

**Answer:** We evaluated model performance across program, age band, geography, language, device type, and available equity-related segments. We reviewed false negatives carefully and required governance approval before model promotion.

### Q58. How did you handle model drift?

**Answer:** Monitored score distribution, alert outcome relationship, subgroup performance, and feature distributions. Drift alerts triggered review and possible retraining or rollback.

### Q59. How did you handle audit for AI output?

**Answer:** Stored prompt version, model version, retrieved source IDs, tool calls, response metadata, user action, and feedback. Full PHI prompt retention was controlled and minimized based on policy.

### Q60. How did you handle production incident communication?

**Answer:** Used severity-based communication templates, incident commander, clinical operations contact, executive updates, and post-incident review. For patient-impacting incidents, privacy and clinical leadership were included.

### Q61. How did you ensure engineering understood clinical context?

**Answer:** Clinical workflow walkthroughs, glossary, nurse shadow sessions, synthetic patient journeys, and regular clinical demos helped engineers understand why details like SLA, disposition, and alert severity mattered.

### Q62. How did you handle regulatory uncertainty around hospital-at-home?

**Answer:** We designed configurable programs so the same platform could support RPM, chronic care, transitional care, and hospital-at-home workflows. Billing and regulatory-specific workflows were externalized as configuration and policy-driven documentation.

### Q63. How would you scale from 75K to 250K patients?

**Answer:** Scale ingestion partitions, tune Cosmos partitioning and TTL, add worker replicas, separate analytical workloads, optimize command-center queries, increase vendor certification automation, expand nurse staffing model, and validate cost per enrolled patient.

### Q64. What are your top five risks?

**Answer:** Alert fatigue, device data quality, patient adherence, AI trust/safety, and clinical operations readiness. Technical scaling was important, but operational adoption and clinical safety were equally critical.

### Q65. What was your biggest engineering leadership contribution?

**Answer:** Turning a broad digital-health idea into an executable platform roadmap with domain ownership, clinical governance, scalable architecture, DevSecOps, measurable pilot outcomes, and production operating model.
