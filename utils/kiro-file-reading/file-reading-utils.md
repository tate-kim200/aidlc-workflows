# File Reading Utilities

## Kiro Global File Reader

**Location**: `~/.kiro/kiro-utils/kiro-read`

**Purpose**: Read Excel, CSV, JSON, and Google Drive files when standard fs_read tool cannot handle them.

## When to Use

Use this utility when:
- Reading Excel files (.xlsx, .xls)
- Reading CSV files with complex formatting
- Downloading and reading Google Drive files
- Any file format that fs_read cannot handle directly

## Usage

```bash
# Read entire Excel file (all sheets)
~/.kiro/kiro-utils/kiro-read "/path/to/file.xlsx"

# Read specific Excel sheet
~/.kiro/kiro-utils/kiro-read "/path/to/file.xlsx" "Sheet Name"

# Read CSV file
~/.kiro/kiro-utils/kiro-read "/path/to/file.csv"

# Read JSON file
~/.kiro/kiro-utils/kiro-read "/path/to/file.json"

# Download and read Google Drive file
~/.kiro/kiro-utils/kiro-read "https://drive.google.com/file/d/FILE_ID/view"
```

## Output Format

Returns JSON with:
- Excel: `{"sheet_name": [{"col1": "val1", "col2": "val2"}, ...]}`
- CSV/JSON: `[{"col1": "val1", "col2": "val2"}, ...]`
- Error: `{"error": "error message"}`

## Environment

- Automatically creates virtual environment at `~/.kiro/kiro-utils/venv`
- Installs required packages: pandas, openpyxl, requests, xlrd
- Self-contained and doesn't affect project dependencies

## Integration with Kiro Workflow

When user requests analysis of Excel/CSV files or Google Drive links:
1. Use this utility to read the file
2. Parse the JSON output
3. Provide analysis based on the structured data
4. Save results to project if needed
