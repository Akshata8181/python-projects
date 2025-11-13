
HISTORY_FILE = "history.txt"

def show_history():
    try:
        with open(HISTORY_FILE, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("no history found!")
        return

    if not lines:
        print("no history found!")
    else:
        for line in reversed(lines):
            print(line.rstrip())

def clear_history():
    with open(HISTORY_FILE, 'w'):
        pass
    print("history cleared.")

def save_to_history(equation, result):
    with open(HISTORY_FILE, 'a') as f:
        f.write(f"{equation} = {result}\n")

def calculator(user_input):
    s = user_input.strip()
    s_no_space = s.replace(' ', '')

    # find the operator (ignore a leading minus as part of a negative number)
    op = None
    for c in '+-*/':
        if c in s_no_space[1:]:
            op = c
            break

    if not op:
        print("invalid input. use format: number operator number (e.g. 8+8 or 8 + 8)")
        return

    parts = s_no_space.split(op)
    if len(parts) != 2:
        print("invalid input. use format: number operator number")
        return

    try:
        num1 = float(parts[0])
        num2 = float(parts[1])
    except ValueError:
        print("invalid numbers.")
        return

    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 == 0:
            print("division by zero error.")
            return
        result = num1 / num2
    else:
        print("invalid operator.")
        return

    print("result:", result)
    save_to_history(user_input, result)

def main():
    print('---SIMPLE CALCULATOR (type history, clear or exit)')
    while True:
        user_input = input("enter calculation ( +,-,/,*) or command (history, clear or exit): ").strip()
        if user_input == 'exit':
            print('goodbye')
            break
        elif user_input == 'history':
            show_history()
        elif user_input == 'clear':
            clear_history()
        else:
            calculator(user_input)

if __name__ == "__main__":
    main()
