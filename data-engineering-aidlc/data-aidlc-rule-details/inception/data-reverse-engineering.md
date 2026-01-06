# Data Pipeline Reverse Engineering

**Purpose**: Analyze existing data pipeline codebase and generate comprehensive ETL/ELT design artifacts

**Execute when**: Brownfield data project detected (existing pipeline code found in workspace)

**Skip when**: Greenfield data project (no existing pipeline code)

**Rerun behavior**: Always rerun when brownfield project detected, even if artifacts exist. This ensures artifacts reflect current pipeline state

## Step 1: Data Pipeline Discovery

### 1.1 Data Pipeline Workspace Scan
- Airflow DAGs (*.py files in dags/ directory)
- Spark jobs (*.py files with PySpark imports)
- ETL scripts (data processing modules)
- Data orchestration tools (Prefect, Luigi, etc.)
- Package types: Pipeline, Processors, Connectors, Transformers, Validators

### 1.2 Data Business Context Analysis
- Core data business processes being implemented
- Data value chain and business impact
- Data products and their consumers
- Business KPIs and metrics supported by the pipeline
- Data-driven business transactions and workflows

### 1.3 Data Infrastructure Discovery
- **Orchestration**: Airflow, Prefect, Step Functions, Glue Workflows
- **Compute**: EMR, EMR Serverless, Glue Jobs, Lambda functions, ECS tasks
- **Storage**: S3 buckets, data lakes, data warehouses (Redshift, Snowflake)
- **Streaming**: Kinesis, Kafka, MSK configurations
- **Infrastructure as Code**: CDK, Terraform, CloudFormation for data resources

### 1.4 Data Processing Framework Discovery
- **Batch Processing**: Spark (PySpark, Scala), Pandas, Dask
- **Stream Processing**: Kafka Streams, Kinesis Analytics, Flink
- **SQL Engines**: Athena, Presto, Trino queries
- **ML Pipelines**: SageMaker, MLflow, Kubeflow configurations

### 1.5 Data Architecture Discovery
- **Data Sources**: APIs, databases, files, streaming sources
- **Data Sinks**: Data warehouses, data marts, APIs, files
- **Data Flow**: Extract → Transform → Load patterns
- **Data Formats**: Parquet, JSON, CSV, Avro, Delta Lake
- **Partitioning Strategies**: Date-based, hash-based partitioning schemes

### 1.6 Data Quality & Monitoring Analysis
- Data validation rules and quality checks
- Data lineage tracking mechanisms
- Monitoring and alerting configurations
- Error handling and retry mechanisms
- Data freshness and SLA requirements

## Step 2: Generate Data Business Overview Documentation

Create `aidlc-docs/inception/reverse-engineering/data-business-overview.md`:

```markdown
# Data Business Overview

## Core Data Business
[Describe the primary data business processes and value propositions]

## Data Value Chain
[Map how data flows through the organization to create business value]

## Data Products & Consumers
[List data products produced and their consumers/stakeholders]

## Business KPIs & Metrics
[Key performance indicators supported by the data pipeline]

## Data-Driven Business Processes
[Business processes that depend on this data pipeline]
```

## Step 3: Generate Data Pipeline Architecture Documentation

Create `aidlc-docs/inception/reverse-engineering/data-pipeline-architecture.md`:

```markdown
# Data Pipeline Architecture

## Pipeline Overview
[High-level description of the data pipeline architecture]

## Data Flow Diagram
[Mermaid diagram showing data flow from sources to sinks]

## Orchestration Layer
- **Tool**: [Airflow/Prefect/Step Functions/etc.]
- **DAGs/Workflows**: [List of main workflows]
- **Scheduling**: [Scheduling patterns and dependencies]

## Compute Layer
- **Batch Processing**: [Spark/EMR/Glue jobs]
- **Stream Processing**: [Kinesis/Kafka/MSK configurations]
- **Serverless**: [Lambda functions for data processing]

## Storage Layer
- **Data Lake**: [S3 buckets and organization]
- **Data Warehouse**: [Redshift/Snowflake/BigQuery]
- **Caching**: [Redis/ElastiCache for performance]

## Data Formats & Standards
- **File Formats**: [Parquet/JSON/CSV/Avro/Delta]
- **Schema Management**: [Schema registry/evolution strategy]
- **Partitioning**: [Partitioning strategies used]
```

## Step 4: Generate Data Processing Components Documentation

Create `aidlc-docs/inception/reverse-engineering/data-processing-components.md`:

```markdown
# Data Processing Components

## Extract Components
[Components responsible for data extraction from various sources]

| Component | Source Type | Technology | Schedule | Output Format |
|-----------|-------------|------------|----------|---------------|
| [Name] | [API/DB/File] | [Tool] | [Frequency] | [Format] |

## Transform Components
[Components responsible for data transformation and business logic]

| Component | Input | Transformation Logic | Technology | Output |
|-----------|-------|---------------------|------------|--------|
| [Name] | [Source] | [Logic Description] | [Spark/SQL] | [Target] |

## Load Components
[Components responsible for loading data to target systems]

| Component | Target System | Load Pattern | Technology | SLA |
|-----------|---------------|--------------|------------|-----|
| [Name] | [Warehouse/Lake] | [Batch/Stream] | [Tool] | [Time] |

## Validation Components
[Components responsible for data quality and validation]

| Component | Validation Rules | Technology | Action on Failure |
|-----------|------------------|------------|-------------------|
| [Name] | [Rules] | [Tool] | [Alert/Stop/Continue] |
```
## Step 5: Generate Data Source & Sink Inventory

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
[Visual representation of data flow from sources to sinks]

    ```mermaid
    graph LR
        A[Source 1] --> B[Transform 1]
        C[Source 2] --> B
        B --> D[Sink 1]
        B --> E[Sink 2]
    ```

## Data Dependencies
[Critical dependencies and upstream/downstream relationships]
```

## Step 6: Generate Data Quality & Monitoring Documentation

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

## Step 7: Generate Technology Stack Documentation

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

## Step 8: Generate Data Pipeline Dependencies Documentation

Create `aidlc-docs/inception/reverse-engineering/data-pipeline-dependencies.md`:

```markdown
# Data Pipeline Dependencies

## Pipeline Dependency Graph
[Mermaid diagram showing pipeline dependencies and execution order]

    ```mermaid
    graph TD
        A[Data Collection] --> B[Data Validation]
        B --> C[Data Transformation]
        C --> D[Data Loading]
        D --> E[Data Quality Checks]
    ```

## Critical Path Analysis
[Analysis of critical paths and bottlenecks in the pipeline]

## Upstream Dependencies
[External systems and data sources that this pipeline depends on]

## Downstream Dependencies
[Systems and processes that depend on this pipeline's output]

## Failure Impact Analysis
[Impact analysis of component failures on downstream systems]

# Code Structure

## Build System
- **Type**: [Maven/Gradle/npm/Brazil]
- **Configuration**: [Key build files and settings]

## Key Classes/Modules
[Mermaid class diagram or module hierarchy]

## Design Patterns
### [Pattern Name]
- **Location**: [Where used]
- **Purpose**: [Why used]
- **Implementation**: [How implemented]

## Critical Dependencies
### [Dependency Name]
- **Version**: [Version number]
- **Usage**: [How and where used]
- **Purpose**: [Why needed]
```

## Step 4: Generate API Documentation

Create `aidlc-docs/inception/reverse-engineering/api-documentation.md`:

```markdown
# API Documentation

## REST APIs
### [Endpoint Name]
- **Method**: [GET/POST/PUT/DELETE]
- **Path**: [/api/path]
- **Purpose**: [What it does]
- **Request**: [Request format]
- **Response**: [Response format]

## Internal APIs
### [Interface/Class Name]
- **Methods**: [List with signatures]
- **Parameters**: [Parameter descriptions]
- **Return Types**: [Return type descriptions]

## Data Models
### [Model Name]
- **Fields**: [Field descriptions]
- **Relationships**: [Related models]
- **Validation**: [Validation rules]
```

## Step 5: Generate Component Inventory

Create `aidlc-docs/inception/reverse-engineering/component-inventory.md`:

```markdown
# Component Inventory

## Application Packages
- [Package name] - [Purpose]

## Infrastructure Packages
- [Package name] - [CDK/Terraform] - [Purpose]

## Shared Packages
- [Package name] - [Models/Utilities/Clients] - [Purpose]

## Test Packages
- [Package name] - [Integration/Load/Unit] - [Purpose]

## Total Count
- **Total Packages**: [Number]
- **Application**: [Number]
- **Infrastructure**: [Number]
- **Shared**: [Number]
- **Test**: [Number]
```

## Step 6: Generate Technology Stack Documentation

Create `aidlc-docs/inception/reverse-engineering/technology-stack.md`:

```markdown
# Technology Stack

## Programming Languages
- [Language] - [Version] - [Usage]

## Frameworks
- [Framework] - [Version] - [Purpose]

## Infrastructure
- [Service] - [Purpose]

## Build Tools
- [Tool] - [Version] - [Purpose]

## Testing Tools
- [Tool] - [Version] - [Purpose]
```

## Step 7: Generate Dependencies Documentation

Create `aidlc-docs/inception/reverse-engineering/dependencies.md`:

```markdown
# Dependencies

## Internal Dependencies
[Mermaid diagram showing package dependencies]

### [Package A] depends on [Package B]
- **Type**: [Compile/Runtime/Test]
- **Reason**: [Why dependency exists]

## External Dependencies
### [Dependency Name]
- **Version**: [Version]
- **Purpose**: [Why used]
- **License**: [License type]
```

## Step 8: Generate Code Quality Assessment

Create `aidlc-docs/inception/reverse-engineering/code-quality-assessment.md`:

```markdown
# Code Quality Assessment

## Test Coverage
- **Overall**: [Percentage or Good/Fair/Poor/None]
- **Unit Tests**: [Status]
- **Integration Tests**: [Status]

## Code Quality Indicators
- **Linting**: [Configured/Not configured]
- **Code Style**: [Consistent/Inconsistent]
- **Documentation**: [Good/Fair/Poor]

## Technical Debt
- [Issue description and location]

## Patterns and Anti-patterns
- **Good Patterns**: [List]
- **Anti-patterns**: [List with locations]
```

## Step 9: Create Timestamp File

Create `aidlc-docs/inception/reverse-engineering/reverse-engineering-timestamp.md`:

```markdown
# Reverse Engineering Metadata

**Analysis Date**: [ISO timestamp]
**Analyzer**: AI-DLC
**Workspace**: [Workspace path]
**Total Files Analyzed**: [Number]

## Artifacts Generated
- [x] architecture.md
- [x] code-structure.md
- [x] api-documentation.md
- [x] component-inventory.md
- [x] technology-stack.md
- [x] dependencies.md
- [x] code-quality-assessment.md
```

## Step 10: Update State Tracking

Update `aidlc-docs/aidlc-state.md`:

```markdown
## Reverse Engineering Status
- [x] Reverse Engineering - Completed on [timestamp]
- **Artifacts Location**: aidlc-docs/inception/reverse-engineering/
```

## Step 11: Present Completion Message to User

```markdown
# 🔍 Reverse Engineering Complete

[AI-generated summary of key findings from analysis in the form of bullet points]

> **📋 <u>**REVIEW REQUIRED:**</u>**  
> Please examine the reverse engineering artifacts at: `aidlc-docs/inception/reverse-engineering/`

> **🚀 <u>**WHAT'S NEXT?**</u>**
>
> **You may:**
>
> 🔧 **Request Changes** - Ask for modifications to the reverse engineering analysis if required
> ✅ **Approve & Continue** - Approve analysis and proceed to **Requirements Analysis**
```

## Step 12: Wait for User Approval

- **MANDATORY**: Do not proceed until user explicitly approves
- **MANDATORY**: Log user's response in audit.md with complete raw input
