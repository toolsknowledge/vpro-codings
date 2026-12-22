"""
    matplotlib
    **********
        matplotlib - used to draw/plot the graphs
        Ex.
                line plot
                Bar Chart
                Pie Chart
                Scatter Plot
                Sub plots
                ---
                ---
                ---
"""
# # Example - 1
# # Line Plot
# import matplotlib.pyplot as plt

# # x-axis data
# months = ["Jan","Feb","Mar","Apr","May","June"]

# # y-axis data
# emp1 = [55,60,65,62,72,80]
# emp2 = [60,65,62,72,80,85]

# # reserve space for plot
# plt.figure(figsize=(10,5))

# # line plot
# plt.plot(months,
#          emp1,
#          marker="o",
#          linestyle="-",
#          linewidth=2,
#          label="emp1")

# plt.plot(months,emp2,
#          marker="x",
#          linestyle=":",
#          linewidth=3,
#          label="emp2",
#          color="red")

# plt.xlabel("Months")
# plt.ylabel("Sales")
# plt.title("Line Plot")
# plt.xticks(rotation=45)
# plt.ylim(0,100)
# plt.grid()
# plt.legend()
# plt.annotate("emp1 highest sales",
#              xy=("June",80),
#              xytext=("May",90),
#              arrowprops=dict(arrowstyle="->"))
# plt.savefig("lineplot.png")
# plt.show()


# Example - 2
# Bar Chart
# import matplotlib.pyplot as plt
# months = ["Jan","Feb","Mar","Apr","May","June"]
# sales = [120,150,180,140,200,230]
# profit = [30,40,55,35,65,80]

# plt.figure(figsize=(10,5))
# bars = plt.bar(months,sales)
# bars1 = plt.bar(months,profit)

# plt.xlabel("Months")
# plt.ylabel("Sales & Profits")
# plt.title("Months <> Sales & Profits")

# for bar in bars:
#     value = bar.get_height()
#     plt.text(bar.get_x() + (bar.get_width()/2),value,str(value),ha="center",va="center")

# for bar in bars1:
#     value = bar.get_height()
#     plt.text(bar.get_x() + (bar.get_width()/2),value,str(value),ha="center",va="center")

# plt.grid()
# plt.xticks(rotation=45)

# plt.savefig("bar_chart.png")
# plt.show()


# Example-3
# import matplotlib.pyplot as plt
# import pandas as pd
# data = pd.read_csv("scatter_ex.csv")
# x-axis data
# hours = data["hours"]
# y-axis data
# marks = data["marks"]
# c = color
# s = size
# plt.scatter(hours,marks,c="red",marker="o",s=90)
# plt.xlabel("Hours")
# plt.ylabel("Marks")
# plt.title("Hours <> Marks")
# plt.savefig("scatter.png")
# plt.show()


# Example-4
# Pie Chart
# import matplotlib.pyplot as plt

# expenses = [30,40,15,10,5]
# categories = ["Rent","Salaries","Marketing","Food","Other"]
# colors = ["red","blue","green","orange","purple"]
# explode = [0,0.1,0,0,0]
# plt.pie(expenses,
#         labels=categories,
#         colors=colors,
#         explode=explode,
#         startangle=90,
#         autopct='%1.1f%%')
# plt.title("Emp Life Cycle")
# plt.legend()
# plt.savefig("pie.png")
# plt.show()

# Example-5
# histogram
# import matplotlib.pyplot as plt
# marks = [45,50,52,55,58,
#          60,62,65,67,68,
#          70,72,75,78,80,
#          82,85,88,90,92]
# bins 5
# 92 - 45 = 47 / 5 = 9
# bin 1: 45 - 54
# bin 2: 54 - 63
# bin 3: 63 - 72
# bin 4: 72 - 81
# bin 5: 81 - last
# plt.hist(marks,bins=5)
# plt.title("Student Marks Distribution")
# plt.xlabel("Marks")
# plt.ylabel("Students")
# plt.grid(axis="y",linestyle="--",alpha=0.5)
# plt.savefig("histo.png")
# plt.show()


# # Example-6
# import matplotlib.pyplot as plt

# # Line Plot
# plt.subplot(2,2,1)
# x = [1,2,3]
# y = [10,20,30]
# plt.plot(x,y)
# plt.title("Line Plot")
# plt.xlabel("Hours")
# plt.ylabel("Marks")

# # bar chart
# plt.subplot(2,2,2)
# plt.bar(x,y)
# plt.title("Bar Chart")
# plt.xlabel("Hours")
# plt.ylabel("Marks")

# # scatter plot


# # pie chart

# plt.show()


# Example - 7
# Heat Map
# heatmap
# python std1 - 90(dark green). std2 - 60(green). std3 - 40(light green)
# import matplotlib.pyplot as plt
# students = ["Std1","Std2","Std3","Std4"]
# subjects = ["Python","Java","SQL","React"]
# marks = [[80,70,85,75],
#          [90,85,88,92],
#          [60,65,70,68],
#          [85,90,92,88]]
# plt.imshow(marks,cmap="coolwarm")
# plt.xticks(range(len(students)),subjects)
# plt.yticks(range(len(students)),students)
# plt.colorbar(label="marks")
# plt.title("Heat Map")
# plt.savefig("heat.png")
# plt.show()

# Example-8
# Box Plot
# box-plot (analysis 1st quarter, half year, 3rd querter,.....)
# import matplotlib.pyplot as plt

# python_marks = [45,50,52,55,58,60,65,68,70,72]
# java_marks = [40,48,50,55,60,62,65,70,75,90]
# sql_marks = [50,55,58,60,62,65,68,70,72,95]

# plt.boxplot([python_marks,java_marks,sql_marks])
# plt.xticks([1,2,3],["Python","Java","SQL"])
# plt.title("Subject wise marks distribution")
# plt.ylabel("Marks")
# plt.grid(axis='y',linestyle="--",alpha=0.5)
# plt.savefig("box.png")
# plt.show()


import matplotlib.pyplot as plt
# plt.subplot(2,2,1)

axes,fig = plt.subplot()
axes[0] = [2,2,1]
fig.plot([1,2,3],[10,20,30])

axes,fig = plt.subplot()
axes[1] = [2,2,2]
fig.bar([1,2,3],[10,20,30])

axes,fig = plt.subplot()
axes[2] = [2,2,3]
fig.pie()