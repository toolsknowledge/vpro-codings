# import LogisticRegression Algorithm
# Supervised
# Classification
from sklearn.linear_model import LogisticRegression

# Training Data
# X (Feature)
X = [[1],[2],[3],[4],[5],[6]]
# y (label)
y = [0,0,0,1,1,1]

# initilize the model
model = LogisticRegression()

# Train the model
model.fit(X,y)

hours = input("Enter Study Hours")

# Predict
res1 = model.predict([[float(hours)]])
if res1[0] == 1:
    print("Student will Pass")
else:
    print("Student will Fail")
