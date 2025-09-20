
from datetime import datetime

# List to hold todos: each todo is a dict with 'title' and 'date'
todo_list = []

def add_todo():
    title = input("Enter To-Do title: ")
    date_input = input("Enter date (YYYY-MM-DD): ")
    try:
        date = datetime.strptime(date_input, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date format, please use YYYY-MM-DD")
        return
    todo_list.append({"title": title, "date": date})
    print("To-Do added!")

def view_todos():
    if not todo_list:
        print("No To-Dos yet!")
        return
    print("\nTo-Do List:")
    for idx, todo in enumerate(todo_list, start=1):
        print(f"{idx}. {todo['title']} - Due by {todo['date']}")

def delete_todo():
    view_todos()
    if not todo_list:
        return
    try:
        idx = int(input("Enter To-Do number to delete: "))
        if 1 <= idx <= len(todo_list):
            removed = todo_list.pop(idx - 1)
            print(f"Deleted To-Do: {removed['title']}")
        else:
            print("Invalid To-Do number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_all_todos():
    todo_list.clear()
    print("All To-Dos deleted!")

def main():
    while True:
        print("\nTo-Do Application")
        print("1. Add To-Do")
        print("2. View To-Dos")
        print("3. Delete a To-Do")
        print("4. Delete all To-Dos")
        print("5. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
            add_todo()
        elif choice == "2":
            view_todos()
        elif choice == "3":
            delete_todo()
        elif choice == "4":
            delete_all_todos()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please choose again.")

if __name__ == "__main__":
    main()