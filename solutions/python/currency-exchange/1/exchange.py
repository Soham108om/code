def exchange_money(budget, exchange_rate):
    """Calculate estimated value after exchange."""
    return budget / exchange_rate


def get_change(budget, exchanging_value):
    """Calculate currency left after an exchange."""
    return budget - exchanging_value


def get_value_of_bills(denomination, number_of_bills):
    """Calculate the total value of currency bills."""
    return int(denomination * number_of_bills)


def get_number_of_bills(amount, denomination):
    """Calculate the number of whole bills."""
    return int(amount // denomination)


def get_leftover_of_bills(amount, denomination):
    """Calculate the leftover amount after getting whole bills."""
    return amount % denomination


def exchangeable_value(budget, exchange_rate, spread, denomination):
    """Calculate the maximum exchangeable value."""
    
    # Increase exchange rate by spread
    exchange_rate = exchange_rate * (1 + spread / 100)

    # Exchange the money
    exchanged_money = budget / exchange_rate

    # Number of whole bills
    bills = int(exchanged_money // denomination)

    # Total exchangeable value
    return bills * denomination