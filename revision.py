"""
    functions
    *********
        business logic
            (or)
        set of "statements" called as "function"

        "reuse" the business logic

        1) function definition
                "def" is the keyword, used to define the functions
                "pass" is the keyword, used to define the empty function
        2) function calling
"""

# Examle - 1
# def greet():
#     print("welcome to greet function !!!")

# greet()
# greet()
# greet()
# greet()
# greet()


# Example - 2
# def addition():
#     num1 = 200
#     num2 = 100
#     res = num1 + num2
#     print(f"Addition : {res}")
    
# addition()

# Subtraction
# Multiplication
# Division
# Square of a num
# Cube of a num
# power of a number

# Example - 3
# def addition(num1,num2):
#     res = num1 + num2
#     print(f"Addition : {res}")

# addition(200,100)

# Example - 4
# def addition():
#     num1 = 200
#     num2 = 100
#     res = num1 + num2
#     return res

# x = addition()
# print(f"Addition : {x}")


# Example - 5
# def addition(num1,num2):
#     res = num1 + num2
#     return res

# x = addition(200,100)
# print(f"Addition : {x}")

# no parameters - no return type
# no parameters - with return type
# with parameters - no return type
# with parameters - with return type
# Example - 6
# def login(username,password):
#     if username == "vpro" and password == "vpro@123":
#         return "Login Success !!!"
#     else:
#         return "Login Fail"

# res = login("vpro","vpro@123")
# print(res)

# even / odd number
# prime number / not

# variable - length parameters/arguments
# *
# tuple
# only one 
# last

# def test(*param1):
#     print( sum(param1) )

# test(10,20,30,40,50)
# max()
# min()
# len()
# average


# def test(*param1,*param2):
# SyntaxError

# def test(*param1,param2):
#     pass

# test(10,20)     # TypeError:
    
# param1 & param2 - normal / positional parameters
# param3 - variable-length parameter / tuple parameter
# def test(param1, param2, *param3):
#     print( param1, param2, param3 )

# test(10,20,30,40,50)


# def test(**param1):
#     print(param1)

# test(name="std1",age=20,marks=90)


# def test(**param1, **param2):
#     pass
# # SyntaxError


# def test(**param1,param2,param3):
#     pass

# param1,param2 - normal/positional
# param3 - tuple(variable-length)
# param4 - dict(keyword-length parameter)
# def test(param1,param2,*param3,**param4):
#     print(param1, param2, param3, param4)

# test(10,20,30,40,50,name="std1",age=20,marks=90)
# test()
# test(10)
# test(10,20)

"""
            variable-length                         keyword-length
    1) *                                        **
    2) tuple                                    dictionary
    3) always last                              always last
        (positional + variable-length)          (positional + keyword length)
                                                (positional + variable-length + keyword-length)
"""
# default parameters
def addition(num1=200,num2=100):
    print(num1, num2)

addition()
addition(2,1)
addition(num2=1000)
addition("Hello")