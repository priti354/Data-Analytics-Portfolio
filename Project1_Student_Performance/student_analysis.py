import pandas as pd
import matplotlib.pyplot as plt

# 1. CSV डेटा पढ़ें
df = pd.read_csv('students.csv')

# 2. डेटा की सफाई (Duplicates हटाएं और खाली नंबरों की जगह 0 भरें)
df = df.drop_duplicates()
df = df.fillna(0)

# 3. Total, Average और Grade निकालें
df['Total'] = df['Math'] + df['Science'] + df['English']
df['Average'] = (df['Total'] / 3).round(2)

def get_grade(avg):
    if avg >= 85: return 'A'
    elif avg >= 70: return 'B'
    elif avg >= 50: return 'C'
    else: return 'Fail'

df['Grade'] = df['Average'].apply(get_grade)

# 4. साफ डेटा को नई CSV और Excel में सेव करें
df.to_csv('cleaned_students.csv', index=False)
df.to_excel('cleaned_students.xlsx', index=False)
print("Data Cleaned Successfully!\n", df)

# 5. Matplotlib से चार्ट बनाएं और सेव करें
plt.bar(df['Name'], df['Average'], color='skyblue')
plt.title('Student Average Marks')
plt.xlabel('Students')
plt.ylabel('Average Score')
plt.savefig('student_chart.png')
print("Chart saved as student_chart.png")