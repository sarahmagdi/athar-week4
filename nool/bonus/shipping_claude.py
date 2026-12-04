"""Shipping fee calculator. Written by Claude, not by GitHub Copilot."""
import csv
import sys
from decimal import ROUND_CEILING, Decimal, InvalidOperation

ZONES = {
    Decimal("50"): ("cairo", "giza"),
    Decimal("65"): ("alexandria", "qalyubia", "sharqia", "gharbia", "dakahlia",
                    "beheira", "monufia"),
    Decimal("85"): ("aswan", "luxor", "qena", "sohag", "assiut", "minya",
                    "red sea", "matrouh"),
}
BASE_FEES = {name: fee for fee, names in ZONES.items() for name in names}


def shipping_fee(governorate: str, weight_kg: Decimal, order_total: Decimal) -> Decimal:
    base = BASE_FEES.get(governorate.strip().casefold())
    if base is None:
        raise ValueError("UNKNOWN_GOVERNORATE")
    if not (weight_kg.is_finite() and order_total.is_finite()) or order_total < 0:
        raise ValueError("INVALID_NUMBER")
    if weight_kg <= 0:
        raise ValueError("INVALID_WEIGHT")
    if order_total >= Decimal("1500"):
        return Decimal("0")
    extra = max(Decimal("0"), weight_kg - 2).to_integral_value(rounding=ROUND_CEILING)
    return base + extra * 10


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python shipping.py orders.csv", file=sys.stderr)
        return 2
    sys.stdout.reconfigure(encoding="utf-8")
    failed = False
    with open(argv[1], encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            try:
                fee = shipping_fee(row["governorate"] or "",
                                   Decimal(row["weight_kg"] or ""),
                                   Decimal(row["order_total"] or ""))
                result = f"{fee:.2f}"
            except InvalidOperation:
                result, failed = "INVALID_NUMBER", True
            except ValueError as error:
                result, failed = str(error), True
            print(f"{row['order_id']},{result}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
