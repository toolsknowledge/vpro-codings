"""
    tuples
    ******
        collection of hetrogeneous and indexed elements called as tuple
        immutable
        () / tuple() constructor
        supports both positive/negative indexes
"""
# Example - 1 (unpacking)
# t1 = (10,20,30,40,50)
# e1,e2,e3,e4,e5 = t1
# print(e1,e2,e3,e4,e5,sep=" | ")


# # Example - 2
# t1 = (100,200,300,400,500)
# e1, *list1, e5 = t1

# # list1 = [200,300,400]
# e2, *list2 = list1

# # list2 = [300,400]
# e3,e4 = list2
# print(e1,e2,e3,e4,e5,sep=" | ")

# Example - 3
# import sys
# list1 = [10,20,30,40,50]
# t1 = (10,20,30,40,50)
# print(sys.getsizeof(list1))
# print(sys.getsizeof(t1))

# Example - 4
# t1 = 10,20,30,40,50
# print(type(t1))

# t2 = 10
# print(type(t2))

# t3 = 100,
# print(type(t3))


# Example - 5
# t1 = 10,20,30,40,50,10,30
# print(t1.count(10))
# print(t1.count(60))
# print(t1.index(30))
# print(max(t1))
# min()
# len()
# sum()
# average = sum() / len()


# Example - 6
# t1 = 10,50,20,40,30
# sorted()


# Example-7
# t1 = 100,200,300,400,500
# search 300 with "in" operator
# search 3000 with "not in"
# search 500 with "not in"


# Example-8
# t1 = 100,200,300,400,500
# 100,300,500               ::2
# 100,400                   ::3
# 500,400,300,200,100       ::-1
# 500,300,100               ::-2
# 500,200                   ::-3


# Example-9
# t1 = 100,200,300,400,500
# 100 with positive
# 200 with negative 
# 300 with positive
# 400 with negative
# 500 with positive
# print(t1[0:2])    # 0 - included and 2 - excluded
# print(t1[0:4])
# print(t1[:3])       # 0:3   
# print(t1[2:])
# print(t1[:1+1+1])   # 0:3
# print(t1[1:3])
# print(t1[-2:])
# print(t1[-4:])
# print(t1[-5:])
# print(t1[-5:-2])

# Example - 10
# t1 = 10,20,30,40,50
# list1 = list(t1)
# print(list1)

# t2 = tuple(list1)
# print(t2)


# Example - 11 (Swaping)
# x = 200
# y = 100
# y,x = x,y
# print(x,y)


# Example - 12
def calc():
    return 100+100, 100-100, 100*100,100/100
add,sub,mul,div = calc()
print(add,sub,mul,div)
