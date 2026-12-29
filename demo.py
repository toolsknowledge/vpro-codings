# x = lambda num1:num1*num1
# res = x(2)
# print(res)

# cube of a num

# add = lambda num1,num2: num1 + num2
# res = add(200,100)
# print(res)

# add - 3 numbers
# sub - 2 numbers
# mul - 2 numbers
# div - 2 numbers


# max = lambda a,b: a if a>b else b
# res = max(200,100)
# print(res)


# large (among 3)
# even / odd number

def test(num1,num2):
    return num1+num2, num1-num2, num1*num2, num1/num2

t1 = test(200,100)
add,sub,mul,div = t1
print(add,sub,mul,div)


