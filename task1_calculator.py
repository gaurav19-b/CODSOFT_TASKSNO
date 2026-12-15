def calculator():
  print("=== Simple Calculator ===")
  try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
  except ValueError:
    print("Invalid input! Please enter numbers only.")
    return

  op = input("Choose operation (+, -, *, /): ").strip()

  if op == "+":
    print(f"Result: {num1 + num2}")
  elif op == "-":
    print(f"Result: {num1 - num2}")
  elif op == "*":
    print(f"Result: {num1 * num2}")
  elif op == "/":
    if num2 == 0:
      print("Error: Cannot divide by zero.")
    else:
      print(f"Result: {num1 / num2}")
  else:
    print("Invalid operation.")


if __name__ == "__main__":
  calculator()

