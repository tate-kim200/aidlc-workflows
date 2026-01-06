# Data Lineage Mapping

## Purpose
**Map complete data flow from sources to targets with business context**

This stage focuses on:
- End-to-end data lineage visualization
- Business impact analysis of data dependencies
- Data governance and compliance mapping
- Cross-pipeline dependency identification

## Prerequisites
- DAG Architecture Design must be complete
- Scheduling Specification must be complete
- Data sources and targets identified

## Execute When
**CONDITIONAL**: Execute if any of these conditions are met:
- Multiple data sources with complex relationships
- Regulatory compliance requirements (GDPR, SOX, etc.)
- Cross-pipeline dependencies exist
- Data governance framework needed
- Business impact analysis required

## Skip When
- Simple single-source to single-target pipeline
- No regulatory requirements
- Isolated pipeline with no dependencies

## Steps to Execute

### Step 1: Data Source Lineage Analysis

#### 1.1 Source System Mapping
For each data source, document:
- **System of Record**: Primary source system
- **Data Ownership**: Business owner and technical owner
- **Update Frequency**: How often source data changes
- **Business Process**: What business activity creates this data
- **Compliance Classification**: PII, sensitive, public data

#### 1.2 Source Dependencies
```yaml
source_lineage:
  customer_master:
    system_of_record: "CRM Database"
    business_owner: "Customer Success Team"
    technical_owner: "Data Engineering Team"
    update_pattern: "Real-time via CDC"
    business_process: "Customer onboarding and updates"
    compliance_tags: ["PII", "GDPR"]
    upstream_systems: ["Salesforce", "Support System"]
```

### Step 2: Transformation Lineage Mapping

#### 2.1 Business Logic Lineage
For each transformation, document:
- **Business Rule**: What business logic is applied
- **Input Fields**: Source fields with business meaning
- **Output Fields**: Target fields with business purpose
- **Business Owner**: Who owns this transformation logic
- **Change Impact**: What breaks if this transformation changes

#### 2.2 Data Quality Lineage
- **Quality Rules**: What validations are applied
- **Quality Metrics**: How data quality is measured
- **Quality Owner**: Who is responsible for data quality
- **Remediation Process**: What happens when quality fails

### Step 3: Target System Lineage

#### 3.1 Consumer Mapping
For each target system, document:
- **Data Consumers**: Who uses this data
- **Business Use Cases**: How data is used for decisions
- **SLA Requirements**: When data must be available
- **Impact Analysis**: Business impact if data is delayed/missing

#### 3.2 Downstream Dependencies
```yaml
target_lineage:
  customer_analytics_mart:
    consumers:
      - name: "Marketing Dashboard"
        business_use: "Customer segmentation"
        sla: "Available by 6 AM daily"
        impact: "Marketing campaigns delayed"
      - name: "Executive Reports"
        business_use: "Customer metrics reporting"
        sla: "Available by 8 AM daily"
        impact: "Executive decision making impacted"
```

### Step 4: Cross-Pipeline Dependencies

#### 4.1 Upstream Pipeline Dependencies
- **Dependency Type**: Data, schema, timing dependencies
- **Failure Impact**: What happens if upstream pipeline fails
- **Recovery Strategy**: How to handle upstream failures
- **Communication Protocol**: How failures are communicated

#### 4.2 Downstream Pipeline Dependencies
- **Dependent Pipelines**: Pipelines that consume this data
- **Dependency Criticality**: Critical, important, or optional
- **Notification Requirements**: Who to notify of changes
- **Change Management**: How to coordinate changes

### Step 5: Compliance and Governance Mapping

#### 5.1 Data Classification
- **Sensitivity Levels**: Public, internal, confidential, restricted
- **Regulatory Requirements**: GDPR, CCPA, SOX, HIPAA
- **Retention Policies**: How long data must be kept
- **Access Controls**: Who can access what data

#### 5.2 Audit Trail Requirements
- **Change Tracking**: What changes must be logged
- **Access Logging**: What access must be tracked
- **Compliance Reporting**: What reports are required
- **Data Lineage Documentation**: What lineage must be maintained

### Step 6: Generate Data Lineage Artifacts

#### Create: `aidlc-docs/pipeline-flow/data-lineage-mapping.md`
```markdown
# Data Lineage Mapping: [Pipeline Name]

## Executive Summary
**Business Purpose**: [High-level business value]
**Data Classification**: [Sensitivity level]
**Compliance Requirements**: [Regulatory requirements]
**Business Impact**: [What depends on this pipeline]

## End-to-End Data Flow
[Mermaid diagram showing complete data lineage]

## Source Systems Lineage
### Source: [Source Name]
- **System of Record**: [Primary source]
- **Business Owner**: [Who owns this data]
- **Technical Owner**: [Who maintains this system]
- **Business Process**: [What creates this data]
- **Compliance Tags**: [PII, GDPR, etc.]
- **Update Pattern**: [How often data changes]

## Transformation Lineage
### Transformation: [Business Rule Name]
- **Business Purpose**: [Why this transformation exists]
- **Business Owner**: [Who owns this logic]
- **Input Lineage**: [Source fields and their origin]
- **Output Lineage**: [Target fields and their purpose]
- **Quality Rules**: [What validations are applied]
- **Change Impact**: [What breaks if this changes]

## Target Systems Lineage
### Target: [Target Name]
- **Data Consumers**: [Who uses this data]
- **Business Use Cases**: [How data drives decisions]
- **SLA Requirements**: [When data must be available]
- **Impact Analysis**: [Business impact of delays]

## Cross-Pipeline Dependencies
### Upstream Dependencies
- **Pipeline**: [Dependency name]
- **Dependency Type**: [Data/Schema/Timing]
- **Failure Impact**: [What happens if upstream fails]
- **Recovery Strategy**: [How to handle failures]

### Downstream Dependencies
- **Pipeline**: [Dependent pipeline name]
- **Dependency Criticality**: [Critical/Important/Optional]
- **Change Coordination**: [How to manage changes]

## Compliance and Governance
- **Data Classification**: [Sensitivity levels]
- **Regulatory Requirements**: [Compliance needs]
- **Retention Policies**: [Data lifecycle]
- **Access Controls**: [Who can access what]
- **Audit Requirements**: [What must be tracked]
```

#### Create: `aidlc-docs/pipeline-flow/lineage-visualization.mmd`
```mermaid
graph TD
    subgraph "Source Systems"
        CRM[Customer CRM<br/>PII, GDPR<br/>Real-time CDC]
        TXN[Transaction DB<br/>Financial Data<br/>Batch Daily]
    end
    
    subgraph "Pipeline Processing"
        EXTRACT[Extract Customer Data<br/>Owner: Data Eng<br/>SLA: 30 min]
        TRANSFORM[Calculate CLV<br/>Owner: Analytics<br/>Business Rule: Marketing]
        VALIDATE[Data Quality Check<br/>Owner: Data Eng<br/>99.9% accuracy]
    end
    
    subgraph "Target Systems"
        DW[Analytics Warehouse<br/>Consumer: BI Team<br/>SLA: 6 AM daily]
        API[Customer API<br/>Consumer: Web App<br/>SLA: Real-time]
    end
    
    subgraph "Downstream Impact"
        DASH[Marketing Dashboard<br/>Impact: Campaign delays]
        RPT[Executive Reports<br/>Impact: Decision delays]
    end
    
    CRM --> EXTRACT
    TXN --> EXTRACT
    EXTRACT --> TRANSFORM
    TRANSFORM --> VALIDATE
    VALIDATE --> DW
    VALIDATE --> API
    DW --> DASH
    DW --> RPT
```

## Completion Message
Present this message to user:

**Data Lineage Mapping Complete**

The data lineage has been mapped with:
- ✅ End-to-end data flow visualization
- ✅ Business context for all data transformations
- ✅ Cross-pipeline dependency analysis
- ✅ Compliance and governance mapping
- ✅ Impact analysis for all data consumers

**Next Steps:**
- Review lineage mapping with data governance team
- Validate business context with data owners
- Confirm compliance requirements with legal team

**Ready to proceed to Construction Phase?**

A) Continue to Construction Phase (ETL Logic Specification)
B) Request changes to data lineage mapping
