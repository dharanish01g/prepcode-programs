class Bank:
    def __init__(self, name, balance, phone_number):
        self.name = name
        self.balance = balance
        self.phone_number = phone_number
    
    def percentage(self):
        print(f"Yearly Percent: {self.balance * 5/100}")
    
    def loan(self):
        eligible = False
        if self.balance > 10000:
            eligible = True
        print(f"Loan Eligible: {eligible}")

u1 = Bank("Arun", 999, 1234567890)
u1.percentage()
u1.loan()