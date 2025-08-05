#method of try of try catch with many exception
# try:
#    a=int(input("enter the number1:"))
#    b=int(input("enter the number2:"))

#    result=a/b 
#    print(result)

# except ZeroDivisionError as e:
#  print(e)
#  print("you have divide by zero") 
#  a=int(input("enter the number1:"))
#  b=int(input("enter the number2:"))   
#  result=a/b 
#  print(result)

# except ValueError as e:
#  print(e)
#  print("you have entered the character")
#  a=int(input("enter the number1:"))
#  b=int(input("enter the number2:"))   
#  result=a/b 
#  print(result)

#method3 Custom Exception with single Exception handler

# try:
#     age=int(input("enter the age"))
#     if age<0:
#         raise Exception("you have entered negative value in age")
#     elif age==0:
#         raise Exception("you have entered zero ") 
#     print("my age is",age)

# except Exception as e:
#     print(e)
#     print("invalid age")
    
