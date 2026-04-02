# Simplified carbon calculation (approximate), editable for future improvements.

TRANSPORT_FACTOR = {
    "walk": 0.0,
    "bike": 0.0,
    "bus": 0.08,
    "train": 0.05,
    "auto": 0.16,
    "car": 0.21,
}

ELECTRICITY_FACTOR = 0.82  # kg CO2 per unit (approx)
WASTE_FACTOR = {"low": 0.2, "medium": 0.5, "high": 0.9}
FOOD_FACTOR = {"veg": 1.0, "mixed": 1.6, "nonveg": 2.2}

def calculate_co2(transport_mode: str, transport_km: float, electricity_units: float, waste_level: str, food_type: str) -> float:
    t = TRANSPORT_FACTOR.get(transport_mode, 0.1) * max(0, transport_km)
    e = ELECTRICITY_FACTOR * max(0, electricity_units)
    w = WASTE_FACTOR.get(waste_level, 0.5) * 10  # daily waste proxy
    f = FOOD_FACTOR.get(food_type, 1.6)
    return round(t + e + w + f, 2)

def eco_points_from_co2(co2_value: float) -> int:
    # Reward lower emissions (0..100)
    pts = int(100 - co2_value)
    if pts < 0: pts = 0
    if pts > 100: pts = 100
    return pts
