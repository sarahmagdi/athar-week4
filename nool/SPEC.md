# Shipping fee calculator

## What it does
Returns the shipping fee in EGP from a governorate, parcel weight and order total.
`python shipping.py orders.csv` prints one line per order.

## Interface
- `shipping_fee(governorate: str, weight_kg: Decimal, order_total: Decimal) -> Decimal` in `shipping.py`.
- Errors raise `ValueError` whose message is the error code.
- Input columns: `order_id,governorate,weight_kg,order_total`.
- Output per row: `order_id,fee` (2 decimals) or `order_id,ERROR_CODE`.
- Exit code 1 if any row had an error, otherwise 0. Later rows are still processed.

## Rules
1. Zone 1, base 50 EGP: Cairo, Giza.
2. Zone 2, base 65 EGP: Alexandria, Qalyubia, Sharqia, Gharbia, Dakahlia, Beheira, Monufia.
3. Zone 3, base 85 EGP: Aswan, Luxor, Qena, Sohag, Assiut, Minya, Red Sea, Matrouh.
4. Names ignore case and surrounding spaces. Other names: `UNKNOWN_GOVERNORATE`.
5. Base covers up to 2 kg. Each extra kg or part of a kg adds 10 EGP.
6. Order total of 1500.00 or more ships free.
7. Weight must be above 0: `INVALID_WEIGHT`.
8. Inputs are validated before free shipping is applied.
9. A value that is not a finite number, or a negative total: `INVALID_NUMBER`.

## Edge cases
Weight exactly 2.0; weight 2.01; total exactly 1500.00; odd spacing and case; unknown name; weight 0.

## Checks
| Governorate, kg, total | Expected |
|---|---|
| Giza, 2.01, 300.00 | 60.00 |
| Cairo, 2.0, 300.00 | 50.00 |
| Aswan, 3.01, 100.00 | 105.00 |
| Alexandria, 5, 1500.00 | 0.00 |
| Alexandria, 1, 1499.99 | 65.00 |
| "  gIzA ", 1, 100.00 | 50.00 |
| Atlantis, 1, 100.00 | UNKNOWN_GOVERNORATE |
| Cairo, 0, 2000.00 | INVALID_WEIGHT |
