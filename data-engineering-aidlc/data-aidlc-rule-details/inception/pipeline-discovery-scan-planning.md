# Pipeline Discovery & Scan Planning

**Purpose**: Discover and categorize pipeline files before detailed reverse engineering analysis

**Execute when**: Brownfield data project detected (before reverse engineering)

**Skip when**: Greenfield data project (no existing pipeline code)

## Step 1: Automated File Discovery

### 1.1 Scan Workspace for Pipeline Files

Automatically discover and categorize files in the workspace using **path-based patterns**:

**Data Pipeline Scripts**:
- Airflow DAGs (`**/dags/**/*.py`, `**/airflow/**/*.py`)
- Spark Jobs (`**/spark/**/*.py`)
- Data Processing (`**/pipelines/**/*.py`, `**/etl/**/*.py`, `**/processing/**/*.py`)
- Custom Modules (`**/src/**/*.py`, `**/modules/**/*.py`)

**Configuration Files**:
- Airflow configs (`airflow.cfg`, `**/*airflow*.yaml`, `**/*airflow*.json`)
- Spark configs (`**/*spark*.conf`, `**/*spark*.yaml`)
- Database configs (`**/*db*.yaml`, `**/*database*.json`)
- Infrastructure configs (`**/*.tf`, `**/*cdk*.py`, `**/*cloudformation*.yaml`)

**Documentation Files**:
- README files (`**/README.md`, `**/readme.txt`)
- Design docs (`**/docs/**/*.md`, `**/documentation/**/*.md`)
- Planning docs (`**/docs/**/*plan*.md`, `**/docs/**/*spec*.md`, `**/docs/**/*requirement*.md`)
- Data docs (`**/docs/**/*data*.md`, `**/docs/**/*schema*.md`)

**SQL and Query Files**:
- SQL scripts (`**/*.sql`)
- Query files (`**/*query*.sql`, `**/*view*.sql`)
- Schema files (`**/*schema*.sql`, `**/*ddl*.sql`)

**Test Files**:
- Test scripts (`**/test_*.py`, `**/*_test.py`)
- Integration tests (`**/*integration*.py`)
- Data validation (`**/*validate*.py`, `**/*quality*.py`)

## Step 2: Generate Scan Target Document

Create `aidlc-docs/inception/reverse-engineering/scan-targets.md`:

```markdown
# Pipeline Scan Targets

## Discovered Files by Category

### Data Pipeline Scripts
| File Path | Type |
|-----------|------|
| [path] | [Airflow/Spark/Package] |

### Configuration Files  
| File Path | Type |
|-----------|------|
| [path] | [Config type] |

### Documentation Files
| File Path | Type |
|-----------|------|
| [path] | [Doc type] |

### SQL and Query Files
| File Path | Type |
|-----------|------|
| [path] | [SQL type] |

### Test Files
| File Path | Type |
|-----------|------|
| [path] | [Test type] |

## Scan Exclusions

### Default Exclusions (can be overridden)
- `node_modules/`, `.git/`, `__pycache__/`
- `*.pyc`, `*.log`, `*.tmp`
- `venv/`, `.venv/`, `env/`

### Custom Exclusions
[User can specify additional patterns to exclude]
```

## Step 3: Present Scan Plan to User

Present the scan targets document with the following message:

```markdown
# 🔍 Pipeline Discovery Complete

**Files Discovered**: [Total count] files across [category count] categories

> **📋 <u>**SCAN PLAN REVIEW:**</u>**  
> Please review the scan targets at: `aidlc-docs/inception/reverse-engineering/scan-targets.md`
>
> **For each file category, you can:**
> - ✅ **Include/Exclude** files from analysis
> - ⚙️ **Set scan depth** (Code Only / Code+Comments / Full Analysis)
> - 📁 **Add custom files** not automatically discovered
> - 🚫 **Add exclusion patterns** for files to skip

> **🚀 <u>**WHAT'S NEXT?**</u>**
>
> **You may:**
>
> 🔧 **Modify Scan Plan** - Adjust file selection and scan depths
> ✅ **Approve & Continue** - Proceed with current scan plan to **Reverse Engineering Analysis**
```

## Step 4: Wait for User Approval and Modifications

- **MANDATORY**: Do not proceed until user explicitly approves the scan plan
- **Allow modifications**: User can request changes to file selection or scan depths
- **Update scan targets**: Modify the scan-targets.md file based on user feedback
- **MANDATORY**: Log user's response in audit.md with complete raw input

## Step 5: Finalize and Proceed

Once user approves the scan plan in `scan-targets.md`:
- **MANDATORY**: Log user's approval in audit.md with timestamp
- **Proceed directly** to **Data Reverse Engineering** stage using the approved scan-targets.md file
- **No additional configuration file needed** - scan-targets.md serves as the final configuration

## Step 6: Update State Tracking

Update `aidlc-docs/aidlc-state.md`:

```markdown
## Pipeline Discovery Status
- [x] Pipeline Discovery & Scan Planning - Completed on [timestamp]
- **Scan Targets**: aidlc-docs/inception/reverse-engineering/scan-targets.md
- **Ready for**: Reverse Engineering Analysis
```

## Step 7: Automatic Transition

Automatically proceed to the **Data Reverse Engineering** stage with the approved scan-targets.md file.
