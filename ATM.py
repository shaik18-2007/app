bal=5000
print("Welcome to ATM \n 1.check bal\n 2.diposit\n 3.withdraw\n 4.PIN_GEN\n")
  
try:
    pin = int(input("set your pin:"))
    if len(str(pin)) ==4:
        print("pin set successfully")     
    else:
        print("pin must be 4 numbers!")
except ValueError:
    print("Invalid pin. Enter only numbers.")  
a=int(input("Enter your choice:"))
if a==1:
    n=int(input("enter the pin:")) 
    if n==pin:
        print(bal)
    else:                         
        print("Incorrect pin.") 
elif a==2:
    n=int(input("Enter your pin:"))
    if n==pin:
       b=int(input("Enter the amount to deposit:"))
       bal =bal+ b
       print(bal)
    else:
       print("Invalid pin. Try again")
elif a==3:
    n=int(input("Enter your pin:"))
    if n==pin:
        b=int(input("Enter the amount to withdraw:"))
        bal =bal- b 
        print(bal)
        if b>>bal:
            print("Insufficiant balance!")
        else:
           print(bal)
    else:
        print("Invalid pin. Try again!")    

      







