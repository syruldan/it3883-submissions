"""
IT 3883 Final Exam - Sprint 2
Program: Coin Amount Interpreter

This corrected implementation accepts singular and plural coin names,
validates the input, supports multiple coin phrases, and formats the
result as dollars with exactly two decimal places.
"""

import re

# Values are stored as integer cents to avoid floating-point rounding.
COIN_VALUES = {
    "penny": 1,
    "pennies": 1,
    "nickel": 5,
    "nickels": 5,
    "dime": 10,
    "dimes": 10,
    "quarter": 25,
    "quarters": 25
}

def convert_sentence(sentence):
    """
    Convert a pseudo-English coin sentence into a dollar amount.

    Raises ValueError if the sentence is empty, contains no coin phrases,
    or includes an unrecognized denomination / unparsed text.
    """
    if not sentence or not sentence.strip():
        raise ValueError("Input cannot be empty.")

    text = sentence.lower().strip()

    # Each valid phrase is a quantity followed by a coin denomination.
    pattern = re.compile(r"(\d+)\s+(pennies|penny|nickels|nickel|dimes|dime|quarters|quarter)\b")
    matches = list(pattern.finditer(text))

    if not matches:
        raise ValueError("No valid coin quantity and denomination were found.")

    # Remove recognized phrases and the connector word 'and'.
    remainder = pattern.sub("", text)
    remainder = re.sub(r"\band\b", "", remainder)
    remainder = re.sub(r"[\s,]+", "", remainder)

    if remainder:
        raise ValueError(f"Unrecognized input: {remainder}")

    total_cents = 0
    for match in matches:
        quantity = int(match.group(1))
        denomination = match.group(2)

        if quantity < 0:
            raise ValueError("Coin quantities cannot be negative.")

        total_cents += quantity * COIN_VALUES[denomination]

    return total_cents / 100


def main():
    print("Coin Amount Interpreter - Sprint 2")
    sentence = input("Enter a coin description: ")

    try:
        amount = convert_sentence(sentence)
        print(f"Total: ${amount:.2f}")
    except ValueError as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()
