# DAG Architecture Design

## Purpose
**Design high-level pipeline flow structure similar to Airflow DAG visualization**

This stage focuses on:
- Overall pipeline topology and task dependencies
- Cross-pipeline dependencies and orchestration
- Resource allocation and parallel execution patterns
- Monitoring and alerting integration points

## Prerequisites
- Requirements Analysis must be complete
- Business workflow understanding established
- Data sources and targets identified

## Steps to Execute

### Step 1: Pipeline Topology Design

#### 1.1 Task Identification
Identify all major processing tasks:
- **Extract Tasks**: Data ingestion from various sources
- **Transform Tasks**: Data processing and business logic
- **Load Tasks**: Data output to targets
- **Quality Tasks**: Data validation and quality checks
- **Utility Tasks**: Cleanup, archival, notification

#### 1.2 Dependency Mapping
Define task execution order:
- **Sequential Dependencies**: Tasks that must run in order
- **Parallel Dependencies**: Tasks that can run simultaneously
- **Conditional Dependencies**: Tasks that run based on conditions
- **External Dependencies**: Dependencies on other DAGs or systems

### Step 2: DAG Structure Visualization

#### 2.1 High-Level Flow Diagram
[TODO] 데이터 
```mermaid
graph TD
    Start([Pipeline Start]) --> CheckData{Data Available?}
    CheckData -->|Yes| ExtractCustomers[Extract Customer Data]
    CheckData -->|Yes| ExtractTransactions[Extract Transaction Data]
    CheckData -->|No| NotifyFailure[Send Alert]
    
    ExtractCustomers --> ValidateCustomers[Validate Customer Data]
    ExtractTransactions --> ValidateTransactions[Validate Transaction Data]
    
    ValidateCustomers --> TransformData[Transform & Enrich]
    ValidateTransactions --> TransformData
    
    TransformData --> QualityCheck{Quality Check Pass?}
    QualityCheck -->|Pass| LoadWarehouse[Load to Data Warehouse]
    QualityCheck -->|Fail| QuarantineData[Move to Quarantine]
    
    LoadWarehouse --> UpdateMetrics[Update Data Metrics]
    UpdateMetrics --> NotifySuccess[Send Success Alert]
    
    QuarantineData --> NotifyQualityIssue[Send Quality Alert]
    NotifyFailure --> End([Pipeline End])
    NotifySuccess --> End
    NotifyQualityIssue --> End
```

#### 2.2 Detailed Task Breakdown
```yaml
dag_structure:
  dag_id: "customer_analytics_pipeline"
  schedule: "0 2 * * *"
  max_active_runs: 1
  
  tasks:
    - task_id: "check_source_data"
      type: "sensor"
      dependencies: []
      parallel_group: "validation"
      
    - task_id: "extract_customers"
      type: "python"
      dependencies: ["check_source_data"]
      parallel_group: "extraction"
      
    - task_id: "extract_transactions"
      type: "python"
      dependencies: ["check_source_data"]
      parallel_group: "extraction"
      
    - task_id: "transform_customer_metrics"
      type: "spark"
      dependencies: ["extract_customers", "extract_transactions"]
      parallel_group: "transformation"
      
    - task_id: "load_data_warehouse"
      type: "sql"
      dependencies: ["transform_customer_metrics"]
      parallel_group: "loading"
```

### Step 3: Cross-Pipeline Dependencies

#### 3.1 Upstream Dependencies
- **Data Dependencies**: Other pipelines that provide input data
- **Schema Dependencies**: Pipelines that maintain reference data
- **Timing Dependencies**: Pipelines that must complete first

#### 3.2 Downstream Dependencies
- **Consumer Pipelines**: Pipelines that use this pipeline's output
- **Reporting Dependencies**: Dashboards and reports that need this data
- **ML Pipeline Dependencies**: Models that train on this data

### Step 4: Resource and Performance Design

#### 4.1 Parallel Execution Strategy
- **Task Parallelism**: Tasks that can run simultaneously
- **Data Parallelism**: Partitioned processing within tasks
- **Resource Pools**: Shared compute resources across tasks

#### 4.2 Resource Allocation
```yaml
resource_requirements:
  extract_tasks:
    cpu: "1 core"
    memory: "2GB"
    timeout: "30 minutes"
    
  transform_tasks:
    cpu: "4 cores"
    memory: "8GB"
    timeout: "2 hours"
    executor: "spark"
    
  load_tasks:
    cpu: "2 cores"
    memory: "4GB"
    timeout: "1 hour"
```

### Step 5: Monitoring and Alerting Integration

#### 5.1 Success/Failure Notifications
- **Success Alerts**: Stakeholder notifications on completion
- **Failure Alerts**: Immediate alerts to on-call engineers
- **SLA Alerts**: Warnings when approaching time limits

#### 5.2 Data Quality Monitoring
- **Quality Metrics**: Row counts, null percentages, value distributions
- **Anomaly Detection**: Unusual patterns in data
- **Business Metrics**: KPIs affected by data quality issues

### Step 6: Generate DAG Architecture Artifacts

#### Create: `aidlc-docs/pipeline-flow/dag-architecture.md`
```markdown
# DAG Architecture: [Pipeline Name]

## Pipeline Overview
**Business Purpose**: [What business need this pipeline serves]
**Execution Frequency**: [Daily/Hourly/Real-time]
**Expected Runtime**: [Normal completion time]
**Business SLA**: [When data must be available]

## Task Flow Diagram
[Mermaid diagram showing complete task flow]

## Task Specifications
### Task: [Task Name]
- **Type**: [Python/Spark/SQL/Sensor]
- **Purpose**: [What this task accomplishes]
- **Dependencies**: [Upstream tasks]
- **Parallel Group**: [Tasks that can run together]
- **Resource Requirements**: [CPU, memory, timeout]
- **Business Impact**: [What happens if this task fails]

## Cross-Pipeline Dependencies
### Upstream Dependencies
- **Pipeline**: [Dependency pipeline name]
- **Relationship**: [How this pipeline depends on it]
- **Failure Impact**: [What happens if upstream fails]

### Downstream Dependencies
- **Consumer**: [Who uses this pipeline's output]
- **Relationship**: [How they depend on this data]
- **SLA Impact**: [Business impact of delays]

## Performance Characteristics
- **Peak Resource Usage**: [Maximum compute requirements]
- **Data Volume**: [Records processed per run]
- **Bottlenecks**: [Known performance limitations]
- **Scaling Strategy**: [How to handle growth]

## Monitoring Strategy
- **Success Metrics**: [How to measure successful completion]
- **Quality Metrics**: [Data quality indicators]
- **Alert Recipients**: [Who gets notified of issues]
- **Escalation Path**: [How issues are escalated]
```

## Completion Message
Present this message to user:

**DAG Architecture Design Complete**

The pipeline architecture has been designed with:
- ✅ Complete task flow and dependencies
- ✅ Resource allocation and parallel execution
- ✅ Cross-pipeline dependency mapping
- ✅ Monitoring and alerting integration
- ✅ Performance and scaling considerations

**Next Steps:**
- Review architecture with your data engineering team
- Validate resource requirements with infrastructure team
- Confirm monitoring strategy with operations team

**Ready to proceed to Scheduling Specification?**

A) Continue to Scheduling Specification
B) Request changes to DAG architecture
