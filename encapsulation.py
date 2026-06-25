# Encapsulation --> hide details
# access modifier: 1. Public, Protected, Private

class Bank:
    def __init__(self, holder_name, initial_deposit) -> None:
        self.holder_name = holder_name # public attribute
        # self.blance = initial_deposit
        self._branch = 'banani' # protected variable or attribute
        self.__balance = initial_deposit # private attribute
    
    def deposit(self, amount):
        self.__balance += amount
    
    def get_balance(self):
        return self.__balance
    
    def withdraw(self, amout):
        if amout < self.__balance:
            self.__balance = self.__balance - amout
            return amout
        else:
            return 'Not Enough Blance'

rafsun = Bank('Choto Bhai', 1000)

print(rafsun.holder_name)
rafsun.holder_name = 'boro bhai'
rafsun.deposit(45000)
print(rafsun.get_balance())
print(rafsun.holder_name)
print(rafsun._branch)

# print(dir(rafsun))
print(rafsun._Bank__balance)