# res = list( map(lambda num1:num1*100,[1,2,3,4,5]) )
# print(res)

# [100,200,300,400,500] --- [1,2,3,4,5]

# res = tuple( filter(lambda num1:num1>=30,(10,20,30,40,50)) )
# print(res)

# (1,2,3,4,5) --- even numbers


# from functools import reduce
# res = reduce(lambda num1,num2:num1+num2,(1,2,3,4,5))
# print(res)

# from functools import reduce
# res = reduce(lambda num1,num2:num1+num2,
#              tuple( 
#                  filter(lambda num1:num1<=2,
#                            tuple( 
#                                map(lambda num1:num1/100,[100,200,300,400,500]))) ))
# print(res)

# (1,2,3,4,5)
# (1,2)


# Recurssive
# function calling itself called as Recurssive
# def count(n):
#     if n == 0:
#         return
#     print(n)
#     count(n-1)

# count(5)

# def fibo(n):
#     if n <= 1:
#         return n
#     return fibo(n-1) + fibo(n-2)

# print( fibo(6) )


# def verify_tickets():
#     yield 1
#     yield 2
#     yield 3

# res = verify_tickets()
# print(next(res))
# print(next(res))
# print(next(res))


# def outer():
#     def inner():
#         print("Hello")
#     inner()

# outer()

# Closure
# def outer():
#     x = 10
#     def inner():
#         print(x)
#     inner()

# outer()


def test():
    a = 10
    b = 20
    c = a + b
    print(c)

x = test
x()

