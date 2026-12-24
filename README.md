# excel-date-parser

Small Python library for normalizing Excel serial dates and common exported date values.

## What It Does

- Converts Excel serial integers and floats
- Supports `1900` and `1904` date systems
- Preserves time-of-day for fractional serials
- Accepts ISO-like date strings as a fallback

## Install

```bash
pip install -e .[dev]
```

## Library Usage

```python
from excel_date_parser import parse_excel_date

parse_excel_date(45205)
parse_excel_date(45205.5)
parse_excel_date("2024-05-01")
```

## CLI Usage

```bash
excel-date-parser --value 45205
excel-date-parser --value 45205.5 --epoch 1900
```

## Non-Goals

- Parsing arbitrary natural-language date strings
- Reading Excel workbooks directly
- Detecting date columns from CSV files automatically
- Preserving Excel formatting metadata

## Notes

For the Excel 1900 leap-year bug, serial `60` is normalized to `1900-02-28` because Python cannot represent the fake date `1900-02-29`.
