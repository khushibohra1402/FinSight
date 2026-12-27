"""Rules for representing money."""

from decimal import Decimal, InvalidOperation

ONE_PAISA = Decimal("0.01")
# Matches a future NUMERIC(14, 2) database column.
MAX_AMOUNT = Decimal("999999999999.99")


class InvalidAmountError(ValueError):
    """Raised when a value cannot be used as a transaction amount."""


def parse_amount(value: str | Decimal, MAX_AMOUNT: str | Decimal = Decimal("999999999999.99")) -> Decimal:
    """Return a positive amount with exactly two decimal places."""
    if not isinstance(value, (str, Decimal)):
        raise InvalidAmountError(
            f"amount must be str or Decimal, not {type(value).__name__}"
        )
    try:
        amount = Decimal(value)
    except InvalidOperation:
        raise InvalidAmountError(f"not a number: {value!r}") from None
    max= Decimal(MAX_AMOUNT)
    if not amount.is_finite():
        raise InvalidAmountError("amount must be finite")
    if amount <= 0:
        raise InvalidAmountError("amount must be greater than zero")
    if amount > max:
        raise InvalidAmountError("amount is too large")
    exp = amount.as_tuple().exponent
    if isinstance(exp, int) and exp < -2:
        raise InvalidAmountError("amount allows at most two decimal places")

    return amount.quantize(ONE_PAISA)
