import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('train.csv')

# Drop columns with >40% missing values
threshold = 0.4 * len(df)
df_cleaned = df.dropna(thresh=len(df)-threshold, axis=1)

# Fill missing numerical values with median
df_cleaned = df_cleaned.fillna(df_cleaned.median(numeric_only=True))

# Create Visualization
plt.figure(figsize=(10, 6))
sns.histplot(df_cleaned['SalePrice'], kde=True)
plt.title('Distribution of House Sale Prices')
plt.savefig('Task1_Visualization.png') # This saves the image
plt.show()