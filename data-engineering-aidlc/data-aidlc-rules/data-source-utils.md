# Data Source Reading Utilities

## Kiro Global Data Reader

**Location**: `~/.kiro/kiro-utils/kiro-read`

**Purpose**: Read various data source formats including Excel, CSV, JSON, databases, and APIs when standard fs_read tool cannot handle them.

## When to Use

Use this utility when:
- Reading Excel files (.xlsx, .xls) with complex formatting
- Reading CSV files with special encoding or delimiters
- Connecting to databases for schema analysis
- Fetching data from REST APIs for pipeline design
- Downloading and reading Google Drive/Sheets files
- Any data source format that fs_read cannot handle directly

## Usage

```bash
# Read entire Excel file (all sheets)
~/.kiro/kiro-utils/kiro-read "/path/to/file.xlsx"

# Read specific Excel sheet
~/.kiro/kiro-utils/kiro-read "/path/to/file.xlsx" "Sheet Name"

# Read CSV file with custom delimiter
~/.kiro/kiro-utils/kiro-read "/path/to/file.csv" --delimiter=";"

# Read JSON file
~/.kiro/kiro-utils/kiro-read "/path/to/file.json"

# Connect to database and read schema
~/.kiro/kiro-utils/kiro-read --db-connection="postgresql://user:pass@host:port/db" --table="table_name"

# Fetch data from REST API
~/.kiro/kiro-utils/kiro-read --api-url="https://api.example.com/data" --headers='{"Authorization": "Bearer token"}'

# Download and read Google Drive file
~/.kiro/kiro-utils/kiro-read "https://drive.google.com/file/d/FILE_ID/view"

# Read Google Sheets
~/.kiro/kiro-utils/kiro-read "https://docs.google.com/spreadsheets/d/SHEET_ID/edit"
```

## Output Format

Returns JSON with:
- Excel: `{"sheet_name": [{"col1": "val1", "col2": "val2"}, ...]}`
- CSV/JSON: `[{"col1": "val1", "col2": "val2"}, ...]`
- Database: `{"schema": {...}, "sample_data": [...]}`
- API: `{"data": [...], "metadata": {...}}`
- Error: `{"error": "error message"}`

## Data Pipeline Integration

When analyzing data sources for pipeline design:
1. Use this utility to read source data samples
2. Analyze data structure, quality, and patterns
3. Generate data profiling reports
4. Design appropriate transformation logic
5. Document data lineage and dependencies

## Environment

- Automatically creates virtual environment at `~/.kiro/kiro-utils/venv`
- Installs required packages: pandas, openpyxl, requests, xlrd, sqlalchemy, psycopg2
- Self-contained and doesn't affect project dependencies

## Data Source Analysis Features

### Schema Detection
- Automatically detect data types and formats
- Identify primary keys and relationships
- Analyze data distribution and patterns

### Data Quality Assessment
- Check for missing values and nulls
- Identify duplicate records
- Validate data format consistency
- Generate data quality reports

### Sample Data Extraction
- Extract representative samples for analysis
- Preserve data relationships and structure
- Support for large dataset sampling strategies
