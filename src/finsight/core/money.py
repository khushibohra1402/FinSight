"""Rules for representing money."""

from decimal import Decimal, InvalidOperation

ONE_PAISA = Decimal("0.01")
# Only two-decimal currencies, because parse_amount assumes two places.
SUPPORTED_CURRENCIES = frozenset({"INR", "USD", "EUR", "GBP"})
# Matches a future NUMERIC(14, 2) database column.
MAX_AMOUNT = Decimal("999999999999.99")


class InvalidAmountError(ValueError):
    """Raised when a value cannot be used as a transaction amount."""


def parse_amount(
    value: str | Decimal, max_amount: str | Decimal = MAX_AMOUNT
) -> Decimal:
    """Return a positive amount with exactly two decimal places."""
    if not isinstance(value, (str, Decimal)):
        raise InvalidAmountError(
            f"amount must be str or Decimal, not {type(value).__name__}"
        )
    try:
        amount = Decimal(value)
    except InvalidOperation:
        raise InvalidAmountError(f"not a number: {value!r}") from None
    try:
        max_amount = Decimal(max_amount)
    except InvalidOperation:
        raise ValueError(f"max_amount is not a number: {max_amount!r}") from None
    if not max_amount.is_finite() or max_amount <= 0 or max_amount > MAX_AMOUNT:
        raise ValueError(
            "Max amount cannot be infinite, negative or greater than limit"
        )
    if not amount.is_finite():
        raise InvalidAmountError("amount must be finite")
    if amount <= 0:
        raise InvalidAmountError("amount must be greater than zero")
    if amount > max_amount:
        raise InvalidAmountError("amount is too large")
    exp = amount.as_tuple().exponent
    if isinstance(exp, int) and exp < -2:
        raise InvalidAmountError("amount allows at most two decimal places")

    return amount.quantize(ONE_PAISA)
