import json as js
import time as t 
from classes.user import User
import os

def cl_scr():
    os.system('cls' if os.name=="nt" else 'clear')

class ATM:
    __instance = None

    def __new__(cls, *args, **kwargs):
        if ATM.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    def __load_data(self):
        try:
            with open("ATM_project/data/accounts.json", 'r') as f :
                return js.load(f)
        except FileNotFoundError:
            print("unable to connect data file")
            return []
        except Exception as er:
            print(er)
            return []

    def __save_data(self,data):
        try:
            with open("ATM_project/data/accounts.json", 'w') as f :
                js.dump(data,f,indent=4)
        except FileNotFoundError:
            print("unable to connect data file")
            return []
        except Exception as er:
            print(er)
            return []

    def __acc_num_generator(self):
        try:
            if temp_id := self.data[-1]['acc_num'] :
                return temp_id + 1 
        except IndexError :
            return 1001

    def register(self, name, phone_number, email, password, pin):
        self.data = self.__load_data()
        new_user = {
            "name": name,
            "phone_number": phone_number,
            "email": email,
            "password": password,
            "pin": pin,
            "acc_num": self.__acc_num_generator(),
            "balance": 0,
            "reg_time": t.strftime("%Y|%m|%d, %H : %M : %S"),
        }
        self.data.append(new_user)
        self.__save_data(self.data)
        print(f"""
===================================================================================================
Acccount Created Succesfully
Your account number is : {new_user['acc_num']}
===================================================================================================
""")
        t.sleep(3)




    def login(self, email, password):
        self.data = self.__load_data()
        for user in self.data:
            if user['email'] == email and user['password'] == password:
                client = User(user['name'],user['pin'],user['acc_num'],user['balance'])
                while True:
                    cl_scr()
                    print(f"""
===================================================================================================
---------------------->ATM Management System | User Interface<-------------------||Press Q for exit

++++++++++++++|User Details|++++++++++++++
+       Name        : {user['name']}     
+  Account Number   : {user['acc_num']}  
+  Current Balance  : {user['balance']}  
++++++++++++++++++++++++++++++++++++++++++

--->  1. Withdraw Amount
--->  2. Deposit Amount
--->  3. Change Pin 
===================================================================================================
""")
                    try :
                        value = input("Enter Your Choice : ")
                        choice = int(value)

                        if choice == 1:
                            while True:
                                try:
                                    amount = int(input(f"Enter The Amount You want to withdraw : "))
                                    pin = input(f"Enter The pin : ")
                                    client.withdraw(amount,pin)
                                    
                                    user |= client()
                                    self.__save_data(self.data)
                                    cl_scr()
                                    break
                                except Exception as er:
                                    print(er)
                                    input()
                        elif choice == 2 :
                            while True:
                                try:
                                    amount = int(input("Enter the Amount You Want To Deposit : "))
                                    pin = input(f"Enter The pin : ")
                                    client.deposit(amount,pin)
                                    
                                    user |= client()
                                    self.__save_data(self.data)
                                    cl_scr()
                                    break
                                except Exception as er:
                                    print(er)
                                    input()

                        elif choice == 3 :
                            while True:
                                try:
                                    old_pin = input("Enter The Old Pin : ")
                                    new_pin = input("Enter The New Pin : ")
                                    if old_pin.isnumeric() and new_pin.isnumeric():
                                        client.change_pin(old_pin,new_pin)
                                    print(f"""
account {user['acc_num']} Pin Updated at 
{t.strftime("%Y|%m|%d, %H : %M : %S")}
""")                                
                                    t.sleep(2)
                                    user |= client()
                                    self.__save_data(self.data)
                                    cl_scr()
                                    break

                                except Exception as er :
                                    print(er)
                                    input()
                        else:
                            cl_scr()
                            print(f"""
===================================================================================================
-----> {choice} is not a Valid input...
    Please Enter a Valid Choice...
===================================================================================================
""")
                            t.sleep(2)
                            continue

                    except ValueError as er :
                        if value in "qQ":
                            cl_scr()
                            break
                    except Exception as er : 
                        print(er)
                        input()
                break
        else:
            print("""
===================================================================================================
Invalid Email Try again...
===================================================================================================
""")
        t.sleep(2)
        self.__save_data(self.data)
