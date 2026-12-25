"""
    pandas is the python library
    pandas, able to read the data from Excel / CSV / JSON / .....
    pandas able to handle tabular data (Ex. Rows & Columns)
    
    Step 1.
        create virtual environment
        > python -m venv venv
            (or)
        > python3 -m venv venv
            (or)
        > py -m venv venv

        Note : venv folder will create automatically in current path

    Step 2.
        create requirements.txt file

    Step 3.
        activate virtaul environment

        windows
        *******
            > venv\Scripts\activate
        
        mac
        ***
            > source venv/bin/activate 

    Step 4.
        download the libraries
            > pip install -r requirements.txt
                    (or)
            > python -m pip install -r requirements.txt  
                    (or)
            > py -m pip install -r requirements.txt

"""

# Example-1
# import pandas as pd
# print(pd.__version__)


# Example-2
# import pandas as pd
# data = [10,20,30,40,50]
# res = pd.Series(data)
# print(res)

# res1 = pd.Series(data,index=["a","b","c","d","e"])
# print(res1)

# res2 = pd.Series(data,index=["Emp1","Emp2","Emp3","Emp4","Emp5"])
# print(res2)

# res3 = pd.Series(data)
# res3 = res3.to_string(index=False)
# print(res3)


# Example-3
# import pandas as pd
# data = {
#     "name" : ["Std1","Std2","Std3","Std4","Std5"],
#     "marks" : [60,70,80,90,100],
#     "dept" : ["CSE","IT","CSIT","ECE","EEE"]
# }
# res = pd.DataFrame(data)
# print(res)


# Example - 4
# import pandas as pd
# data = pd.read_csv("students.csv")
# print(data)

# print(data.shape)
# print(data.columns)
# print(data.dtypes)

# print(data.head())
# print(data.head(2))

# print(data.tail())
# print(data.tail(3))

# print(data["name"], data.name)
# print(data[["name","marks"]])

# print(data.loc[0])
# print(data.loc[0:3])        # 0 - included and 3 also included

# print( data[ data["marks"]>12 ] )

# grade = ["A","B","C","D","E"]
# data["grade"] = grade
# print(data)

# print( data.drop("dept",axis=1) )

# print( data.sort_values("marks") )
# print( data.sort_values("marks",ascending=False) )

# print( data["marks"].max() )
# min()
# sum()
# mean()

# data["address"] = ["Hyd","Vjy","Chennai","Bng","Kolkata"]
# data.to_csv("latest.csv")


# Example-5
# import pandas as pd
# data = pd.read_csv("emps.csv")
# print(data)

# print( data.groupby("dept")["salary"].max() )
# print( data.groupby("dept")["salary"].min() )
# print( data.groupby("dept")["salary"].sum() )
# print( data.groupby("dept")["salary"].mean() )


# Example-6
# import pandas as pd
# students = pd.DataFrame({
#     "student_id":[101,102,103,104],
#     "name":["std1","std2","std3","std4"]
# })

# marks = pd.DataFrame({
#     "student_id" : [101,102,103,105],
#     "marks":[80,90,75,88]
# })

# res = pd.merge(students,marks,on="student_id",how="inner")
# print(res)

# res1 = pd.merge(students,marks,on="student_id",how="left")
# print(res1)

# res2 = pd.merge(students,marks,on="student_id",how="right")
# print(res2)

# res3 = pd.merge(students,marks,on="student_id",how="outer")
# print(res3)


# Example-7
# import pandas as pd
# df = pd.DataFrame({
#     "name":["Std1","Std2","Std3","Std4"],
#     "marks":[80,90,70,60],
#     "age":[20,21,22,23]
# })
# df["marks"] = 100
# print(df)

# df["marks"] = df["marks"] + 10
# print(df)

# df[["marks","age"]] = 0
# print(df)

# x = df.loc[0]
# x["marks"] = 1
# print(x)

# 1st, 2nd, 3rd, 4th

# Example-8
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Ram","Ram","Ravi","Ravi"],
#     "products":["Laptop","Mobile","Laptop","Mobile"],
#     "sales":[50000,20000,60000,30000]
# })
# print(df)
# res = df.pivot(index="Name",columns="products",values="sales")
# print(res)

# Example-9
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Ram","Ravi","Anil","Kiran"],
#     "marks":[80,None,90,None]
# })
# print(df)

# df.drop(1,inplace=True)
# print(df)

# x = df.drop(3,inplace=False)
# print(x)
# print(df)

# df.drop([0,1],inplace=True)
# print(df)


# df.fillna(100,inplace=True)
# print(df)

# df["marks"] = df["marks"].ffill()
# print(df)

# df["marks"] = df["marks"].bfill()
# print(df)

# df["marks"] = df["marks"].fillna( df["marks"].mean() )
# print(df)

# df.dropna(inplace=True)
# print(df)

# print( df.isnull() )
# print( df.isnull().sum() )


# Example-10
import pandas as pd

data = {
    "Name": ["Ravi", "Sita", "John", "Kiran"],
    "Age": [25, 30, 22, 28],
    "City": ["Hyderabad", "Chennai", "Mumbai", "Delhi"]
}

df = pd.DataFrame(data, index=[101, 102, 103, 104])

# print(df)

# 0 1 2 3 4 -- positions
# 101, 102, 103, 104 - labels
# print(df.loc[101])
# 102
# 103
# 104

# print(df.loc[102,"Name"])
# 22
# Delhi

# print(df.loc[101:103])      # 1 - included and 3- also included

# print(df.iloc[0])
# print(df.iloc[0,0])
# Hyderabad
# 30
# John

# print(df.iloc[1:3])     # 1 included and 3 - excluded

# differences between loc & iloc
