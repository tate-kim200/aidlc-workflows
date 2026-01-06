# Business Context Mapping

## Purpose
**Map detailed business context and rationale for all data transformations**

This stage focuses on:
- Business justification for each data transformation
- Stakeholder mapping and data ownership
- Business impact analysis and decision support
- Regulatory and compliance context

## Prerequisites
- ETL Logic Specification must be complete
- Data Schema Design recommended
- Business requirements understood

## Execute When
**CONDITIONAL**: Execute if any of these conditions are met:
- Complex business logic requiring justification
- Multiple stakeholders with different data needs
- Regulatory compliance requirements
- Business impact analysis needed
- Data governance framework required

## Skip When
- Simple technical transformations only
- Single stakeholder with clear requirements
- No compliance or governance needs

## Steps to Execute

### Step 1: Business Stakeholder Mapping

#### 1.1 Data Owner Identification
For each data element, identify:
- **Business Owner**: Who owns the business definition
- **Technical Owner**: Who maintains the technical implementation
- **Data Steward**: Who ensures data quality and compliance
- **Primary Users**: Who makes decisions based on this data
- **Secondary Users**: Who consumes this data indirectly

#### 1.2 Stakeholder Matrix
```yaml
stakeholder_mapping:
  customer_lifetime_value:
    business_owner: "VP Marketing"
    technical_owner: "Data Engineering Team"
    data_steward: "Data Governance Team"
    primary_users: ["Marketing Analysts", "Customer Success Team"]
    secondary_users: ["Executive Team", "Sales Team"]
    decision_impact: "Customer segmentation and marketing spend allocation"
```

### Step 2: Business Logic Justification

#### 2.1 Transformation Business Context
For each transformation, document:
- **Business Problem**: What business problem this solves
- **Business Rule**: The specific business logic being implemented
- **Business Value**: How this creates business value
- **Success Metrics**: How success is measured
- **Failure Impact**: What happens if this logic is wrong

#### 2.2 Business Logic Examples
```yaml
business_transformations:
  calculate_customer_lifetime_value:
    business_problem: "Marketing needs to identify high-value customers for targeted campaigns"
    business_rule: "CLV = Total historical purchases + Predicted future value based on purchase frequency"
    business_value: "Enables 15% improvement in marketing ROI through better targeting"
    success_metrics: "Marketing campaign conversion rate > 8%"
    failure_impact: "Misallocated marketing budget, reduced campaign effectiveness"
    
  customer_churn_risk_scoring:
    business_problem: "Customer Success needs early warning of potential churn"
    business_rule: "Risk score based on transaction recency, frequency, and support interactions"
    business_value: "Proactive retention efforts reduce churn by 20%"
    success_metrics: "Churn prediction accuracy > 85%"
    failure_impact: "Missed retention opportunities, increased customer acquisition costs"
```

### Step 3: Decision Support Mapping

#### 3.1 Business Decision Context
Map how data supports business decisions:
- **Decision Type**: Strategic, tactical, or operational
- **Decision Maker**: Who makes the decision
- **Decision Frequency**: How often decision is made
- **Data Requirements**: What data is needed for the decision
- **Timing Requirements**: When data must be available

#### 3.2 Decision Support Examples
```yaml
decision_support:
  marketing_budget_allocation:
    decision_type: "Strategic"
    decision_maker: "CMO"
    decision_frequency: "Quarterly"
    data_requirements: ["Customer CLV", "Acquisition costs", "Channel performance"]
    timing_requirements: "Available by 1st of each quarter"
    business_impact: "$2M quarterly marketing budget allocation"
    
  customer_retention_actions:
    decision_type: "Operational"
    decision_maker: "Customer Success Managers"
    decision_frequency: "Daily"
    data_requirements: ["Churn risk scores", "Customer health metrics"]
    timing_requirements: "Updated daily by 8 AM"
    business_impact: "Individual customer retention decisions"
```

### Step 4: Regulatory and Compliance Context

#### 4.1 Compliance Requirements
Document compliance context:
- **Regulatory Framework**: GDPR, CCPA, SOX, HIPAA, etc.
- **Data Classification**: PII, sensitive, confidential, public
- **Retention Requirements**: How long data must be kept
- **Access Controls**: Who can access what data
- **Audit Requirements**: What must be tracked and reported

#### 4.2 Compliance Mapping
```yaml
compliance_context:
  customer_personal_data:
    regulatory_frameworks: ["GDPR", "CCPA"]
    data_classification: "PII"
    retention_policy: "7 years after last transaction"
    access_controls: "Role-based, need-to-know basis"
    audit_requirements: "All access logged, quarterly compliance reports"
    
  financial_transaction_data:
    regulatory_frameworks: ["SOX", "PCI-DSS"]
    data_classification: "Financial"
    retention_policy: "10 years for audit purposes"
    access_controls: "Segregation of duties, dual approval"
    audit_requirements: "Complete audit trail, annual compliance certification"
```

### Step 5: Business Impact Analysis

#### 5.1 Impact Assessment
Analyze business impact of:
- **Data Availability**: What happens if data is not available
- **Data Quality**: Impact of poor data quality
- **Data Latency**: Effect of delayed data
- **Data Accuracy**: Consequences of incorrect data

#### 5.2 Impact Matrix
```yaml
business_impact_analysis:
  customer_analytics_mart:
    data_unavailable:
      impact: "Marketing campaigns cannot be optimized"
      severity: "High"
      mitigation: "Use previous day's data with alert"
      
    poor_data_quality:
      impact: "Incorrect customer segmentation"
      severity: "Medium"
      mitigation: "Quality monitoring with automatic alerts"
      
    data_latency:
      impact: "Delayed marketing decisions"
      severity: "Medium"
      mitigation: "SLA monitoring with escalation"
      
    data_inaccuracy:
      impact: "Misallocated marketing budget"
      severity: "High"
      mitigation: "Validation rules and business user review"
```

### Step 6: Generate Business Context Artifacts

#### Create: `aidlc-docs/construction/{unit-name}/business-context-mapping.md`
```markdown
# Business Context Mapping: [Unit Name]

## Executive Summary
**Business Purpose**: [High-level business value]
**Key Stakeholders**: [Primary business users]
**Business Impact**: [What business decisions this supports]
**Compliance Requirements**: [Regulatory context]

## Stakeholder Mapping
### Data Element: [Data Element Name]
- **Business Owner**: [Who owns business definition]
- **Technical Owner**: [Who maintains implementation]
- **Data Steward**: [Who ensures quality]
- **Primary Users**: [Who makes decisions with this data]
- **Decision Impact**: [What decisions are affected]

## Business Logic Justification
### Transformation: [Business Rule Name]
- **Business Problem**: [What problem this solves]
- **Business Rule**: [Specific logic implemented]
- **Business Value**: [How this creates value]
- **Success Metrics**: [How success is measured]
- **Failure Impact**: [Consequences of failure]

## Decision Support Context
### Decision: [Decision Type]
- **Decision Maker**: [Who decides]
- **Decision Frequency**: [How often]
- **Data Requirements**: [What data is needed]
- **Timing Requirements**: [When data is needed]
- **Business Impact**: [Scale of decision impact]

## Regulatory and Compliance
- **Regulatory Frameworks**: [Applicable regulations]
- **Data Classification**: [Sensitivity level]
- **Retention Requirements**: [How long to keep data]
- **Access Controls**: [Who can access]
- **Audit Requirements**: [What must be tracked]

## Business Impact Analysis
### Impact Scenario: [Scenario Name]
- **Impact Description**: [What happens]
- **Severity Level**: [High/Medium/Low]
- **Mitigation Strategy**: [How to handle]
- **Escalation Path**: [Who to notify]

## Success Metrics and KPIs
- **Data Quality KPIs**: [How to measure data quality]
- **Business Value KPIs**: [How to measure business impact]
- **Operational KPIs**: [How to measure operational success]
- **Compliance KPIs**: [How to measure compliance]
```

## Completion Message
Present this message to user:

**Business Context Mapping Complete**

The business context has been mapped with:
- ✅ Comprehensive stakeholder mapping
- ✅ Business justification for all transformations
- ✅ Decision support context and requirements
- ✅ Regulatory and compliance framework
- ✅ Business impact analysis and mitigation strategies

**Next Steps:**
- Review business context with stakeholders
- Validate decision support requirements
- Confirm compliance requirements with legal team

**Ready to proceed to Infrastructure Design?**

A) Continue to Infrastructure Design
B) Request changes to business context mapping
