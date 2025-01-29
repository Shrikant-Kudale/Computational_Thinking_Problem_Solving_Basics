"""Day 29: Student gradebook and GPA analyzer."""
import sys
from bisect import bisect_right

CREDITS = {"Maths": 4, "Programming": 3, "Physics": 3}
CUTOFFS = [40, 50, 60, 70, 80, 90]
POINTS = [0, 5, 6, 7, 8, 9, 10]


def grade_point(marks):
    if not 0 <= marks <= 100:
        raise ValueError("marks must be between 0 and 100")
    return POINTS[bisect_right(CUTOFFS, marks)]


def gpa(marks_by_course):
    """Credit weighted average of grade points."""
    credits = sum(CREDITS[c] for c in marks_by_course)
    if credits == 0:
        return 0.0
    weighted = sum(CREDITS[c] * grade_point(m) for c, m in marks_by_course.items())
    return round(weighted / credits, 2)


def ranking(book):
    """Highest GPA first, names break ties."""
    return sorted(((n, gpa(m)) for n, m in book.items()), key=lambda r: (-r[1], r[0]))


def menu():
    book = {}
    while True:
        choice = input("1 Add student  2 Ranking  3 Exit: ").strip()
        if choice == "1":
            name = input("Name: ").strip()
            try:
                book[name] = {c: int(input(f"{c} marks: ")) for c in CREDITS}
                print("GPA:", gpa(book[name]))
            except ValueError as error:
                book.pop(name, None)      # never keep invalid records
                print("Error:", error)
        elif choice == "2":
            print(ranking(book))
        elif choice == "3":
            break


if __name__ == "__main__":
    if "--menu" in sys.argv:
        menu()
    else:
        demo = {
            "Asha": {"Maths": 92, "Programming": 85, "Physics": 74},
            "Ravi": {"Maths": 65, "Programming": 91, "Physics": 55},
        }
        print(ranking(demo))   # [('Asha', 9.1), ('Ravi', 7.6)]
