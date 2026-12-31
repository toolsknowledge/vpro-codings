"""
    collection of hetrogeneous elements called as tuple
    () / tuple() constructor
    immutable
    positive & negative indexes
"""

# t1 = (10,20,30,40,50)
# for element in t1:
#     print(element)


# subs = ("ML","DL","NLP","GENAI","AGENTICAI")


# t1 = (10,20,30,40,50)
# for index,element in enumerate(t1):
#     print(index,element,sep="--->")


# t1 = (10,20,30,40,50)
# t2 = (100,200,300,400,500,600)
# for element1,element2 in zip(t1,t2):
#     print(element1, element2, sep=" | ")


# t1 = ("m1","m2","m3","m4","m5")
# t2 = ("py","ml","dl","nlp","agenticai")

# t1 = (10,20,30)
# list1 = list(t1)
# print(list1)

# t2 = tuple(list1)
# print(t2)

# t1 = ((10,20),
#       (30,40),
#       (50,60),
#       (70,80),
#       (90,100))
# for inner in t1:
#     for element in inner:
#         print(element)



# t1 = 10,20,30,40,50
# print( type(t1) )           # <class 'tuple'>

# t2 = 100
# print( type(t2) )           # <class 'int'>

# t3 = 100,
# print( type(t3) )           # <class 'tuple'>


# t1 = 10,20,30,40,50
# e1, *list1, e5 = t1
# e2, *list2 = list1
# e3,e4 = list2
# print(e1, e2, e3, e4, e5,sep=" | ")



# t1 = 10,20,30,40,50,10,30
# print( t1.count(10) )
# print( t1.count(100) )
# print( t1.index(30) )
# print( max(t1) )
# min()
# sum()
# len()
# average = sum() / len()



# t1 = 100,200,300,400,500
# print( 300 in t1 )
# print( 3000 not in t1 )
# print( 500 not in t1 )


# x = 200
# y = 100
# y,x=x,y
# print(x,y)


# t1 = 100,200,300,400,500
# print( t1[::2] )
# print( t1[::3] )
# print( t1[::-1] )
# print( t1[::-2] )
# print( t1[::-3] )

# t1 = 100,200,300,400,500
# print( t1[0] )
# print( t1[-4] )
# print( t1[2] )
# print( t1[-2] )
# print( t1[4] )
# print( t1[0:2] )        # 0 - included and 2 - excluded
# print( t1[0:4] )
# print( t1[:3] )         # 0:3
# print( t1[2:] )
# print( t1[:1+1+1])      # 0:3
# print( t1[1:3] )
# print( t1[-2:] )
# print( t1[-4:] )
# print( t1[-5:] )
# print( t1[-5:-2] )


# def calc():
#     return 100+100, 100-100, 100*100, 100/100

# t1 = calc()
# add,sub,mul,div = t1
# print(add,sub,mul,div)


"""
    1st  - Dictionaries
    2 - Sets
    3 - Loops
    4 - Conditions
    5 - Exception Handling
    
"""