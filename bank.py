


balance =0.0

transactions =[]
def deposit(amount):
    global balance
    balance += amount
    transactions.append(f'Deposited {amount}/-')
    print(f'{amount} deposited successfully\n')

def withdraw(amount):
    global balance
    
    if amount > balance:
        print('Insufficent Balance')
    else:
        balance = balance - amount
        transactions.append(f'withdraw {amount}')
        print(f'{amount} withdraw successfully\n')

def checkBalance():
    print(f'current Balance: {balance}\n')

def transactionsHistory():
    if not transactions:
        print('No transactions yet. \n')
    else:
        print('----- transaction History---')
        for t in transactions:
            print('-',t)
        deposit = sum(1 for t in transactions if 'Deposited' in t)
        withdraw = sum(1 for t in transactions if 'withdraw' in t)
        
        print(f'\n Total deposits:{deposit}')
        print(f'\n Total withdraws:{withdraw}')
        
    

def menu():
    while True:
        print("-------bank------")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. check balance")
        print("4. View Transaction History")
        print("5. Exit")
        
        choice = input('Enter your Choice:')
        
        if choice == '1':
            amount = float(input('Enter your amount to deposit:'))
            deposit(amount)
        elif choice == '2':
            amount = float(input('Enter your amount to withdraw:'))
            withdraw(amount)
        elif choice =='3':
            checkBalance()
        elif choice == '4':
            transactionsHistory()
        elif choice == '5':
            print('Thank you for using bank')
            break
        else:
            print('Invalid Choice')
            
menu()