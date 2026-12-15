tasks = []


def main():
  while True:
    print("\n=== TO-DO LIST ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Done")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")
    choice = input("Select option (1-6): ").strip()

    if choice == "1":
      title = input("Enter task: ").strip()
      if title:
        tasks.append({"title": title, "done": False})
        print("Task added!")
      else:
        print("Task cannot be empty.")
    elif choice == "2":
      if not tasks:
        print("No tasks yet.")
      for i, t in enumerate(tasks, 1):
        status = "Done" if t["done"] else "Pending"
        print(f"{i}. [{status}] {t['title']}")
    elif choice == "3":
      try:
        num = int(input("Task number to mark done: "))
        if 1 <= num <= len(tasks):
          tasks[num - 1]["done"] = True
          print("Marked as done!")
        else:
          print("Invalid task number.")
      except ValueError:
        print("Please enter a valid number.")
    elif choice == "4":
      try:
        num = int(input("Task number to update: "))
        if 1 <= num <= len(tasks):
          new_title = input("New task title: ").strip()
          if new_title:
            tasks[num - 1]["title"] = new_title
            print("Updated!")
          else:
            print("Title cannot be empty.")
        else:
          print("Invalid task number.")
      except ValueError:
        print("Please enter a valid number.")
    elif choice == "5":
      try:
        num = int(input("Task number to delete: "))
        if 1 <= num <= len(tasks):
          tasks.pop(num - 1)
          print("Deleted!")
        else:
          print("Invalid task number.")
      except ValueError:
        print("Please enter a valid number.")
    elif choice == "6":
      print("Goodbye!")
      break
    else:
      print("Invalid choice.")


if __name__ == "__main__":
  main()