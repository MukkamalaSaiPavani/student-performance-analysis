import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("student_data.csv")

# Average grade by gender
gender_avg = df.groupby("sex")[["G1","G2","G3"]].mean()
print("Average grades by gender:\n", gender_avg)

# Correlation between absences and final grade (G3)
correlation = df["absences"].corr(df["G3"])
print("Correlation between absences & final grade:", correlation)

# Bar chart - average final grade by gender
gender_avg["G3"].plot(kind="bar", color=["pink","lightblue"])
plt.title("Average Final Grade (G3) by Gender")
plt.ylabel("Grade")
plt.show()

# Scatter plot - absences vs final grade
plt.scatter(df["absences"], df["G3"])
plt.xlabel("Absences")
plt.ylabel("Final Grade (G3)")
plt.title("Absences vs Final Grade")
plt.show()
# Average final grade by gender
print("Average G3 by gender:\n", df.groupby("sex")["G3"].mean())

# Correlation between absences and final grade
print("Correlation between absences & G3:", df["absences"].corr(df["G3"]))

# Max and Min grades
print("Highest final grade:", df["G3"].max())
print("Lowest final grade:", df["G3"].min())
