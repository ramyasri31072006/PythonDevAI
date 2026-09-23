from BankAccount import *

def main():
    print("Bank Name:", BankAccount.bank_name)

    H1 = BankAccount("Ravi Kumar", "Savings", 5000, 3107)
    H2 = BankAccount("Anitha Sharma", "Current", 20000, 7429)

    print("Total Accounts:", BankAccount.get_total_accounts())

    print(H1)
    print(H2)

    H1.deposit(2000)
    H1.withdraw(1500, 3107)
    H1.add_annual_interest()

    print("H1 Balance:", H1.balance)

    H2.change_pin(7429, 1234)
    H2.withdraw(1000, 1234)

    try:
        H2.withdraw(1500, 3107)
    except ValueError as e:
        print("Blocked:", e)

    try:
        H2.withdraw(25000, 1234)
    except ValueError as e:
        print("Blocked:", e)

    try:
        H2.deposit(-500)
    except ValueError as e:
        print("Blocked:", e)

   
    try:
        H2.balance = 99999
    except AttributeError as e:
        print("Blocked:", e)

    print(H1)
    print(H2)


if __name__ == "__main__":
    main()