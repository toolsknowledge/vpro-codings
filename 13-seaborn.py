"""
    seaborn
    *******
        seaborn library, used to plot the Graphs
        Ex.
            line plot
            Bar Chart
            Scatter Plot
            HeatMap
            Box Plot
            ---
            ---
            ---
        seaborn library, built on top of "matplotlib"
        seaborn provides ready made datasets
            tips, titanic, flights, mpg, taxis, car_crashes, exercise, diamonds
        requirements.txt
            seaborn
        
        pip install -r requirements.txt

        import seaborn as sns
"""
# Example-1
# Line Plot
# import seaborn as sns
# import matplotlib.pyplot as plt
# tips = sns.load_dataset("tips")
# sns.lineplot(data=tips,x="size",y="total_bill")
# plt.show()



# Example-2
# Scatter Plot
# sns.scatterplot(data=tips,x="size",y="total_bill",hue="sex")


# Example-3
# Bar Chart
# sns.barplot(data=tips,x="day",y="total_bill")


# Example-4
# histo
# sns.histplot(tips["total_bill"],bins=20,kde=False)


# Example-5
# Heatmap
# flights = sns.load_dataset("flights")
# pivot = flights.pivot(index="month",columns="year",values="passengers")
# sns.heatmap(pivot,annot=True,fmt="d",cmap="plasma")

"""
                matplotlib                              seaborn
    draw the plots                                      
                LinePlot
                Bar Chart                                   ""
                Pie Chart
                Scatter Plot
                Heat Map
                Box Plot
                ---
                ---

    no readymade datasets                               we have readymade datasets
                                                        Ex.
                                                                tips
                                                                flights
    able to build rich graphs                           able to build rich graphs with
    with more codings                                   less codings (Ex. parent:matplotlib)
"""