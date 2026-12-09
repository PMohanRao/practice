class account:
    def __init__(self,balance,name):
        self.balance=balance
        self.name=name
        print("account holder: ",self.name)
        print("intial balance: ",self.balance)
        print("\n")
    def deposit(self,amount):
        self.balance=self.balance+amount
        print("deposite",amount)
        print("current balance: ",self.balance)
        print("deposit successfully\n")
    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance=self.balance-amount 
            print("deposite",amount)
            print("current balance: ",self.balance)
            print("withdraw succesfully\n")
        else:
            print("insufficiant balance")
    def display(self):
        print("account holder: ",self.name)
        print("remaining balance",self.balance)
a1=account(1000,"mohan")
a1.deposit(1000)
a1.withdraw(500)
a1.display()

    

