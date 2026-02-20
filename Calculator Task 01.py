while True:
    print("\nCalculator")
    print("Example: 5 + 3")
    print("Type 'exit' to quit")

    user_input = input("Enter: ")

    if user_input.lower() == "exit":
        break

    if user_input.lower() == "clear":
        print("\n" * 10)
        continue

    try:
        num1, op, num2 = user_input.split()
        num1 = float(num1)
        num2 = float(num2)

        if op == "+":
            print("Result:", num1 + num2)
        elif op == "-":
            print("Result:", num1 - num2)
        elif op == "*":
            print("Result:", num1 * num2)
        elif op == "/":
            if num2 == 0:
                print("Cannot divide by zero")
            else:
                print("Result:", num1 / num2)
        else:
            print("Invalid operator")

    except:
        print("Invalid input")