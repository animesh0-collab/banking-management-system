import random

accounts={

}

def create_account():
    while True:

        namee =input("Enter the account holder's name:").strip()
           
        if not namee.replace(" ","").isalpha():
            print("Enter a valid username")
            continue
        break
    while True:
        initial_amt = input("Enter initial deposit:")
        if not initial_amt.isdigit():
            print("Enter a valid amount")
            continue
        else:
            initial_amt = int(initial_amt)
            break 
    acc_num = random.randint(1000, 9999)
    while acc_num in accounts:
        acc_num = random.randint(1000, 9999)
    accounts[acc_num] = {
        "name": namee,
        "balance": initial_amt,
        "history": [f"Account created with initial deposit of ₹{initial_amt}"]
    }

    print(f"\nAccount created successfully!")
    print(f"Account Number: {acc_num}")
    print(f"Account Holder: {namee}")
    print(f"Current Balance: ₹{initial_amt}")
    
    