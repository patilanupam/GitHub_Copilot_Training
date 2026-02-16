def calculate_shipping(weight, distance, express=False):
    base_rate = 5.0
    weight_rate = 0.5 * weight
    distance_rate = 0.1 * distance
    total = base_rate + weight_rate + distance_rate
    if express:
        total *= 1.5
    return round(total, 2)