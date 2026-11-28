# Python & Data Wrangling — Week 3

## 📌 Project Overview

This project is part of **Week 3: Python & Data Wrangling**. The main objective is to use Python and Pandas to inspect, clean, transform, filter, and visualize a messy dataset.

The project uses an exercise dataset containing information such as exercise duration, date, pulse, maximum pulse, and calories burned.

The dataset is cleaned by handling missing values, removing duplicate records, correcting inconsistent data, creating new columns, filtering records, and generating visualizations using Matplotlib and Seaborn.

---

## 🎯 Objectives

The main objectives of this project are:

- Learn Python basics for data analysis.
- Read and analyze an Excel dataset using Pandas.
- Inspect rows, columns, data types, and missing values.
- Handle missing data.
- Remove duplicate records.
- Clean and convert date values.
- Identify and correct abnormal data values.
- Filter rows based on conditions.
- Create new calculated columns.
- Generate statistical summaries.
- Create data visualizations using Matplotlib and Seaborn.
- Export the cleaned dataset.

---

## 🛠️ Technologies Used

- **Python**
- **Pandas**
- **Matplotlib**
- **Seaborn**
- **OpenPyXL**
- **VS Code**
- **GitHub**

---

## 📂 Project Structure

```text
Week_3_Python_Data_Wrangling/
│
├── week3 data.csv.xlsx
├── main.py
├── cleaned_week3_dataset.csv
├── cleaned_week3_dataset.xlsx
└── README.md
```

---

## 📊 Dataset

The dataset contains exercise-related information with the following columns:

| Column | Description |
|---|---|
| `Duration` | Duration of the exercise |
| `Date` | Date of the exercise |
| `Pulse` | Average pulse during exercise |
| `Maxpulse` | Maximum pulse during exercise |
| `Calories` | Calories burned during exercise |

The original dataset contains **32 rows and 5 columns**.

---

## 🔍 Data Cleaning Performed

### 1. Missing Values

Missing values were identified using:

```python
df.isnull().sum()
```

Missing `Calories` values were handled using the mean:

```python
df["Calories"] = df["Calories"].fillna(
    df["Calories"].mean()
)
```

The missing date was also handled appropriately.

---

### 2. Date Cleaning

The `Date` column contained inconsistent date formats.

The values were cleaned and converted into proper datetime format:

```python
df["Date"] = (
    df["Date"]
    .astype(str)
    .str.replace("'", "", regex=False)
)

df["Date"] = pd.to_datetime(
    df["Date"],
    format="mixed"
)
```

---

### 3. Duplicate Records

Duplicate records were checked using:

```python
df.duplicated().sum()
```

Duplicate rows were removed using:

```python
df = df.drop_duplicates()
```

---

### 4. Abnormal Data

An abnormal duration value was identified during data inspection.

The value `450` was corrected to `45` based on the surrounding exercise-duration records.

```python
df.loc[
    df["Duration"] == 450,
    "Duration"
] = 45
```

---

## ➕ New Columns Created

### Pulse Difference

A new column was created to calculate the difference between maximum pulse and average pulse:

```python
df["Pulse_Difference"] = (
    df["Maxpulse"] - df["Pulse"]
)
```

### Duration Category

Exercise duration was categorized into Short and Long:

```python
df["Duration_Category"] = df["Duration"].apply(
    lambda x: "Short" if x < 60 else "Long"
)
```

---

## 🔎 Data Filtering

Rows with pulse greater than 105 were filtered using:

```python
high_pulse = df[df["Pulse"] > 105]
```

Multiple conditions can also be used:

```python
result = df[
    (df["Duration"] == 60) &
    (df["Pulse"] > 105)
]
```

---

## 📈 Data Visualization

### Matplotlib

A line graph was created to visualize calories burned over time:

```python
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
```

### Seaborn Histogram

A histogram was created to understand the distribution of calories:

```python
sns.histplot(
    df["Calories"],
    kde=True
)

plt.title("Calories Distribution")
plt.xlabel("Calories")
plt.ylabel("Frequency")

plt.show()
```

### Scatter Plot

A scatter plot was created to compare Pulse and Maximum Pulse:

```python
sns.scatterplot(
    data=df,
    x="Pulse",
    y="Maxpulse"
)

plt.title("Pulse vs Maximum Pulse")
plt.xlabel("Pulse")
plt.ylabel("Maximum Pulse")

plt.show()
```

---

## 📋 Statistical Analysis

The `describe()` function was used to generate statistical information:

```python
df.describe()
```

This provides information such as:

- Count
- Mean
- Standard deviation
- Minimum
- Maximum
- Quartiles

---

## 💾 Output Files

After completing the data-cleaning process, the cleaned dataset is exported into:

```text
cleaned_week3_dataset.csv
```

and

```text
cleaned_week3_dataset.xlsx
```

These files contain the cleaned and transformed data.

---

## ▶️ How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project

Open the project folder in **VS Code**.

### Step 3: Install required libraries

```bash
pip install pandas openpyxl matplotlib seaborn
```

### Step 4: Run the Python program

```bash
python main.py
```

### Step 5: View the results

The program will:

1. Read the dataset.
2. Display the dataset information.
3. Check missing values.
4. Clean the data.
5. Remove duplicates.
6. Create new columns.
7. Filter records.
8. Display statistical information.
9. Generate graphs.
10. Save the cleaned datasets.

---

## 📌 Key Learning Outcomes

Through this project, I learned how to:

- Work with Pandas DataFrames.
- Read Excel files using Python.
- Inspect and understand datasets.
- Detect and handle missing values.
- Remove duplicate records.
- Clean date values.
- Identify abnormal data.
- Filter DataFrame records.
- Create calculated columns.
- Perform basic statistical analysis.
- Create visualizations using Matplotlib and Seaborn.
- Export cleaned data into CSV and Excel formats.

---

## 🚀 Future Improvements

The project can be further improved by:

- Adding more data validation.
- Detecting outliers automatically.
- Creating interactive dashboards.
- Performing deeper statistical analysis.
- Adding more visualization techniques.
- Automating the complete data-cleaning pipeline.

---

## 👨‍💻 Author

**Praneeth Vemula**

This project was completed as part of **Week 3: Python & Data Wrangling**.

---

## 📄 License

This project is created for **educational and learning purposes**.
