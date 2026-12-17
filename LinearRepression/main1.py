from sklearn.linear_model import LinearRegression
                                    # y = mx + c
                                    # X & y
                                    # m = ? and c = ?
                                    # x = 10
                                    # y ?
import numpy as np

# Features
X = np.array([[500],[1000],[1500],[2000],[2500]])

# Labeled
y = np.array([10,20,40,80,160])

# initilize the model
model = LinearRegression()

# Training
model.fit(X,y)          # m = ?  c = ?

print(model.coef_[0])
m = model.coef_[0]      

print(f"Slope : {m}")

c = model.intercept_
print(f"Constant: {c}")     

x = 3000
prediction = model.predict([[x]])
print(f"Predicted Result : {prediction[0]}")


