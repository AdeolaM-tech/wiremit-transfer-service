

from decimal import Decimal, ROUND_HALF_UP


def calculate_fee(amount: Decimal) -> Decimal:
    """
    Calculate a 3% transfer fee,
    with a minimum charge of $2.00.
    """

    fee = amount * Decimal("0.03")

    if fee < Decimal("2.00"):
        fee = Decimal("2.00")

    return fee.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
