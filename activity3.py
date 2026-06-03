print(" Enter marks in 5 subjects:")

markone = int(input())
marktwo = int(input())
markthree = int(input())
markfour = int(input())
markfive = int(input())

total = markone + marktwo + markthree + markfour + markfive
avg = int(total / 5)

validrange = range(0, 101)

if avg not in validrange:
    print("Invalid input.")

elif avg in range(90, 101):
    print("Grade A1")

elif avg in range(80, 90):
    print("Grade A2")

elif avg in range(70, 80):
    print("Grade B1")

elif avg in range(60, 70):
    print("Grade B2")

elif avg in range(50, 60):
    print("Grade C1")

elif avg in range(40, 50):
    print("Grade C2")

elif avg in range(30, 40):
    print("Grade D1")

elif avg in range(20, 30):
    print("Grade D2")

elif avg in range(0, 20):
    print("Grade E")

