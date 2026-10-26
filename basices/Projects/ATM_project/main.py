from classes.ATM import ATM
import os 
import time 

def cl_scr():
    os.system('cls' if os.name == 'nt' else 'clear')

cl_scr()
print(fr"""
===================================================================================================
                              WELCOME TO ATM MANAGEMENT SYSTEM
===================================================================================================
""")
time.sleep(2)

atm = ATM()
while True:
    cl_scr()
    print(f"""
===================================================================================================
----------------------------------->ATM Management System<-----------------------||Press Q for exit

-->  1. Login 
-->  2. Register  

===================================================================================================
""")
    try :
        value = input("Enter Your Choice : ")
        choice = int(value)

        if choice == 1:
            try:
                atm.login(
                    input("\nEnter Your Email : "),
                    input("Enter Your Password : ")
                )
            except Exception as er:
                print(er)
                input()

        elif choice == 2 :
            try:
                name = input("\nEnter Your Name : ")
                number = input("Enter Your Phone Number : ")
                email = input("Enter Your E-mail : ")
                password = input("Enter Your Password : ")
                while True:
                    pin = input("Enter Your Pin : ")
                    if len(pin) == 4 and pin.isnumeric():
                        break
                    print("Not a valid 4 number Pin ")

                atm.register(name,number,email,password,pin)
                
            except Exception as er:
                print(er)
                input
        else:
            cl_scr()
            print(f"""
===================================================================================================
-----> {choice} is not a Valid input...
       Please Enter a Valid Choice...
===================================================================================================
""")
            time.sleep(2)
            continue

    except ValueError as er :
        if value in "qQ":
            for i in range(3,0,-1):
                cl_scr()
                print(f"""
===================================================================================================
Closing System in {i}
===================================================================================================
""")
                time.sleep(0.6)
            break
    except Exception as er : 
        print(er)
        input()
cl_scr()
