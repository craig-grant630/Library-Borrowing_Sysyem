import books_functionality as bk
import customer_functionality as cf
import borrowing_functionality as bf

#=======================================================================================================================
# Class interfaces will have all the menus screens and the logic
class Interfaces:
    def __init__(self):
        self.main_menu()

    def main_menu(self):
        while True:
            print("----------------")
            print("Main Menu")
            print("1. Books")
            print("2. Customers")
            print("3. Borrowings")
            print("4. Exit")
            print("Please select a menu option>\n")

            try:
                choice = int(input("Enter your choice [1-4]: "))
            except ValueError:
                input("Sorry, I don’t recognise that option, press ’Enter’ to return to the main")
                continue
            if choice == 1:
                self.books_submenu()
            elif choice == 2:
                self.customer_submenu()
            elif choice == 3:
                self.borrowings_submenu()
            elif choice == 4:
                print("Thank you for using the library borrowing system")
                print("Goodbye")
                break
            else:
                input("Sorry, I don’t recognise that option, press ’Enter’ to return to the main")

    @staticmethod
    def books_submenu():
        book_options = bk.BookOptions()
        while True:
            print("----------------")
            print("Books SubMenu")
            print("1. Show all books in library")
            print("2. Show all currently available books for borrowing")
            print("3. Add a new book")
            print("4. Remove a book")
            print("5. Return to main menu")
            print("Please select a menu option>\n")

            try:
                choice = int(input("Enter your choice [1-5]: "))
            except ValueError:
                input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
                continue
            if choice == 1:
                book_options.show_all_books()
            elif choice == 2:
                book_options.show_available_books()
            elif choice == 3:
                book_options.add_book()
            elif choice == 4:
                book_options.remove_book()
            elif choice == 5:
                break
            else:
                input("Sorry, I don’t recognise that option, press ’Enter’ to return to the main")
    @staticmethod
    def customer_submenu():
        customer_options = cf.CustomerOptions()
        while True:
            print("----------------")
            print("Customer SubMenu")
            print("1. List all customers")
            print("2. Add a new customer")
            print("3. Return to main menu")
            print("Please select a menu option>\n")

            try:
                choice = int(input("Enter your choice [1-3]: "))
            except ValueError:
                input("Sorry, I don’t recognise that option, press ’Enter’ to return to the main")
                continue
            if choice == 1:
                customer_options.show_all_customers()
            elif choice == 2:
                customer_options.create_customer()
            elif choice == 3:
                break
            else:
                input("Sorry, I don’t recognise that option, press ’Enter’ to return to the main")

    @staticmethod
    def borrowings_submenu():
        borrow_options = bf.BorrowingOptions()
        while True:
            print("----------------")
            print("Borrowings")
            print("1. Borrow a book")
            print("2. Show all borrowings")
            print("3. Return to main menu")
            print("Please select a menu option>\n")

            try:
                choice = int(input("Enter your choice [1-3]: "))
            except ValueError:
                input("Sorry, I don’t recognise that option, press ’Enter’ to return to the main")
                continue
            if choice == 1:
                borrow_options.borrow_book()
            elif choice == 2:
                borrow_options.show_all_borrowings()
            elif choice == 3:
                break
            else:
                input("Sorry, I don’t recognise that option, press ’Enter’ to return to the main")