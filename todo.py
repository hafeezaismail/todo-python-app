# todo.py

todos = []  # List to store todo items

def show_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add a To-Do")
    print("2. View All To-Dos")
    print("3. Delete a To-Do")
    print("4. Delete All To-Dos")
    print("5. Exit")
    print("===========================\n")

def add_todo():
    title = input("Enter To-Do Title: ")
    date = input("Enter Due Date (YYYY-MM-DD): ")
    todos.append({"title": title, "date": date})
    print("✅ To-Do added successfully!")

def view_todos():
    if not todos:
        print("No To-Dos available.")
    else:
        print("\nYour To-Do List:")
        for idx, todo in enumerate(todos, start=1):
            print(f"{idx}. {todo['title']} (Due: {todo['date']})")

def delete_todo():
    view_todos()
    if todos:
        try:
            index = int(input("Enter To-Do number to delete: ")) - 1
            if 0 <= index < len(todos):
                removed = todos.pop(index)
                print(f"🗑️ Deleted: {removed['title']}")
            else:
                print("⚠️ Invalid number.")
        except ValueError:
            print("⚠️ Please enter a valid number.")

def delete_all_todos():
    global todos
    todos = []
    print("🗑️ All To-Dos deleted successfully!")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_todo()
        elif choice == "2":
            view_todos()
        elif choice == "3":
            delete_todo()
        elif choice == "4":
            delete_all_todos()
        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("⚠️ Invalid choice, try again!")

if __name__ == "__main__":
    main()
