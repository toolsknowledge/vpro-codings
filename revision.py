"""
    graphs
    ******
        matplotlib is the module/library, used to display the graphs
        Ex.
            LinePlot
            Bar Chart
            Pie Chart
            Scatter Plot
            Subplot
            Box Plot
            Histo Gram
            ---
            ---
            ---
        requirements.txt
            matplotlib
        pip install -r requirements.txt
"""
# # Example - 1
# # Line Plot
# import matplotlib.pyplot as plt

# # x-axis data
# months = ["Jan","Feb","Mar","Apr","May","June"]

# # y-axis data
# emp1 = [55,60,65,62,72,80]
# emp2 = [60,65,62,72,80,85]

# # reserve the space to plot graph
# plt.figure(figsize=(10,5))

# # draw the line plot
# plt.plot(months,
#          emp1,
#          marker="o",
#          linestyle="-",
#          linewidth=2,
#          label="emp1")
# plt.plot(months,
#          emp2,
#          marker="x",
#          linestyle=":",
#          linewidth=3,
#          color="red",
#          label="emp2")

# plt.xlabel("Months")
# plt.ylabel("Sales")
# plt.title("Line plot")
# plt.xticks(rotation=45)
# plt.ylim(0,100)
# plt.grid()
# plt.legend()
# plt.annotate("emp1 highest sales",
#              xy=("June",80),
#              xytext=("May",90),
#              arrowprops=dict(arrowstyle="->"))
# plt.savefig("line_plot.png")

# plt.show()


# # Example - 2
# # Bar Chart
# import matplotlib.pyplot as plt

# # x-axis data
# months = ["Jan","Feb","Mar","Apr","May","June"]

# # y-axis data
# sales = [120,150,180,140,200,230]
# profit = [30,40,55,35,65,80]

# plt.figure(figsize=(10,5))
# bars = plt.bar(months,sales)
# bars1 = plt.bar(months,profit)

# for bar in bars:
#     value = bar.get_height()
#     plt.text(bar.get_x() + (bar.get_width()/2),value,str(value),ha="center",va="center")

# for bar in bars1:
#     value = bar.get_height()
#     plt.text(bar.get_x() + (bar.get_width()/2),value,str(value),ha="center",va="center")

# plt.xlabel("Months")
# plt.ylabel("Sales & Profits")
# plt.title("Months <> Sales & Profits")
# plt.grid()
# plt.xticks(rotation=45)
# plt.savefig("bar_chart.png")
# plt.show()


# Example-3
# Scatter Plot
import matplotlib.pyplot as plt
import pandas as pd
data = pd.read_csv("scatter_ex.csv")
# x - axis data
hours = data["hours"]
# y-axis data
marks = data["marks"]
plt.scatter(hours,marks,color="green",marker="x",s=180)
plt.xlabel("Hours")
plt.ylabel("Marks")
plt.title("Hours <> Marks")
plt.savefig("scatter.png")
plt.show()

