"""Generate orders.csv: fixed tricky rows plus seeded random rows."""
import csv
import random

TRICKY = [
    ("Cairo", "2.0", "300.00"),
    ("Giza", "2.01", "300.00"),
    ("Alexandria", "5", "1500.00"),
    ("  gIzA  ", "1", "100.00"),
    ("Atlantis", "1", "100.00"),
    ("Cairo", "0", "200.00"),
]
# The spec lists English names only, so Arabic names are expected to be rejected.
ARABIC = [("القاهرة", "1.5", "250.00"), ("الجيزة", "3", "400.00")]
NAMES = ["Cairo", "Giza", "Alexandria", "Sharqia", "Dakahlia", "Aswan", "Luxor", "Red Sea"]


def main() -> None:
    rng = random.Random(42)
    rows = TRICKY + ARABIC
    for _ in range(22):
        weight = f"{rng.randint(10, 800) / 100:.2f}"
        total = f"{rng.randint(5000, 200000) / 100:.2f}"
        rows.append((rng.choice(NAMES), weight, total))
    with open("orders.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["order_id", "governorate", "weight_kg", "order_total"])
        for number, row in enumerate(rows, 1):
            writer.writerow([f"O{number:03}", *row])


if __name__ == "__main__":
    main()
