import os


def clear():
    """Clear the terminal on Windows, macOS and Linux."""
    os.system("cls" if os.name == "nt" else "clear")

logo = """
           _            _       _             
          | |          | |     | |            
  ___ __ _| | ___ _   _| | __ _| |_ ___  _ __ 
 / __/ _` | |/ __| | | | |/ _` | __/ _ \| '__|
| (_| (_| | | (__| |_| | | (_| | || (_) | |   
 \___\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
 
 _____________________
|  _________________  |
| | JO           0. | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|
"""

def add(n1, n2):
  return n1 + n2

def subtract(n1, n2):
  return n1 - n2

def multiply(n1, n2):
  return n1 * n2

def divide(n1, n2):
  return n1 / n2

operations = {
  "+": add,
  "-": subtract,
  "*": multiply,
  "/": divide
}

def ask_number(prompt):
  while True:
    try:
      return float(input(prompt))
    except ValueError:
      print("That's not a number, try again.")


def calculator():
  while True:
    print(logo)
    num1 = ask_number("What's the first number?: ")
    for symbol in operations:
      print(symbol)
    while True:
      operation_symbol = input("Pick an operation: ").strip().replace("x", "*")
      if operation_symbol not in operations:
        print("Please pick one of: + - * /")
        continue
      num2 = ask_number("What's the next number?: ")
      while operation_symbol == "/" and num2 == 0:
        num2 = ask_number("You can't divide by zero. Pick another number: ")
      answer = operations[operation_symbol](num1, num2)
      print(f"{num1} {operation_symbol} {num2} = {answer}")
      if input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation: ") == 'y':
        num1 = answer
      else:
        clear()
        break


calculator()
