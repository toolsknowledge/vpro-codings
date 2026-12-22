"""
Pie Chart with matplotlib  (beginner friendly)
**********************************************
A pie chart shows how a WHOLE is divided into PARTS.
Each slice = one category, slice size = its share (percentage) of the total.

Story used here: "How a student spends a 24-hour day"

Run:  python 12-vibe-graphs.py
"""

import matplotlib.pyplot as plt

# ---------------------------------------------------------------
# STEP 1: Sample data
# ---------------------------------------------------------------
# labels -> names of the slices
# hours  -> value of each slice (matplotlib converts them to % itself)
labels = ["Sleep", "College", "Study", "Games", "Social Media", "Food", "Exercise"]
hours = [8, 6, 3, 2, 2, 2, 1]          # total = 24 hours

# ---------------------------------------------------------------
# STEP 2: Styling data
# ---------------------------------------------------------------
# colors  -> one color per slice
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974", "#64B5CD", "#E39B3B"]

# explode -> pull a slice out of the pie (0 = stay, 0.1 = pulled out)
# Here we pull out "Study" (index 2) to highlight it
explode = [0, 0, 0.12, 0, 0, 0, 0]

# ---------------------------------------------------------------
# STEP 3: Create the figure (the canvas)
# ---------------------------------------------------------------
plt.figure(figsize=(9, 7), facecolor="#F7F7F7")   # width, height in inches + background

# ---------------------------------------------------------------
# STEP 4: Draw the pie chart with the important properties
# ---------------------------------------------------------------
wedges, texts, autotexts = plt.pie(
    hours,                          # the data
    labels=labels,                  # name written next to each slice
    colors=colors,                  # slice colors
    explode=explode,                # pull slices out
    autopct="%1.1f%%",              # show percentage with 1 decimal place
    pctdistance=0.78,               # how far from centre the % text is (0=centre, 1=edge)
    labeldistance=1.1,              # how far from centre the label is
    startangle=90,                  # where the first slice starts (90 = top)
    counterclock=False,             # draw slices clockwise
    shadow=True,                    # soft shadow behind the pie
    radius=1.0,                     # size of the pie
    wedgeprops={                    # style of each slice
        "edgecolor": "white",       #   border color
        "linewidth": 2,             #   border thickness
        "width": 0.6,               #   <1 makes a DONUT chart (remove it for a full pie)
    },
    textprops={"fontsize": 11, "color": "#333333"},   # style of the labels
)

# ---------------------------------------------------------------
# STEP 5: Fine-tune the text inside the slices
# ---------------------------------------------------------------
for t in autotexts:                 # autotexts = the percentage texts
    t.set_color("white")
    t.set_fontweight("bold")
    t.set_fontsize(10)

# ---------------------------------------------------------------
# STEP 6: Title, centre text and legend
# ---------------------------------------------------------------
plt.title("A Student's Day (24 hours)", fontsize=18, fontweight="bold", color="#222222", pad=20)

# Text in the hole of the donut
plt.text(0, 0, "24 hrs", ha="center", va="center", fontsize=20, fontweight="bold", color="#444444")

# Legend: box listing each slice with its hours
plt.legend(
    wedges,                                         # what to show
    [f"{l} - {h} hrs" for l, h in zip(labels, hours)],
    title="Activities",                             # legend title
    loc="center left",                              # position inside the bbox
    bbox_to_anchor=(1.0, 0.5),                      # place it to the right of the pie
    fontsize=10,
    frameon=True,                                   # draw the box
)

# Annotation arrow pointing at the exploded slice
plt.annotate(
    "Keep this slice growing!",
    xy=(-0.55, -0.7), xytext=(-1.7, -1.15),
    fontsize=10, color="#C44E52",
    arrowprops={"arrowstyle": "->", "color": "#C44E52"},
)

# Make the pie a perfect circle (not an oval)
plt.axis("equal")

# ---------------------------------------------------------------
# STEP 7: Save and show
# ---------------------------------------------------------------
plt.tight_layout()                                  # avoid clipped text
plt.savefig("vibe_pie.png", dpi=150, bbox_inches="tight")   # save as image
plt.show()                                          # open the window
