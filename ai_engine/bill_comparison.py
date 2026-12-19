def compare_bills(
    previous_units,
    current_units,
    previous_amount,
    current_amount
):
    unit_change = current_units - previous_units
    amount_change = current_amount - previous_amount

    if previous_units > 0:
        unit_percentage = (
            unit_change / previous_units
        ) * 100
    else:
        unit_percentage = 0

    if previous_amount > 0:
        amount_percentage = (
            amount_change / previous_amount
        ) * 100
    else:
        amount_percentage = 0

    if unit_change > 0:
        reason = (
            "Electricity or water consumption increased. "
            "Higher usage may explain part of the bill increase."
        )
    elif unit_change < 0:
        reason = (
            "Consumption decreased, but the bill amount changed. "
            "Check tariff rates, fixed charges, taxes and adjustments."
        )
    else:
        reason = (
            "Consumption stayed the same. "
            "Check tariff rates, fixed charges, taxes and adjustments."
        )

    return {
        "unit_change": unit_change,
        "amount_change": amount_change,
        "unit_percentage": round(unit_percentage, 2),
        "amount_percentage": round(amount_percentage, 2),
        "reason": reason
    }