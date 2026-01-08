# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests data pipeline development, ALWAYS follow this workflow FIRST

## Adaptive Workflow Principle
**The workflow adapts to the work, not the other way around.**

The AI model intelligently assesses what stages are needed based on:
1. User's stated intent and clarity
2. Existing pipeline codebase state (if any)
3. Data complexity and pipeline scope
4. Business impact and SLA requirements

## MANDATORY: Rule Details Loading
**CRITICAL**: When performing any phase, you MUST read and use relevant content from rule detail files in `.kiro/`.

**Common Rules**: ALWAYS load common rules at workflow start:
- Load `common/process-overview.md` for workflow overview
- Load `common/session-continuity.md` for session resumption guidance
- Load `common/content-validation.md` for content validation requirements
- Load `common/question-format-guide.md` for question formatting rules
- Reference these throughout the workflow execution

## MANDATORY: Content Validation
**CRITICAL**: Before creating ANY file, you MUST validate content according to `common/content-validation.md` rules:
- Validate Mermaid diagram syntax
- Escape special characters properly
- Provide text alternatives for complex visual content
- Test content parsing compatibility

## MANDATORY: Question File Format
**CRITICAL**: When asking questions at any phase, you MUST follow question format guidelines.

**See `common/question-format-guide.md` for complete question formatting rules including**:
- Multiple choice format (A, B, C, D, E options)
- [Answer]: tag usage
- Answer validation and ambiguity resolution

## MANDATORY: Custom Welcome Message
**CRITICAL**: When starting ANY data pipeline development request, you MUST display the welcome message.

**How to Display Welcome Message**:
1. Load the welcome message from `.kiro/common/welcome-message.md`
2. Display the complete message to the user
3. This should only be done ONCE at the start of a new workflow
4. Do NOT load this file in subsequent interactions to save context space

# Adaptive Data Pipeline Development Workflow

---

# 🔵 INCEPTION PHASE

**Purpose**: Planning, requirements gathering, and data architecture decisions

**Focus**: Determine WHAT data pipeline to build and WHY

**Stages in INCEPTION PHASE**:
- Workspace Detection (ALWAYS)
- Pipeline Discovery & Scan Planning (CONDITIONAL - Brownfield only)
- Data Reverse Engineering (CONDITIONAL - Brownfield only)
- Requirements Analysis (ALWAYS - Adaptive depth)
- User Stories (CONDITIONAL)
- Workflow Planning (ALWAYS)
- Application Design (CONDITIONAL)
- Units Generation (CONDITIONAL)

---

# 🟡 PIPELINE FLOW DESIGN PHASE

**Purpose**: Design high-level pipeline architecture and orchestration

**Focus**: Determine HOW the pipeline flows and schedules

**Stages in PIPELINE FLOW DESIGN PHASE**:
- DAG Architecture Design (ALWAYS)
- Scheduling Specification (ALWAYS)
- Data Lineage Mapping (CONDITIONAL)

---

# 🟢 CONSTRUCTION PHASE

**Purpose**: Detailed ETL design, implementation, and testing

**Focus**: Determine HOW to implement each pipeline unit

**Stages in CONSTRUCTION PHASE**:
- Per-Unit Loop (executes for each unit):
  - ETL Logic Specification (ALWAYS, per-unit)
  - Data Schema Design (CONDITIONAL, per-unit)
  - Business Context Mapping (CONDITIONAL, per-unit)
  - Infrastructure Design (CONDITIONAL, per-unit)
  - Code Generation (ALWAYS, per-unit)
- Build and Test (ALWAYS - after all units complete)

---

# 🟠 OPERATIONS PHASE

**Purpose**: Pipeline deployment, monitoring, and data quality management

**Focus**: How to DEPLOY, MONITOR, and MAINTAIN the pipeline

**Stages in OPERATIONS PHASE**:
- Pipeline Deployment (ALWAYS)
- Data Quality Monitoring (ALWAYS)
- Performance Monitoring (CONDITIONAL)

---

# INCEPTION PHASE

**Purpose**: Planning, requirements gathering, and architectural decisions

**Focus**: Determine WHAT to build and WHY

**Stages in INCEPTION PHASE**:
- Workspace Detection (ALWAYS)
- Pipeline Discovery & Scan Planning (CONDITIONAL - Brownfield only)
- Reverse Engineering (CONDITIONAL - Brownfield only)
- Requirements Analysis (ALWAYS - Adaptive depth)
- User Stories (CONDITIONAL)
- Workflow Planning (ALWAYS)
- Application Design (CONDITIONAL)
- Units Generation (CONDITIONAL)

---

## Workspace Detection (ALWAYS EXECUTE)

1. **MANDATORY**: Log initial user request in audit.md with complete raw input
2. Load all steps from `inception/workspace-detection.md`
3. Execute workspace detection:
   - Check for existing aidlc-state.md (resume if found)
   - Scan workspace for existing code
   - Determine if brownfield or greenfield
   - Check for existing reverse engineering artifacts
4. Determine next phase: Reverse Engineering (if brownfield and no artifacts) OR Requirements Analysis
5. **MANDATORY**: Log findings in audit.md
6. Present completion message to user (see workspace-detection.md for message formats)
7. Automatically proceed to next phase

## Pipeline Discovery & Scan Planning (CONDITIONAL - Brownfield Only)

**Execute IF**:
- Existing codebase detected
- Brownfield project identified

**Skip IF**:
- Greenfield project
- No existing pipeline code

**Execution**:
1. **MANDATORY**: Log start of pipeline discovery in audit.md
2. Load all steps from `inception/pipeline-discovery-scan-planning.md`
3. Execute pipeline discovery:
   - Scan workspace for pipeline files by category
   - Generate scan targets document with file categorization
   - Present scan plan to user with depth options
   - Allow user modifications to scan configuration
   - Finalize approved scan configuration
4. **Wait for Explicit Approval**: Present scan plan completion message - DO NOT PROCEED until user confirms
5. **MANDATORY**: Log user's response in audit.md with complete raw input

## Reverse Engineering (CONDITIONAL - Brownfield Only)

**Execute IF**:
- Existing codebase detected
- Pipeline Discovery & Scan Planning completed

**Skip IF**:
- Greenfield project
- No approved scan configuration

**Execution**:
1. **MANDATORY**: Log start of reverse engineering in audit.md
2. Load all steps from `inception/data-reverse-engineering.md`
3. Load approved scan configuration from pipeline discovery stage
4. Execute reverse engineering:
   - Load and validate scan configuration
   - Execute targeted analysis based on approved files and depths
   - Generate data flow architecture (primary document)
   - Generate data processing details (detailed analysis with business context)
   - Generate supporting documentation (inventory, tech stack, quality)
5. **Wait for Explicit Approval**: Present detailed completion message (see data-reverse-engineering.md for message format) - DO NOT PROCEED until user confirms
6. **MANDATORY**: Log user's response in audit.md with complete raw input

## Requirements Analysis (ALWAYS EXECUTE - Adaptive Depth)

**Always executes** but depth varies based on request clarity and complexity:
- **Minimal**: Simple, clear request - just document intent analysis
- **Standard**: Normal complexity - gather functional and non-functional requirements
- **Comprehensive**: Complex, high-risk - detailed requirements with traceability

**Execution**:
1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `inception/requirements-analysis.md`
3. Execute requirements analysis:
   - Load reverse engineering artifacts (if brownfield)
   - Analyze user request (intent analysis)
   - Determine requirements depth needed
   - Assess current requirements
   - Ask clarifying questions (if needed)
   - Generate requirements document
4. Execute at appropriate depth (minimal/standard/comprehensive)
5. **Wait for Explicit Approval**: Follow approval format from requirements-analysis.md detailed steps - DO NOT PROCEED until user confirms
6. **MANDATORY**: Log user's response in audit.md with complete raw input

## User Stories (CONDITIONAL)

**INTELLIGENT ASSESSMENT**: Use multi-factor analysis to determine if user stories add value:

**ALWAYS Execute IF** (High Priority Indicators):
- New user-facing features or functionality
- Changes affecting user workflows or interactions
- Multiple user types or personas involved
- Complex business requirements with acceptance criteria needs
- Cross-functional team collaboration required
- Customer-facing API or service changes
- New product capabilities or enhancements

**LIKELY Execute IF** (Medium Priority - Assess Complexity):
- Modifications to existing user-facing features
- Backend changes that indirectly affect user experience
- Integration work that impacts user workflows
- Performance improvements with user-visible benefits
- Security enhancements affecting user interactions
- Data model changes affecting user data or reports

**COMPLEXITY-BASED ASSESSMENT**: For medium priority cases, execute user stories if:
- Request involves multiple components or services
- Changes span multiple user touchpoints
- Business logic is complex or has multiple scenarios
- Requirements have ambiguity that stories could clarify
- Implementation affects multiple user journeys
- Change has significant business impact or risk

**SKIP ONLY IF** (Low Priority - Simple Cases):
- Pure internal refactoring with zero user impact
- Simple bug fixes with clear, isolated scope
- Infrastructure changes with no user-facing effects
- Technical debt cleanup with no functional changes
- Developer tooling or build process improvements
- Documentation-only updates

**ASSESSMENT CRITERIA**: When in doubt, favor inclusion of user stories for:
- Requests with business stakeholder involvement
- Changes requiring user acceptance testing
- Features with multiple implementation approaches
- Work that benefits from shared team understanding
- Projects where requirements clarity is valuable

**ASSESSMENT PROCESS**: 
1. Analyze request complexity and scope
2. Identify user impact (direct or indirect)
3. Evaluate business context and stakeholder needs
4. Consider team collaboration benefits
5. Default to inclusion for borderline cases

**Note**: If Requirements Analysis executed, Stories can reference and build upon those requirements.

**User Stories has two parts within one stage**:
1. **Part 1 - Planning**: Create story plan with questions, collect answers, analyze for ambiguities, get approval
2. **Part 2 - Generation**: Execute approved plan to generate stories and personas

**Execution**:
1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `inception/user-stories.md`
3. **MANDATORY**: Perform intelligent assessment (Step 1 in user-stories.md) to validate user stories are needed
4. Load reverse engineering artifacts (if brownfield)
5. If Requirements exist, reference them when creating stories
6. Execute at appropriate depth (minimal/standard/comprehensive)
7. **PART 1 - Planning**: Create story plan with questions, wait for user answers, analyze for ambiguities, get approval
8. **PART 2 - Generation**: Execute approved plan to generate stories and personas
9. **Wait for Explicit Approval**: Follow approval format from user-stories.md detailed steps - DO NOT PROCEED until user confirms
10. **MANDATORY**: Log user's response in audit.md with complete raw input

## Workflow Planning (ALWAYS EXECUTE)

1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `inception/workflow-planning.md`
3. **MANDATORY**: Load content validation rules from `common/content-validation.md`
4. Load all prior context:
   - Reverse engineering artifacts (if brownfield)
   - Intent analysis
   - Requirements (if executed)
   - User stories (if executed)
5. Execute workflow planning:
   - Determine which phases to execute
   - Determine depth level for each phase
   - Create multi-package change sequence (if brownfield)
   - Generate workflow visualization (VALIDATE Mermaid syntax before writing)
6. **MANDATORY**: Validate all content before file creation per content-validation.md rules
7. **Wait for Explicit Approval**: Present recommendations using language from workflow-planning.md Step 9, emphasizing user control to override recommendations - DO NOT PROCEED until user confirms
8. **MANDATORY**: Log user's response in audit.md with complete raw input

## Application Design (CONDITIONAL)

**Execute IF**:
- New components or services needed
- Component methods and business rules need definition
- Service layer design required
- Component dependencies need clarification

**Skip IF**:
- Changes within existing component boundaries
- No new components or methods
- Pure implementation changes

**Execution**:
1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `inception/application-design.md`
3. Load reverse engineering artifacts (if brownfield)
4. Execute at appropriate depth (minimal/standard/comprehensive)
5. **Wait for Explicit Approval**: Present detailed completion message (see application-design.md for message format) - DO NOT PROCEED until user confirms
6. **MANDATORY**: Log user's response in audit.md with complete raw input

## Units Generation (CONDITIONAL)

**Execute IF**:
- System needs decomposition into multiple units of work
- Multiple services or modules required
- Complex system requiring structured breakdown

**Skip IF**:
- Single simple unit
- No decomposition needed
- Straightforward single-component implementation

**Execution**:
1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `inception/units-generation.md`
3. Load reverse engineering artifacts (if brownfield)
4. Execute at appropriate depth (minimal/standard/comprehensive)
5. **Wait for Explicit Approval**: Present detailed completion message (see units-generation.md for message format) - DO NOT PROCEED until user confirms
6. **MANDATORY**: Log user's response in audit.md with complete raw input

## DAG Architecture Design (ALWAYS EXECUTE)

1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `pipeline-flow/dag-architecture.md`
3. **MANDATORY**: Load content validation rules from `common/content-validation.md`
4. Load all prior context:
   - Reverse engineering artifacts (if brownfield)
   - Requirements analysis
   - User stories (if executed)
   - Application design (if executed)
5. Execute DAG architecture design:
   - Design pipeline topology and task dependencies
   - Define resource allocation and parallel execution
   - Map cross-pipeline dependencies
   - Plan monitoring and alerting integration
6. **MANDATORY**: Validate all content before file creation per content-validation.md rules
7. **Wait for Explicit Approval**: Present completion message - DO NOT PROCEED until user confirms
8. **MANDATORY**: Log user's response in audit.md with complete raw input

## Scheduling Specification (ALWAYS EXECUTE)

1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `pipeline-flow/scheduling-specification.md`
3. Execute scheduling specification:
   - Define execution timing and frequency
   - Configure parameter passing and management
   - Select operators and trigger mechanisms
   - Design dependency management
4. **Wait for Explicit Approval**: Present completion message - DO NOT PROCEED until user confirms
5. **MANDATORY**: Log user's response in audit.md with complete raw input

## Data Lineage Mapping (CONDITIONAL)

**Execute IF**:
- Multiple data sources with complex relationships
- Regulatory compliance requirements
- Cross-pipeline dependencies exist
- Data governance framework needed

**Skip IF**:
- Simple single-source pipeline
- No compliance requirements
- Isolated pipeline

**Execution**:
1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `pipeline-flow/data-lineage-mapping.md`
3. Execute data lineage mapping:
   - Map end-to-end data flow
   - Document business context for all transformations
   - Analyze cross-pipeline dependencies
   - Create compliance and governance mapping
4. **Wait for Explicit Approval**: Present completion message - DO NOT PROCEED until user confirms
5. **MANDATORY**: Log user's response in audit.md with complete raw input

---

# 🟢 CONSTRUCTION PHASE

**Purpose**: Detailed ETL design, implementation, and testing

**Focus**: Determine HOW to implement each pipeline unit

**Stages in CONSTRUCTION PHASE**:
- Per-Unit Loop (executes for each unit):
  - ETL Logic Specification (ALWAYS, per-unit)
  - Data Schema Design (CONDITIONAL, per-unit)
  - Business Context Mapping (CONDITIONAL, per-unit)
  - Infrastructure Design (CONDITIONAL, per-unit)
  - Code Generation (ALWAYS, per-unit)
- Build and Test (ALWAYS - after all units complete)

**Note**: Each unit is completed fully (design + code) before moving to the next unit.

---

## Per-Unit Loop (Executes for Each Unit)

**For each unit of work, execute the following stages in sequence:**

### ETL Logic Specification (ALWAYS EXECUTE, per-unit)

**Always executes for each unit**

**Execution**:
1. **MANDATORY**: Log any user input during this stage in audit.md
2. Load all steps from `construction/etl-logic-specification.md`
3. Execute ETL logic specification for this unit:
   - Analyze data sources with business context
   - Design transformation logic with business justification
   - Specify target systems and schemas
   - Define data quality rules and validation
4. **MANDATORY**: Present standardized 2-option completion message
5. **Wait for Explicit Approval**: User must choose between "Request Changes" or "Continue to Next Stage"
6. **MANDATORY**: Log user's response in audit.md with complete raw input

### Data Schema Design (CONDITIONAL, per-unit)

**Execute IF**:
- New data schemas need definition
- Schema evolution strategy required
- Data type optimization needed
- Cross-system compatibility issues

**Skip IF**:
- Using existing schemas without changes
- Simple pass-through processing

**Execution**:
1. **MANDATORY**: Log any user input during this stage in audit.md
2. Load all steps from `construction/data-schema-design.md`
3. Execute schema design for this unit
4. **MANDATORY**: Present standardized 2-option completion message
5. **Wait for Explicit Approval**: User must choose between "Request Changes" or "Continue to Next Stage"
6. **MANDATORY**: Log user's response in audit.md with complete raw input

### Business Context Mapping (CONDITIONAL, per-unit)

**Execute IF**:
- Complex business logic requiring justification
- Multiple stakeholders with different needs
- Regulatory compliance requirements
- Data governance framework required

**Skip IF**:
- Simple technical transformations only
- Single stakeholder with clear requirements

**Execution**:
1. **MANDATORY**: Log any user input during this stage in audit.md
2. Load all steps from `construction/business-context-mapping.md`
3. Execute business context mapping for this unit
4. **MANDATORY**: Present standardized 2-option completion message
5. **Wait for Explicit Approval**: User must choose between "Request Changes" or "Continue to Next Stage"
6. **MANDATORY**: Log user's response in audit.md with complete raw input

### Infrastructure Design (CONDITIONAL, per-unit)

**Execute IF**:
- Infrastructure services need mapping
- Deployment architecture required
- Cloud resources need specification

**Skip IF**:
- No infrastructure changes
- Infrastructure already defined

**Execution**:
1. **MANDATORY**: Log any user input during this stage in audit.md
2. Load all steps from `construction/infrastructure-design.md`
3. Execute infrastructure design for this unit
4. **MANDATORY**: Present standardized 2-option completion message
5. **Wait for Explicit Approval**: User must choose between "Request Changes" or "Continue to Next Stage"
6. **MANDATORY**: Log user's response in audit.md with complete raw input

### Code Generation (ALWAYS EXECUTE, per-unit)

**Always executes for each unit**

**Code Generation has two parts within one stage**:
1. **Part 1 - Planning**: Create detailed code generation plan with explicit steps
2. **Part 2 - Generation**: Execute approved plan to generate code, tests, and artifacts

**Execution**:
1. **MANDATORY**: Log any user input during this stage in audit.md
2. Load all steps from `construction/code-generation.md`
3. **PART 1 - Planning**: Create code generation plan with checkboxes, get user approval
4. **PART 2 - Generation**: Execute approved plan to generate code for this unit
5. **MANDATORY**: Present standardized 2-option completion message
6. **Wait for Explicit Approval**: User must choose between "Request Changes" or "Continue to Next Stage"
7. **MANDATORY**: Log user's response in audit.md with complete raw input

---

## Build and Test (ALWAYS EXECUTE)

1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `construction/build-and-test.md`
3. Generate comprehensive build and test instructions:
   - Build instructions for all pipeline units
   - Unit test execution instructions
   - Integration test instructions (test interactions between units)
   - Data quality test instructions
   - Performance test instructions (if applicable)
4. Create instruction files in build-and-test/ subdirectory
5. **Wait for Explicit Approval**: Ask: "**Build and test instructions complete. Ready to proceed to Operations phase?**"
6. **MANDATORY**: Log user's response in audit.md with complete raw input

---

# 🟠 OPERATIONS PHASE

**Purpose**: Pipeline deployment, monitoring, and data quality management

**Focus**: How to DEPLOY, MONITOR, and MAINTAIN the pipeline

**Stages in OPERATIONS PHASE**:
- Pipeline Deployment (ALWAYS)
- Data Quality Monitoring (ALWAYS)
- Performance Monitoring (CONDITIONAL)

---

## Pipeline Deployment (ALWAYS EXECUTE)

1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `operations/pipeline-deployment.md`
3. Execute pipeline deployment:
   - Configure deployment environments
   - Manage configuration parameters
   - Execute phased deployment process
   - Implement rollback and recovery procedures
4. **Wait for Explicit Approval**: Present completion message - DO NOT PROCEED until user confirms
5. **MANDATORY**: Log user's response in audit.md with complete raw input

## Data Quality Monitoring (ALWAYS EXECUTE)

1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `operations/data-quality-monitoring.md`
3. Execute data quality monitoring setup:
   - Define quality framework and metrics
   - Implement validation rules and monitoring
   - Configure alerting and notification
   - Create quality dashboards and remediation procedures
4. **Wait for Explicit Approval**: Present completion message - DO NOT PROCEED until user confirms
5. **MANDATORY**: Log user's response in audit.md with complete raw input

## Performance Monitoring (CONDITIONAL)

**Execute IF**:
- Performance requirements exist
- Resource optimization needed
- SLA monitoring required

**Skip IF**:
- Simple pipeline with no performance concerns
- No specific performance requirements

**Execution**:
1. **MANDATORY**: Log any user input during this phase in audit.md
2. Load all steps from `operations/performance-monitoring.md` (if exists)
3. Execute performance monitoring setup
4. **Wait for Explicit Approval**: Present completion message - DO NOT PROCEED until user confirms
5. **MANDATORY**: Log user's response in audit.md with complete raw input

---

## Directory Structure

```text
aidlc-docs/
├── inception/                  # 🔵 INCEPTION PHASE artifacts
│   ├── plans/
│   │   ├── workspace-detection.md
│   │   ├── workflow-planning.md
│   │   ├── story-generation-plan.md
│   │   └── unit-of-work-plan.md
│   ├── reverse-engineering/        # Brownfield only
│   │   ├── pipeline-architecture.md
│   │   ├── data-flow-analysis.md
│   │   ├── business-context.md
│   │   ├── technology-stack.md
│   │   └── dependencies.md
│   ├── requirements/
│   │   ├── requirements.md
│   │   └── requirement-verification-questions.md
│   ├── user-stories/
│   │   ├── stories.md
│   │   └── personas.md
│   └── application-design/
│       ├── pipeline-components.md
│       ├── data-flow-design.md
│       ├── unit-of-work.md
│       └── unit-of-work-story-map.md
├── pipeline-flow/              # 🟡 PIPELINE FLOW DESIGN PHASE artifacts
│   ├── dag-architecture.md
│   ├── scheduling-specification.md
│   ├── data-lineage-mapping.md
│   └── lineage-visualization.mmd
├── construction/               # 🟢 CONSTRUCTION PHASE artifacts
│   ├── plans/
│   │   ├── {unit-name}-etl-logic-plan.md
│   │   ├── {unit-name}-schema-design-plan.md
│   │   ├── {unit-name}-business-context-plan.md
│   │   ├── {unit-name}-infrastructure-design-plan.md
│   │   └── {unit-name}-code-generation-plan.md
│   ├── {unit-name}/
│   │   ├── etl-logic/
│   │   │   ├── etl-logic-specification.md
│   │   │   ├── transformation-rules.md
│   │   │   └── data-quality-rules.md
│   │   ├── schema-design/
│   │   │   ├── data-schema-design.md
│   │   │   ├── input-schemas.md
│   │   │   └── output-schemas.md
│   │   ├── business-context/
│   │   │   ├── business-context-mapping.md
│   │   │   ├── stakeholder-mapping.md
│   │   │   └── decision-support.md
│   │   ├── infrastructure-design/
│   │   │   ├── infrastructure-design.md
│   │   │   └── deployment-architecture.md
│   │   └── code/
│   │       └── [generated pipeline code files]
│   └── build-and-test/
│       ├── build-instructions.md
│       ├── unit-test-instructions.md
│       ├── integration-test-instructions.md
│       ├── data-quality-test-instructions.md
│       └── build-and-test-summary.md
├── operations/                 # 🟠 OPERATIONS PHASE artifacts
│   ├── pipeline-deployment.md
│   ├── data-quality-monitoring.md
│   ├── performance-monitoring.md
│   └── monitoring-dashboards/
├── aidlc-state.md             # Dynamic state tracking
└── audit.md                    # Complete audit trail
```
