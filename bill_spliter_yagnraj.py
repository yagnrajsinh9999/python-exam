


print("Welcome to the Bill Splitter App!\n")

while True:
    NumOfPeople = int(input("Enter number of people: "))
    TotalBill = float(input("Enter total bill amount: "))
    Tip_percent = int(input("Enter tip percentage (0/5/10/15/20): "))
    if NumOfPeople <= 0:
        print("Number of people must be greater than zero. Please try again.\n")
        continue  
    TipAmount = (Tip_percent / 100) * TotalBill
    TotalAmount = TotalBill + TipAmount
    PerPersonAmount = TotalAmount / NumOfPeople

    print(f"\nTotal Bill amount: ₹{TotalBill}")
    print(f"Total Bill(with tip): ₹{TotalAmount}")
    print(f"Amount Per Person: ₹{PerPersonAmount}\n")
     
    y= input("Would you like to calculate another bill? (y/n): ").lower()
    if y != 'y':
        print("Thank you for using the Bill Splitter!")
        break



