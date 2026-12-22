# Invoice CSV Parser

## Project Description
This project reads invoice records from a CSV file using Python.

It validates input data, converts values into appropriate data types, processes valid records, and logs invalid records into a separate error log file.

## Technologies Used
- Python
- CSV Module
- Datetime Module
- VS Code

## Project Files
- `main.py` – Main Python program.
- `practice-data.csv` – Input invoice data.
- `test-data.csv` – Test data containing invalid records.
- `empty-data.csv` – Empty input test file.
- `output.csv` – Valid processed records.
- `error_log.txt` – Invalid records and error details.
- `validation-template.csv` – Test validation results.

## How to Run
1. Install Python.
2. Keep all project files in the same folder.
3. Open the project folder in VS Code.
4. Run:

```bash
python main.py
```

## Data Validation
- Date values are validated using the `YYYY-MM-DD` format.
- Quantity, unit price and tax rate are converted into integers.
- Invalid records are written to `error_log.txt`.
- Valid records are saved in `output.csv`.

## Assumptions
- Input CSV contains the required column headers.
# Invoice CSV Parser

## Project Description
This project reads invoice records from a CSV file using Python.

It validates input data, converts values into appropriate data types, processes valid records, and logs invalid records into a separate error log file.

## Technologies Used
- Python
- CSV Module
- Datetime Module
- VS Code

## Project Files
- `main.py` – Main Python program.
- `practice-data.csv` – Input invoice data.
- `test-data.csv` – Test data containing invalid records.
- `empty-data.csv` – Empty input test file.
- `output.csv` – Valid processed records.
- `error_log.txt` – Invalid records and error details.
- `validation-template.csv` – Test validation results.

## How to Run
1. Install Python.
2. Keep all project files in the same folder.
3. Open the project folder in VS Code.
4. Run:

```bash
python main.py
```

## Data Validation
- Date values are validated using the `YYYY-MM-DD` format.
- Quantity, unit price and tax rate are converted into integers.
- Invalid records are written to `error_log.txt`.
- Valid records are saved in `output.csv`.

## Assumptions
- Input CSV contains the required column headers.
- Dates follow the `YYYY-MM-DD` format.
- Numeric fields contain valid integer values.
- All project sample data is synthetic.

## Validation Results

| Test ID | Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | Valid records saved | Valid records saved in output.csv | Pass |
| T02 | Empty input | No records processed | No records found and no errors | Pass |
| T03 | Invalid data | Invalid records logged | INV002 and INV003 logged | Pass |

Evidence is available in the corresponding CSV and log files.

## Limitations
- The program expects the required CSV column headers.
- Numeric fields currently support integer values only.
- The program does not calculate invoice totals or tax amounts.
- The program is designed for sample CSV files, not production invoice systems.

## Validation Results

| Test ID | Test Case    | Expected Result        | Observed Result                   | Status |
|---      |---           |---                     |---                                |---     |
| T01     | Normal input | Valid records saved    | Valid records saved in output.csv | Pass   |
| T02     | Empty input  | No records processed   | No records found and no errors    | Pass   |
| T03     | Invalid data | Invalid records logged | INV002 and INV003 logged          | Pass   |

Evidence is available in the corresponding CSV and log files.
## Validation Evidence

The following screenshots demonstrate the test results:

- Normal Test: evidence/normal-test.png
- Empty Test: evidence/empty-test.png
- Invalid Test: evidence/invalid-test.png

## Limitations
- The program expects the required CSV column headers.
- Numeric fields currently support integer values only.
- The program does not calculate invoice totals or tax amounts.
- The program is designed for sample CSV files, not production invoice systems.