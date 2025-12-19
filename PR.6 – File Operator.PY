import os
from datetime import datetime

class JournalManager:
    def __init__(self, filename="journal.txt"):
        self.filename = filename

    def add_entry(self):
        try:
            entry = input("Enter your journal entry:\n")
            time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(self.filename, "a") as file:
                file.write(f"[{time}]\n{entry}\n\n")
            print("Entry added successfully!")
        except:
            print("Error while writing to file.")

    def view_entries(self):
        try:
            with open(self.filename, "r") as file:
                print("\n--- Journal Entries ---")
                print(file.read())
        except FileNotFoundError:
            print("No journal entries found. Add a new entry first.")

    def search_entry(self):
        try:
            keyword = input("Enter keyword to search: ")
            with open(self.filename, "r") as file:
                found = False
                for line in file:
                    if keyword.lower() in line.lower():
                        print(line)
                        found = True
                if not found:
                    print("No matching entries found.")
        except FileNotFoundError:
            print("Journal file does not exist.")

    def delete_entries(self):
        try:
            if os.path.exists(self.filename):
                confirm = input("Are you sure? (yes/no): ")
                if confirm.lower() == "yes":
                    os.remove(self.filename)
                    print("All journal entries deleted.")
                else:
                    print("Delete cancelled.")
            else:
                print("No journal entries to delete.")
        except:
            print("Error while deleting file.")


# Main Program
jm = JournalManager()

while True:
    print("\n--- Personal Journal Manager ---")
    print("1. Add New Entry")
    print("2. View All Entries")
    print("3. Search an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        jm.add_entry()
    elif choice == "2":
        jm.view_entries()
    elif choice == "3":
        jm.search_entry()
    elif choice == "4":
        jm.delete_entries()
    elif choice == "5":
        print("Thank you for using Journal Manager. Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")
