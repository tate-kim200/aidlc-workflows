# ETL Logic Specification

## Purpose
**Define detailed Extract-Transform-Load logic with data lineage and business context**

This stage focuses on:
- Data source and target specifications with schemas
- Transformation logic with business justification
- Data quality rules and validation logic
- Processing patterns and optimization strategies

## Prerequisites
- Scheduling Specification must be complete
- Data sources and targets identified
- Business requirements understood

## Steps to Execute

### Step 1: Data Source Analysis

#### 1.1 Source System Specification
For each data source, document:
- **Source Type**: Database, API, File, Stream
- **Connection Details**: Host, credentials, endpoints
- **Data Format**: JSON, CSV, Parquet, Avro
- **Update Frequency**: Real-time, batch, event-driven
- **Data Volume**: Records per day, file sizes
- **Business Context**: What business process generates this data

#### 1.2 Source Schema Definition
```yaml
source_schema:
  table: customer_transactions
  fields:
    - name: transaction_id
      type: string
      nullable: false
      description: "Unique transaction identifier"
      business_meaning: "Primary key for financial transactions"
    - name: customer_id
      type: string
      nullable: false
      description: "Customer identifier"
      business_meaning: "Links to customer master data"
    - name: amount
      type: decimal(10,2)
      nullable: false
      description: "Transaction amount in USD"
      business_meaning: "Revenue impact for business metrics"
```

### Step 2: Transformation Logic Design

#### 2.1 Business Logic Mapping
For each transformation, document:
- **Business Rule**: What business logic is being implemented
- **Input Data**: Source fields and their business meaning
- **Output Data**: Target fields and their business purpose
- **Calculation Logic**: Formulas, aggregations, enrichments
- **Business Justification**: Why this transformation is needed

#### 2.2 Data Processing Patterns
- **Aggregation**: Sum, count, average calculations
- **Enrichment**: Lookup tables, reference data joins
- **Cleansing**: Data standardization, deduplication
- **Validation**: Business rule checks, data quality rules
- **Partitioning**: How data is organized for performance

#### 2.3 Transformation Examples
```python
# Business Rule: Calculate customer lifetime value
def calculate_clv(transactions_df):
    """
    Business Context: CLV helps marketing team identify high-value customers
    Input: customer_transactions (transaction_id, customer_id, amount, date)
    Output: customer_clv (customer_id, total_spent, transaction_count, avg_order_value)
    """
    return transactions_df.groupBy("customer_id").agg(
        sum("amount").alias("total_spent"),
        count("transaction_id").alias("transaction_count"),
        avg("amount").alias("avg_order_value")
    )
```

### Step 3: Target System Specification

#### 3.1 Target Schema Design
```yaml
target_schema:
  table: customer_metrics_mart
  partition_by: ["year", "month"]
  fields:
    - name: customer_id
      type: string
      nullable: false
      description: "Customer identifier"
      business_purpose: "Enable customer-level analytics"
    - name: total_spent
      type: decimal(12,2)
      nullable: false
      description: "Customer lifetime value"
      business_purpose: "Marketing segmentation and targeting"
```

#### 3.2 Data Quality Rules
- **Completeness**: Required fields must not be null
- **Accuracy**: Amount values must be positive
- **Consistency**: Customer IDs must exist in master data
- **Timeliness**: Data must be processed within SLA
- **Uniqueness**: No duplicate customer records per partition

### Step 4: Data Lineage Documentation

#### 4.1 End-to-End Data Flow
```mermaid
graph LR
    A[Source: customer_transactions] --> B[Transform: calculate_clv]
    B --> C[Validate: data_quality_checks]
    C --> D[Target: customer_metrics_mart]
    
    E[Source: customer_master] --> F[Enrich: add_customer_details]
    F --> B
```

#### 4.2 Business Impact Mapping
- **Upstream Impact**: What happens if source data is delayed/missing
- **Downstream Impact**: Which reports/dashboards depend on this data
- **Business Stakeholders**: Who uses this data for decision making
- **SLA Requirements**: When data must be available for business use

### Step 5: Generate ETL Logic Artifacts

#### Create: `aidlc-docs/pipeline-unit/etl-logic-specification.md`
```markdown
# ETL Logic Specification: [Unit Name]

## Business Context
**Purpose**: [Why this pipeline exists from business perspective]
**Stakeholders**: [Who uses this data]
**Business Impact**: [What decisions depend on this data]

## Data Sources
### Source 1: [Source Name]
- **Type**: [Database/API/File/Stream]
- **Location**: [Connection details]
- **Schema**: [Field definitions with business meaning]
- **Update Pattern**: [How often data changes]
- **Business Context**: [What business process creates this data]

## Transformation Logic
### Rule 1: [Business Rule Name]
- **Business Purpose**: [Why this transformation is needed]
- **Input**: [Source fields and their meaning]
- **Logic**: [Calculation/aggregation/enrichment details]
- **Output**: [Target fields and their purpose]
- **Quality Checks**: [Validation rules]

## Target Specification
### Target: [Target Name]
- **Type**: [Data warehouse/Data lake/API]
- **Schema**: [Field definitions with business purpose]
- **Partitioning**: [How data is organized]
- **Usage**: [How downstream systems use this data]

## Data Quality Framework
- **Completeness Rules**: [Required field validations]
- **Accuracy Rules**: [Value range and format checks]
- **Consistency Rules**: [Cross-reference validations]
- **Timeliness Rules**: [Processing SLA requirements]

## Performance Considerations
- **Data Volume**: [Expected record counts]
- **Processing Time**: [Expected runtime]
- **Resource Requirements**: [Memory, CPU needs]
- **Optimization Strategy**: [Partitioning, caching, etc.]
```

## Completion Message
Present this message to user:

**ETL Logic Specification Complete**

The ETL logic has been documented with:
- ✅ Source systems with business context
- ✅ Transformation logic with business justification
- ✅ Target schemas with business purpose
- ✅ Data quality rules and validation logic
- ✅ Data lineage and impact analysis

**Next Steps:**
- Review transformation logic with business stakeholders
- Validate data quality rules with data consumers
- Confirm performance requirements and SLAs

**Ready to proceed to Infrastructure Design?**

A) Continue to Infrastructure Design
B) Request changes to ETL logic specification
