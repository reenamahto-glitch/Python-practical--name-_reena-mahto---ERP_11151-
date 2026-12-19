# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 5 | Question: 5.2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(5)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
df = pd.DataFrame(np.random.randint(35, 100, (20, 5)), columns=subjects)

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5


def get_grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(get_grade)
print(df.head())

avg = df[subjects].mean()
grades = df["Grade"].value_counts()
print("\nSubject averages:\n", avg)

# (a) Bar chart
plt.figure(figsize=(7, 5))
bars = plt.bar(subjects, avg, color=["red", "green", "blue", "orange", "purple"], label="Average marks")
for b in bars:
    plt.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, round(b.get_height(), 1), ha="center")
plt.title("Average Marks per Subject")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.grid(axis="y")
plt.legend()
plt.savefig("bar_chart.png", dpi=300)
plt.close()

# (b) Pie chart with exploded top slice
explode = [0.1] + [0] * (len(grades) - 1)
plt.figure(figsize=(6, 6))
plt.pie(grades, labels=grades.index, autopct="%1.1f%%", explode=explode)
plt.title("Grade Distribution")
plt.legend()
plt.savefig("pie_chart.png", dpi=300)
plt.close()

# (c) Histogram
plt.figure(figsize=(7, 5))
plt.hist(df["Percentage"], bins=6, color="skyblue", edgecolor="black", label="Students")
plt.title("Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid()
plt.legend()
plt.savefig("histogram.png", dpi=300)
plt.close()

print("Charts saved!")
