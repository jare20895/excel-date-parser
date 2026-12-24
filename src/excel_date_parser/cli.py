from __future__ import annotations

import argparse

from .core import parse_excel_date


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse Excel serial dates.")
    parser.add_argument("--value", required=True, help="Excel serial or ISO-like date string")
    parser.add_argument("--epoch", default="1900", choices=["1900", "1904"])
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    result = parse_excel_date(args.value, epoch=args.epoch, strict=args.strict)
    print(result.isoformat() if result is not None else "null")


if __name__ == "__main__":
    main()
