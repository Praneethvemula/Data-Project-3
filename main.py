import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================================
# 1. READ THE DATASET
# ==========================================

df = pd.read_excel("week3 data.csv.xlsx")

print("Original Dataset:")
print(df)


# ==========================================
# 2. BASIC INFORMATION
# ==========================================

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
df.info()


# ==========================================
# 3. CHECK MISSING VALUES
# ==========================================

print("\nMissing Values:")
print(df.isnull().sum())


# ==========================================
# 4. HANDLE MISSING CALORIES
# ==========================================

df["Calories"] = df["Calories"].fillna(
    df["Calories"].mean()
)


# ==========================================
# 5. HANDLE MISSING DATE
# ==========================================

df["Date"] = df["Date"].fillna("'2020/12/22'")


# ==========================================
# 6. CLEAN DATE COLUMN
# ==========================================

df["Date"] = (
    df["Date"]
    .astype(str)
    .str.replace("'", "", regex=False)
)

df["Date"] = pd.to_datetime(
    df["Date"],
    format="mixed"
)


# ==========================================
# 7. CHECK DUPLICATES
# ==========================================

print("\nNumber of Duplicate Rows:")
print(df.duplicated().sum())


# ==========================================
# 8. REMOVE DUPLICATES
# ==========================================

df = df.drop_duplicates()


# ==========================================
# 9. FIX ABNORMAL DURATION
# ==========================================

df.loc[
    df["Duration"] == 450,
    "Duration"
] = 45


# ==========================================
# 10. CREATE NEW COLUMN
# ==========================================

df["Pulse_Difference"] = (
    df["Maxpulse"] - df["Pulse"]
)


# ==========================================
# 11. CREATE DURATION CATEGORY
# ==========================================

df["Duration_Category"] = df["Duration"].apply(
    lambda x: "Short" if x < 60 else "Long"
)


# ==========================================
# 12. FILTER DATA
# ==========================================

high_pulse = df[df["Pulse"] > 105]

print("\nExercises with Pulse Greater Than 105:")
print(high_pulse)


# ==========================================
# 13. STATISTICS
# ==========================================

print("\nStatistical Summary:")
print(df.describe())


# ==========================================
# 14. CHECK CLEANED DATA
# ==========================================

print("\nCleaned Dataset:")
print(df)


# ==========================================
# 15. SAVE CLEANED DATA
# ==========================================

df.to_csv(
    "cleaned_week3_dataset.csv",
    index=False
)

df.to_excel(
    "cleaned_week3_dataset.xlsx",
    index=False
)


# ==========================================
# 16. MATPLOTLIB VISUALIZATION
# ==========================================

plt.plot(
    df["Date"],
    df["Calories"]
)

plt.title("Calories Burned Over Time")
plt.xlabel("Date")
plt.ylabel("Calories")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# ==========================================
# 17. SEABORN VISUALIZATION
# ==========================================

sns.histplot(
    df["Calories"],
    kde=True
)

plt.title("Calories Distribution")
plt.xlabel("Calories")
plt.ylabel("Frequency")

plt.show()


# ==========================================
# 18. SCATTER PLOT
# ==========================================

sns.scatterplot(
    data=df,
    x="Pulse",
    y="Maxpulse"
)

plt.title("Pulse vs Maximum Pulse")
plt.xlabel("Pulse")
plt.ylabel("Maximum Pulse")

plt.show()


print("\nData cleaning completed successfully!")