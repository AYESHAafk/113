valid=False
while not valid:
    try:
     n=int(input("enter a number"))
     while n%2==0:
       print("you will be haunted forever!!!")
     valid=True
    except ValueError:
      print("invalid 😒")
     

    
