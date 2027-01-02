from decimal import Decimal

import pytest

from finsight.core.money import InvalidAmountError, parse_amount


@pytest.mark.parametrize(
    ("raw", "expected", "MAX_AMOUNT"),
    [
        ("1250", "1250.00", None),
        ("99.5", "99.50", None),
        ("0.01", "0.01", None),
        ("999999999999.99", "999999999999.99", None),
    ],
)
def test_accepts_valid_amounts(
    raw: str, expected: str, MAX_AMOUNT: Decimal | None
) -> None:
    result = (
        parse_amount(raw)
        if MAX_AMOUNT is None
        else parse_amount(raw, max_amount=MAX_AMOUNT)
    )
    assert str(result) == expected


def test_accepts_amount_equal_to_lower_cap() -> None:
    assert parse_amount("500", max_amount=Decimal("500")) == Decimal("500.00")


def test_rejects_amount_above_lower_cap() -> None:
    with pytest.raises(InvalidAmountError):
        parse_amount("500.01", max_amount=Decimal("500"))


@pytest.mark.parametrize("cap", ["0", "-1", "NaN", "Infinity", "abc", "1000000000000"])
def test_rejects_bad_cap(cap: str) -> None:
    with pytest.raises(ValueError) as error:
        parse_amount("1", max_amount=cap)
    assert not isinstance(error.value, InvalidAmountError)


@pytest.mark.parametrize(
    "raw",
    ["0", "-5", "abc", "", "NaN", "Infinity", "10.999", "1000000000000", 10.5],
)
def test_rejects_invalid_amounts(raw: object) -> None:
    with pytest.raises(InvalidAmountError):
        parse_amount(raw)  # type: ignore[arg-type]


def test_addition_is_exact() -> None:
    assert parse_amount("0.10") + parse_amount("0.20") == Decimal("0.30")
