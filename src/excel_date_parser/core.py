from __future__ import annotations

from datetime import date, datetime, time, timedelta
from typing import Iterable


def is_excel_serial(value: object) -> bool:
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return True
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return False
        try:
            float(text)
        except ValueError:
            return False
        return True
    return False


def parse_excel_date(value: object, *, epoch: str = "1900", strict: bool = False) -> date | datetime | None:
    if value is None:
        return None

    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        if is_excel_serial(text):
            return _from_serial(float(text), epoch=epoch)
        return _parse_string(text, strict=strict)

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return _from_serial(float(value), epoch=epoch)

    if strict:
        raise ValueError(f"Unsupported value type: {type(value)!r}")
    return None


def coerce_excel_dates(values: Iterable[object], *, epoch: str = "1900", strict: bool = False) -> list[date | datetime | None]:
    return [parse_excel_date(value, epoch=epoch, strict=strict) for value in values]


def _from_serial(serial: float, *, epoch: str) -> date | datetime:
    if epoch not in {"1900", "1904"}:
        raise ValueError("epoch must be '1900' or '1904'")

    whole_days = int(serial)
    fractional = serial - whole_days

    if epoch == "1900":
        base = datetime(1899, 12, 31)
        if whole_days >= 60:
            whole_days -= 1
    else:
        base = datetime(1904, 1, 1)

    result = base + timedelta(days=whole_days, seconds=round(fractional * 86400))
    if result.time() == time(0, 0):
        return result.date()
    return result


def _parse_string(text: str, *, strict: bool) -> date | datetime:
    if "T" not in text and " " not in text:
        try:
            return date.fromisoformat(text)
        except ValueError:
            pass

    try:
        return datetime.fromisoformat(text)
    except ValueError:
        pass

    if strict:
        raise ValueError(f"Could not parse date string: {text!r}")
    return None
