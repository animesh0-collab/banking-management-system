import random
from operations import create_account
from operations import deposit
from operations import withdraw
from operations import check_balance
from operations import trans_history


    
        
def main_menu():
    while True:
        print("-----------Welcome to FUEL BANK--------------")
        print("1.Create Account")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Check Balance")
        print("5.Transaction History")
        print("6.Exit")


        choice = input("Enter a number:").strip()

        if choice == "1":
            create_account()
        elif choice =="2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            check_balance()
        elif choice == "5":
           trans_history()
        elif choice == "6":
            print("Thankyou for visiting")
            break
        else:
                print("You have entered an invalid number")


main_menu()

            


