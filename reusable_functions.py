
#=======================================================================================================================
# Search class - used to search for a book from user details
class Searching:
    # create an instance that stores the book that has been searched for
    def __init__(self, data):
        self.choice_of_book = self.search(data)

    @staticmethod
    def print_search_results(books, search_term, search_label):
        print("Removing a book:\n")
        print(f"The following books that contain '{search_term}' in their {search_label}, please select a book:")
        print(f"{"":<8}{"ISBN_Number":<19}  {"Title":<25}  {"Author":<30}  {"Genre":<15}")
        for book, number in zip(books, range(len(books))):
            print(f"{number+1:<5}  {book["isbn"]:<19}  {book["title"]:<25}  {book["author"]:<30}  {book["genre"]:<15}")

    # Method to search for the book
    def search(self, data):

        result = []
        print("1. Search by ISBN Number")
        print("2. Search by Title")
        print("3. Search by Author")
        print("4. Search by Genre")
        fields = [("isbn", "ISBN Number"), ("title","Title"), ("author","Author"), ("genre", "Genre")]
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            input("\nSorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return None
        if choice > 4 or choice < 1:
            input("\nSorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return None
        search_label = fields[choice-1][1]
        print(f"You are searching a book by {search_label}")
        search_term = str(input("Please enter search string: "))

        for book in data:
            if book[fields[choice-1][0]].lower().find(search_term.lower()) != -1:
                result.append(book)

        if not result:
            input(f"There are no books with '{search_term}' in {search_label}. Press 'Enter' to return to the menu")
            return None

        self.print_search_results(result, search_term, search_label)
        try:
            choice = int(input(f"\n Select Choice [1-{len(result)}]: "))
        except ValueError:
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return None
        if choice < 1 or choice > len(result):
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return None
        else:
            choice_of_book = result[choice - 1]

        return choice_of_book

#=======================================================================================================================
# checking validation details functions - these are global function used in different classes
# op1_op2 are used for option 1 (re-enter details) or option 2 (go back to the menu)
def op1_op2():
    try:
        choice = int(input("Enter choice [1-2]: "))
        if choice == 2:
            return None
        if choice != 1:
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return None
    except ValueError:
        input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
        return None
    return True
# This function is used to validate users inputs depending on if a book or customer is inputting.
# The data used will be the FIELDS in book and customer classes
def checking_details(data):
    new_data = {}
    for key, label, validator in data:
        while True:
            user_input = input(f"Please enter {label}: ").strip()
            if validator(user_input):
                new_data[key] = user_input
                break

            print(f"\nYou have entered an invalid {label}, do you want to:")
            print(f"1. Re-enter the {label}")
            print("2. Quit and return to menu")

            if op1_op2() is None:
                return None

    return new_data
