"""Day 05: Guard clauses and verifying boolean simplifications."""
from itertools import product


def exam_status(marks, attendance, fees_paid):
    """Return a student's status using early returns."""
    if not 0 <= marks <= 100:
        return "Invalid marks"
    if not 0 <= attendance <= 100:
        return "Invalid attendance"
    if not fees_paid:
        return "Hall ticket held"
    if attendance < 75:
        return "Detained"
    if marks < 40:
        return "Fail"
    return "Pass"


def are_equivalent(f, g, variables):
    """Two expressions are equivalent if they agree on every input row."""
    for row in product([False, True], repeat=variables):
        if f(*row) != g(*row):
            return False
    return True


if __name__ == "__main__":
    students = [(82, 90, True), (35, 80, True), (90, 60, True), (70, 80, False)]
    for record in students:
        print(record, "->", exam_status(*record))
    # Expected statuses: Pass, Fail, Detained, Hall ticket held

    # De Morgan's law
    original = lambda a, b: not (a or b)
    simpler = lambda a, b: (not a) and (not b)
    print("De Morgan holds:", are_equivalent(original, simpler, 2))  # True

    # Absorption law
    print("Absorption holds:",
          are_equivalent(lambda a, b: a or (a and b), lambda a, b: a, 2))  # True

    # A wrong simplification is caught
    print("Wrong rule holds:",
          are_equivalent(original, lambda a, b: (not a) or (not b), 2))  # False
