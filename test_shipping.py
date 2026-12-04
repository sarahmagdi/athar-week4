import subprocess
import sys
from decimal import Decimal
from pathlib import Path

import pytest

from shipping import shipping_fee

SCRIPT = Path(__file__).resolve().parents[1] / "shipping.py"


@pytest.mark.parametrize("gov,kg,total,fee", [
    ("Giza", "2.01", "300.00", "60"),
    ("Cairo", "2.0", "300.00", "50"),
    ("Aswan", "3.01", "100.00", "105"),
    ("Alexandria", "5", "1500.00", "0"),
    ("Alexandria", "1", "1499.99", "65"),
    ("  gIzA ", "1", "100.00", "50"),
    ("red sea", "2", "100.00", "85"),
])
def test_fee(gov, kg, total, fee):
    assert shipping_fee(gov, Decimal(kg), Decimal(total)) == Decimal(fee)


@pytest.mark.parametrize("gov,kg,total,code", [
    ("Atlantis", "1", "100", "UNKNOWN_GOVERNORATE"),
    ("Cairo", "0", "2000", "INVALID_WEIGHT"),
    ("Cairo", "-1", "100", "INVALID_WEIGHT"),
    ("Cairo", "NaN", "100", "INVALID_NUMBER"),
    ("Cairo", "1", "-5", "INVALID_NUMBER"),
])
def test_errors(gov, kg, total, code):
    with pytest.raises(ValueError, match=code):
        shipping_fee(gov, Decimal(kg), Decimal(total))


def test_command_handles_bom_and_bad_rows(tmp_path):
    path = tmp_path / "o.csv"
    path.write_text(
        "order_id,governorate,weight_kg,order_total\n"
        "A,Cairo,abc,100\nB,Giza,1,100\n",
        encoding="utf-8-sig",
    )
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True
    )
    assert result.returncode == 1
    assert result.stdout.splitlines() == ["A,INVALID_NUMBER", "B,50.00"]
