# ==========================================================
# FINAL PROJECT CODE
# ==========================================================
# -----------------------------
# STEP 1: IMPORT LIBRARIES
# -----------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Graph style
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
# -----------------------------
# STEP 2: LOAD DATASET
# -----------------------------
df = pd.read_excel(r"C:\Users\Yash Sharma\Downloads\Python_Dataset.xlsx")
# -----------------------------
# STEP 3: CLEAN COLUMN NAMES
# -----------------------------
df.columns = df.columns.str.strip()
# -----------------------------
# STEP 4: BASIC INFO
# -----------------------------
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
# -----------------------------
# STEP 5: REMOVE DUPLICATES
# -----------------------------
df = df.drop_duplicates().copy()
# -----------------------------
# STEP 6: CLEAN TEXT COLUMNS
# -----------------------------
df["Diet_Type"] = (
    df["Diet_Type"]
    .astype(str)
    .str.replace("Diet:", "", regex=False)
    .str.strip()
)
df["Course_name"] = (
    df["Course_name"]
    .astype(str)
    .str.replace("Course:", "", regex=False)
    .str.strip()
)
df["Cuisine_name"] = df["Cuisine_name"].astype(str).str.strip()
# -----------------------------
# STEP 7: CONVERT NUMERIC COLUMNS
# -----------------------------
df["Ratings_of_Dish"] = pd.to_numeric(df["Ratings_of_Dish"], errors="coerce")
df["Prepration_time"] = pd.to_numeric(
    df["Prepration_time"].astype(str).str.extract(r"(\d+)")[0], errors="coerce"
)
df["Cooking_time"] = pd.to_numeric(
    df["Cooking_time"].astype(str).str.extract(r"(\d+)")[0], errors="coerce"
)
df["Total_time"] = pd.to_numeric(
    df["Total_time"].astype(str).str.extract(r"(\d+)")[0], errors="coerce"
)
# -----------------------------
# STEP 8: HANDLE MISSING VALUES
# -----------------------------
df["Ratings_of_Dish"] = df["Ratings_of_Dish"].fillna(df["Ratings_of_Dish"].mean())
df["Prepration_time"] = df["Prepration_time"].fillna(0)
df["Cooking_time"] = df["Cooking_time"].fillna(0)
df["Total_time"] = df["Total_time"].fillna(0)
# -----------------------------
# STEP 9: STANDARDIZE COURSE TYPES
# -----------------------------
def clean_course(value):
    value = str(value).lower()
    if "breakfast" in value:
        return "Breakfast"
    elif "dessert" in value or "sweet" in value:
        return "Dessert"
    elif "snack" in value or "starter" in value or "appetizer" in value:
        return "Snack"
    else:
        return "Main Course"
df["Course_name"] = df["Course_name"].apply(clean_course)
# -----------------------------
# STEP 10: CREATE INGREDIENT COUNT
# -----------------------------
df["Ingredient_Count"] = df["Ingredients_of_Dish"].astype(str).apply(
    lambda x: len([item for item in x.split(",") if item.strip() != ""])
)
# -----------------------------
# STEP 11: CREATE COMPLEXITY SCORE
# -----------------------------
df["Complexity"] = (
    df["Ingredient_Count"]
    + (df["Prepration_time"] * 0.3)
    + (df["Cooking_time"] * 0.7)
)
# ==========================================================
# QUESTION 1
# ==========================================================
print("\nQUESTION 1:")
print("How does Rating Distribution differ between High Protein Vegetarian and High Protein Non-Vegetarian dishes? What does it signify?")
veg = df[df["Diet_Type"].str.contains("High Protein Vegetarian", case=False, na=False)]
nonveg = df[df["Diet_Type"].str.contains("High Protein Non", case=False, na=False)]
veg_rating = veg["Ratings_of_Dish"].mean()
nonveg_rating = nonveg["Ratings_of_Dish"].mean()
print("\nQ1 RESULT")
print("High Protein Veg Avg Rating:", round(veg_rating, 2))
print("High Protein Non-Veg Avg Rating:", round(nonveg_rating, 2))
plt.figure(figsize=(9,5))
bars = plt.bar(
    ["High Protein Veg", "High Protein Non-Veg"],
    [veg_rating, nonveg_rating],
    color=["teal", "coral"],
    edgecolor="black",
    linewidth=1.5,
    width=0.6
)
plt.title("Q1: Average Rating Comparison", fontsize=16, fontweight="bold")
plt.ylabel("Average Rating")
plt.ylim(4.7, 5.0)
plt.grid(axis="y", linestyle="--", alpha=0.4)
for bar in bars:
    y = bar.get_height()
    plt.text(bar.get_x()+bar.get_width()/2, y+0.01, f"{y:.2f}",
             ha="center", fontweight="bold")
plt.tight_layout()
plt.show()
# ==========================================================
# QUESTION 2
# ==========================================================
print("\nQUESTION 2:")
print("How does Dish Complexity vary across Highly Rated (>4.5) Indian and International Cuisines?")
high = df[df["Ratings_of_Dish"] > 4.5].copy()
indian = high[high["Cuisine_name"].str.contains("Indian", case=False, na=False)]
international = high[~high["Cuisine_name"].str.contains("Indian", case=False, na=False)]
indian_complexity = indian["Complexity"].mean()
international_complexity = international["Complexity"].mean()
print("\nQ2 RESULT")
print("Indian Avg Complexity:", round(indian_complexity, 2))
print("International Avg Complexity:", round(international_complexity, 2))
plt.figure(figsize=(9,5))
bars = plt.bar(
    ["Indian", "International"],
    [indian_complexity, international_complexity],
    color=["royalblue", "purple"],
    edgecolor="black",
    linewidth=1.5,
    width=0.6
)
plt.title("Q2: Complexity Comparison", fontsize=16, fontweight="bold")
plt.ylabel("Average Complexity")
plt.ylim(35, 50)
plt.grid(axis="y", linestyle="--", alpha=0.4)
for bar in bars:
    y = bar.get_height()
    plt.text(bar.get_x()+bar.get_width()/2, y+0.3, f"{y:.2f}",
             ha="center", fontweight="bold")
plt.tight_layout()
plt.show()
# ==========================================================
# QUESTION 3
# ==========================================================
print("\nQUESTION 3:")
print("Calculate the variation of cooking time across various Vegetarian Diet Types. Which Vegetarian Diet Type takes maximum time for cooking?")
veg_types = df[df["Diet_Type"].str.contains("Vegetarian", case=False, na=False)].copy()
cook_variation = veg_types.groupby("Diet_Type")["Cooking_time"].mean()
print("\nQ3 RESULT")
print(cook_variation.round(2))
plt.figure(figsize=(12,6))
sns.boxplot(
    data=veg_types,
    x="Diet_Type",
    y="Cooking_time",
    hue="Diet_Type",
    palette=["teal", "gold", "purple"],
    linewidth=2,
    showfliers=False,
    legend=False
)
plt.title("Q3: Cooking Time Variation", fontsize=16, fontweight="bold")
plt.xlabel("Diet Type")
plt.ylabel("Cooking Time (mins)")
plt.ylim(0, 80)
plt.xticks(rotation=20)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()
# ==========================================================
# QUESTION 4
# ==========================================================
print("\nQUESTION 4:")
print("How many dishes are Diabetic-Friendly and Sugar-Free?")
diabetic_count = df["Discrption_of_Dish"].astype(str).str.contains(
    "diabetic", case=False, na=False
).sum()
sugarfree_count = df["Discrption_of_Dish"].astype(str).str.contains(
    "sugar free|sugar-free", case=False, na=False
).sum()
print("\nQ4 RESULT")
print("Diabetic Friendly Dishes:", int(diabetic_count))
print("Sugar Free Dishes:", int(sugarfree_count))
plt.figure(figsize=(8,6))
plt.pie(
    [diabetic_count, sugarfree_count],
    labels=["Diabetic Friendly", "Sugar Free"],
    autopct="%1.1f%%",
    startangle=90,
    colors=["teal", "gold"],
    wedgeprops={"edgecolor":"white","linewidth":2}
)
plt.title("Q4: Healthy Dish Count", fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()
# ==========================================================
# QUESTION 5
# ==========================================================
print("\nQUESTION 5:")
print("What is the most common Cuisine Type for each Course?")
common_cuisine = df.groupby("Course_name")["Cuisine_name"].agg(
    lambda x: x.mode().iloc[0]
)
print("\nQ5 RESULT")
print(common_cuisine)
plt.figure(figsize=(9,5))
order_list = df["Course_name"].value_counts().index
ax = sns.countplot(
    data=df,
    x="Course_name",
    hue="Course_name",
    order=order_list,
    palette=["royalblue", "teal", "gold", "coral"],
    legend=False
)
plt.title("Q5: Dish Count by Course", fontsize=16, fontweight="bold")
plt.xlabel("Course Type")
plt.ylabel("Count")
plt.grid(axis="y", linestyle="--", alpha=0.4)
for p in ax.patches:
    ax.annotate(
        str(int(p.get_height())),
        (p.get_x()+p.get_width()/2, p.get_height()+5),
        ha="center",
        fontweight="bold"
    )
plt.tight_layout()
plt.show()
# -----------------------------
# STEP 12: SAVE CLEANED DATASET
# -----------------------------
df.to_excel("Cleaned_Food_Dataset.xlsx", index=False)
print("\n✅ Project Completed Successfully")
print("✅ Cleaned file saved as: Cleaned_Food_Dataset.xlsx")
