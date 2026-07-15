import os

lst = []
file_path = "my_file.txt"

if os.path.exists(file_path):
    with open(file_path , "r")as f:
        for line in f:
            lst.append(line.strip())

while True:
    os.system("cls")
    print('''1: Add
2: View
3: Remove
4: Exit''')

    try:
        a = int(input("Choose The Number: "))
    except ValueError:
        print("Please enter a valid number (1–4).")
        continue

    if a == 1:
        b = input("Add Your Task: ")
        lst.append(b)

        # Save immediately after removing
        with open(file_path, "w") as f:
            for task in lst:
                f.write(task + "\n")

        input("\nPress Enter to return to menu...")

    elif a == 2:
        if not lst:
            print("No tasks yet.")
        else:
            print("Your Tasks:")
            for i, task in enumerate(lst, start=1):
                print(f"{i}. {task}")
        input("\nPress Enter to return to menu...")

    elif a == 3:
        if not lst:
            print("No tasks to remove.")
        else:
            print("Which task do you want to remove?")
            
            for i, task in enumerate(lst, start=1):
                print(f"{i}: {task}")
            choice =int(input(""))
            if 1 <= choice <=len(lst):
                lst.pop(choice-1)
                print("Removed")
            else:
                print("Invalid choice")

            # Save immediately after removing
            with open(file_path, "w") as f:
                for task in lst:
                    f.write(task + "\n")

        input("\nPress Enter to return to menu...")

    elif a == 4:
        print("Goodbye!")
        break  

    else:
        print("Invalid option")
        input("\nPress Enter to return to menu...")
