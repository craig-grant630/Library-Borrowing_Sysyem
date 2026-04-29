# 📚 Library Borrowing System

A Python command-line application for managing a library's book inventory, customer records, and borrowing transactions. Data is persisted using local JSON files.

---

## Features

- **Book Management** — View all books, check available copies, add new books, and remove books from the catalogue
- **Customer Management** — List all registered customers and add new ones
- **Borrowing** — Search for a book, borrow it against a customer name, and set a loan duration (1–30 days)
- **Return Date Calculation** — Automatically calculates and stores a return date based on the number of days borrowed
- **Available Copy Tracking** — Available copy count is decremented on each borrow and updated in the inventory
- **Persistent Storage** — All data is read from and written back to JSON files on startup and exit

---

## Project Structure

```
Library-Borrowing_Sysyem/
├── main.py                     # Entry point — loads files, runs UI, saves on exit
├── display_interfaces.py       # All menus and navigation logic
├── books_functionality.py      # Book class and book-related options
├── customer_functionality.py   # Customer class and customer-related options
├── borrowing_functionality.py  # Borrowing class, validation, and borrow options
├── handle_files.py             # File I/O handler and shared file state
├── reusable_functions.py       # Shared helpers (search, input prompts, etc.)
└── json_files/
    ├── books.json              # Book inventory data
    ├── customers.json          # Customer records
    └── borrowings.json         # Active borrowing records
```

---

## Getting Started

### Prerequisites

- Python 3.x

No third-party packages are required — the project uses only the Python standard library (`datetime`, `json`).

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/craig-grant630/Library-Borrowing_Sysyem.git
   cd Library-Borrowing_Sysyem
   ```

2. **Run the application**
   ```bash
   python main.py
   ```

---

## Usage

When launched, the program presents a main menu:

```
----------------
Main Menu
1. Books
2. Customers
3. Borrowings
4. Exit
```

### Books Submenu
| Option | Description |
|--------|-------------|
| 1 | Show all books in the library |
| 2 | Show all books currently available for borrowing |
| 3 | Add a new book |
| 4 | Remove a book |

### Customers Submenu
| Option | Description |
|--------|-------------|
| 1 | List all customers |
| 2 | Add a new customer |

### Borrowings Submenu
| Option | Description |
|--------|-------------|
| 1 | Borrow a book (search → select → enter customer name + loan days) |
| 2 | Show all current borrowings with return dates |

When borrowing a book:
- The customer name must already exist in the system
- Loan duration must be between **1 and 30 days**
- A return date is calculated automatically and saved
- The book's available copy count is decremented in the inventory

---

## Data Format

Books, customers, and borrowings are each stored as JSON arrays. A borrowing record looks like:

```json
{
  "isbn": "978-3-16-148410-0",
  "title": "Example Book",
  "author": "Jane Doe",
  "customer_name": "John Smith",
  "no_of_days": 14,
  "return_date": "13/05/2026"
}
```

---

## Testing

The project currently has no automated test suite. The sections below describe how to add one using Python's built-in `unittest` framework — no extra packages needed.

### Running Tests

Once test files are in place, run all tests from the project root with:

```bash
python -m unittest discover -s tests -v
```

Or run a single test file directly:

```bash
python -m unittest tests/test_borrowing.py -v
```

### Recommended Test Structure

```
Library-Borrowing_Sysyem/
└── tests/
    ├── __init__.py
    ├── test_borrowing.py       # Borrowing class and validation logic
    ├── test_books.py           # Book class methods
    └── test_reusable.py        # Shared helper functions
```

### What to Test

The key areas of testable logic in this project are:

**`Borrowing` class** (`borrowing_functionality.py`)

| Method | What to verify |
|--------|---------------|
| `calc_return_date()` | Returns a date exactly N days from today in `DD/MM/YYYY` format |
| `validate_name()` | Returns `True` for a name present in the customer list, `False` otherwise |
| `validate_no_of_days()` | Returns `True` for 1–30, `False` for 0, 31, and negative values |

**`Searching` class** (`reusable_functions.py`)

| Behaviour | What to verify |
|-----------|---------------|
| Search match | Matching books are returned when a search term is found |
| No match | Returns `None` / empty result when no book matches |
| Case-insensitive | `"python"` matches `"Python"` and `"PYTHON"` |

**`checking_details()`** (`reusable_functions.py`)

Verify that valid inputs are accepted and invalid inputs are rejected according to each field's validator.

### Example Test File

```python
# tests/test_borrowing.py
import unittest
from datetime import datetime, timedelta
from borrowing_functionality import Borrowing

class TestBorrowingReturnDate(unittest.TestCase):

    def test_return_date_14_days(self):
        b = Borrowing("123", "Test Book", "Author", "Alice", 14)
        expected = (datetime.now() + timedelta(days=14)).strftime("%d/%m/%Y")
        self.assertEqual(b.return_date, expected)

    def test_return_date_1_day(self):
        b = Borrowing("123", "Test Book", "Author", "Alice", 1)
        expected = (datetime.now() + timedelta(days=1)).strftime("%d/%m/%Y")
        self.assertEqual(b.return_date, expected)


class TestBorrowingValidation(unittest.TestCase):

    def setUp(self):
        self.customers = [{"name": "Alice"}, {"name": "Bob"}]

    def test_validate_name_exists(self):
        self.assertTrue(Borrowing.validate_name("Alice", self.customers))

    def test_validate_name_not_found(self):
        self.assertFalse(Borrowing.validate_name("Charlie", self.customers))

    def test_valid_days_boundary_low(self):
        self.assertTrue(Borrowing.validate_no_of_days(1))

    def test_valid_days_boundary_high(self):
        self.assertTrue(Borrowing.validate_no_of_days(30))

    def test_invalid_days_zero(self):
        self.assertFalse(Borrowing.validate_no_of_days(0))

    def test_invalid_days_over_limit(self):
        self.assertFalse(Borrowing.validate_no_of_days(31))

    def test_invalid_days_negative(self):
        self.assertFalse(Borrowing.validate_no_of_days(-5))


if __name__ == "__main__":
    unittest.main()
```

---

## Author

Made by [Craig Grant](https://github.com/craig-grant630)
