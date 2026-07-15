import os
dic = {}

file_path= "myfile.txt"

if os.path.exists(file_path):
    with open(file_path ,"r") as f:
        for line in f:
            parts = line.strip().split(":")
            if len(parts) == 2:
                name,number = parts
                dic[name] = number


while True:
    #os.system("cls")
    print('''Phonebook App
1: Add Contact
2: View Contacts
3: Search Contact1
4: Remove Contact
5: Exit
''')
    try:
        user= int(input("Chose an option"))
    except ValueError:
        print("Please enter a valid number (1–5).")
        continue

    if user == 1:
        print("Add Contact Name: ")
        name = input("")    
        number = int(input("Write the number"))
        dic[name] = number
        print("You've added number succesfully \n") 
        input("Press enter to go back the main menu ")

    elif user == 2:
        if not dic:
            print("Empty")
        else:
            for name, number in dic.items():
                print(name, ":", number)
        input("Press enter to go back the main menu ")

    elif user == 3:
        search= input("Enter the name to search: ")

        if search in dic:

            print(search , ":" , dic[search], "\n")

            input("Press enter to go back the main menu ")

        else:
            print ("contact not found")
    elif user == 4:
        for name, number in dic.items():
            print(name, ":", number)

        remove = input("Which name you want to remmove?")

        if remove in dic:
            dic.pop(remove)
            print("Removed successfully")
        else:
            print("Contact not found")

        input("Press enter to go back the main menu ")
    elif user == 5:
        print("GoodBye")
        break 
     # Save immediately after removing
    with open(file_path, "w") as f:  
        for name, number in dic.items():
            f.write(name + ":" + str(number) + "\n")

                 



