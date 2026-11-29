class BankAccount:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self._balance = balance

    def deposit(self, amount):
        if isinstance(amount, (int, float)) and not isinstance(amount, bool) and amount > 0:
            self._balance += amount
            print(f"Deposited: {amount}. New balance: {self._balance}")
        else:
            print("Deposit amount must be a positive number.")

    def withdraw(self, amount):
        if isinstance(amount, (int, float)) and not isinstance(amount, bool) and 0 < amount <= self._balance:
            self._balance -= amount
            print(f"Withdrew: {amount}. New balance: {self._balance}")
            return True
        print("Withdrawal amount must be positive and cannot exceed the available balance.")
        return False

    def transfer(self, other_account, amount):
        if not isinstance(other_account, BankAccount) or other_account == self:
            print("Transfer failed: invalid or same target account.")
            return
        if self.withdraw(amount):
            other_account.deposit(amount)
            print(f"Transferred: {amount} to {other_account.owner}.")

    def get_balance(self):
        return self._balance

    def __str__(self):
        return f"BankAccount(owner={self.owner}, account_number={self.account_number}, balance={self._balance})"

    def __eq__(self, other):
        if isinstance(other, BankAccount):
            return self.account_number == other.account_number
        return False

    def __lt__(self, other):
        if isinstance(other, BankAccount):
            return self._balance < other._balance
        return NotImplemented


class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, interest_rate, balance=0):
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest_amount = self._balance * self.interest_rate
        self.deposit(interest_amount)
        print(f"Added interest: {interest_amount}. New balance: {self._balance}")


class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, credit_limit, balance=0):
        super().__init__(owner, account_number, balance)
        self.credit_limit = credit_limit

    def withdraw(self, amount):
        if isinstance(amount, (int, float)) and not isinstance(amount, bool) and amount > 0:
            if self._balance - amount >= -self.credit_limit:
                self._balance -= amount
                print(f"Withdrew: {amount}. New balance: {self._balance}")
                return True
            print("Withdrawal would exceed credit limit.")
            return False
        print("Withdrawal amount must be a positive number.")
        return False


