from pathlib import Path


def createfile():
    try:
        name = input("Enter the name of the file: ")
        path = Path(name)

        if not path.exists():
            with open(path, "w") as fs:
                data = input("Enter the data to write in the file: ")
                fs.write(data)
            print("File created successfully")
        else:
            print("File already exists")

    except Exception as err:
        print(f"An error occurred: {err}")


def readfile():
    try:
        name = input("Enter the file name to read: ")
        path = Path(name)

        if path.exists():
            with open(path, "r") as fs:
                content = fs.read()
                print("\nFile Content:")
                print(content)
        else:
            print("No such file exists")

    except Exception as err:
        print(f"An error occurred: {err}")


def updatefile():
    try:
        name = input("Enter the file name to update: ")
        path = Path(name)

        if not path.exists():
            print("No such file exists")
            return

        print("\nOperations you can perform:")
        print("1. Rename the file")
        print("2. Append data to the file")
        print("3. Overwrite the file")

        choice = int(input("Enter your option: "))

        if choice == 1:
            newName = input("Enter the new file name: ")
            new_path = Path(newName)

            if not new_path.exists():
                path.rename(new_path)
                print("File renamed successfully")
            else:
                print("A file with this name already exists")

        elif choice == 2:
            with open(path, "a") as fs:
                data = input("Enter the data to append: ")
                fs.write("\n" + data)
            print("Data appended successfully")

        elif choice == 3:
            with open(path, "w") as fs:
                data = input("Enter the data to overwrite: ")
                fs.write(data)
            print("File overwritten successfully")

        else:
            print("Invalid choice")

    except Exception as err:
        print(f"An error occurred: {err}")


def deletefile():
    try:
        name = input("Enter the file name to delete: ")
        path = Path(name)

        if path.exists():
            path.unlink()
            print("File deleted successfully")
        else:
            print("No such file exists")

    except Exception as err:
        print(f"An error occurred: {err}")


print("1. Create File")
print("2. Read File")
print("3. Update File")
print("4. Delete File")

try:
    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        createfile()
    elif choice == 2:
        readfile()
    elif choice == 3:
        updatefile()
    elif choice == 4:
        deletefile()
    else:
        print("Invalid choice")

except ValueError:
    print("Please enter a valid number.")