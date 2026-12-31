"""
    dictionaries
    ************
        representing data in the form of a key & value pairs called as dictionary
        we will create dictionary with the help of either {} / dict() constructor
        keys must be immutable
        values must be mutable
"""
# Example - 1
# d1 = {
#     "num1" : 200,
#     "num2" : 100
# }
# print( d1.keys() )
# print( d1.values() )
# print( d1.items() )

# Example - 2
# d1 = {
#     "num1" : 200,
#     "num2" : 100   
# }
# print(d1["num1"])       # 200
# print(d1["num2"])       # 100
# # print(d1["num3"])       # KeyError
# print( d1.get("num3",0) ) # 0


# Example - 3
# d1 = {}

# # adding key&value pairs dynamically
# d1["num1"] = 200
# d1["num2"] = 100
# d1["num3"] = 300
# print(d1)

# # delete num3
# d1.pop("num3")      # pop() - dictionary
# print(d1)

# # delete last key&value pair
# d1.popitem()
# print(d1)

# # delete num1
# del d1["num1"]      # del - global
# print(d1)

# # delete dictionary
# del d1
# print(d1)       # NameError


# Example - 4 (duplicate keys)
# d1 = {
#     "key1" : 200,
#     "key1" : 100,
#     "key2" : 300
# }
# print(d1)


# Example - 5 (duplicate values)
# d1 = {
#     "key1" : 100,
#     "key2" : 100
# }
# print(d1)


# Example - 6 (loop)
# d1 = {
#     "num1" : 200,
#     "num2" : 100,
#     "num3" : 50
# }
# for key in d1.keys():
#     print(key)

# for value in d1.values():
#     print(value)

# for key,value in d1.items():
#     print(key,value,sep="--->")


# Example - 7 (Nested Dictionary)
# d1 = {
#     "101" : {"name":"std1","marks":90},
#     "102" : {"name":"std2","marks":80}
# }
# print( d1["101"]["name"] )  # std1
# 90
# std2
# 80

# for inner in d1.values():
#     for key,value in inner.items():
#         print(key,value,sep="---->")


# Example - 8 (dict comprehension)
# d1 = {x: x*x for x in range(1,6)}
# print(d1)


# Example - 9 (swap key & value)
# d1 = {"num1" : 0, "num2": 1}    # {"0":"num1","1":"num2"}
# d2 = {value:key for key,value in d1.items()}
# print(d2)


# Example - 10
# text = "hello"
# # h - 1
# # e - 1
# # l = 2
# # o - 1

# count = {}

# for ch in text:
#     count[ch] = count.get(ch,0) + 1

# print(count)



# Example - 11
# d1 = {
#     "name" : "std1"
# }
# d2 = {
#     "marks" : 90
# }
# d1.update(d2)
# print(d1)

# Example - 12
# search - (in) / (not in)
# d1 = {
#     "num1" : 300,
#     "num2" : 200,
#     "num3" : 100
# }
# print( "num1" in d1 )
# search num3
# search num4 with "not in"


# Example - 13 (sorting - 1) keys 2) values)
# d1 = {
#     "Anil" : 90,
#     "Venkat" : 80,
#     "Charan" : 85
# }

# # d2 = dict( sorted(d1.items()) )
# # print(d2)       # based on keys

# d2 = dict( sorted(d1.items(),key=lambda item:item[1]) )
# print(d2)       # based on values


# Example - 14 (identify common keys)
d1 = {
    "key1" : 10,
    "key2" : 20
}
d2 = {
    "key1" : 100,
    "key3" : 300
}
res = d1.keys() & d2.keys()
print(res)