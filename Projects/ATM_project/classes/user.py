import json as js
import time as t

class User:
    def __init__(self, name, pin, acc_num, balance):
        self.data = {
            'name' : name,
            'pin' : pin,
            'acc_num' : acc_num,
            'balance' : balance
        }

    def __call__(self):
        return self.data

    def withdraw(self, amount, pin):
        while pin != self.data['pin']:
            pin = input("The Pin is not Correct...\nGive New one or Press enter to Cancel Transaction")
            if pin == "":
                return

        if not (amount > 0 and amount < self.data['balance']):
            try:
                while True:
                    value = input(
                        "The amount is not suffecient...\nGive New one or Press enter to Cancel Transaction"
                    )
                    amount = int(value)
                    break
            except ValueError as er:
                if value == "":
                    return
                print(er)

        self.data['balance'] -= amount
        data = None
        try:
            with open("ATM_project/data/trans.json",'r') as f:
                data = js.load(f)
            data.append({
                "Account_num": self.data["acc_num"],
                "transaction_type": "withdraw",
                "amount": amount,
                "date_and_time": t.strftime("%Y|%m|%d, %H : %M : %S"),
                "balance_after_transaction": self.data["balance"],
            })
            with open("ATM_project/data/trans.json",'w') as f:
                js.dump(data,f,indent=4)
            print(f"""
Amount {amount} has been debited 
from account {self.data['acc_num']} on
{t.strftime("%Y|%m|%d, %H : %M : %S")}
""")
            t.sleep(2)
        except Exception as er:
            print(er)
            input()

    def deposit(self, amount, pin):
        if pin == self.data['pin']:
            if amount > 0 : 
                self.data['balance'] += amount
                data = None
                try:
                    with open("ATM_project/data/trans.json",'r') as f:
                        data = js.load(f)
                    data.append({
                        "Account_num": self.data["acc_num"],
                        "transaction_type": "deposit",
                        "amount": amount,
                        "date_and_time": t.strftime("%Y|%m|%d, %H : %M : %S"),
                        "balance_after_transaction": self.data["balance"],
                    })
                    with open("ATM_project/data/trans.json", "w") as f:
                        js.dump(data,f,indent=4)
                    print(f"""
Amount {amount} has been Credited 
from account {self.data['acc_num']} on
{t.strftime("%Y|%m|%d, %H : %M : %S")}
""")    
                    t.sleep(2)
                except Exception as er:
                    print(er)
                    input()
            else:
                raise Exception("Invalid deposit amount...")
        else:
            print("Enter a Correct pin")
            t.sleep(2)

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.data['pin']:
            self.data['pin'] = new_pin
        else:
            raise Exception("Incorrect Pin...   ")
