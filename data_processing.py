import pandas as pd
# 1. Load dataset
df = pd.read_csv("Book1.csv")
print("Original Dataset:")
print(df)

# 2. Inspect dataset
print("\nDataset Information:")
print(df.info())
print("\nStatistical Summary:")
print(df.describe())

# 3. Handle incorrect data types
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')

# 4. Handle missing values
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
df['Attendance'] = df['Attendance'].fillna(df['Attendance'].mean())

# 5. Remove duplicate records
df = df.drop_duplicates()

# 6. Data filtering
print("\nStudents with Marks above 80:")
print(df[df['Marks'] > 80])

# 7. Data sorting
print("\nStudents Sorted by Marks:")
print(df.sort_values(by='Marks', ascending=False))

# 8. Grouping data
print("\nDepartment-wise Average Marks:")
print(df.groupby('Department')['Marks'].mean())

# 9. Statistical analysis
print("\nMean Marks:", df['Marks'].mean())
print("Maximum Marks:", df['Marks'].max())
print("Minimum Marks:", df['Marks'].min())

# 10. Save cleaned dataset
df.to_csv("cleaned_student_data.csv", index=False)
print("\nPreprocessing Completed Successfully!")