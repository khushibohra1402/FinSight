"""Command-line entry point."""

from decimal import Decimal

from finsight.core.money import parse_amount


def main() -> None:
    expenses = [parse_amount(raw) for raw in ("1250", "99.50", "0.10")]
    total = sum(expenses, Decimal("0.00"))
    print(f"Total expenses: INR {total}")


if __name__ == "__main__":
    main()
