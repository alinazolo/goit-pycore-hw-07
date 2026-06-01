from collections import UserDict
from datetime import datetime, timedelta


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)


class Birthday(Field):
    def __init__(self, value):
        try:
            birthday = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")

        super().__init__(birthday)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)

    def remove_phone(self, phone):
        phone_to_remove = self.find_phone(phone)

        if phone_to_remove:
            self.phones.remove(phone_to_remove)
        else:
            raise ValueError("Phone number not found.")

    def edit_phone(self, old_phone, new_phone):
        phone_to_edit = self.find_phone(old_phone)

        if phone_to_edit:
            phone_to_edit.value = Phone(new_phone).value
        else:
            raise ValueError("Phone number not found.")

    def find_phone(self, phone):
        for item in self.phones:
            if item.value == phone:
                return item
        return None

def __str__(self):
    phones = "; ".join(p.value for p in self.phones) if self.phones else "No phones"
    birthday = (
        self.birthday.value.strftime("%d.%m.%Y") if self.birthday else "Not specified"
    )

    return f"Contact name: {self.name.value}, phones: {phones}, birthday: {birthday}"


class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError("Contact was not found")

    def get_upcoming_birthdays(self):
        upcoming_birthdays = []
        today = datetime.today().date()

        for record in self.data.values():
            if record.birthday is None:
                continue

            birthday = record.birthday.value
            birthday_this_year = birthday.replace(year=today.year)

            if birthday_this_year < today:
                birthday_this_year = birthday.replace(year=today.year + 1)

            days_difference = (birthday_this_year - today).days

            if days_difference < 7:
                congratulation_date = birthday_this_year

                if congratulation_date.isoweekday() == 6:
                    congratulation_date += timedelta(days=2)
                elif congratulation_date.isoweekday() == 7:
                    congratulation_date += timedelta(days=1)

                upcoming_birthdays.append(
                    {
                        "name": record.name.value,
                        "congratulation_date": congratulation_date.strftime("%d.%m.%Y"),
                    }
                )

        return upcoming_birthdays


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError as error:
            return f"Error: {error}"

        except KeyError as error:
            return f"Error: {error}"

        except IndexError:
            return "Error: not enough arguments. Please check the command format."

        except TypeError:
            return "Error: invalid command format."

    return inner


def parse_input(user_input):
    cmd, *args = user_input.strip().split()
    cmd = cmd.lower()
    return cmd, *args


@input_error
def add_contact(args, book: AddressBook):
    name, phone, *_ = args

    record = book.find(name)
    message = "Contact updated."

    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."

    record.add_phone(phone)

    return message


@input_error
def change_contact(args, book: AddressBook):
    name, old_phone, new_phone, *_ = args

    record = book.find(name)

    if record is None:
        raise KeyError("Contact was not found.")

    record.edit_phone(old_phone, new_phone)

    return "Phone number updated."


@input_error
def show_phone(args, book: AddressBook):
    name, *_ = args

    record = book.find(name)

    if record is None:
        raise KeyError("Contact was not found.")

    if not record.phones:
        return "This contact has no phone numbers."

    return "; ".join(phone.value for phone in record.phones)


@input_error
def show_all(book: AddressBook):
    if not book.data:
        return "Address book is empty."

    result = []

    for record in book.data.values():
        result.append(str(record))

    return "\n".join(result)


@input_error
def add_birthday(args, book: AddressBook):
    name, birthday, *_ = args

    record = book.find(name)

    if record is None:
        raise KeyError("Contact was not found.")

    record.add_birthday(birthday)

    return "Birthday added."


@input_error
def show_birthday(args, book: AddressBook):
    name, *_ = args

    record = book.find(name)

    if record is None:
        raise KeyError("Contact was not found.")

    if record.birthday is None:
        return "Birthday is not specified."

    return record.birthday.value.strftime("%d.%m.%Y")


@input_error
def birthdays(args, book: AddressBook):
    upcoming_birthdays = book.get_upcoming_birthdays()

    if not upcoming_birthdays:
        return "No birthdays in the next week."

    result = ["Upcoming birthdays:"]

    for item in upcoming_birthdays:
        result.append(f"- {item['name']}: {item['congratulation_date']}")

    return "\n".join(result)


def main():
    book = AddressBook()

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")

        if not user_input.strip():
            print("Invalid command.")
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, book))

        elif command == "change":
            print(change_contact(args, book))

        elif command == "phone":
            print(show_phone(args, book))

        elif command == "all":
            print(show_all(book))

        elif command == "add-birthday":
            print(add_birthday(args, book))

        elif command == "show-birthday":
            print(show_birthday(args, book))

        elif command == "birthdays":
            print(birthdays(args, book))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
