#!/usr/bin/python3

import time
 
t = time.localtime(time.time())
localtime = time.asctime(t)
str = "Current Time:" + time.asctime(t)
 
print(str)

while True:
    e ='[Error!]: Enter the right value!'
    u = input(
        "[Choose by the number]\n"
        "1) a + a\n"
        "2) a - a\n"
        "3) a × a\n"
        "4) a ÷ a\n"
        "5) out/end\n"
        "Your choice 😄: "
    )
    
    if u == "1":
        try:
            a = float(input("\nFirst number: "))
            b = float(input("Second number: "))
            
            result = a + b
            print(f"Result: {result:.2f}\n")
            
        except ValueError:
            print(f"{e}\n") 
              
    elif u == "2":
        try:
            a = float(input("\nFirst number: "))
            b = float(input("Second number: "))
            
            result = a - b
            print(f"Result: {result:.2f}\n")
            
        except ValueError:
            print(f"{e}\n")   
            
    elif u == "3":
        try:
            a = int(input("\nFirst number: "))
            b = int(input("Second number: "))
            
            result = a * b
            print(f"Result: {result:.2f}\n")
            
        except ValueError:
            print(f"{e}\n")   
            
    elif u == "4":
        try:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            
            result = a/b
            print(f"Result: {result:.2f}\n")
        except ValueError:
            print(f"{e}\n")   
            
    elif u == "5":
        print("bye²")     
        break 
        
        
    else:
        print(f"{e}")        