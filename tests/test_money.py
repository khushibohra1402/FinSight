from decimal import Decimal

import pytest

from finsight.domain.money import InvalidAmountError, parse_amount


@pytest.mark.parametrize(
    ("raw", "expected","MAX_AMOUNT"),
    [
        ("1250", "1250.00",None),
        ("99.5", "99.50",None),
        ("0.01", "0.01",None),
        ("999999999999.99", "999999999999.99",None),
        ("1000000000000.99","1000000000000.99",Decimal("1000000000000.99"))
    ],
)
def test_accepts_valid_amounts(raw: str, expected: str, MAX_AMOUNT : Decimal | None) -> None:
    result = (parse_amount(raw)
        if MAX_AMOUNT is None
        else parse_amount(raw, MAX_AMOUNT=MAX_AMOUNT))
    assert str(result) == expected

@pytest.mark.parametrize(
    "raw",
    ["0", "-5", "abc", "", "NaN", "Infinity", "10.999", "1000000000000", 10.5],
)
def test_rejects_invalid_amounts(raw: object) -> None:
    with pytest.raises(InvalidAmountError):
        parse_amount(raw)  # type: ignore[arg-type]


def test_addition_is_exact() -> None:
    assert parse_amount("0.10") + parse_amount("0.20") == Decimal("0.30")
