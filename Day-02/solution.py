"""Day 02: Turning an ATM flowchart into Python."""

NOTE_VALUES = (500, 200, 100)  # largest note first


def validate(balance, amount):
    """Decision diamonds from the flowchart. Returns (ok, message)."""
    if amount <= 0:
        return False, "Amount must be positive"
    if amount % 100 != 0:
        return False, "Amount must be a multiple of 100"
    if amount > balance:
        return False, "Insufficient balance"
    return True, "Approved"


def split_into_notes(amount):
    """Process box: decide how many notes of each value to give."""
    notes = {}
    for value in NOTE_VALUES:
        count = amount // value      # whole notes of this value
        if count:
            notes[value] = count
        amount %= value              # what is still left to pay
    return notes


def withdraw(balance, amount):
    """Full algorithm: validate, update balance, dispense notes."""
    ok, message = validate(balance, amount)
    if not ok:
        return balance, message, {}
    return balance - amount, message, split_into_notes(amount)


if __name__ == "__main__":
    balance = 5000
    # Walkthrough of three requests, one after another
    for request in (1800, 250, 9000):
        balance, status, notes = withdraw(balance, request)
        print(f"Request {request}: {status}, notes={notes}, balance={balance}")
    # Expected output:
    # Request 1800: Approved, notes={500: 3, 200: 1, 100: 1}, balance=3200
    # Request 250: Amount must be a multiple of 100, notes={}, balance=3200
    # Request 9000: Insufficient balance, notes={}, balance=3200
