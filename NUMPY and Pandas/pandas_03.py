# import pandas as pd
# data=[["Atul","India","Kanpur"],
#       ["rajesh","India","Mirzapur"],
#       ["Sam","Russia","idk"]]
# df=pd.DataFrame(data,columns=["Name","Country","City"],index=["p1","p2","p3"])
# print(df)


# data={"Name":["joe","Michael","trevor","Franklin","jason","lucia"],
#       "age":[50,48,52,29,25,23],
#       "marks":[84,90,96,98,93,23]}
# df=pd.DataFrame(data,index=['s1','s2','s3','s4','s5','s6'])
# print(df)
# print(df.loc[1])
# print(df.loc[1,'Name'])



# data = {
#     'Name': ['Aman', 'Rohan', 'Rahul', 'Priya'],
#     'Age': [20, 19, 21, 20],
#     'Marks': [85, 90, 75, 95]
# }

# df = pd.DataFrame(data)

# # Drop column
# print(df.drop(columns=['Marks']))

# # Rename column and display first 2 rows
# print(df.rename(columns={'Marks': 'Score'}).head(2))

# # Count unique ages
