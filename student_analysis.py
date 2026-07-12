import pandas as pd

# Read CSV file
df = pd.read_excel("student_marks.Csv.xlsx")
print(df.head())
print(df.columns.tolist())

# Calculate Total
subjects = ["Python", "Java", "DBMS", "Excel", "Statistics"]
df["Total"] = df[subjects].sum(axis=1)

# Calculate Percentage
df["Percentage"] = df["Total"] / 5

# Top 3 Students
top3 = df.sort_values(by="Percentage", ascending=False).head(3)

print("\n🏆 Top 3 Students 🏆")
print(top3[["Name", "Percentage"]])

# Grade Function
def grade(p):
    if p >= 90:
        return "A+"
    elif p >= 80:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 60:
        return "C"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

# Pass/Fail
df["Result"] = df["Percentage"].apply(lambda x: "Pass" if x >= 40 else "Fail")

print(df)

# Topper
topper = df.loc[df["Percentage"].idxmax()]
print("\nTopper:")
print(topper[["Name", "Percentage"]])

# Subject-wise Average
print("\nSubject-wise Average:")
print(df[subjects].mean())

import matplotlib.pyplot as plt

# -----------------------------
# Bar Chart - Student Percentage
# -----------------------------
plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Percentage"], color=["red","blue","green","orange","purple","cyan","pink","yellow","brown","gray"])
plt.title("Student Percentage")
plt.xlabel("Students")
plt.ylabel("Percentage")
plt.ylim(0,100)
plt.show()

# -----------------------------
# Pie Chart - Grade Distribution
# -----------------------------
grade_count = df["Grade"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Grade Distribution")
plt.show()

import matplotlib.pyplot as plt

# Bar Chart - Student Percentage
plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Percentage"], color="skyblue")
plt.title("Student Percentage")
plt.xlabel("Students")
plt.ylabel("Percentage")
plt.show()

# Pie Chart - Grade Distribution
grade_count = df["Grade"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Grade Distribution")
plt.show()

# Export Result to Excel
output_file = "student_result.xlsx"

df.to_excel(output_file, index=False)

print(f"\n✅ Result exported successfully to '{output_file}'")