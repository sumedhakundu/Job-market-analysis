import pandas as pd
import matplotlib.pyplot as plt

# I am opening my data file

df = pd.read_csv('DataAnalyst.csv')

# I want to clean the Rating column first

# Some ratings are -1 which means unknown, so I remove them

df_clean = df[df['Rating'] != -1]

# CHART 3 - Company ratings distribution

plt.figure(figsize=(10, 6))
plt.hist(df_clean['Rating'], bins=20, color='green', edgecolor='black')
plt.title('Distribution of Company Ratings for Data Analyst Jobs')
plt.xlabel('Company Rating')
plt.ylabel('Number of Companies')
plt.tight_layout()
plt.savefig('chart3_ratings.png')
plt.show()
print("Chart 3 saved!")