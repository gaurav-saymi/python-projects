# creating an atm simulator

def atm_session(): 
    current_balance = 50000
    valid_inputs = [1, 2, 3, 4]
    valid_dispense_bills = [10,20,50,100,500]

    while True:
        try:
            print("What would you like to do?")
            print("1. Withdraw")
            print("2. Deposit")
            print("3. Check balance")
            print("4. Exit")
            
            user_input = int(input("Enter your option (1, 2, 3, 4): ")) 

            if user_input not in valid_inputs:
                print("Please enter a valid option")
                continue
            
            if user_input == 1:
                print("Current balance: ", current_balance)
                withdraw_input = int(input("How much would you like to withdraw? "))
                bills = int(input("What bills would you like the amount in? (10,20,50,100,500) "))
                print()

                if withdraw_input > current_balance:
                    print("Current balance is not enough")
                if withdraw_input <= current_balance and bills in valid_dispense_bills:
                    print("Withrdraw amount: ", withdraw_input)
                    print("Current balance: ", current_balance - withdraw_input)
                    current_balance -= withdraw_input
                    print()
                  
                else:
                    print(f"Withdraw amount has to be higher than {valid_dispense_bills[0]}")
                    print()

            if user_input == 2:
                print("Current balance: ", current_balance)
                deposit_amount = int(input("Enter deposit amount: "))
                print("Deposited amount ", deposit_amount)
                current_balance += deposit_amount
                print("Current balance: ", current_balance)
                print()

            if user_input == 3:
                print("Your current balance is: ", current_balance)
                print()

            if user_input == 4:
                print()
                print("Thank you for using our ATM.")
                break
            
        except Exception as e:
            print(f"Other Errors: {e}")

atm_session()