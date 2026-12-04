"""Split an INR expense in exact paise using integer weights."""
import argparse
import re


def allocate(paise, weights):
    if paise < 0 or not weights or any(weight <= 0 for weight in weights):
        raise ValueError("Use a nonnegative amount and at least one positive weight.")

    total_weight = sum(weights)
    shares, remainders = zip(*(divmod(paise * weight, total_weight) for weight in weights))
    shares = list(shares)
    order = sorted(range(len(weights)), key=lambda index: (-remainders[index], index))
    for index in order[:paise - sum(shares)]:
        shares[index] += 1
    return shares


def parse_amount(amount):
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", amount):
        raise ValueError("Enter an INR amount such as 125.50, with up to two decimals.")
    rupees, _, paise = amount.partition(".")
    return int(rupees) * 100 + int(paise.ljust(2, "0"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("amount", help="expense in rupees")
    parser.add_argument("weights", type=int, nargs="+", help="positive weights in participant order")
    args = parser.parse_args()
    try:
        shares = allocate(parse_amount(args.amount), args.weights)
    except ValueError as error:
        parser.error(str(error))
    for index, share in enumerate(shares, start=1):
        rupees, paise = divmod(share, 100)
        print(f"Person {index}: INR {rupees}.{paise:02d}")


if __name__ == "__main__":
    main()
