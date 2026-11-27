import calculator2 
import sys
user_input = sys.argv[1]
number1 = sys.argv[2]
number2 = sys.argv[3]
print(f"user input is :",user_input)
if user_input=="add" :
    print(f"addition value is ",calculator2.addition(number1,number2))
elif user_input=="sub" :
    print(f"subtraction value is ",calculator2.subtraction(number1,number2))      
elif user_input=="mul" :
    print(f"multiplication value is ",calculator2.multi(number1,number2))
else:
    print(f"division value is ",calculator2.division(number1,number2))