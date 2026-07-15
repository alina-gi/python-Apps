

nums = list(map(int,input("Enter numbers separated by spaces").split()))
Even=[]
Odd=[]

for i in nums:
    if i % 2 == 0:
        Even.append( i)
    else:
        Odd.append(i)

print("Even numbers:", Even)
print("Odd numbers:", Odd)
print("Total Even:", len(Even))
print("Total Odd:", len(Odd)) 



nums = list(map(int, input("Enter Marks separated by spaces: ").split()))
total = sum(nums)
length = len(nums)
ave = total/length

def caculate_grade(ave):
    if ave >= 90 and ave <= 100:
        print("Your Grade is : A+")
    elif ave >= 80 and ave < 90:
        print("Your Grade is : A")
    elif ave >= 70 and ave < 80:
        print("Your Grade is : B")
    elif ave >= 60 and ave < 70:
        print("Your Grade is : C")
    else:
        print("Your Grade is : F")



print("Your numbers is:",str(nums))
print("Total Marks :", total )
print("Average: ", ave)
caculate_grade(ave)

