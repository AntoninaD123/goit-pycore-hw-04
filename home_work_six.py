
#task 1
def total_salary(path):
    """
    This function analyzes a text file with developer salaries
    and returns a tuple: (total_salary, average_salary).
    
    :param path: path to the text file
    :return: (total_salary, average_salary)
    """
    try:
        total = 0
        count = 0
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue  
                try:
                    name, salary_str = line.split(',')
                    salary = float(salary_str)
                    total += salary
                    count += 1
                except ValueError:
                    print(f"Error in line: '{line}'. Skipping.")
                    continue

        if count == 0:
            return 0, 0  
        average = total / count
        return total, average

    except FileNotFoundError:
        print(f"File not found at path: '{path}'")
        return 0, 0
    except Exception as e:
        print(f"An error occurred while processing the file: {e}")
        return 0, 0


total, average = total_salary("path/to/salary_file.txt")
print(f"Total salary: {total}, Average salary: {average}")


#task 2
def get_cats_info(path):
    """
    Reads a text file containing information about cats and returns
    a list of dictionaries with each cat's info.
    
    :param path: path to the text file
    :return: list of dictionaries, each containing 'id', 'name', 'age'
    """
    cats_list = []
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue  
                try:
                    cat_id, name, age = line.split(',')
                    cat_dict = {
                        "id": cat_id,
                        "name": name,
                        "age": age
                    }
                    cats_list.append(cat_dict)
                except ValueError:
                    print(f"Error parsing line: '{line}'. Skipping.")
                    continue
        return cats_list

    except FileNotFoundError:
        print(f"File not found at path: '{path}'")
        return []
    except Exception as e:
        print(f"An error occurred while processing the file: {e}")
        return []


cats_info = get_cats_info("path/to/cats_file.txt")
print(cats_info)

#task 3
#!/usr/bin/env python3
"""
Script: hw03.py
Description: Visualizes the directory structure with colored output for directories and files.
Usage: python hw03.py /path/to/your/directory
"""

import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)

def print_directory_structure(path: Path, indent: str = ""):
    """
    Recursively prints the structure of the directory with colored output.
    
    :param path: Path object of the directory to visualize
    :param indent: Current indentation for visual structure
    """
    if not path.exists():
        print(f"{Fore.RED}Error: The path '{path}' does not exist.")
        return
    if not path.is_dir():
        print(f"{Fore.RED}Error: The path '{path}' is not a directory.")
        return

    for item in sorted(path.iterdir()):
        if item.is_dir():
            print(f"{indent}{Fore.BLUE}📂 {item.name}")
            print_directory_structure(item, indent + "    ")
        else:
            print(f"{indent}{Fore.GREEN}📜 {item.name}")


def main():
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Usage: python {sys.argv[0]} /path/to/directory")
        sys.exit(1)

    dir_path = Path(sys.argv[1])
    print(f"{Fore.YELLOW}Directory structure for: {dir_path}\n")
    print_directory_structure(dir_path)


if __name__ == "__main__":
    main()

#task 4
def parse_input(user_input):
    """
    Parses user input into command and arguments.
    Converts command to lowercase for case-insensitivity.
    """
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args, contacts):
    """
    Adds a new contact to the contacts dictionary.
    Args:
        args: [name, phone]
        contacts: dict storing contacts
    Returns:
        Confirmation string
    """
    if len(args) < 2:
        return "Error: Please provide both name and phone number."
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    """
    Changes phone number of existing contact.
    """
    if len(args) < 2:
        return "Error: Please provide both name and new phone number."
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return f"Error: Contact '{name}' not found."


def show_phone(args, contacts):
    """
    Returns the phone number of the requested contact.
    """
    if len(args) < 1:
        return "Error: Please provide the contact name."
    name = args[0]
    if name in contacts:
        return f"{name}'s phone number is {contacts[name]}"
    else:
        return f"Error: Contact '{name}' not found."


def show_all(contacts):
    """
    Returns all contacts as formatted string.
    """
    if not contacts:
        return "No contacts found."
    result = ["All contacts:"]
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")
    return "\n".join(result)


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()


#thank you for any comments :) 