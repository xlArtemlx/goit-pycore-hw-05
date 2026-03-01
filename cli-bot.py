from typing import Callable, Dict, List, Tuple, TypedDict


class Contact(TypedDict):
    name: str
    phone: str


def input_error(func: Callable) -> Callable:
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter the argument for the command."
        except KeyError:
            return "Contact not found."

    return inner


def parse_input(user_input: str) -> Tuple[str, List[str]]:
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd = parts[0].lower()
    args = parts[1:]
    return cmd, args


@input_error
def add_contact(args: List[str], contacts: Dict[str, Contact]) -> str:
    name, phone = args
    contacts[name] = {"name": name, "phone": phone}
    return "Contact added."


@input_error
def change_contact(args: List[str], contacts: Dict[str, Contact]) -> str:
    name, phone = args
    contacts[name]["phone"] = phone
    return "Contact updated."


@input_error
def show_phone(args: List[str], contacts: Dict[str, Contact]) -> str:
    name = args[0]
    return contacts[name]["phone"]


def show_all(contacts: Dict[str, Contact]) -> str:
    if not contacts:
        return "No contacts saved."

    lines = [f"{contact['name']}: {contact['phone']}" for contact in contacts.values()]
    return "\n".join(lines)


def say_hello() -> str:
    return "How can I help you?"


def execute_command(command: str, args: List[str], contacts: Dict[str, Contact]) -> str:
    commands: Dict[str, Callable[..., str]] = {
        "add": add_contact,
        "change": change_contact,
        "phone": show_phone,
        "all": lambda _args, _contacts: show_all(_contacts),
        "hello": lambda _args, _contacts: say_hello(),
    }

    handler = commands.get(command)
    if handler is None:
        return "Invalid command."

    return handler(args, contacts)


def main() -> None:
    contacts: Dict[str, Contact] = {}

    print("Welcome to the assistant bot!")

    while True:
        try:
            user_input = input("Enter a command: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGood bye!")
            break

        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break

        if command == "":
            print("Enter a command.")
            continue

        response = execute_command(command, args, contacts)
        print(response)

main()