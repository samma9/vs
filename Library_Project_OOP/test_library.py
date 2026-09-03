from book import FictionBook, ReferenceBook
from user import StudentUser, StaffUser, AdminUser
from library import LibraryFacade


def run_test(test_number, feature, actual, expected):
    print(f"TEST {test_number}: {feature}")
    print(f"Expected: {expected}")
    print(f"Actual:   {actual}")

    if actual == expected:
        print("Result:   PASS")
    else:
        print("Result:   FAIL")

    print("-" * 50)


# Test 1 — Student loan period
student = StudentUser("Ava", "S001", 11)

run_test(
    1,
    "StudentUser.get_loan_period()",
    student.get_loan_period(),
    14
)


# Test 2 — Loan periods for different user subclasses
staff = StaffUser("Mr Chen", "T001", "English")
admin = AdminUser("Ms Patel", "A001", "Librarian")

users = [student, staff, admin]
actual_periods = []

for user in users:
    actual_periods.append(user.get_loan_period())

run_test(
    2,
    "Loan periods for different user subclasses",
    actual_periods,
    [14, 28, 56]
)


# Test 3 — Borrow an available fiction book
fiction_book = FictionBook(
    "The Hobbit",
    "J.R.R. Tolkien",
    "Fantasy"
)

borrow_message = fiction_book.borrow_item()
actual_result = (borrow_message, fiction_book.available)

expected_result = (
    "You have borrowed 'The Hobbit'.",
    False
)

run_test(
    3,
    "FictionBook.borrow_item() — available book",
    actual_result,
    expected_result
)


# Test 4 — Attempt to borrow the same fiction book again
borrow_message = fiction_book.borrow_item()
actual_result = (borrow_message, fiction_book.available)

expected_result = (
    "'The Hobbit' is already on loan.",
    False
)

run_test(
    4,
    "FictionBook.borrow_item() — unavailable book",
    actual_result,
    expected_result
)


# Test 5 — Attempt to borrow a reference book
reference_book = ReferenceBook(
    "World Atlas",
    "Dorling Kindersley",
    "Reference"
)

borrow_message = reference_book.borrow_item()
actual_result = (borrow_message, reference_book.available)

expected_result = (
    "'World Atlas' is for library use only and cannot be borrowed.",
    True
)

run_test(
    5,
    "ReferenceBook.borrow_item()",
    actual_result,
    expected_result
)


# Test 6 — Borrow through the façade
library = LibraryFacade()

facade_student = StudentUser("Ava", "S001", 11)
facade_book = FictionBook(
    "The Hobbit",
    "J.R.R. Tolkien",
    "Fantasy"
)

library.add_book(facade_book)
library.register_user(facade_student)

actual_result = library.borrow_book(
    facade_student,
    facade_book
)

expected_result = (
    "You have borrowed 'The Hobbit'.\n"
    "Loan period: 14 days."
)

run_test(
    6,
    "LibraryFacade.borrow_book()",
    actual_result,
    expected_result
)


# Test 7 — Inactive user attempts to borrow
inactive_library = LibraryFacade()

inactive_student = StudentUser("Mia", "S003", 10)
inactive_book = FictionBook(
    "Animal Farm",
    "George Orwell",
    "Dystopian"
)

inactive_library.add_book(inactive_book)
inactive_library.register_user(inactive_student)
inactive_student.deactivate()

actual_result = (
    inactive_library.borrow_book(
        inactive_student,
        inactive_book
    ),
    inactive_book.available
)

expected_result = (
    "The user account is inactive.",
    True
)

run_test(
    7,
    "Inactive user attempts to borrow",
    actual_result,
    expected_result
)