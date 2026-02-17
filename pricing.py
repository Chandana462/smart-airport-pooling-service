def calculate_price(distance, waiting_count):

    base_fare = 50
    rate = 10

    if waiting_count > 10:
        multiplier = 1.5
    else:
        multiplier = 1.0

    price = base_fare + (distance * rate)
    price *= multiplier
    price *= 0.8

    return round(price, 2)
