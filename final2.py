# كلاس العقار 
class Property:
    def __init__(self, property_id, address, price):
        self.property_id = property_id
        self.address = address
        self.price = price
        self.is_rented = False
        self.is_sold = False

    def to_dict(self):
        return {
            "property_id": self.property_id,
            "address": self.address,
            "price": self.price,
            "is_rented": self.is_rented,
            "is_sold": self.is_sold
        }

# كلاس المستخدمين
class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name
        }

#كلاس العمليات على العقار
class Transaction:
    def __init__(self, transaction_id, property_id, user_id, transaction_type):
        self.transaction_id = transaction_id
        self.property_id = property_id
        self.user_id = user_id
        self.transaction_type = transaction_type

    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "property_id": self.property_id,
            "user_id": self.user_id,
            "transaction_type": self.transaction_type
        }

# كلاس شركة المقاولات
class ContractingCompany:
    def __init__(self):
        self.properties = []
        self.users = []
        self.transactions = []
        self.load_data()

    # دالة التحقق من صحة المدخلات
    def validate_input(self, input_value, data_type):
        try:
            if data_type == int:
                return int(input_value)
            elif data_type == float:
                return float(input_value)
        except ValueError:
            raise ValueError(f"Invalid input: Expected {data_type.__name__}.")

    # دالة إضافة عقار 
    def add_property(self, address, price):
        new_id = len(self.properties) + 1
        new_property = Property(new_id, address, price)
        self.properties.append(new_property)
        print(f"Property {address} added with ID {new_id}.")

    # دالة إضافة مستخدم
    def add_user(self, name):
        new_id = len(self.users) + 1
        new_user = User(new_id, name)
        self.users.append(new_user)
        print(f"User {name} added with ID {new_id}.")

    # دالة تأجير عقار
    def rent_property(self, property_id, user_id):
        try:
            prop = next(p for p in self.properties if p.property_id == property_id)
            user = next(u for u in self.users if u.user_id == user_id)
            if not prop.is_rented and not prop.is_sold:
                prop.is_rented = True
                transaction = Transaction(len(self.transactions) + 1, property_id, user_id, 'rent')
                self.transactions.append(transaction)
                print(f"Property {property_id} rented to user {user_id}.")
            else:
                print(f"Property {property_id} is either sold or already rented.")
        except StopIteration:
            print("Invalid property ID or user ID.")

    # دالة بيع عقار
    def sell_property(self, property_id, user_id):
        try:
            prop = next(p for p in self.properties if p.property_id == property_id)
            user = next(u for u in self.users if u.user_id == user_id)
            if not prop.is_sold:
                prop.is_sold = True
                transaction = Transaction(len(self.transactions) + 1, property_id, user_id, 'sell')
                self.transactions.append(transaction)
                print(f"Property {property_id} sold to user {user_id}.")
            else:
                print(f"Property {property_id} is already sold.")
        except StopIteration:
            print("Invalid property ID or user ID.")

    # دالة حفظ البيانات للملف
    def save_data(self):
        self.save_list('properties.txt', self.properties)
        self.save_list('users.txt', self.users)
        self.save_list('transactions.txt', self.transactions)

    # دالة مساعدة لحفظ البيانات في الملف
    def save_list(self, filename, data_list):
        with open(filename, 'w') as file:
            for item in data_list:
                file.write(f"{item.to_dict()}\n")

    # تحميل البيانات من الملفات
    def load_data(self):
        self.load_list('properties.txt', self.properties, Property)
        self.load_list('users.txt', self.users, User)
        self.load_list('transactions.txt', self.transactions, Transaction)

    # دالة مساعدة لتحميل البيانات من الملف
    def load_list(self, filename, data_list, cls):
        try:
            with open(filename, 'r') as file:
                for line in file:
                    data_dict = eval(line.strip())
                    data_list.append(cls(**data_dict))
        except FileNotFoundError:
            print(f"{filename} not found. Starting with empty data.")

    # إظهار البيانات (الخصائص والمستخدمون والمعاملات)
    def show_data(self):
        print("\nProperties:")
        for prop in self.properties:
            print(prop.to_dict())
        print("\nUsers:")
        for user in self.users:
            print(user.to_dict())
        print("\nTransactions:")
        for trans in self.transactions:
            print(trans.to_dict())

# دالة القائمة الرئيسية
def main_menu(company):
    while True:
        print("\n*** Contracting Company Management System ***")
        print("1. Buy Property")
        print("2. Rent Property")
        print("3. Sell Property")
        print("4. Add User")
        print("5. Show Data")
        print("6. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == '1':
                address = input("Enter property address: ")
                price = company.validate_input(input("Enter property price: "), float)
                company.add_property(address, price)

            elif choice == '2':
                property_id = company.validate_input(input("Enter property ID to rent: "), int)
                user_id = company.validate_input(input("Enter user ID: "), int)
                company.rent_property(property_id, user_id)

            elif choice == '3':
                property_id = company.validate_input(input("Enter property ID to sell: "), int)
                user_id = company.validate_input(input("Enter user ID: "), int)
                company.sell_property(property_id, user_id)

            elif choice == '4':
                user_name = input("Enter user name: ")
                company.add_user(user_name)

            elif choice == '5':
                company.show_data()

            elif choice == '6':
                company.save_data()
                print("Data saved. Exiting program.")
                break

            else:
                print("Invalid choice, please try again.")

        except ValueError as ve:
            print(ve)

# دالة تشغيل البرنامج
if __name__ == "__main__":
    company = ContractingCompany()
    main_menu(company)
