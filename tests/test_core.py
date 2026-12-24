from datetime import date, datetime

from excel_date_parser import coerce_excel_dates, is_excel_serial, parse_excel_date


def test_integer_serial_parses_to_date() -> None:
    assert parse_excel_date(1) == date(1900, 1, 1)


def test_fractional_serial_preserves_time() -> None:
    assert parse_excel_date(2.5) == datetime(1900, 1, 2, 12, 0, 0)


def test_1900_leap_bug_is_normalized() -> None:
    assert parse_excel_date(60) == date(1900, 2, 28)


def test_iso_string_is_supported() -> None:
    assert parse_excel_date("2024-05-01") == date(2024, 5, 1)


def test_bulk_coercion() -> None:
    assert coerce_excel_dates([1, "", None]) == [date(1900, 1, 1), None, None]


def test_is_excel_serial() -> None:
    assert is_excel_serial("45205")
    assert not is_excel_serial("not-a-date")
