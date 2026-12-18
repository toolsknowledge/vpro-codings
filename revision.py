# Example - 7
# import numpy as np
# arr1 = np.array([[10,20],
#                  [40,50]])
# new_row = [70,80]
# arr2 = np.vstack((arr1,new_row))
# print(arr2)
# new_col = [[30],[60],[90]]
# arr3 = np.hstack((arr2,new_col))
# print(arr3)


# Example - 8
# import numpy as np
# arr1 = np.array([[10,20],
#                  [40,50],
#                  [70,80]])
# arr2 = np.delete(arr1,0,axis=0)
# print(arr2)
# arr3 = np.delete(arr2,0,axis=1)
# print(arr3)


# Example-9 (vectorization)
# import numpy as np
# arr1 = np.array([10,20,30])
# arr2 = np.array([1,2,3])
# arr3 = arr1 + arr2
# print(arr3)


# Example - 10 (broadcasting)
# import numpy as np
# arr1 = np.array([10,20,30])
# x = 1
# arr2 = arr1 + x
# print(arr2)

# Example-11
# import numpy as np
# arr1 = np.array([10,20,30])     # [[10],[20],[30]] reshape(-1,1)
# arr2 = arr1.reshape(-1,1)
# print(arr2)


# Example-12
# import numpy as np
# arr1 = np.array([10,50,20,40,30])
# print( np.max(arr1) )
# min()
# sum()
# mean()
# sort() -- ascending
# decending order


# Example - 13
# import numpy as np
# arr1 = np.array([10,20,30,40,50,60])
# arr2 = arr1.reshape(2,3)
# print(arr2)
# arr3 = arr2.flatten()
# print(arr3)

# 1D - 3D
# 3D - 1D

# Example-14
# import numpy as np
# arr1 = np.array([[1,2],
#                  [3,4]])
# print(np.sum(arr1))
# print(np.sum(arr1,axis=0))
# print(np.sum(arr1,axis=1))
# print(np.transpose(arr1))
# print(np.linalg.det(arr1))

# Example - 15
# import numpy as np
# arr1 = np.array([4,2])
# arr2 = np.array([3,5])
# print(np.greater(arr1,arr2))
# print(np.less(arr1,arr2))
# print(np.equal(arr1,arr2))


# Example-16
# import numpy as np
# arr1 = np.random.rand(3)
# print(arr1)

# Example-17
# import numpy as np
# arr1 = np.random.randint(1,10,5)
# print(arr1)

# Example - 18
# import numpy as np
# arr1 = np.array([10,20,30,40,50,60,70,80,90,100])
# arr2 = np.where(arr1>=40,"Pass","Fail")
# print(arr2)

# Example - 19
# import numpy as np
# arr1 = np.array([10,50,30,20,40])
# print(np.argsort(arr1))     # [0 3 2 4 1]

# Example - 20
# import numpy as np
# arr1 = np.array([10,20,30])
# arr2 = arr1     # shallow copy
# arr1[0] = 100
# print(arr2)

# arr2 = arr1.copy()  # deep copy
# arr1[0] = 100
# print(arr2)


# Example - 21
# import numpy as np
# arr1 = np.array([[1,2],
#                  [3,4]])
# arr2 = np.array([[5,6],
#                  [7,8]])
# print( arr1 @ arr2 )        # [r0 x c0,   r0 x c1
#                             #. r1 x c0    r1 x c1]
# print( arr1 * arr2 )


# Example - 22
import numpy as np
arr1 = np.array([1,2,3,4,5])
arr1[0] = 100
arr1[1:4] = 1000        # [100,1000,1000,1000,5]
arr1[arr1<6] = 2000
print(arr1)