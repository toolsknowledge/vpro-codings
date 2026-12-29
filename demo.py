"""
    pandas
    ******
        pandas is the predefined library
        pandas library able to deal tabular data
        Ex.
                rows & columns
        pandas library able to handle 
                Excel Sheets
                CSV Files
                JSON Files
                --
                --
                --
    step 1.
        > python -m venv venv
                (or)
        > python3 -m venv venv
                (or)
        > py -m venv venv


    Step 2.
        create requirements.txt

    Step 3.
        source venv/bin/activate (mac book)
        venv\Scripts\activate (windows)

    Step 4.
        pip install -r requirements.txt
                (or)
        pip3 install -r requirements.txt
                (or)
        python -m pip install -r requirements.txt
                (or)
        py -m pip install -r requirements.txt
"""
# Example - 1
# import pandas as pd
# print(pd.__version__)


# Example - 2
# import pandas as pd
# data = [10,20,30,40,50]

# res = pd.Series(data)
# print(res)

# res1 = pd.Series(data,index=["a","b","c","d","e"])
# print(res1)

# res2 = pd.Series(data,index=["emp1","emp2","emp3","emp4","emp5"])
# print(res2)

# res3 = pd.Series(data)
# res3 = res3.to_string(index=False)
# print(res3)


# Example - 3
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

# print( data.head() )
# print( data.head(3) )

# print( data.tail() )
# print( data.tail(2) )

# grade = ["A Grade","B Grade","C Grade","D Grade","E Grade"]
# data["grade"] = grade
# data.to_csv("latest.csv")

# print( data.drop("dept",axis=1) )

# print(data["marks"].max())
# min()
# sum()
# mean()

# print( data.sort_values("marks") )
# print( data.sort_values("marks",ascending=False))

# # print( data["name"] )
# # print( data.name )
# print( data[["name","dept"]] )

# Example - 5
# import pandas as pd
# data = pd.read_csv("emps.csv")
# print( data.groupby("dept")["salary"].max() )
# min()
# sum()
# mean()

# Example - 6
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

# res = pd.merge(students,marks,on="student_id",how="left")
# print(res)

# res = pd.merge(students,marks,on="student_id",how="right")
# print(res)

# res = pd.merge(students,marks,on="student_id",how="outer")
# print(res)

# Example - 7
# import pandas as pd
# df = pd.DataFrame({
#     "name":["Std1","Std2","Std3","Std4"],
#     "marks":[80,90,70,60],
#     "age":[20,21,22,23]
# })
# print(df)

# df["marks"] = 100
# print(df)

# df["marks"] = df["marks"] + 10
# print(df)

# df[["marks","age"]] = 0
# print(df)


# 0 1 2 3 -- positions
# df.loc[0,"marks"] = 10
# print(df)
# std2
# std3
# std4


# Example - 8
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Ram","Ram","Ravi","Ravi"],
#     "products":["Laptop","Mobile","Laptop","Mobile"],
#     "sales":[50000,20000,60000,30000]
# })
# print(df)
# pivot = df.pivot(index="Name",columns="products",values="sales")
# print(pivot)

# Example - 9
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Ram","Ravi","Anil","Kiran"],
#     "marks":[80,None,90,None]
# })

# new_df = df.drop(1,inplace=False)
# print(new_df)
# print(df)

# df.drop(1,inplace=True)
# print(df)

# df.drop([1,3],inplace=True)
# print(df)

# df.fillna(100,inplace=True)
# print(df)

# df["marks"] = df["marks"].ffill()
# print(df)

# df["marks"] = df["marks"].bfill()
# print(df)

# df["marks"] = df["marks"].fillna(df["marks"].mean())
# print(df)

# df.dropna(inplace=True)
# print(df)

# print( df.isnull() )

# print( df.isnull().sum() )


# Example - 10
import pandas as pd
data = {
    "Name": ["Ravi", "Sita", "John", "Kiran"],
    "Age": [25, 30, 22, 28],
    "City": ["Hyderabad", "Chennai", "Mumbai", "Delhi"]
}
df = pd.DataFrame(data,index=[101,102,103,104])

# 0 1 2 3 - positions -iloc()
# 101 102 103 104 -- labels -- loc()

# print(df.loc[101])
# 102, 103, 104

# print(df.loc[101,"Name"])
# 22
# Delhi

# print(df.loc[101:103])  # 101 - included and 103-included

# print( df.iloc[0] )
print( df.iloc[0,0] )
# 22
# Delhi

print(df.iloc[0:3])     # 0 included and 3 excluded