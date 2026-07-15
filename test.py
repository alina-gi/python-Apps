import os
dic={}

file_path = "myfile.txt"

if os.path.exists(file_path):
    with open(file_path , "r") as f:
        for line in f:
            parts= line.strip().split(":")
            if len(parts)== 2:
                name,number = parts
                dic[name]= number


while True:
    print("""
    1: Add Contact
    2: View Contact
    3: Exit""")
    
    try: 
        user = int(input("Choose: "))
    except ValueError:
        print("Invalid Choice")

    if user == 1:
        name = input("Name: ")
        number = int(input("Number: "))
        dic[name] = number
        print("You've added number sucesfylly \n")
        
        with open(file_path ,"w") as f:
            for name,number in dic.items():
                f.write(name + ":"+ str(number) +"\n")

    
    elif user == 2:
        if not dic:
            print("Empty")
        else:
            for name,number in dic.items():
                print(f"{name} : {number}")

    elif user == 3:
        print("GoodBye")
        break
            

    