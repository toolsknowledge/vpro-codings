# Integer
# whole number representing Integer

# Example - 10
# num1 = 200
# num2 = 100
# add = num1 + num2
# print(f"Addition : {add}")
# sub
# mul
# div
# square of a num1
# cube of a num2

# Example - 11
# num1 = 2
# res = num1 ** 3 
# print(f"{num1} power 3: {res}")


# Example - 12
# float - fractional numbers called as float
# x = 0.1
# y = 0.2
# z = x + y   # 0.30000000000000004
# print(z)


# bool
# True & False (True - T Capital) (False - F Capital)
# True - 1 & False - 0
# bool is the child datatype of integer
# Example - 13
# flag = True
# flag1 = False
# res = "Agentic AI" if flag else "FDE"
# print(res)

# res1 = "Agentic AI" if flag1 else "FDE"
# print(res1)


# Example -14
# print(1 + True)
# print(True + True)
# print(True + 1 + False + True)
# print(True / False) # 1/0 # ZeroDivisionError
# print(False/True)   # 0


# Example - 15
# type() is the predefined function, used to know the datatype
# print( type("Hello") )      # <class 'str'>
# print( type(100) )          # <class 'int'>
# print( type(100.12345) )    # <class 'float'>
# print( type(True) )         # <class 'bool'>
# print( isinstance(1,int) )
# print( isinstance(True,int) )

# Example - 16
# sep="" is the tokenizer, used to separate the variables
# sub1 = "gen ai"
# sub2 = "agentic ai"
# print(sub1,sub2,sep=" ➡ ")

# Example - 17
# end=" " is the tokenizer, used to display result side by side
# x = 200
# y = 100
# print(x,end=" ")
# print(y)


# Example - 18
# large number among two numbers
# num1 = 200
# num2 = 100
# res = num1 if num1 > num2 else num2
# print(res)


# Example - 19
# large number among three
# num1 = 100
# num2 = 200
# num3 = 300

# res = num1 if (num1>num2) and (num1>num3) else num2 if (num2>num3) else num3
# print(res)

# Example - 20
num = 12.34567

print( type( float(f"{num:.1f}") ) )

# latest
print(f"{num:.2f}")
print(type( f"{num:.1f}" ))

# another sol
print( format(num,".2f") )
print( type( format(num,".1f")) )

str = "python"
print( str[1:5:2] )   # yh

