# list
# collection of "hetrogeneous" elements called as "list"
# [] / list() constructor
# mutable
# supports both "positive" & "negative" indexes
# Example - 21
# list1 = [10,20,30,40,50]
# print( list1[0] )
# print( list1[-1] )
# print( list1[::2] )
# print( list1[::3] )
# print( list1[::-1] )
# print( list1[::-2] )
# print( list1[::-3] )
# print( list1[0:2] )
# print( list1[3:] )
# print( list1[-3:] )

# Example - 22
# list2 = [1,10,100,1000,10000]
# list2[0] = 2
# print(list2)            # [2, 10, 100, 1000, 10000]


# Example - 23
# list3 = [10,50,20,40,30]
# print( max(list3) )
# print( min(list3) )
# print( len(list3) )
# print( sum(list3) )
# print( sum(list3) / len(list3) )
# x = sorted(list3)   # sorted() function called as "immutable" function
# print(x)            # [10, 20, 30, 40, 50]
# print(list3)        # [10, 50, 20, 40, 30]


# Example - 24
# list4 = [1,5,2,4,3]
# list4.sort()            # sort() function is the mutable function
# print(list4)            # [1, 2, 3, 4, 5]

"""
    differences between sorted() and sort()
        sorted()                    sort()
    1) immutable                   mutable
    2) global                      related to lists
"""

# tuple
# collection of "hetrogeneous" elements called as "tuple"
# () / tuple() constructor
# immutable
# supports both "positive" & "negative" indexes

# Example - 25
# t1 = (10,20,30,40,50)
# print(t1[0])
# Repeat all operation like Example-21

# Example - 26
# t2 = (10,20,30,40,50)
# t2[0] = 100         # TypeError


# Example - 27
# t3 = (10,50,20,40,30)
# max(), min(), len(), sum(), avg, sorted()

# Example - 28
# import sys
# list1 = [10,20,30,40,50]
# tuple1 = (10,20,30,40,50)
# print(sys.getsizeof(list1))     # 104
# print(sys.getsizeof(tuple1))    # 80


"""
    differences between list & tuple

        list                            tuple
    collection of hetrogeneous          ""
    elements

    [] / list() constructor             () / tuple() constructor

    mutable                             immutable

    supports both positive/             ""
    negative indexes

    ocupies more memory compared        ocupies less memory compared to lists
    to tuple
"""

"""
    dictionaries
    ************
        representing data in the form of a key & value pairs
        {} / dict() constructor
        keys are immutable
        values are mutable
"""
# Example - 29
# d1 = {
#     "frontend" : "ReactJS",
#     "backend" : "FastAPI",
#     "database" : "MongoDB"
# }
# print( d1.keys() )
# print( d1.values() )
# print( d1.items() )
# print( d1["frontend"] )
# FastAPI
# MongoDB


# Set
# Set never allows duplicates
# Set never allows indexes
# {} / set() constructor
# unordered
# Example - 30
s1 = {1,1,2,3}
print(s1)

s2 = {1,True,1.0}
print(s2)

s3 = {"VPro","VPro","vpro"}
print(s3)

s4 = {}
print(type(s4))     # <class 'dict'>

s5 = set()
print(type(s5))     # <class 'set'>


# Example - 31
# None
# Empty / Blank Value
emp = None
print(emp)


