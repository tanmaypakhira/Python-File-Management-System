
from pathlib import Path

# Current working directory
BASE_DIR = Path.cwd()


def read_file_folder():
    """Display files and folders in the current directory."""
    items = sorted(BASE_DIR.iterdir())

    print("\n------ FILES & FOLDERS ------")

    if not items:
        print("Directory is empty.")
        return

    for index, item in enumerate(items, start=1):
        item_type = "Folder" if item.is_dir() else "File"
        print(f"{index}. {item.name} ({item_type})")


def get_file_path(message):
    """Get and validate a file path."""
    name = input(message).strip()

    if not name:
        print("File name cannot be empty.")
        return None

    path = (BASE_DIR / name).resolve()

    # Prevent accessing files outside the project directory
    if not path.is_relative_to(BASE_DIR.resolve()):
        print("Access outside the project directory is not allowed.")
        return None

    return path


def create_file():
    try:
        read_file_folder()
        path = get_file_path("Enter file name: ")

        if path is None:
            return

        if path.exists():
            print("File already exists.")
            return

        if path.parent != BASE_DIR.resolve():
            print("Only files in the current directory are supported.")
            return

        data = input("Write your content: ")
        path.write_text(data, encoding="utf-8")

        print("File created successfully!")

    except OSError as err:
        print(f"Error: {err}")


def read_file():
    try:
        read_file_folder()
        path = get_file_path("Enter file name to read: ")

        if path is None:
            return

        if not path.is_file():
            print("File does not exist.")
            return

        print("\n------ FILE CONTENT ------")
        print(path.read_text(encoding="utf-8"))
        print("--------------------------")

    except OSError as err:
        print(f"Error: {err}")


def update_file():
    try:
        read_file_folder()
        path = get_file_path("Enter file name to update: ")

        if path is None:
            return

        if not path.is_file():
            print("File does not exist.")
            return

        print("\n1. Rename file")
        print("2. Overwrite file")
        print("3. Append content")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            new_path = get_file_path("Enter new file name: ")

            if new_path is None:
                return

            if new_path.exists():
                print("A file with this name already exists.")
                return

            if new_path.parent != BASE_DIR.resolve():
                print("Only files in the current directory are supported.")
                return

            path.rename(new_path)
            print("File renamed successfully!")

        elif choice == "2":
            data = input("Enter new content: ")
            path.write_text(data, encoding="utf-8")
            print("File overwritten successfully!")

        elif choice == "3":
            data = input("Enter content to append: ")
            with path.open("a", encoding="utf-8") as file:
                file.write(data)

            print("Content appended successfully!")

        else:
            print("Invalid choice.")

    except OSError as err:
        print(f"Error: {err}")


def delete_file():
    try:
        read_file_folder()
        path = get_file_path("Enter file name to delete: ")

        if path is None:
            return

        if not path.is_file():
            print("File does not exist.")
            return

        confirm = input(
            f"Are you sure you want to delete '{path.name}'? (y/n): "
        ).strip().lower()

        if confirm == "y":
            path.unlink()
            print("File deleted successfully!")
        else:
            print("Deletion cancelled.")

    except OSError as err:
        print(f"Error: {err}")


def main():
    while True:
        print("\n========== FILE MANAGEMENT SYSTEM ==========")
        print("1. Create File")
        print("2. Read File")
        print("3. Update File")
        print("4. Delete File")
        print("5. View Files & Folders")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_file()

        elif choice == "2":
            read_file()

        elif choice == "3":
            update_file()

        elif choice == "4":
            delete_file()

        elif choice == "5":
            read_file_folder()

        elif choice == "6":
            print("Thank you for using File Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
