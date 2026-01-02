# Data Pipeline Functional Design

## Purpose
**Detailed data processing logic design per unit**

Data Pipeline Functional Design focuses on:
- Detailed data transformation logic and algorithms for the unit
- Data models with schemas, formats, and relationships
- Data quality rules, validation logic, and processing constraints
- Technology-agnostic design (no infrastructure concerns)

**Note**: This builds upon high-level pipeline design from Application Design (INCEPTION phase)

## Prerequisites
- Units Generation must be complete
- Unit of work artifacts must be available
- Application Design recommended (provides high-level pipeline structure)
- Execution plan must indicate Functional Design stage should execute

## Overview
Design detailed data processing logic for the unit, technology-agnostic and focused purely on data transformation functions.

## Steps to Execute

### Step 1: Analyze Data Pipeline Unit Context
- Read unit definition from `aidlc-docs/inception/application-design/unit-of-work.md`
- Read assigned stories from `aidlc-docs/inception/application-design/unit-of-work-story-map.md`
- Understand data processing responsibilities and boundaries
- Analyze data sources, transformations, and target outputs

### Step 2: Create Data Pipeline Functional Design Plan
- Generate plan with checkboxes [] for data pipeline functional design
- Focus on data transformation logic, data models, data quality rules
- Each step should have a checkbox []

### Step 3: Generate Data-Specific Context Questions
**DIRECTIVE**: Thoroughly analyze the data pipeline unit definition and functional design artifacts to identify ALL areas where clarification would improve the data processing design. Be proactive in asking questions to ensure comprehensive understanding.

**CRITICAL**: Default to asking questions when there is ANY ambiguity or missing detail that could affect data pipeline functional design quality. It's better to ask too many questions than to make incorrect assumptions.

- EMBED questions using [Answer]: tag format
- Focus on ANY ambiguities, missing information, or areas needing clarification
- Generate questions wherever user input would improve data processing design decisions
- **When in doubt, ask the question** - overconfidence leads to poor data pipeline designs

**Data Pipeline Question categories to consider** (evaluate ALL categories):
- **Data Transformation Logic** - Ask about data mapping rules, aggregation logic, enrichment processes, and calculation methods
- **Data Models & Schemas** - Ask about data structures, field definitions, data types, and schema evolution strategies
- **Data Quality Rules** - Ask about validation rules, completeness checks, accuracy requirements, and error handling
- **Data Flow & Processing** - Ask about data inputs, outputs, intermediate stages, and processing patterns
- **Data Integration Points** - Ask about source system connections, target system requirements, and data exchange formats
- **Data Validation & Monitoring** - Ask about quality metrics, monitoring requirements, and alerting thresholds
- **Data Lineage & Governance** - Ask about data lineage tracking, governance requirements, and compliance needs

### Step 4: Execute Functional Design Plan
Execute the approved plan with checkboxes, creating detailed data processing design artifacts.

## Completion Message Format

**MANDATORY**: Use this exact 2-option format for completion message:

---

**Data Pipeline Functional Design Complete**

The functional design for this data processing unit has been completed with detailed:
- Data transformation logic and processing rules
- Data models, schemas, and format specifications  
- Data quality validation and monitoring requirements
- Technology-agnostic data processing workflows

**Choose your next action:**

**A) Request Changes** - Request modifications to the functional design
**B) Continue to Next Stage** - Proceed with the current functional design

---

**CRITICAL**: Do NOT create 3-option menus or other emergent navigation patterns. Use ONLY the standardized 2-option format above.
