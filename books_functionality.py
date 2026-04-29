import re
import urllib.request
from datetime import datetime
import reusable_functions as reuse
import handle_files as files


#=======================================================================================================================
#Book, Customer, Borrowing Classes - all create instances of a book, customer or a borrowing

class Book:

    # Validation Functions - static, not instance classes. Keep all book validations in one place.
    #===========================
    @staticmethod
    def validate_isbn(isbn):
        pattern = r"^978-\d{4,5}-\d{4,5}-\d$"
        if not re.match(pattern, isbn):
            return False
        digits_only = isbn.replace("-", "")
        if len(digits_only) != 13:
            return False
        return True

    @staticmethod
    def validate_author(author):
        pattern = r"^[a-zA-Z0-9\s’,]+$"
        if not author.strip():
            return False
        return bool(re.match(pattern, author))

    @staticmethod
    def validate_genre(genre):

        url = " https://devweb2025.cis.strath.ac.uk/~jsb20110/genres"
        with urllib.request.urlopen(url) as response:
            html = response.read().decode('utf-8')
            # Extract genres from <li> tags - used lecture videos
            genres = re.findall(r"<li>(.*?)</li>", html, re.IGNORECASE)
            return any(genre.lower() == g.lower() for g in genres)

    @staticmethod
    def validate_year(year_str):
        if not year_str.isdigit():
            return False
        year = int(year_str)
        current_year = datetime.now().year
        return 1967 <= year <= current_year

    @staticmethod
    def validate_copies(copies_str):
        if not copies_str.isdigit():
            return False
        return 1 <= int(copies_str) <= 20
#============================================
    # This states the dict key, users prompt and validation needed
    FIELDS = [
        ("isbn", "ISBN Number", validate_isbn),
        ("title", "Title", lambda x: len(x) > 0),
        ("author", "Author", validate_author),
        ("genre", "Genre", validate_genre),
        ("year", "Year", validate_year),
        ("total_copies", "Total Copies", validate_copies)
    ]
    # Creates instance of a new book object, upon creation available books will equal total books
    def __init__(self, isbn, title, author, genre, year, total_copies, available_copies=None):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.total_copies = total_copies
        if available_copies is not None:
            self.available_copies = available_copies
        else:
            self.available_copies = total_copies
    # print the book if needed
    def __str__(self):
        return (f"ISBN: {self.isbn}, Author: {self.author}\n"
                f"Genre: {self.genre}, Total Copies: {self.total_copies}")
    # Create a dictionary of the book when needed
    def dict(self):
        return self.__dict__
    # Add the books to books inventory
    def adding(self, book_list):
        book_list.append(self.dict())
        files.FileHandler.write_file("json_files/books.json", book_list)
    # subtract and add available books depending on borrowings
    def add_avail_copy(self):
        self.available_copies += 1

    def sub_avail_copy(self):
        self.available_copies -= 1


# Booking submenu options
class BookOptions(files.FileInstance):
    def __init__(self):
        super().__init__()

    # ======================================= Option 1
    @staticmethod
    def print_books_inventory(books):
        print("Current Inventory:\n")
        print(f"{"ISBN_Number":<19}  {"Title":<25}  {"Author":<30}  {"Genre":<15} {"Year":^7}  {"Total Copies":<12}")
        for book in books:
            print(
                f"{book["isbn"]:<19}  {book["title"]:<25}  {book["author"]:<30}  {book["genre"]:<15}  {book["year"]:^7}  {book["total_copies"]:^12}")

    def show_all_books(self):
        if not self.books:
            input("Sorry, there are no books at the moment, press any key to return to the menu")
            return
        else:
            self.print_books_inventory(self.books)
            input("\nPress 'Enter' to return to the menu")
            return
    # ============================================= Option 2
    def available(self):
        available_books=[]
        for book in self.books:
            if book["available_copies"] > 0:
                available_books.append(book)
        return available_books

    @staticmethod
    def print_avail_books_inventory(books):
        print("Current Inventory:\n")
        print(f"{"ISBN_Number":<19}  {"Title":<25}  {"Author":<30}  {"Available Copies":^12}")
        for book in books:
            print(f"{book["isbn"]:<19}  {book["title"]:<25}  {book["author"]:<30}  {book["available_copies"]:^12}")

    def show_available_books(self):
        if not self.available():
            input("Sorry, there are no books at the moment, press any key to return to the menu")
            return
        else:
            self.print_avail_books_inventory(self.available())
            input("\nPress 'Enter' to return to the menu")
            return
    # =========================================== Option 3
    def add_book(self):
        print("\nAdding a New Book to the system:")

        new_book = reuse.checking_details(Book.FIELDS)
        if not new_book:
            return
        else:
            new_book_data = new_book

        # Create the new Book using the Book class
        book_obj = Book(
            new_book_data['isbn'], new_book_data['title'], new_book_data['author'],
            new_book_data['genre'], int(new_book_data['year']), int(new_book_data['total_copies'])
        )

        print("\nYou are about to add the following book to the system:\n")
        print(book_obj)
        print("Please select an option>\n")
        print("1. Add book to system")
        print("2. Quit without saving and return to menu")

        try:
            choice = int(input("Enter choice [1-2]: "))
        except ValueError:
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return

        if choice == 2:
            return
        elif choice == 1:
            book_obj.adding(self.books)
        else:
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return
    # ===================================== Option 4
    def remove_book(self):
        print("\nRemoving Book from the library inventory:")
        print("Please search for a book to remove:")
        remove_book = reuse.Searching(self.books).choice_of_book
        if remove_book is None:
            return

        for borrowed_book in self.borrowings:
            if borrowed_book["isbn"] == remove_book["isbn"]:
                print("Error removing a book:")
                input("You cannot remove a book that is currently borrowed. Please try again in the future. Press 'Enter' to return to the menu")
                return

        print("You are about to remove the book from the system:")
        print(f"ISBN: {remove_book['isbn']}, Author: {remove_book['author']}")
        print(f"Genre: {remove_book['genre']}, Total Copies: {remove_book['total_copies']}")
        print("Please select an option>\n")

        print("1. Delete Book from the system")
        print("2. Quit without saving and return to menu")

        try:
            choice = int(input("Enter choice [1-2]: "))
        except ValueError:
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return

        if choice == 2:
            return
        elif choice == 1:
            self.books.remove(remove_book)
            files.FileHandler.write_file("json_files/books.json", self.books)
        else:
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return
        return