# Data Quality Monitoring

## Purpose
**Implement comprehensive data quality monitoring and alerting for production pipelines**

This stage focuses on:
- Data quality metrics and thresholds
- Automated quality validation and alerting
- Data quality dashboards and reporting
- Quality issue remediation procedures

## Prerequisites
- Pipeline Deployment must be complete
- Data Schema Design must be complete
- Business Context Mapping recommended

## Execute When
**ALWAYS**: This stage always executes for data pipeline operations

## Steps to Execute

### Step 1: Data Quality Framework Definition

#### 1.1 Quality Dimensions
Define quality metrics across dimensions:
- **Completeness**: Missing or null values
- **Accuracy**: Correctness of data values
- **Consistency**: Data consistency across systems
- **Timeliness**: Data freshness and latency
- **Validity**: Data format and range validation
- **Uniqueness**: Duplicate detection and handling

#### 1.2 Quality Metrics Framework
```yaml
data_quality_framework:
  completeness:
    - metric: "null_percentage"
      description: "Percentage of null values per field"
      threshold: "< 5%"
      severity: "warning"
      
    - metric: "missing_records"
      description: "Expected vs actual record count"
      threshold: "within 2% of expected"
      severity: "critical"
      
  accuracy:
    - metric: "value_range_validation"
      description: "Values within expected business ranges"
      threshold: "> 99%"
      severity: "warning"
      
    - metric: "format_validation"
      description: "Data matches expected formats"
      threshold: "> 99.5%"
      severity: "critical"
      
  consistency:
    - metric: "cross_system_consistency"
      description: "Data consistency across source systems"
      threshold: "> 98%"
      severity: "warning"
      
  timeliness:
    - metric: "data_freshness"
      description: "Time since last data update"
      threshold: "< 4 hours"
      severity: "critical"
```

### Step 2: Quality Validation Rules

#### 2.1 Field-Level Validation
Define validation rules for each field:
- **Data Type Validation**: Ensure correct data types
- **Range Validation**: Check value ranges
- **Format Validation**: Validate formats (email, phone, etc.)
- **Business Rule Validation**: Check business constraints

#### 2.2 Validation Rules Example
```yaml
field_validation_rules:
  customer_id:
    - rule: "NOT NULL"
      severity: "critical"
      action: "reject_record"
      
    - rule: "LENGTH BETWEEN 5 AND 20"
      severity: "critical"
      action: "reject_record"
      
    - rule: "MATCHES PATTERN '^[A-Z0-9]+$'"
      severity: "warning"
      action: "flag_for_review"
      
  transaction_amount:
    - rule: "NOT NULL"
      severity: "critical"
      action: "reject_record"
      
    - rule: "ABS(amount) <= 1000000"
      severity: "warning"
      action: "flag_for_review"
      
    - rule: "amount != 0"
      severity: "warning"
      action: "log_warning"
      
  email_address:
    - rule: "MATCHES EMAIL_PATTERN"
      severity: "warning"
      action: "flag_for_review"
      
    - rule: "DOMAIN IN ALLOWED_DOMAINS"
      severity: "info"
      action: "log_info"
```

### Step 3: Quality Monitoring Implementation

#### 3.1 Monitoring Architecture
Implement monitoring system:
- **Real-time Monitoring**: Stream processing quality checks
- **Batch Monitoring**: Scheduled quality assessments
- **Historical Trending**: Quality metrics over time
- **Alerting System**: Automated notifications

#### 3.2 Monitoring Configuration
```yaml
quality_monitoring:
  real_time_checks:
    - check: "null_value_detection"
      frequency: "per_record"
      threshold: "immediate_alert_if_critical_field_null"
      
    - check: "format_validation"
      frequency: "per_record"
      threshold: "alert_if_format_invalid"
      
  batch_checks:
    - check: "completeness_assessment"
      frequency: "hourly"
      threshold: "alert_if_completeness < 95%"
      
    - check: "consistency_validation"
      frequency: "daily"
      threshold: "alert_if_consistency < 98%"
      
  trending_analysis:
    - metric: "quality_score_trend"
      frequency: "daily"
      threshold: "alert_if_declining_trend > 3_days"
      
    - metric: "error_rate_trend"
      frequency: "hourly"
      threshold: "alert_if_error_rate_increasing"
```

### Step 4: Alerting and Notification

#### 4.1 Alert Configuration
Configure alerts for different scenarios:
- **Critical Alerts**: Immediate notification for critical issues
- **Warning Alerts**: Scheduled notifications for warnings
- **Info Alerts**: Daily summaries for informational items
- **Escalation Alerts**: Escalation for unresolved issues

#### 4.2 Alert Routing
```yaml
alert_configuration:
  critical_alerts:
    recipients: ["data-engineering-oncall@company.com"]
    channels: ["slack:#data-alerts", "pagerduty"]
    frequency: "immediate"
    escalation: "15_minutes_if_unacknowledged"
    
  warning_alerts:
    recipients: ["data-team@company.com"]
    channels: ["slack:#data-quality"]
    frequency: "hourly_digest"
    escalation: "daily_if_unresolved"
    
  info_alerts:
    recipients: ["data-stakeholders@company.com"]
    channels: ["email"]
    frequency: "daily_summary"
    escalation: "none"
```

### Step 5: Quality Dashboard and Reporting

#### 5.1 Dashboard Requirements
Create dashboards for:
- **Real-time Quality Metrics**: Current quality status
- **Historical Trends**: Quality metrics over time
- **Issue Tracking**: Open quality issues and resolution
- **Business Impact**: Quality impact on business metrics

#### 5.2 Dashboard Configuration
```yaml
quality_dashboard:
  real_time_metrics:
    - widget: "quality_score_gauge"
      metric: "overall_quality_score"
      refresh: "1_minute"
      
    - widget: "error_rate_chart"
      metric: "error_rate_by_pipeline"
      refresh: "5_minutes"
      
  historical_trends:
    - widget: "quality_trend_line"
      metric: "daily_quality_scores"
      timeframe: "30_days"
      
    - widget: "issue_resolution_time"
      metric: "average_resolution_time"
      timeframe: "7_days"
      
  business_impact:
    - widget: "downstream_impact"
      metric: "affected_business_processes"
      refresh: "15_minutes"
```

### Step 6: Quality Issue Remediation

#### 6.1 Remediation Procedures
Define procedures for handling quality issues:
- **Issue Classification**: Categorize quality issues
- **Remediation Workflows**: Step-by-step resolution
- **Data Recovery**: How to fix corrupted data
- **Prevention Measures**: How to prevent recurrence

#### 6.2 Remediation Workflows
```yaml
remediation_procedures:
  data_completeness_issue:
    classification: "critical"
    immediate_actions:
      - "Stop downstream processing"
      - "Notify business stakeholders"
      - "Investigate root cause"
    remediation_steps:
      - "Identify missing data source"
      - "Backfill missing data if possible"
      - "Update validation rules if needed"
      - "Resume processing"
    prevention:
      - "Add upstream data availability checks"
      - "Implement data source monitoring"
      
  data_accuracy_issue:
    classification: "warning"
    immediate_actions:
      - "Flag affected records"
      - "Continue processing with warnings"
      - "Notify data stewards"
    remediation_steps:
      - "Validate business rules"
      - "Correct data if possible"
      - "Update transformation logic"
      - "Reprocess affected data"
    prevention:
      - "Enhance validation rules"
      - "Add business rule testing"
```

### Step 7: Generate Quality Monitoring Artifacts

#### Create: `aidlc-docs/operations/data-quality-monitoring.md`
```markdown
# Data Quality Monitoring: [Pipeline Name]

## Quality Framework Overview
**Quality Dimensions**: [Completeness, Accuracy, Consistency, Timeliness, Validity, Uniqueness]
**Monitoring Approach**: [Real-time + Batch monitoring]
**Alert Strategy**: [Critical/Warning/Info classification]

## Quality Metrics and Thresholds
### Completeness Metrics
| Metric | Threshold | Severity | Action |
|--------|-----------|----------|--------|
| Null percentage | < 5% | Warning | Alert data team |
| Missing records | Within 2% | Critical | Stop processing |

### Accuracy Metrics
| Metric | Threshold | Severity | Action |
|--------|-----------|----------|--------|
| Value range validation | > 99% | Warning | Flag for review |
| Format validation | > 99.5% | Critical | Reject records |

## Validation Rules
### Field: [Field Name]
- **Rule**: [Validation rule]
- **Severity**: [Critical/Warning/Info]
- **Action**: [What happens when rule fails]

## Monitoring Configuration
### Real-time Checks
- **Check**: [Check name]
- **Frequency**: [How often]
- **Threshold**: [When to alert]

### Batch Checks
- **Check**: [Check name]
- **Frequency**: [How often]
- **Threshold**: [When to alert]

## Alert Configuration
### Critical Alerts
- **Recipients**: [Who gets notified]
- **Channels**: [How they're notified]
- **Escalation**: [Escalation procedure]

### Warning Alerts
- **Recipients**: [Who gets notified]
- **Channels**: [How they're notified]
- **Frequency**: [How often]

## Quality Dashboard
**Dashboard URL**: [Link to dashboard]
**Key Metrics**: [Most important metrics to watch]
**Refresh Frequency**: [How often dashboard updates]

## Remediation Procedures
### Issue Type: [Issue category]
- **Classification**: [Severity level]
- **Immediate Actions**: [What to do immediately]
- **Remediation Steps**: [How to fix the issue]
- **Prevention**: [How to prevent recurrence]
```

## Completion Message
Present this message to user:

**Data Quality Monitoring Complete**

The data quality monitoring has been implemented with:
- ✅ Comprehensive quality framework and metrics
- ✅ Field-level validation rules and thresholds
- ✅ Real-time and batch monitoring systems
- ✅ Automated alerting and notification
- ✅ Quality dashboards and reporting
- ✅ Issue remediation procedures

**Next Steps:**
- Deploy quality monitoring to production
- Configure dashboard access for stakeholders
- Test alert systems and escalation procedures

**Ready to proceed to Performance Monitoring (if needed)?**

A) Continue to Performance Monitoring
B) Complete Operations Phase
C) Request changes to quality monitoring
