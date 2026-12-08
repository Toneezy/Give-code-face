#For inputs
Balance = float(input("Please enter your balance: "))
Amount = float(input("Please enter the amount you want to spend: "))

#Checking if amount entered is valid
if Amount <= 0:
    print("error, invalid input entered, please enter new input")
else:
    #Fee Calculations
    if Amount <= 500:
        fee = 2.50
    elif Amount <= 1000:
        fee = 5.00
    else:
        fee = 7.55

    Deducted = Amount + fee

    #Transaction completion process
    if Deducted <= Balance:
        Remaining = Balance - Deducted
        print("Transaction completed successfully!")
        print("fee:", fee)
        print("Total amount spent: ", Deducted)
        print("Remaining balance: ", Remaining)
    else:
        print("Error, insufficient balance (re enter smth more reasonable gng)")