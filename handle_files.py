import os
import json
from datetime import datetime

class FileInstance:
    def __init__(self):
        try:
            self.books = FileHandler.read_file("json_files/books.json")
            self.borrowings = FileHandler.read_file("json_files/borrowings.json")
            self.customers = FileHandler.read_file("json_files/customers.json")
        except ValueError:
            FileHandler().reset_files()
            self.books = []
            self.borrowings = []
            self.customers = []

# This class will have methods to handle the files
class FileHandler:
    # Firstly creates an instance of required files and checks existence
    def __init__(self):
        self.required_files = ["json_files/books.json", "json_files/customers.json", "json_files/borrowings.json"]
        self.check_files_exist()

    # Check for file existence
    def check_files_exist(self):
        reset = False
        for file in self.required_files:
            if not os.path.exists(file):
                reset = True
        if reset:
            self.reset_files()

    # Triggers method if a file is missing
    def reset_files(self):
        for file in self.required_files:
            with open(file, 'w') as filename:
                json.dump([], filename, indent=4)

    # read and write file are static and do not use an instance - this is to write and read files as needed
    @staticmethod
    def read_file(file):
        with open(file, 'r') as filename:
            data = json.load(filename)
            return data

    @staticmethod
    def write_file(file, data):
        with open(file, 'w') as filename:
            json.dump(data, filename, indent=4)

# This class has methods that will update the files when the user exits the library - outdated borrowings are removed
class UpdateFiles(FileInstance):
    def __init__(self):
        super().__init__()
        self.remove_outdated_borrowings()

    def remove_outdated_borrowings(self):
        current_date = datetime.today()
        updated_borrowings = []

        for borrow in self.borrowings:
            date_str = borrow['return_date']
            borrow_date_obj = datetime.strptime(date_str, '%d/%m/%Y')

            # If return_date is in the past, it is outdated and not needed
            if borrow_date_obj < current_date:
                for book in self.books:
                    if book['isbn'] == borrow['isbn']:
                        book['available_copies'] += 1
            else:
                updated_borrowings.append(borrow)

        # Update the main list and save to files
        self.borrowings = updated_borrowings
        FileHandler.write_file('json_files/borrowings.json', self.borrowings)
        FileHandler.write_file('json_files/books.json', self.books)