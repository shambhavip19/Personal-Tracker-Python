from database import Database
from tracker import Tracker

def main():
    db = Database()
    tracker = Tracker(db)

    while True:
        print("\n1. Add Entry\n2. View Entries\n3. Update Entry\n4. Delete Entry\n5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            date = input("Date (YYYY-MM-DD): ")
            task = input("Task: ")
            progress = int(input("Progress %: "))
            tracker.add_entry(date, task, progress)

        elif choice == '2':
            tracker.view_entries()

        elif choice == '3':
            id = int(input("Enter ID to update: "))
            progress = int(input("New Progress %: "))
            tracker.update_entry(id, progress)

        elif choice == '4':
            id = int(input("Enter ID to delete: "))
            tracker.delete_entry(id)

        elif choice == '5':
            print("👋 Exiting...")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()