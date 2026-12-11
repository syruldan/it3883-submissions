"""
IT 3883 Final Exam - Sprint 1
Program: Coin Amount Interpreter

Initial implementation:
- Reads a sentence containing quantity/coin pairs.
- Converts plural coin names to cents and prints a dollar amount.
- Known limitation: this first version recognizes plural denomination
  names only, so singular forms such as "1 penny" are not recognized.
"""

import re

COIN_VALUES = {
    "pennies": 1,
    "nickels": 5,
    "dimes": 10,
    "quarters": 25
}

def convert_sentence(sentence):
    """Convert recognized plural coin phrases into a dollar amount."""
    total_cents = 0

    # Find a number followed by a word.
    phrases = re.findall(r"(\d+)\s+([A-Za-z]+)", sentence.lower())

    for quantity_text, denomination in phrases:
        quantity = int(quantity_text)

        # Sprint 1 limitation: only plural denomination keys are accepted.
        if denomination in COIN_VALUES:
            total_cents += quantity * COIN_VALUES[denomination]

    return total_cents / 100


def main():
    print("Coin Amount Interpreter - Sprint 1")
    sentence = input("Enter a coin description: ")
    amount = convert_sentence(sentence)
    print(f"Total: ${amount:.2f}")


if __name__ == "__main__":
    main()
