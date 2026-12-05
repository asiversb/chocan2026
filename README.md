# chocan2026
Chocoholic's Anonymous Project PSU CS314 2026. A
command-line simulator of the ChocAn data processing
system: provider and manager terminals, weekly reports
and member/provider record management, backed by SQLite.

## Requirements
- Python 3.10+
- pytest (for tests)

## How to Run
```bash
python test_load.py   

python main.py
```
Choose **1** for the Manager Terminal or **2** for the
Provider Terminal.
- Sample provider number: `200000001`
- Sample member numbers: `100000001` (active), `100000003` (suspended)
- Sample service code: `598470` (Dietitian Session)

Reports are written to the `reports/` folder as .txt files.

## Project Structure
| File | Purpose |
|---|---|
| `main.py` | Entry menu to choose a terminal |
| `provider_terminal.py` | Validate members, bill services, provider directory |
| `manTerm.py` | Manager menu: reports and member/provider records |
| `reportGen.py` | Member, provider, EFT, and summary reports |
| `db.py` | Data access layer (CRUD functions over SQLite) |
| `data.py` | Dataclasses with field validation |
| `test_db.py` | pytest unit tests for the data access layer |

## Testing
```bash
python -m pytest
```

## Team
Aidan, Jonathan, Morgan, Evelyn, Payal