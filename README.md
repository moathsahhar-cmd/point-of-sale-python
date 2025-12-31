# Point of Sale (POS) - No Framework (Python)

Student: Moath Jawad AlSahhar (120220602)

## Requirements
- Python 3.10+ (recommended)
- No external libraries (standard library only)

## Run
```bash
python main.py
```

## Default Users
- cashier / 1234 (role: cashier)
- manager / 1234 (role: manager)

## Notes
- Uses a local SQLite database file: `pos.db`
- Core use cases implemented:
  - Login
  - Process Sale (scan items, checkout, receipt)
  - (Manager) Manage Products (add/update)
