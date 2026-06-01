# Assistant Bot

Assistant Bot is a simple console-based contact management application written in Python.

The program allows users to store contacts, manage phone numbers, add birthdays, and view upcoming birthdays within the next week.

## Features

* Add new contacts
* Add phone numbers to existing contacts
* Store multiple phone numbers for one contact
* Validate phone numbers
* Edit existing phone numbers
* Search and display phone numbers by contact name
* Display all saved contacts
* Add birthdays to contacts
* Show a contact's birthday
* Display upcoming birthdays for the next 7 days
* Move birthday congratulations from weekends to the next Monday
* Basic error handling for incorrect input
* Correctly exit the program using `close` or `exit`

## Requirements

* Python 3.10 or higher

The project uses only standard Python libraries:

* `collections`
* `datetime`

No additional dependencies are required.

## Installation

Clone the repository or download the project files.

```bash
git clone <repository-url>
```

Go to the project folder:

```bash
cd <project-folder>
```

## How to Run

Run the program with:

```bash
python assistant_bot.py
```

If `python` does not work on your system, use:

```bash
python3 assistant_bot.py
```

After starting the program, you will see:

```text
Welcome to the assistant bot!
Enter a command:
```

## Available Commands

### `hello`

Displays a greeting message.

Example:

```text
hello
```

Output:

```text
How can I help you?
```

---

### `add [name] [phone]`

Adds a new contact with a phone number.

If the contact already exists, the phone number is added to the existing contact.

Example:

```text
add John 1234567890
```

Output:

```text
Contact added.
```

If the contact already exists, the output will be:

```text
Contact updated.
```

---

### `change [name] [old phone] [new phone]`

Changes an existing phone number for a contact.

Example:

```text
change John 1234567890 0987654321
```

Output:

```text
Phone number updated.
```

---

### `phone [name]`

Shows all phone numbers for the specified contact.

Example:

```text
phone John
```

Output:

```text
0987654321
```

---

### `all`

Shows all contacts saved in the address book.

Example:

```text
all
```

Output:

```text
Contact name: John, phones: 0987654321, birthday: 05.06.1995
```

---

### `add-birthday [name] [birthday]`

Adds a birthday to an existing contact.

The birthday must be entered in the format `DD.MM.YYYY`.

Example:

```text
add-birthday John 05.06.1995
```

Output:

```text
Birthday added.
```

---

### `show-birthday [name]`

Shows the birthday of the specified contact.

Example:

```text
show-birthday John
```

Output:

```text
05.06.1995
```

---

### `birthdays`

Shows contacts who have birthdays within the next 7 days.

If a birthday falls on Saturday or Sunday, the congratulation date is moved to the next Monday.

Example:

```text
birthdays
```

Output:

```text
Upcoming birthdays:
- John: 05.06.2026
```

---

### `close` or `exit`

Closes the program.

Example:

```text
exit
```

Output:

```text
Good bye!
```

## Data Validation

The program validates user input.

### Phone Number Validation

Phone numbers must contain exactly 10 digits.

Correct example:

```text
1234567890
```

Incorrect examples:

```text
12345
12345678901
12345abc90
```

If the phone number is invalid, the program returns:

```text
Error: Phone number must contain exactly 10 digits.
```

### Birthday Validation

Birthdays must be entered in the format `DD.MM.YYYY`.

Correct example:

```text
05.06.1995
```

Incorrect examples:

```text
1995.06.05
05-06-1995
05/06/1995
```

If the birthday format is invalid, the program returns:

```text
Error: Invalid date format. Use DD.MM.YYYY
```

## Error Handling

The bot handles common user input errors, including:

* Missing command arguments
* Invalid phone number format
* Invalid birthday format
* Contact not found
* Phone number not found
* Empty address book
* Unknown commands

Example:

```text
phone Mike
```

Output:

```text
Error: Contact was not found.
```

## Example Usage

```text
Welcome to the assistant bot!
Enter a command: hello
How can I help you?

Enter a command: add John 1234567890
Contact added.

Enter a command: add-birthday John 05.06.1995
Birthday added.

Enter a command: show-birthday John
05.06.1995

Enter a command: phone John
1234567890

Enter a command: birthdays
Upcoming birthdays:
- John: 05.06.2026

Enter a command: all
Contact name: John, phones: 1234567890, birthday: 05.06.1995

Enter a command: exit
Good bye!
```

## Project Structure

Example project structure:

```text
assistant-bot/
│
├── assistant_bot.py
└── README.md
```

## Main Classes

### `Field`

Base class for contact fields.

### `Name`

Stores a contact name.

### `Phone`

Stores and validates a phone number.

### `Birthday`

Stores and validates a birthday date.

### `Record`

Represents one contact.

It stores:

* contact name
* phone numbers
* birthday

### `AddressBook`

Stores all contact records.

It provides methods to:

* add contacts
* find contacts
* delete contacts
* get upcoming birthdays

## Technologies Used

* Python
* Object-Oriented Programming
* Standard Python Library
* Console Input and Output
* Error Handling with Decorators

## License

This project was created for educational purposes.
