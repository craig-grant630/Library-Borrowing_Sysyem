from datetime import datetime, date
import handle_files as files
import reusable_functions as reuse


class Customer:
    # Validation Functions - static, not instance classes. Keep all customer validations in one place.
    # ===========================
    @staticmethod
    def validate_dob(dob_str):
        try:
            dob = datetime.strptime(dob_str, "%d/%m/%Y").date()
            today = date.today()
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            return 12 <= age <= 99
        except ValueError:
            return False

    @staticmethod
    def validate_telephone(tel):
        return tel.isdigit() and len(tel) == 11
    # =============================
    # This states the dict key, users prompt and validation needed
    FIELDS = [
        ('name', 'Name', lambda x: len(x) > 0),
        ('address', 'Address', lambda x: len(x) > 0),
        ('dob', 'DOB (dd/mm/yyyy)', validate_dob),
        ('telephone', 'Telephone Number', validate_telephone)
    ]

    def __init__(self, name, address, dob, telephone):
        dob_obj = datetime.strptime(dob, "%d/%m/%Y").date()
        today = date.today()

        self.name = name
        self.address = address
        self.dob = dob
        self.telephone = telephone
        self.age = today.year - dob_obj.year - ((today.month, today.day) < (dob_obj.month, dob_obj.day))

    def dict(self):
        return self.__dict__

    def adding(self, customer_list):
        customer_list.append(self.dict())
        files.FileHandler.write_file("json_files/customers.json", customer_list)


# Customer submenu options
class CustomerOptions(files.FileInstance):
    def __init__(self):
        super().__init__()
    # ============================================ Option 1
    @staticmethod
    def print_all_customers(customers):
        print("\n List all customers\n")
        print(f"{'Name':<15}  {'Address':<25}  {'Age':^5}  {'Telephone':<14}")
        for customer in customers:
            print(
                f"{customer['name']:<15}  {customer['address']:<25}  {customer['age']:^5}  {customer['telephone']:<14}")

    def show_all_customers(self):
        if not self.customers:
            input("Sorry, there are no customers at the moment, press any key to return to the menu")
            return
        else:
            self.print_all_customers(self.customers)
            input("\nPress 'Enter' to return to the menu")
            return
    #======================================================= Option 2
    def create_customer(self):
        print("Enter new customer details:")
        new_customer = reuse.checking_details(Customer.FIELDS)
        if not new_customer:
            return
        else:
            new_customer_data = new_customer

        cust_obj = Customer(
            new_customer_data['name'], new_customer_data['address'], new_customer_data['dob'],new_customer_data['telephone'])

        print("Please select an option>\n")
        print("1. Add customer to system")
        print("2. Quit without saving and return to menu")

        try:
            choice = int(input("Enter choice [1-2]: "))
        except ValueError:
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return

        if choice == 2:
            return
        elif choice == 1:
            cust_obj.adding(self.customers)
        else:
            input("Sorry, I don’t recognise that option, press ’Enter’ to return to the menu")
            return