# ==========================================================
# FINAL PROJECT CODE
# ==========================================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import textwrap
# ----------------------------------------------------------
# LOAD DATASET
# ----------------------------------------------------------
student_data = pd.read_excel(r"C:\Users\Yash Sharma\Downloads\Python Updated Data analyst Data (1) (2).xlsx")
# ----------------------------------------------------------
# DATA CLEANING
# ----------------------------------------------------------
student_data = student_data.drop_duplicates()
student_data = student_data.fillna("Unknown")
# ----------------------------------------------------------
# STYLE SETTINGS
# ----------------------------------------------------------
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10,6)
print("===================================================")
print("DATASET SHAPE:", student_data.shape)
print("===================================================")
while True:
    print("\n================ MENU ================")
    print("1  - Unique Students")
    print("2  - Average CGPA")
    print("3  - Students by Graduation Year")
    print("4  - Python Experience Distribution")
    print("5  - Family Income Distribution")
    print("6  - Top 5 Colleges by Average CGPA")
    print("7  - Quantity (Courses Completed)")
    print("8  - Top 10 Cities by Average CGPA")
    print("9  - Family Income vs Average CGPA")
    print("10 - Salary vs CGPA & Python Experience")
    print("11 - Most Popular Events")
    print("12 - Leadership Skills vs Average CGPA")
    print("13 - Leadership Skills vs Expected Salary")
    print("14 - Students Graduating in 2024")
    print("15 - Best Promotion Channel")
    print("16 - Data Science Event Attendees")
    print("17 - High CGPA + More Experience = Higher Salary")
    print("18 - Top 5 Colleges")
    print("0  - Exit")
    print("======================================")
    choice = int(input("Enter question number: "))
    match choice:
        case 1:
            print("\nQ1. Unique Students")
            print(student_data["Email ID"].nunique())
        case 2:
            print("\nQ2. Average CGPA")
            print(round(student_data["CGPA"].mean(), 2))
        case 3:
            print("\nQ3. Students by Graduation Year")
            print(student_data["Year of Graduation"].value_counts().sort_index())
            plt.figure()
            sns.countplot(
                x="Year of Graduation",
                data=student_data,
                hue="Year of Graduation",
                palette="cubehelix",
                legend=False
            )
            plt.title("Students by Graduation Year", fontsize=16, fontweight="bold")
            plt.xlabel("Year")
            plt.ylabel("Students")
            plt.tight_layout()
            plt.show()
            plt.close()
        case 4:
            print("\nQ4. Python Experience Distribution")
            print(student_data["Experience with python (Months)"].describe())
            plt.figure()
            sns.histplot(
                student_data["Experience with python (Months)"],
                bins=20,
                kde=True,
                color="darkorange"
            )
            plt.title("Python Experience Distribution", fontsize=16, fontweight="bold")
            plt.xlabel("Months")
            plt.ylabel("Count")
            plt.tight_layout()
            plt.show()
            plt.close()
        case 5:
            print("\nQ5. Family Income Distribution")
            family_income_stats = student_data["Family Income"].value_counts()
            print(family_income_stats)
            plt.figure()
            sns.barplot(
                x=family_income_stats.index,
                y=family_income_stats.values,
                hue=family_income_stats.index,
                palette="Spectral",
                legend=False
            )
            plt.title("Family Income Distribution", fontsize=16, fontweight="bold")
            plt.xlabel("Income Group")
            plt.ylabel("Students")
            plt.xticks(rotation=30, ha="right")
            plt.tight_layout()
            plt.show()
            plt.close()
        case 6:
            print("\nQ6. Top 5 Colleges by Average CGPA")
            college_cgpa_ranking = student_data.groupby("College Name")["CGPA"].mean().sort_values(ascending=False).head(5)
            print(college_cgpa_ranking)
            labels = [textwrap.fill(i, 35) for i in college_cgpa_ranking.index]
            plt.figure(figsize=(14,8))
            college_bars = plt.barh(
                labels,
                college_cgpa_ranking.values,
                color=["#8E44AD", "#16A085", "#D35400", "#2C3E50", "#C0392B"]
            )
            plt.title("Top 5 Colleges by Average CGPA", fontsize=18, fontweight="bold")
            plt.xlabel("Average CGPA", fontsize=12)
            plt.ylabel("College", fontsize=12)
            plt.xlim(0, 10)
            plt.gca().invert_yaxis()
            for bar in college_bars:
                width = bar.get_width()
                plt.text(
                    width + 0.05,
                    bar.get_y() + bar.get_height()/2,
                    f"{width:.2f}",
                    va="center",
                    fontsize=11
                )
            plt.tight_layout()
            plt.show()
            plt.close()
        case 7:
            print("\nQ7. Quantity (Courses Completed)")
            print(student_data["Quantity"].value_counts())
        case 8:
            print("\nQ8. Top 10 Cities by Average CGPA")
            city_cgpa_stats = student_data.groupby("City")["CGPA"].mean().sort_values(ascending=False).head(10)
            print(city_cgpa_stats)
            plt.figure()
            sns.barplot(
                x=city_cgpa_stats.values,
                y=city_cgpa_stats.index,
                hue=city_cgpa_stats.index,
                palette="rocket",
                legend=False
            )
            plt.title("Top 10 Cities by Average CGPA", fontsize=16, fontweight="bold")
            plt.xlabel("Average CGPA")
            plt.ylabel("City")
            plt.tight_layout()
            plt.show()
            plt.close()
        case 9:
            print("\nQ9. Family Income vs Average CGPA")
            income_cgpa_stats = student_data.groupby("Family Income")["CGPA"].mean()
            print(income_cgpa_stats)
            plt.figure()
            sns.barplot(
                x=income_cgpa_stats.index,
                y=income_cgpa_stats.values,
                hue=income_cgpa_stats.index,
                palette="vlag",
                legend=False
            )
            plt.title("Family Income vs Average CGPA", fontsize=16, fontweight="bold")
            plt.xlabel("Income Group")
            plt.ylabel("Average CGPA")
            plt.xticks(rotation=30, ha="right")
            plt.tight_layout()
            plt.show()
            plt.close()
        case 10:
            print("\nQ10. Salary vs CGPA & Python Experience")
            salary_cgpa_experience = student_data.groupby("Expected salary (Lac)")[["CGPA", "Experience with python (Months)"]].mean()
            print(salary_cgpa_experience)
        case 11:
            print("\nQ11. Most Popular Events")
            event_participation_stats = student_data["Events"].value_counts().head(10)
            print(event_participation_stats)
            plt.figure()
            sns.barplot(
                x=event_participation_stats.values,
                y=event_participation_stats.index,
                hue=event_participation_stats.index,
                palette="husl",
                legend=False
            )
            plt.title("Top 10 Events by Participation", fontsize=16, fontweight="bold")
            plt.xlabel("Students")
            plt.ylabel("Event")
            plt.tight_layout()
            plt.show()
            plt.close()
        case 12:
            print("\nQ12. Leadership Skills vs Average CGPA")
            leadership_cgpa_stats = student_data.groupby("Leadership- skills")["CGPA"].mean()
            print(leadership_cgpa_stats)
        case 13:
            print("\nQ13. Leadership Skills vs Expected Salary")
            leadership_salary_stats = student_data.groupby("Leadership- skills")["Expected salary (Lac)"].mean()
            print(leadership_salary_stats)
            plt.figure()
            sns.barplot(
                x="Leadership- skills",
                y="Expected salary (Lac)",
                data=student_data,
                hue="Leadership- skills",
                palette="Set3",
                estimator="mean",
                legend=False
            )
            plt.title("Leadership Skills vs Expected Salary", fontsize=16, fontweight="bold")
            plt.xlabel("Leadership Skills")
            plt.ylabel("Avg Salary (Lac)")
            plt.tight_layout()
            plt.show()
            plt.close()
        case 14:
            print("\nQ14. Students Graduating in 2024")
            graduates_2024 = student_data[student_data["Year of Graduation"] == 2024]
            print("Total Students:", graduates_2024.shape[0])
        case 15:
            print("\nQ15. Best Promotion Channel")
            print(student_data["How did you come to know about this event?"].value_counts())
        case 16:
            print("\nQ16. Data Science Event Attendees")
            data_science_attendees = student_data[student_data["Events"].str.contains("Data", case=False, na=False)]
            print("Total:", data_science_attendees.shape[0])
        case 17:
            print("\nQ17. High CGPA + More Experience = Higher Salary")
            high_performance_students = student_data[
                (student_data["CGPA"] >= 8) &
                (student_data["Experience with python (Months)"] >= 6)
            ]
            print(high_performance_students[["CGPA", "Experience with python (Months)", "Expected salary (Lac)"]].head())
        case 18:
            print("\nQ18. Top 5 Colleges")
            print(student_data["College Name"].value_counts().head(5))
        case 0:
            print("Project Closed Successfully.")
            break
        case _:
            print("Invalid Choice. Please enter 0 to 18 only.")
