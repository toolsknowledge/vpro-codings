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

# Example - 5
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

