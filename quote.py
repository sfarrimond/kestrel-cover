"""Kestrel Cover renters insurance quote calculator."""
import argparse

BASE_MONTHLY = 6.00      # dollars per month for every policy
RATE_PER_1000 = 0.85     # dollars per month for each $1,000 of belongings
BIKE_ADD_ON = 2.50       # dollars per month to cover one bicycle
DEDUCTIBLE_DISCOUNT = {250: 0.00, 500: 0.50, 1000: 0.20}


def monthly_premium(contents_value, deductible=500, bike=False):
    """Return the monthly price in dollars, rounded to cents."""
    if contents_value <= 0:
        raise ValueError("contents_value must be more than zero")
    if deductible not in DEDUCTIBLE_DISCOUNT:
        choices = sorted(DEDUCTIBLE_DISCOUNT)
        raise ValueError(f"deductible must be one of {choices}")
    price = BASE_MONTHLY + RATE_PER_1000 * contents_value / 1000
    price = price * (1 - DEDUCTIBLE_DISCOUNT[deductible])
    if bike:
        price = price + BIKE_ADD_ON
    return round(price, 2)


def main():
    parser = argparse.ArgumentParser(description="Price a Kestrel Cover policy")
    parser.add_argument("value", type=float, help="value of belongings in dollars")
    parser.add_argument("--deductible", type=int, default=500)
    parser.add_argument("--bike", action="store_true", help="add bicycle cover")
    args = parser.parse_args()
    price = monthly_premium(args.value, args.deductible, args.bike)
    print(f"${price:.2f} per month")


if __name__ == "__main__":
    main()