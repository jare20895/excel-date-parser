# Validation: excel-date-parser

## Command 1

- Command: `.venv/bin/python -m pytest`
- Input: automated tests in `tests/test_core.py`
- Output:

```text
collected 6 items
tests/test_core.py ...... [100%]
6 passed in 0.02s
```

- Why this demonstrates correct behavior: the tests cover integer serial parsing, fractional serial time preservation, the Excel `1900` leap-year bug normalization, ISO string parsing, bulk coercion, and serial detection.

## Command 2

- Command: `.venv/bin/python -m excel_date_parser.cli --value 45205.5 --epoch 1900`
- Input: Excel serial `45205.5` using the `1900` date system
- Output:

```text
2023-10-06T12:00:00
```

- Why this demonstrates correct behavior: the date portion is converted from the serial value and the `.5` fractional component is preserved as `12:00:00`, showing that time-of-day handling works.

## Command 3

- Command: `.venv/bin/python -m excel_date_parser.cli --value 60`
- Input: Excel serial `60`
- Output:

```text
1900-02-28
```

- Why this demonstrates correct behavior: Excel’s fake leap day cannot exist in Python dates, so the tool intentionally normalizes serial `60` to `1900-02-28`, matching the documented behavior.
