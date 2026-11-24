import json
import random
import string
from pathlib import Path
import numpy as np

class BankAccount:
    data = []
    database = r"C:\Users\himan\OneDrive\Desktop\self_practice\BankManagement\data.json"

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("path does not exist")

    except Exception as e:
        print(f"an exception as occured as {type(e).__name__} : {e}")


    @staticmethod
    def __accountnumber():
        a = random.choices(string.digits, k = 12)
        return str("".join(a))


    @classmethod
    def __update(cls):
        with open(BankAccount.database,"w") as fs:
            fs.write(json.dumps(BankAccount.data))


    def createaccount(self):
        try:
            info = {
                "name" : input("enter your name : ") ,
                "age" : int(input("enter your age : ")),
                "email_id" : input("enter your email id : "),
                "phone_number" : int(input("enter your phone number :")),
                "pin" : int(input("enter a 4 digit pin : ")),
                "account_number" : BankAccount.__accountnumber(),
                "balance" : 0
        }
        except Exception as e:
            print(f"an exception as occured as {type(e).__name__} : {e}")

        else: 
            if info["age"] <18:
                print("account cannot be craeted as age is less than 18")

            else:
                while len(str(info["pin"])) != 4:
                    print("your pin is less than 4 digit")
                    info["pin"] = int(input("renter your 4 digit pin :"))
                
                print("Your account is successfully created ")
                print('Your account details are')

                for i in info:
                    print(f"{i} : {info[i]}")

                BankAccount.data.append(info)
                BankAccount.__update()


    def check(self):
        accountno = input('Enter your account number : ')
        for i in self.data:
            if i["account_number"] == accountno:
                break
        else:
            print(f'account number {accountno} is incorrect')
            return

        pinn = int(input('Enter your pin : '))
        if pinn != i['pin']:
            print('PIN is incorrect')
            return
        return i


    def update(self):
        i = BankAccount.check(self)
        if i == None:
            return
        
        print('press 1 for name update\npress 2 for age update\npress 3 for email id update' \
        '\npress 4  for phone number update \npress 5 for pin update')

        a = int(input('Enter your choice : '))
        if a == 1:
            name = input("Enter your updated name : ")
            i['name'] = name
            BankAccount.__update()
            print('Your new updated details are : ')
            for ii in i:
                print(f'{ii} : {i[ii]}')           

        elif a == 2:
            age = int(input('Enter your updated age : '))
            if age < 18:
                print('age cannot be updated as updated age is less than 18 ')
                return
            i['age'] = age
            BankAccount.__update()
            print('Your new updated details are : ')
            for ii in i:
                print(f'{ii} : {i[ii]}') 

        elif a == 3:
            email_id = input('Enter your updated e-mail id : ')
            i['email_id'] = email_id
            BankAccount.__update()
            print('Your new updated details are : ')
            for ii in i:
                print(f'{ii} : {i[ii]}') 

        elif a == 4:
            phone = int(input('Enter your updated phone number : '))
            i['phone_number'] = phone
            BankAccount.__update()
            print('Your new updated details are : ')
            for ii in i:
                print(f'{ii} : {i[ii]}') 

        elif a == 5:
            pin = int(input('Enter your new four digit PIN : '))
            if len(str(pin)) != 4:
                print("PIN cannot be updated as new PIN entered is not of 4 digit")
                return
            i['pin'] = pin
            BankAccount.__update()
            print('Your new updated details are : ')
            for ii in i:
                print(f'{ii} : {i[ii]}') 


    def deposit(self):
        i = BankAccount.check(self)
        if i == None:
            return
        
        credit = int(input('Enter amount of money you want to deposit : '))
        if credit < 0:
            print('Depositing money cannot be negative')
            return
        i['balance'] += credit
        BankAccount.__update()


    def withdraw(self):
        i = BankAccount.check(self)
        if i == None:
            return

        debit = int(input('Enter amount of money you want to withdraw : '))

        if i['balance'] < debit:
            print(f'Balance is insufficient')
        else :
            i['balance'] -= debit
            BankAccount.__update()


    def details(self):
        i = BankAccount.check(self)
        if i == None:
            return

        for ii in i:
            print(f'{ii} : {i[ii]}')


    def delete(self):
        i = BankAccount.check(self)
        if i == None:
            return
        
        if i['balance'] == 0:
            self.data.remove(i)
            BankAccount.__update()
            print('Your account is successfully deleted')

        else:
            print("Account cannot be deleted as balance is not zero")



while True:
    user = BankAccount()

    print("press 1 for create an account")
    print("press 2 for deposit account ")
    print("press 3 for withdraw ")
    print("press 4 for details")
    print("press 5 for update details")
    print("press 6 for delete the account")
    a = int(input("enter the chioce : "))
    while a<1 or a>6:
        print('Choice should be between 1 to 6 (1 and 6 included)')
        a = int(input("enter the chioce : "))

    else:
        if a == 1:
            user.createaccount()

        elif a == 2:
            user.deposit()

        elif a == 3:
            user.withdraw()

        elif a == 4:
            user.details()

        elif a == 5:
            user.update()

        else:
            user.delete()