# OOP 5.6 Library Facade

class LibraryFacade:
    def __init__(self):
        self.__books = []
        self.__users = []

    def add_book(self, book):
        self.__books.append(book)
        return f"{book.title} added to the library."

    def register_user(self, user):
        self.__users.append(user)
        return f"{user.name} registered as a library user."

    def borrow_book(self, user, book):
        if user not in self.__users:
            return "The user is not registered."
        
        if not user.is_active:
            return "The user account is inactive."

        if book not in self.__books:
            return "The book has not been added to the library."

        was_available = book.available
        result = book.borrow_item()

        if was_available and not book.available:
            loan_period = 14
            loan_period = user.get_loan_period()
            return (
                f"{result}\n"
                f"Loan period: {loan_period} days."
            )

        return result