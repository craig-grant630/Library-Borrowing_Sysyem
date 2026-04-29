from datetime import datetime, timedelta
import handle_files as files
import reusable_functions as reuse
import books_functionality as bk


class Borrowing:

    def __init__(self, isbn, title, author, customer_name, no_of_days):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.customer_name = customer_name
        self.no_of_days = no_of_days
        self.return_date = self.calc_return_date()

    def calc_return_date(self):
        today = datetime.now()
        return_date = today + timedelta(days=self.no_of_days)
        return_date = str(return_date.strftime("%d/%m/%Y"))

        return return_date

    def dict(self):
        return self.__dict__

    def adding(self, borrowing_list):
        borrowing_list.append(self.dict())
        files.FileHandler.write_file("json_files/borrowings.json", borrowing_list)

    @staticmethod
    def validate_name(name, customer_file):
        for customer in customer_file:
            if customer['name'] == name:
                return True
        return False

    @staticmethod
    def validate_no_of_days(days):
        if days < 1 or days > 30:
            return False
        return True


# Borrowings submenu options
class BorrowingOptions(files.FileInstance):
    def __init__(self):
        super().__init__()
    # =========================================== Option 1
    def borrow_book(self):
        print("Please search for a book to borrow:\n")
        borrowed_book = reuse.Searching(self.books).choice_of_book
        if borrowed_book is None:
            return

        book_obj = bk.Book(
            borrowed_book['isbn'], borrowed_book['title'], borrowed_book['author'], borrowed_book['genre'],
            int(borrowed_book['year']), int(borrowed_book['total_copies']), int(borrowed_book['available_copies'])
        )

        if not book_obj.available_copies > 0:
            input(f"Sorry, there are no available copies of the book {borrowed_book['title']}, press ’Enter’ to return to the menu.")
            return

        print("Borrow a book:")
        while True:
            name = input("customer name: ")
            if Borrowing.validate_name(name, self.customers):
                break
            print("The customer name entered is not Valid, would you like to:")
            print(f"1. Re-enter the Name")
            print("2. Quit and return to menu")
            if reuse.op1_op2() is None:
                return
        print(book_obj)
        while True:
            try:
                days = int(input("Number of days: "))
            except ValueError:
                print("The number of days entered in invalid, would you like to: ")
                return
            if Borrowing.validate_no_of_days(days):
                break
            print(f"1. Re-enter the Number of days")
            print("2. Quit and return to menu")
            if reuse.op1_op2() is None:
                return
        choice = input("Do you wish to confirm the borrowing (Y/N)?: ").upper()

        if choice == 'N':
            input("Borrowing cancelled, press 'Enter' to return to the menu")
            return
        elif choice == 'Y':
            borr_obj = Borrowing(book_obj.isbn, book_obj.title, book_obj.author, name, days)
            borr_obj.adding(self.borrowings)

            input(f"Book {book_obj.title} borrowed successfully, press ’Enter’ to return to the menu")

            # Update Available copies in the library books inventory
            new_book_list = []
            book_obj.sub_avail_copy()
            for book in self.books:
                if book['isbn'] == book_obj.isbn:
                    self.books.remove(book)
                    book_obj.adding(self.books)
                else:
                    book_obj.adding(new_book_list)
            return
        else:
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return
    # ============================================ Option 2
    @staticmethod
    def print_all_borrowings(borrowings):
        print("\n List Borrowed Books: \n")
        print(f"{'ISBN':<19}  {'title':<25}  {'author':^25}  {'Customer':<15}  {'Return On':<10}")
        for borrow in borrowings:
            print(
                f"{borrow['isbn']:<19}  {borrow['title']:<25}  {borrow['author']:^25}  {borrow['customer_name']:<14}  {borrow['return_date']:<10}")

        print(f"Book copies currently borrowed: {len(borrowings)}")

    def show_all_borrowings(self):
        if not self.borrowings:
            input("Sorry, there are no borrowings at the moment, press 'Enter' to return to the menu")
            return
        else:
            self.print_all_borrowings(self.borrowings)
            input("\nPress 'Enter' to return to the menu")
            return

