# A Simple Todo List App
# This is your first Python project!

# Colors! These are "ANSI escape codes" that terminals understand
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RED = "\033[91m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"  # Back to normal

# The file where we'll save our todos
SAVE_FILE = "todos.txt"

# This list will store all our todos
todos = []


# This function saves todos to a file
def save_todos():
    # 'w' means write mode - it creates or overwrites the file
    with open(SAVE_FILE, "w") as file:
        for todo in todos:
            file.write(todo + "\n")  # Each todo on its own line


# This function loads todos from the file
def load_todos():
    try:
        # 'r' means read mode
        with open(SAVE_FILE, "r") as file:
            for line in file:
                # strip() removes the newline character at the end
                todos.append(line.strip())
        print(f"{CYAN}Loaded {len(todos)} saved todos!{RESET}")
    except FileNotFoundError:
        # File doesn't exist yet - that's okay!
        print(f"{YELLOW}No saved todos found. Starting fresh!{RESET}")

# This function shows all todos
def show_todos():
    if len(todos) == 0:
        print(f"{YELLOW}No todos yet! Add one with 'add'{RESET}")
    else:
        print(f"\n{BOLD}{BLUE}Your Todos:{RESET}")
        print(f"{BLUE}-----------{RESET}")
        # enumerate gives us both the position (i) and the item
        for i, todo in enumerate(todos):
            print(f"  {CYAN}{i + 1}.{RESET} {todo}")
        print()

# This function adds a new todo
def add_todo():
    task = input(f"{YELLOW}What do you need to do? {RESET}")
    todos.append(task)
    save_todos()  # Save to file!
    print(f"{GREEN}Added: {task}{RESET}")

# This function marks a todo as done (removes it)
def complete_todo():
    show_todos()
    if len(todos) > 0:
        try:
            num = int(input(f"{YELLOW}Which number is done? {RESET}"))
            if 1 <= num <= len(todos):
                removed = todos.pop(num - 1)
                save_todos()  # Save to file!
                print(f"{GREEN}Completed: {removed}{RESET}")
            else:
                print(f"{RED}That number doesn't exist!{RESET}")
        except ValueError:
            print(f"{RED}Please enter a number!{RESET}")

# Main program loop
print(f"{BOLD}{BLUE}{'=' * 30}")
print("   Welcome to Todo App!")
print(f"{'=' * 30}{RESET}")

# Load any saved todos from last time
load_todos()

# This loop runs forever until user types 'quit'
while True:
    print(f"\n{BOLD}Commands:{RESET} {GREEN}add{RESET} | {CYAN}list{RESET} | {YELLOW}done{RESET} | {RED}quit{RESET}")
    command = input(f"{BOLD}> {RESET}").lower().strip()

    if command == "add":
        add_todo()
    elif command == "list":
        show_todos()
    elif command == "done":
        complete_todo()
    elif command == "quit":
        print(f"{BLUE}Goodbye!{RESET}")
        break  # This exits the loop
    else:
        print(f"{RED}Unknown command. Try: add, list, done, or quit{RESET}")
