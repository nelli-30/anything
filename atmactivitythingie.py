def atmtransactionStart():
   
    choice = -1

    while choice != 6:
        print("Start ur transacshon")
        print("1. Check balance")
        print("2. withdraw money")
        print("3. deposit money")
        print("4. change pin")
        print("5. pay bills")
        print("6. exit")
        choice = int(input("Enter choice: "))

        match choice:
            case 1:
                print("\nLets see how much money u have...\n")
                balanceChecker()
            case 2:
                print("\nWithdrawal page\n")
                moneyWithdrawy()
            case 3:
                print("\nDeposting page\n")
                depositeMoney()
            case 4:
                print("\nPin change page:33\n")
                pinChanger()
            case 5:
                print("\nLets pay ur bills\n")
                billPayer()
            case 6:
                print("\nExiting program...\n")
            case _:
                print("\nNot in the choices!\n")


balance = 100000000000.75

def balanceChecker():
    print ("here is ur balance:",balance)
    atmtransactionStart()

def moneyWithdrawy():
    withdrawts = int(input("input how much you want to withdraw: "))
    moneynow = balance - withdrawts
    print("you have completed withdrawing the money")
    print("ts is ur current balance:",moneynow)
    atmtransactionStart()

def depositeMoney():
    depositts = int(input("input how much you want to deposit: "))
    moneynowsies = balance + depositts
    print("you have finished depositing the money")
    print("ts is ur current balance:",moneynowsies)
    atmtransactionStart()
                
def pinChanger():
    option = input("your old pass was 1234, are you sure you want to change? y/n: ")
    if option.lower() == "y":
        new_pin = input("Enter your new pin: ")
        con_new_pin = input("Confirm your new pin: ")
        if new_pin == con_new_pin:
            print("you have changed your pin.")
    elif option.lower() == "n":
        print("your pin will stay as 1234")
    atmtransactionStart()

def billPayer():
    choice = -1

    while choice != 6:
        print("Start ur transacshon")
        print("1. pldt")
        print("2. electricity")
        print("3. watir")
        print("4. shopping")
        print("5. back")
        choice = int(input("Enter choice: "))

        match choice:
            case 1:
                print("\npay pldt\n")
                pldtPayer()
            case 2:
                print("\npaay electricity\n")
                electricityPayer()
            case 3:
                print("\npay watir\n")
                waterPayer()
            case 4:
                print("\npay shopping fees\n")
                shoppeePayer()
            case 5:
                print("\nExiting program...\n")
                atmtransactionStart()
            case _:
                print("\nNot in the choices!\n")

def pldtPayer():
    pldtmoney = int(input("input how much you want to pay to pldt: "))
    moneynow = balance - pldtmoney
    print("you have completed withdrawing the money")
    print("ts is ur current balance:",moneynow)
    billPayer()


def electricityPayer():
    tsmoney = int(input("input how much you want to pay for electricity: "))
    moneynow = balance - tsmoney
    print("you have completed withdrawing the money")
    print("ts is ur current balance:",moneynow)
    billPayer()

def waterPayer():
    tsmoney = int(input("input how much you want to pay for water: "))
    moneynow = balance - tsmoney
    print("you have completed withdrawing the money")
    print("ts is ur current balance:",moneynow)
    billPayer()

def shoppeePayer():
    tsmoney = int(input("input how much you want to pay for shopping: "))
    moneynow = balance - tsmoney
    print("you have completed withdrawing the money")
    print("ts is ur current balance:",moneynow)
    billPayer()





atmtransactionStart()
