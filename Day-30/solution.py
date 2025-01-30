"""Day 30: Library search and checkout simulator."""
from collections import defaultdict, deque


class Library:
    def __init__(self, books):
        self.books = dict(books)             # id -> title
        self.loans = {}                      # id -> student
        self.waiting = defaultdict(deque)    # id -> queue of students

    def search(self, keyword):
        """Case-insensitive title search."""
        key = keyword.lower()
        return [(i, t) for i, t in sorted(self.books.items()) if key in t.lower()]

    def checkout(self, book_id, student):
        if book_id not in self.books:
            return "Unknown book"
        holder = self.loans.get(book_id)
        if holder is None:
            self.loans[book_id] = student
            return f"Issued to {student}"
        if holder == student:
            return "Already issued to you"
        if student not in self.waiting[book_id]:
            self.waiting[book_id].append(student)
        return f"{student} added to waiting list"

    def give_back(self, book_id, student):
        if self.loans.get(book_id) != student:
            return "No such loan"
        del self.loans[book_id]
        if self.waiting[book_id]:
            following = self.waiting[book_id].popleft()
            return self.checkout(book_id, following)
        return "Returned"


if __name__ == "__main__":
    lib = Library({101: "Python Basics", 102: "Data Structures", 103: "Advanced Python"})
    print(lib.search("python"))
    # [(101, 'Python Basics'), (103, 'Advanced Python')]
    print(lib.checkout(101, "Asha"))    # Issued to Asha
    print(lib.checkout(101, "Ravi"))    # Ravi added to waiting list
    print(lib.give_back(101, "Asha"))   # Issued to Ravi
    print(lib.give_back(101, "Ravi"))   # Returned
    print(lib.checkout(999, "Asha"))    # Unknown book
