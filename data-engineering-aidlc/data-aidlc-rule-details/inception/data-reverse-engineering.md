# Data Pipeline Reverse Engineering

**Purpose**: Analyze existing data pipeline codebase using approved scan configuration and generate data flow architecture artifacts

**Execute when**: Brownfield data project detected AND scan configuration approved

**Skip when**: Greenfield data project (no existing pipeline code)

**Prerequisites**: Pipeline Discovery & Scan Planning must be completed first

## Step 1: Load Scan Configuration

### 1.1 Load Approved Scan Configuration
- Load scan configuration from `aidlc-docs/inception/reverse-engineering/scan-targets.md`
- Identify files marked for Full Analysis, Code+Comments, and Code Only
- Apply custom exclusions and inclusions as specified
- Respect scan depth settings for each file category

### 1.2 Validate Scan Targets
- Verify all approved files still exist in workspace
- Check file accessibility and permissions
- Report any missing or inaccessible files to user
- Proceed only with available files

## Step 2: Execute Targeted Analysis

### 2.1 Infrastructure Component Discovery
Based on approved configuration files:
- **Orchestration**: Airflow, Prefect, Step Functions, Glue Workflows
- **Compute**: EMR, EMR Serverless, Glue Jobs, Lambda functions, ECS tasks  
- **Storage**: S3 buckets, data lakes, data warehouses (Redshift, MySQL, ElasticSearch)
- **Streaming**: Kinesis, Kafka, MSK configurations
- **Infrastructure as Code**: CDK, Terraform, CloudFormation for data resources

### 2.2 Data Movement Pattern Analysis
Based on approved pipeline scripts:
- **Data Sources**: APIs, databases, files, streaming sources
- **Data Sinks**: Data warehouses, data marts, APIs, files
- **Data Flow Paths**: Source → Transform → Target mappings
- **Data Formats**: Parquet, JSON, CSV, Avro, Delta Lake
- **Partitioning Strategies**: Date-based, hash-based partitioning schemes

### 2.3 Processing Framework Analysis
Based on approved code files:
- **Batch Processing**: Spark (PySpark, Scala), Pandas, Dask
- **Stream Processing**: Kafka Streams, Kinesis Analytics, Flink
- **SQL Engines**: Athena, Presto, Trino queries
- **ML Pipelines**: SageMaker, MLflow, Kubeflow configurations

## Step 3: Generate Data Flow Architecture Documentation

Create `aidlc-docs/inception/reverse-engineering/data-flow-architecture.md`:

```markdown
# Data Flow Architecture

## Infrastructure Overview
[High-level infrastructure components and their roles]

### Orchestration Layer
- **Tool**: [Airflow/Prefect/Step Functions/etc.]
- **DAGs/Workflows**: [List of main workflows with purposes]
- **Scheduling**: [Scheduling patterns and dependencies]

### Compute Layer  
- **Batch Processing**: [Spark/EMR/Glue jobs with resource allocation]
- **Stream Processing**: [Kinesis/Kafka/MSK with throughput specs]
- **Serverless**: [Lambda functions with trigger patterns]

### Storage Layer
- **Data Lake**: [S3 buckets with organization structure]
- **Data Warehouse**: [Redshift/Snowflake/BigQuery with schemas]
- **Caching**: [Redis/ElastiCache for performance optimization]

## Data Movement Flows

### Primary Data Paths
[Mermaid diagram showing main data movement paths]

    ```mermaid
    graph LR
        A[Source System 1] -->|Extract| B[Landing Zone]
        C[Source System 2] -->|Extract| B
        B -->|Transform| D[Processing Layer]
        D -->|Load| E[Data Warehouse]
        D -->|Load| F[Data Lake]
        E -->|Serve| G[Analytics]
        F -->|Serve| H[ML Pipeline]
    ```

### Data Flow Details
| Flow Name | Source | Target | Format | Frequency | Volume | Processing |
|-----------|--------|--------|--------|-----------|--------|------------|
| [Name] | [System] | [System] | [Format] | [Schedule] | [Size] | [Method] |

### Data Transformation Points
| Transformation | Input Format | Output Format | Processing Logic | Tools Used |
|----------------|--------------|---------------|------------------|------------|
| [Name] | [Format] | [Format] | [Logic Summary] | [Spark/SQL/etc] |

## Cross-References
- **Detailed Processing Logic**: See `data-processing-details.md`
- **Quality & Monitoring**: See `data-quality-monitoring.md`
- **Technology Stack**: See `data-technology-stack.md`
```

## Step 4: Generate Data Processing Details Documentation

Create `aidlc-docs/inception/reverse-engineering/data-processing-details.md`:

```markdown
# Data Processing Details

## Processing Components Analysis

### Extract Components
[Components responsible for data extraction from various sources]

| Component | Source Type | Technology | Schedule | Output Format | Business Context |
|-----------|-------------|------------|----------|---------------|------------------|
| [Name] | [API/DB/File] | [Tool] | [Frequency] | [Format] | [Why needed] |

### Transform Components  
[Components responsible for data transformation and business logic]

| Component | Input | Transformation Logic | Technology | Output | Business Rationale |
|-----------|-------|---------------------|------------|--------|-------------------|
| [Name] | [Source] | [Logic Description] | [Spark/SQL] | [Target] | [Business reason based on Planning document] |

### Load Components
[Components responsible for loading data to target systems]

| Component | Target System | Load Pattern | Technology | SLA | Business Impact |
|-----------|---------------|--------------|------------|-----|-----------------|
| [Name] | [Warehouse/Lake] | [Batch/Stream] | [Tool] | [Time] | [Impact if delayed] |

### Validation Components
[Components responsible for data quality and validation]

| Component | Validation Rules | Technology | Action on Failure | Business Criticality |
|-----------|------------------|------------|-------------------|---------------------|
| [Name] | [Rules] | [Tool] | [Alert/Stop/Continue] | [High/Medium/Low] |

```
## Step 5: Generate Supporting Documentation

### 5.1 Data Source & Sink Inventory
Create `aidlc-docs/inception/reverse-engineering/data-source-sink-inventory.md`:

```markdown
# Data Source & Sink Inventory

## Data Sources
[All input data sources for the pipeline]

| Source Name | Type | Technology | Format | Frequency | Volume | Owner |
|-------------|------|------------|--------|-----------|--------|-------|
| [Name] | [API/DB/File/Stream] | [Tech] | [Format] | [Schedule] | [Size] | [Team] |

## Data Sinks  
[All output destinations for processed data]

| Sink Name | Type | Technology | Format | Update Pattern | Consumers | SLA |
|-----------|------|------------|--------|----------------|-----------|-----|
| [Name] | [Warehouse/Lake/API] | [Tech] | [Format] | [Batch/Stream] | [Users] | [Time] |

## Data Lineage Map
[Visual representation of data flow from sources to sinks - references main architecture]

**See**: `data-flow-architecture.md` for detailed data movement flows
```

### 5.2 Technology Stack Documentation  
Create `aidlc-docs/inception/reverse-engineering/data-technology-stack.md`:

```markdown
# Data Technology Stack

## Orchestration & Workflow
- **Primary**: [Airflow/Prefect/Step Functions]
- **Version**: [Version info]
- **Configuration**: [Key configurations]

## Data Processing Engines
- **Batch Processing**: [Spark/EMR/Glue]
- **Stream Processing**: [Kinesis/Kafka/Flink]
- **SQL Engines**: [Athena/Presto/Trino]

## Storage Technologies
- **Data Lake**: [S3/ADLS/GCS]
- **Data Warehouse**: [Redshift/Snowflake/BigQuery]
- **Caching**: [Redis/Memcached]
- **Metadata Store**: [Hive Metastore/Glue Catalog]

## Development & Deployment
- **Languages**: [Python/Scala/SQL]
- **Frameworks**: [PySpark/Pandas/Dask]
- **CI/CD**: [Jenkins/GitHub Actions/CodePipeline]
- **Infrastructure**: [CDK/Terraform/CloudFormation]

## Monitoring & Observability
- **Metrics**: [CloudWatch/Prometheus/Grafana]
- **Logging**: [CloudWatch Logs/ELK Stack]
- **Tracing**: [X-Ray/Jaeger]
- **Data Lineage**: [DataHub/Apache Atlas]
```

### 5.3 Data Quality & Monitoring Documentation
Create `aidlc-docs/inception/reverse-engineering/data-quality-monitoring.md`:

```markdown
# Data Quality & Monitoring

## Data Quality Rules
[Validation rules and quality checks implemented]

| Rule Name | Component | Rule Type | Threshold | Action on Failure |
|-----------|-----------|-----------|-----------|-------------------|
| [Name] | [Component] | [Completeness/Accuracy/etc.] | [Value] | [Alert/Stop] |

## Monitoring & Alerting
[Monitoring setup and alerting mechanisms]

| Metric | Tool | Threshold | Alert Channel | Escalation |
|--------|------|-----------|---------------|------------|
| [Name] | [CloudWatch/Grafana] | [Value] | [Slack/Email] | [Process] |

## Error Handling
[Error handling patterns and retry mechanisms]

| Component | Error Type | Retry Strategy | Fallback Action |
|-----------|------------|----------------|-----------------|
| [Name] | [Type] | [Strategy] | [Action] |

## Data Freshness SLAs
[Service level agreements for data freshness]

| Data Product | Expected Freshness | Current Performance | Alert Threshold |
|--------------|-------------------|-------------------|-----------------|
| [Name] | [Time] | [Actual] | [Threshold] |
```

## Step 6: Create Timestamp File

Create `aidlc-docs/inception/reverse-engineering/reverse-engineering-timestamp.md`:

```markdown
# Reverse Engineering Metadata

**Analysis Date**: [ISO timestamp]
**Analyzer**: AI-DLC Data Engineering
**Workspace**: [Workspace path]
**Scan Configuration**: Based on approved scan-configuration.md
**Total Files Analyzed**: [Number]

## Artifacts Generated
- [x] data-flow-architecture.md (Primary - data movement focused)
- [x] data-processing-details.md (Detailed - processing logic & business context)
- [x] data-source-sink-inventory.md (Supporting)
- [x] data-technology-stack.md (Supporting)
- [x] data-quality-monitoring.md (Supporting)

## Analysis Scope
- **Full Analysis Files**: [Count and types]
- **Code+Comments Files**: [Count and types]  
- **Code Only Files**: [Count and types]
- **Excluded Files**: [Count and reasons]
```

## Step 7: Update State Tracking

Update `aidlc-docs/aidlc-state.md`:

```markdown
## Reverse Engineering Status
- [x] Pipeline Discovery & Scan Planning - Completed on [timestamp]
- [x] Data Reverse Engineering - Completed on [timestamp]
- **Artifacts Location**: aidlc-docs/inception/reverse-engineering/
- **Primary Document**: data-flow-architecture.md
- **Detailed Analysis**: data-processing-details.md
```

## Step 8: Present Completion Message to User

```markdown
# 🔍 Data Pipeline Reverse Engineering Complete

**Analysis Summary:**
- **Primary Focus**: Data movement flows and infrastructure architecture
- **Files Analyzed**: [Number] files across [categories]
- **Key Findings**: [AI-generated bullet points of main data flows and components]

> **📋 <u>**REVIEW REQUIRED:**</u>**  
> **Primary Document**: `aidlc-docs/inception/reverse-engineering/data-flow-architecture.md`
> **Detailed Analysis**: `aidlc-docs/inception/reverse-engineering/data-processing-details.md`
> **Supporting Docs**: Source inventory, technology stack, quality monitoring

> **🚀 <u>**WHAT'S NEXT?**</u>**
>
> **You may:**
>
> 🔧 **Request Changes** - Ask for modifications to the analysis if required
> ✅ **Approve & Continue** - Approve analysis and proceed to **Requirements Analysis**
```

## Step 9: Wait for User Approval

- **MANDATORY**: Do not proceed until user explicitly approves
- **MANDATORY**: Log user's response in audit.md with complete raw input
