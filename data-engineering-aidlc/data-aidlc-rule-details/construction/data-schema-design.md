# Data Schema Design

## Purpose
**Design detailed data schemas for pipeline inputs, outputs, and intermediate stages**

This stage focuses on:
- Input/output schema definitions with business context
- Schema evolution and versioning strategies
- Data type optimization and performance considerations
- Schema validation and compatibility rules

## Prerequisites
- ETL Logic Specification must be complete
- Data sources and targets identified
- Business requirements understood

## Execute When
**CONDITIONAL**: Execute if any of these conditions are met:
- New data schemas need to be defined
- Existing schemas require modifications
- Schema evolution strategy needed
- Data type optimization required
- Cross-system schema compatibility issues

## Skip When
- Using existing schemas without changes
- Simple pass-through data processing
- No schema design complexity

## Steps to Execute

### Step 1: Input Schema Analysis

#### 1.1 Source Schema Documentation
For each data source, document:
- **Current Schema**: Existing field definitions
- **Business Meaning**: What each field represents
- **Data Quality**: Known quality issues or constraints
- **Evolution History**: How schema has changed over time
- **Constraints**: Business rules and validation requirements

#### 1.2 Source Schema Example
```yaml
source_schema:
  table_name: "customer_transactions"
  version: "v2.1"
  last_updated: "2024-01-15"
  
  fields:
    - name: "transaction_id"
      type: "string"
      max_length: 36
      nullable: false
      primary_key: true
      business_meaning: "Unique identifier for each transaction"
      data_quality: "Always populated, UUID format"
      
    - name: "customer_id"
      type: "string"
      max_length: 20
      nullable: false
      foreign_key: "customers.customer_id"
      business_meaning: "Links transaction to customer record"
      data_quality: "99.9% populated, some legacy nulls"
      
    - name: "transaction_amount"
      type: "decimal"
      precision: 10
      scale: 2
      nullable: false
      business_meaning: "Transaction value in USD"
      constraints: "Must be positive for purchases, negative for refunds"
      data_quality: "Always populated, validated at source"
```

### Step 2: Target Schema Design

#### 2.1 Target Schema Requirements
Define target schema based on:
- **Business Requirements**: What data consumers need
- **Performance Requirements**: Query patterns and optimization
- **Storage Requirements**: Partitioning and compression needs
- **Compliance Requirements**: Data retention and privacy rules

#### 2.2 Target Schema Example
```yaml
target_schema:
  table_name: "customer_metrics_mart"
  version: "v1.0"
  partition_strategy: "date_based"
  partition_columns: ["year", "month"]
  
  fields:
    - name: "customer_id"
      type: "string"
      max_length: 20
      nullable: false
      primary_key: true
      business_purpose: "Enable customer-level analytics and reporting"
      index: true
      
    - name: "total_lifetime_value"
      type: "decimal"
      precision: 12
      scale: 2
      nullable: false
      business_purpose: "Customer lifetime value for marketing segmentation"
      derived_from: "SUM(transaction_amount) WHERE transaction_type = 'purchase'"
      
    - name: "last_transaction_date"
      type: "date"
      nullable: true
      business_purpose: "Identify active vs inactive customers"
      derived_from: "MAX(transaction_date)"
      
    - name: "transaction_count"
      type: "integer"
      nullable: false
      business_purpose: "Customer engagement frequency analysis"
      derived_from: "COUNT(transaction_id)"
```

### Step 3: Schema Evolution Strategy

#### 3.1 Versioning Strategy
Define how schemas will evolve:
- **Backward Compatibility**: Rules for maintaining compatibility
- **Version Numbering**: Semantic versioning approach
- **Migration Strategy**: How to handle schema changes
- **Rollback Strategy**: How to revert problematic changes

#### 3.2 Evolution Rules
```yaml
schema_evolution:
  versioning_strategy: "semantic_versioning"
  compatibility_rules:
    - "New optional fields can be added (minor version)"
    - "Field types cannot be changed (major version)"
    - "Required fields cannot be removed (major version)"
    - "Field names cannot be changed (major version)"
    
  migration_strategy:
    - "Gradual rollout with dual-write period"
    - "Validation against both old and new schemas"
    - "Automated compatibility testing"
    - "Rollback plan for each migration"
```

### Step 4: Data Type Optimization

#### 4.1 Performance Optimization
Optimize data types for:
- **Storage Efficiency**: Minimize storage footprint
- **Query Performance**: Optimize for common query patterns
- **Compression**: Choose types that compress well
- **Indexing**: Select appropriate types for indexes

#### 4.2 Type Selection Guidelines
```yaml
type_optimization:
  string_fields:
    - "Use VARCHAR with appropriate length limits"
    - "Consider ENUM for limited value sets"
    - "Use TEXT only for truly variable-length content"
    
  numeric_fields:
    - "Use smallest integer type that fits range"
    - "Use DECIMAL for financial calculations"
    - "Use FLOAT/DOUBLE only when precision loss acceptable"
    
  date_fields:
    - "Use DATE for date-only fields"
    - "Use TIMESTAMP for precise timing"
    - "Consider timezone implications"
```

### Step 5: Schema Validation Framework

#### 5.1 Validation Rules
Define validation rules for:
- **Data Type Validation**: Ensure correct types
- **Range Validation**: Check value ranges
- **Format Validation**: Validate formats (email, phone, etc.)
- **Business Rule Validation**: Check business constraints

#### 5.2 Validation Implementation
```yaml
validation_rules:
  customer_id:
    - rule: "NOT NULL"
      error_action: "REJECT"
    - rule: "LENGTH >= 5 AND LENGTH <= 20"
      error_action: "REJECT"
    - rule: "MATCHES PATTERN '^[A-Z0-9]+$'"
      error_action: "WARN"
      
  transaction_amount:
    - rule: "NOT NULL"
      error_action: "REJECT"
    - rule: "ABS(amount) <= 1000000"
      error_action: "WARN"
    - rule: "amount != 0"
      error_action: "WARN"
```

### Step 6: Generate Schema Design Artifacts

#### Create: `aidlc-docs/construction/{unit-name}/data-schema-design.md`
```markdown
# Data Schema Design: [Unit Name]

## Schema Overview
**Purpose**: [What this schema supports]
**Version**: [Current version]
**Last Updated**: [Date]
**Business Context**: [Why this schema exists]

## Input Schemas
### Source: [Source Name]
**Table**: [table_name]
**Version**: [version]
**Business Context**: [What business process creates this data]

| Field Name | Type | Nullable | Business Meaning | Data Quality Notes |
|------------|------|----------|------------------|-------------------|
| field1 | string(36) | No | Primary identifier | Always populated |
| field2 | decimal(10,2) | No | Transaction amount | Validated at source |

## Target Schemas
### Target: [Target Name]
**Table**: [table_name]
**Partitioning**: [partition strategy]
**Business Purpose**: [How this data is used]

| Field Name | Type | Nullable | Business Purpose | Derived From |
|------------|------|----------|------------------|--------------|
| field1 | string(20) | No | Customer analytics | source.customer_id |
| field2 | decimal(12,2) | No | Marketing segmentation | SUM(source.amount) |

## Schema Evolution
**Versioning Strategy**: [How versions are managed]
**Compatibility Rules**: [What changes are allowed]
**Migration Strategy**: [How changes are deployed]

## Data Type Optimization
**Storage Considerations**: [Why these types were chosen]
**Performance Considerations**: [Query optimization notes]
**Compression Strategy**: [How data is compressed]

## Validation Framework
**Validation Rules**: [What validations are applied]
**Error Handling**: [How validation failures are handled]
**Quality Metrics**: [How schema quality is measured]
```

## Completion Message
Present this message to user:

**Data Schema Design Complete**

The data schemas have been designed with:
- ✅ Input and output schema definitions
- ✅ Business context for all fields
- ✅ Schema evolution and versioning strategy
- ✅ Data type optimization for performance
- ✅ Comprehensive validation framework

**Next Steps:**
- Review schemas with data consumers
- Validate performance assumptions with infrastructure team
- Confirm evolution strategy with data governance team

**Ready to proceed to Business Context Mapping?**

A) Continue to Business Context Mapping
B) Request changes to schema design
