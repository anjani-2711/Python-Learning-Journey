print("Enter Marks : ")
Marks = int(input())

if(Marks > 90 and Marks < 100):
    print("Grade A")
elif(Marks > 65 or Marks < 35 ):
    print("Grade B")
else:
    print("Grade C")
