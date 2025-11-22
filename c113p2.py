try:
 num1,num2=eval(input("enter two numbers seperated by a coma:  "))
 print(num1/num2)

except ZeroDivisionError:
 print("error! cant divide from zero")

except SyntaxError:
 print("error! seprate numbers from a comma i.e: 1,2")

except:
 print("wrong value!")

else:
 print("no error")

finally:
 print("i am here no matter what")
 
