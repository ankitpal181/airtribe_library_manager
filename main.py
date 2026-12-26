from models import Book, Member, Magazine, DVD


book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Today", 2, 45)
dvd = DVD("Inception", 3, 148)
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.borrow(dvd)
    print("Bob borrowed:", dvd.describe())
    bob.borrow(magazine)  # should fail: limit reached
except ValueError as e:
    print("Could not borrow:", e)

# 3. Polymorphism: one loop, no type checks
items = [book, magazine, dvd]

for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

print("Total items created:", Book.total_items)
