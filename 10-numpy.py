# numpy
# numerical python
# perform operations on [] - 1D, [[]] - 2D , [[[]]] - 3D, [[[[[]]]]...] -- ND
# numpy operations are "speed" compared to list operations
# we can achieve better memory management
# numpy offers broadcasting & vectorization

# step 1. create requirements.txt file
"""
    vpro-codings
            requirements.txt
                    numpy
"""

# step 2. create virtual environment
"""
    > python -m venv venv
"""

# step 3. activate virtual environment
"""
    mac book:
        source venv/bin/activate

    windows:
        venv\Scripts\activate
"""

# step 4. download libraries
"""
    pip install -r requirements.txt
            (or)
    python -m pip install -r requirements.txt
"""

# Example - 1
# import numpy as np
# print(np.__version__)           # 2.5.5

# Example - 2
# import numpy as np
# arr1 = np.array([10,20,30,40,50])
# print(arr1.shape)   # (5,)
# print(arr1.dtype)   # int64
# print(arr1.ndim)    # 1

# arr2 = np.array([[10,20,30],
#                  [40,50,60],
#                  [70,80,90]])

# complete

# arr3 = np.array([[[10],
#                   [20],
#                   [30]]])

# complete

# Example - 3
# import numpy as np

# arr1 = np.zeros((3,3))
# print(arr1)

# arr2 = np.zeros((2,2),dtype="int")
# print(arr2)

# arr3 = np.eye(2)
# print(arr3)

# arr4 = np.identity(3)
# print(arr4)

# arr5 = np.full((2,2),2)
# print(arr5)

# arr6 = np.arange(1,10)      # 1 - included and 10 - excluded
# print(arr6)

# arr7 = np.arange(0,10,2)    # 0 - included and 10 - excluded 2 - step up
# print(arr7)                 # [0 2 4 6 8]

# # display odd numbers upto 20

# arr8 = np.linspace(0,1,5)       # 1-0 = 1 / 5 [0, 0.25, 0.5, 0.75, 1]
# print(arr8)


# Example - 4
# import numpy as np
# arr1 = np.array([10,20,30,40,50])
# print( arr1[0] )
# print( arr1[-1] )
# print( arr1[2] )
# print( arr1[0:3] )  # 0 -included and 3 - excluded
# print( arr1[0:4] )
# print( arr1[:2] )    # 0:2
# print( arr1[:1+1+1])    # 0:3
# print( arr1[::2] )
# print( arr1[::3] )
# print( arr1[::-1] )
# print( arr1[::-2])
# print( arr1[::-3])
# print( arr1[-2:] )
# print( arr1[-4:] )
# print( arr1[-5:-2 ])


# Example - 5
# import numpy as np
# arr1 = np.array([[10,20],
#                  [30,40]])
# print(arr1[0][0], arr1[0,0])
# 20
# 30
# 40

# Example - 6
import numpy as np
arr1 = np.array([[10,20,30],
                 [40,50,60],
                 [70,80,90]])
print(arr1[:,0])
# col1
# col2

print(arr1[:,0:2])  # all rows
                    # 0 col onwards included and 2nd col onwards excluded

# all rows, 1st & 2nd cols

print(arr1[0:1:,1])
# 10 30 40 50 60 70 80 90

print(arr1[2::,0])

