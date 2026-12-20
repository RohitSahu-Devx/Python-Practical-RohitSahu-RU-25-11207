# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 5 | Question: 5.2
"""Student subject analysis and three high-resolution Matplotlib charts."""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent


def main():
    students = [
        ("Aarav", 82, 76, 91, 88, 79), ("Diya", 91, 89, 94, 90, 92),
        ("Kabir", 65, 72, 68, 74, 70), ("Meera", 55, 61, 58, 63, 60),
        ("Ishaan", 44, 52, 48, 50, 46), ("Anaya", 96, 93, 98, 95, 97),
        ("Rohan", 73, 78, 75, 71, 80), ("Sara", 88, 84, 86, 90, 87),
        ("Vivaan", 35, 42, 39, 45, 40), ("Aditi", 69, 66, 72, 70, 68),
        ("Arjun", 77, 81, 79, 83, 76), ("Ira", 92, 95, 90, 94, 93),
        ("Reyansh", 58, 55, 62, 57, 60), ("Myra", 84, 87, 82, 85, 89),
        ("Advait", 48, 46, 51, 49, 53), ("Kiara", 71, 74, 70, 76, 73),
        ("Dev", 63, 68, 65, 67, 64), ("Tara", 98, 96, 97, 99, 95),
        ("Neil", 39, 43, 41, 38, 45), ("Riya", 80, 83, 78, 82, 85),
    ]
    subjects = ["Python", "Maths", "AI", "DBMS", "English"]
    df = pd.DataFrame(students, columns=["Name"] + subjects)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

    def grade(p):
        if p >= 90: return "A"
        if p >= 75: return "B"
        if p >= 60: return "C"
        if p >= 40: return "D"
        return "F"

    df["Grade"] = df["Percentage"].apply(grade)
    averages = df[subjects].mean()
    grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

    print("--- STUDENT PERFORMANCE ---")
    print(df.to_string(index=False, formatters={"Percentage": "{:.2f}%".format}))
    print("\nSubject averages:\n", averages.round(2))
    print("\nGrade distribution:\n", grade_counts)

    # (a) Subject average bar chart with value labels.
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(subjects, averages, label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average marks (out of 100)")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE / "subject_averages.png", dpi=300)
    plt.close(fig)

    # (b) Grade distribution pie chart with the largest slice exploded.
    fig, ax = plt.subplots(figsize=(7, 6))
    values = grade_counts.values
    largest = int(values.argmax()) if values.sum() else 0
    explode = [0.10 if i == largest and values[i] > 0 else 0 for i in range(len(values))]
    ax.pie(values, labels=grade_counts.index, autopct="%1.1f%%",
           startangle=90, explode=explode, shadow=True)
    ax.set_title("Percentage Grade Distribution")
    ax.legend(grade_counts.index, title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig(BASE / "grade_distribution.png", dpi=300)
    plt.close(fig)

    # (c) Overall percentage histogram.
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Overall percentage")
    ax.set_ylabel("Number of students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE / "percentage_histogram.png", dpi=300)
    plt.close(fig)

    df.to_csv(BASE / "student_performance.csv", index=False)
    print("\nSaved student_performance.csv and three PNG charts.")


if __name__ == "__main__":
    main()
