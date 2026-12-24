# List
# collection of hetrogeneous elements called as list
# mutable
# [] / list() constructor
# supports both positive indexes(0) and negative indexes(-1)

# Example - 1
# list1 = [10,20,30,40,50]
# print(list1[0])
# print(list1[-3])
# print(list1[4])
# 20 - neg
# 30 - pos
# 40 - neg

# Example - 2 (unpacking)
# list1 = [10,20,30,40,50]
# e1,e2,e3,e4,e5 = list1
# print(e1,e2,e3,e4,e5)

# Example - 3
# list1 = [10,20,30,40,50]
# e1, *list2, e5 = list1
# e2,e3,e4 = list2    # [20,30,40]
# print(e1,e2,e3,e4,e5)


# emps = ["e101","emp1",1000000]
# e_id,e_name,e_sal = emps
# print(e_id,e_name,e_sal)


# Example-4
# list1 = [10,20,30,40,50]
# e1, *list2, e5 = list1
# print(list2)

# e2, *list3 = list2
# print(list3)        # [30,40]

# e3, *list4 = list3
# print(list4)

# e4 = list4
# print e1 - e5

# Example - 5
# list1 = [10,20,30,10,20,40,50]
# print(list1.count(10))
# 20
# 30
# 40
# 50
# 60

# Example - 6
# list1 = [10, 50, 20, 40, 30]
# print( max(list1) )
# min()
# len()
# sum()
# average: sum() / len()

# Example - 7
# list1 = [10]

# list1.append(30)
# print(list1)        # [10, 30]

# list1.insert(1,20)
# print(list1)        # [10, 20, 30]

# list2 = [40,50]
# list1.extend(list2)
# print(list1)        # [10, 20, 30, 40, 50]

# list1.remove(10)
# print(list1)        # [20, 30, 40, 50]

# list1.pop()
# print(list1)        # [20, 30, 40]

# list1.clear()
# print(list1)        # []

# del list1
# print(list1)        # NameError


# Example - 8
# how many ways can we delete element by using index ?
# list1 = [10,20,30,40,50]
# sol1: pop() - lists (last / delete by index)
# list1.pop(0)
# print(list1)

# list1.pop(3)
# print(list1)

# sol2: del - keyword (global) (lists/tuples/dict/set/....)
# del list1[0]
# print(list1)

# del list1[3]
# print(list1)

# Example - 9
# list1 = [10,20,30]
# list2 = [40,50]

# list1.extend(list2)
# print(list1)          # [10, 20, 30, 40, 50]

# list1.append(list2)
# print(list1)            # [10, 20, 30, [40, 50]]


# Example - 10
# list1 = [10,20,30,40,50]
# print( 30 in list1 )
# print( 300 not in list1 )
# print( 50 not in list1 )

# Example - 11
# list1 = [100,200,300,400,500]


# Example - 12 (shallow copy)
# list1 = [10,20,30,40,50]
# list2 = list1
# list1.append(60)
# print(list2)


# Example - 13 (deep copy)
# import copy
# list1 = [10,20,30,40,50]
# list2 = copy.deepcopy(list1)
# list1.append(60)
# print(list2)


# Example - 14
# import copy
# list1 = [10,20,30]
# list2 = list1 # shallow copy
# print(list1 is list2)       # True

# list2 = copy.deepcopy(list1) # deep copy
# print(list1 is list2)       # False

# list2 = list1 # shallow copy
# print(list1 == list2)

# list2 = copy.deepcopy(list1) # deep copy
# print(list1 == list2)       # True


# Example - 15
# list1 = [10,20,30]
# list2 = [40,50,60]
# list3 = [*list1,*list2]
# print(list3)

# Example - 16
# list1 = [10,20,30,40,50]
# for element in list1:
#     print(element)


# Example - 17
# list1 = [[10,20,30],[40,50,60],[70,80,90]]
# for inner in list1:
#     for element in inner:
#         print(element)


# Example - 18
# list1 = [10,20,30]
# list2 = list1 * 2
# print(list2)


# Example - 19
list1 = [10,20,30]
list2 = [40,50,60]
list3 = [e1+e2 for e1,e2 in zip(list1,list2)]
print(list3)


