import math

# Zakresy średnic ISO
DIAMETER_RANGES = [
    (1, 3), (3, 6), (6, 10), (10, 18), (18, 30),
    (30, 50), (50, 80), (80, 120), (120, 180),
    (180, 250), (250, 315), (315, 400), (400, 500),
]

# Współczynniki IT
IT_MULTIPLIERS = {
    "5": 7,
    "6": 10,
    "7": 16,
    "8": 25,
    "9": 40,
    "10": 64,
}

def get_diameter_range(nominal):
    for low, high in DIAMETER_RANGES:
        if low < nominal <= high:
            return low, high
    return None

def calculate_it(nominal, it_grade):
    rng = get_diameter_range(nominal)
    if not rng:
        return None

    low, high = rng
    D = math.sqrt(low * high)

    i = 0.45 * (D ** (1/3)) + 0.001 * D
    multiplier = IT_MULTIPLIERS[it_grade]

    return (multiplier * i) / 1000  # mm

# =========================
# ODCHYŁKI WAŁKÓW (ISO)
# =========================
def get_shaft_deviation(nominal, deviation):
    if deviation == "h":
        es = 0

    elif deviation == "g":
        es = -2.5 * (nominal ** 0.34)

    elif deviation == "f":
        es = -5.5 * (nominal ** 0.41)

    elif deviation == "e":
        es = -11 * (nominal ** 0.41)

    elif deviation == "d":
        es = -16 * (nominal ** 0.44)

    else:
        return None

    return es / 1000  # µm → mm

# =========================
# ODCHYŁKI OTWORÓW
# =========================
def get_hole_deviation(nominal, deviation):
    if deviation == "H":
        return 0
    return None

# =========================
# GŁÓWNA FUNKCJA
# =========================
def calculate(nominal, deviation, it_grade, type_choice):
    IT = calculate_it(nominal, it_grade)
    if IT is None:
        return None

    # WAŁEK
    if type_choice == "shaft":
        es = get_shaft_deviation(nominal, deviation)
        if es is None:
            return None

        ei = es - IT

        min_dim = nominal + ei
        max_dim = nominal + es

    # OTWÓR
    elif type_choice == "hole":
        EI = get_hole_deviation(nominal, deviation)
        if EI is None:
            return None

        ES = EI + IT

        min_dim = nominal + EI
        max_dim = nominal + ES

    else:
        return None

    return round(min_dim, 3), round(max_dim, 3)

