import random
import string


def generate_password():
  print("=== Password Generator ===")
  try:
    length = int(input("Enter password length (e.g., 8, 12): "))
    if length <= 0:
      print("Length must be greater than 0.")
      return
  except ValueError:
    print("Please enter a valid number.")
    return

  print("Complexity: 1 = Letters | 2 = Letters+Numbers | 3 = Strong (All)")
  choice = input("Choose complexity (1/2/3): ").strip()

  if choice == "1":
    chars = string.ascii_letters
  elif choice == "2":
    chars = string.ascii_letters + string.digits
  else:
    chars = string.ascii_letters + string.digits + string.punctuation

  password = "".join(random.choice(chars) for _ in range(length))
  print(f"Generated Password: {password}")


if __name__ == "__main__":
  generate_password()
  