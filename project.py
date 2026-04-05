# password checker
user_1 = "pritam"
user_2 = "others"
breaker = False
attempt = 0
while breaker == False:
    name = input("Enter your name:-") 
    if name == user_1:
        print("Access granted welcome boss ")
        breaker = True
    elif name == user_2:
        print("Access granted welcome")
        breaker = True
    else :
        attempt = attempt +1
        print("Invalid name")
        if(attempt == 3):
         print("System is locked")
         breaker = True