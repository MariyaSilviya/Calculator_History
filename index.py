HISTORY_FILE = "history.txt"

def load_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []


def save_history(history):
    with open(HISTORY_FILE, "w") as file:
        file.write("\n".join(history))


def calculator():
    history = load_history()

    print(f"📂 Loaded {len(history)} previous records")

    while True:
          print("1. Add")
          print("2. Subtract")
          print("3. Multiply")
          print("4. Divide")
          print("5. Show History")
          print("6. Clear History")
          print("7. Exit")

          choice = input("Enter choice: ")

          if choice in ['1', '2', '3', '4']:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    result = num1 + num2
                    op = f"{num1} + {num2} = {result}"

                elif choice == '2':
                    result = num1 - num2
                    op = f"{num1} - {num2} = {result}"

                elif choice == '3':
                    result = num1 * num2
                    op = f"{num1} * {num2} = {result}"

                elif choice == '4':
                    if num2 == 0:
                        print("❌ Cannot divide by zero")
                        continue
                    result = num1 / num2
                    op = f"{num1} / {num2} = {result}"

                print("✅", op)

                history.append(op)
                save_history(history)  

          elif choice == '5':
                if not history:
                    print("No history available")
                else:
                    print("\n📜 History:")
                    for i in history:
                        print(i)

          elif choice == '6':
                history = []
                save_history(history)
                print("History cleared")

          elif choice == '7':
                print("Exiting...")
                break

          else:
                print("Invalid choice")


calculator()