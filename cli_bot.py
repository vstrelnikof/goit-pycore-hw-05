def input_error(func):
    """Декоратор для обробки помилок введення користувача."""
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError as e:
            return f"Contact not found: {e}"
        except ValueError as e:
            return f"Invalid input: {e}"
        except IndexError as e:
            return f"Missing argument: {e}"
        except TypeError as e:
            return f"Type error: {e}"
        except Exception as e:
            return f"Unexpected error: {e}"
    return inner

def parse_input(user_input: str) -> tuple[str, list[str]]:
    """Розбирає введений рядок на команду та аргументи"""
    cmd, *args = user_input.strip().split()
    return cmd.lower(), args

@input_error
def add_contact(args, contacts: dict) -> str:
    """Додає новий контакт"""
    if len(args) != 2:
        raise ValueError("You must provide exactly 2 arguments: name and phone.")
    name, phone = args
    contacts[name] = phone
    return f"Contact '{name}' added."

@input_error
def change_contact(args, contacts: dict) -> str:
    """Змінює номер телефону існуючого контакту"""
    if len(args) != 2:
        raise ValueError("You must provide exactly 2 arguments: name and new phone.")
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return f"Contact '{name}' updated."
    else:
        raise KeyError(name)

@input_error
def show_phone(args, contacts: dict) -> str:
    """Показує номер телефону за ім'ям."""
    if len(args) != 1:
        raise IndexError("You must provide exactly 1 argument: name.")
    name = args[0]
    if name in contacts:
        return f"{name}: {contacts[name]}"
    else:
        raise KeyError(name)

@input_error
def show_all(contacts: dict) -> str:
    """Виводить усі контакти"""
    if not contacts:
        return "No contacts saved."
    return "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])

def main() -> None:
    contacts = {}
    print("Welcome to the assistant bot!")

    commands = {
        "hello": lambda args: "How can I help you?",
        "add": lambda args: add_contact(args, contacts),
        "change": lambda args: change_contact(args, contacts),
        "phone": lambda args: show_phone(args, contacts),
        "all": lambda args: show_all(contacts),
        "exit": lambda args: "Good bye!",
        "close": lambda args: "Good bye!",
    }
    command_keys = commands.keys()

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        match command:
            case command if command in command_keys:
                result = commands[command](args)
                print(result)
                if command in ("exit", "close"):
                    break
            case _:
                print("Invalid command.")

if __name__ == "__main__":
    main()