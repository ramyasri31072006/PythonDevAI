class BankAccount:
    bank_name = "State Bank Of India"
    total_accounts = 0
    interest_rate = 4.0
    MIN_BALANCE = 500
    _next_account_number = 1000

    def __init__(self, holder_name, account_type, deposit, pin):
        self.holder_name = holder_name
        self.account_type = account_type

        if deposit < BankAccount.MIN_BALANCE:
            raise ValueError("Initial deposit must be at least 500.")

        self.__balance = deposit
        self.__pin = pin

        self.account_number = BankAccount.generate_account_num()
        BankAccount.total_accounts += 1

    @classmethod
    def generate_account_num(cls):
        cls._next_account_number += 1
        return cls._next_account_number

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.__balance += amount
        return self.__balance

    def withdraw(self, amount, pin):
        if not self.__verify_pin(pin):
            raise ValueError("Incorrect PIN.")

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError("Insufficient funds. Minimum balance of 500 must be maintained.")

        self.__balance -= amount
        return self.__balance

    def __verify_pin(self, pin):
        return pin == self.__pin

    def change_pin(self, old_pin, new_pin):
        if not self.__verify_pin(old_pin):
            raise ValueError("Incorrect old PIN.")

        if not (1000 <= new_pin <= 9999):
            raise ValueError("PIN must be a 4-digit number.")

        self.__pin = new_pin
        print("PIN changed successfully.")

    def add_annual_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        return interest

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @staticmethod
    def is_valid_amount(amount):
        return amount > 0

    def __str__(self):
        return (f"Account[{self.account_number}] "
                f"{self.holder_name} | "
                f"{self.account_type} | "
                f"Balance: {self.__balance:.2f}")