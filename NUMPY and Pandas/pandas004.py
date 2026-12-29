import pandas as pd
import numpy as np

# df1 = pd.DataFrame({
#     'Name': ['Ishaan', 'Avika', 'Naman', 'Kartikey', 'Rohan'],
#     'Maths': [85, 90, 78, 92, 88],
#     'Python': [80, 85, 82, 88, 84]
# })

# df1['Total Marks'] = df1['Maths'] + df1['Python']
# average_total_marks = df1['Total Marks'].mean()
# print(f"Average Total Marks: {average_total_marks}")

# df = pd.DataFrame()
# df[['Maths', 'Python', 'Total Marks']] = df1[['Maths', 'Python', 'Total Marks']]
# print("\nUpdated DataFrame with Marks:")
# print(df)

# print(df['Maths'] > 80)




# data = [10, 20, 30, 40]

# s = pd.Series(data)

# print(s)

# creating custom index
data=[10,20,30,40]
s=pd.Series(data,index=['A','B','C','D'])
print(s)
