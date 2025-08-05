# task 2
#plots

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Titanic dataset from seaborn
data = sns.load_dataset('titanic')
print("Built-in Titanic dataset loaded successfully!")

# Set orange color palette
custom_palette = ['#FFA500', '#FF8C00']
sns.set_palette(custom_palette)
sns.set_style('whitegrid')

# 1. Count of Survivors
plt.figure(figsize=(6, 4))
sns.countplot(x='survived', data=data)
plt.title("Survival Count")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.ylabel("Number of Passengers")
plt.tight_layout()
plt.show()

# 2. Count by Gender
plt.figure(figsize=(6, 4))
sns.countplot(x='sex', data=data)
plt.title("Gender Distribution")
plt.xlabel("Sex")
plt.ylabel("Number of Passengers")
plt.tight_layout()
plt.show()

# 3. Gender vs Survival
plt.figure(figsize=(6, 4))
sns.countplot(x='sex', hue='survived', data=data)
plt.title("Gender-wise Survival Count")
plt.xlabel("Sex")
plt.ylabel("Count")
plt.legend(title='Survived', labels=['No', 'Yes'])
plt.tight_layout()
plt.show()

# 4. Age Distribution
plt.figure(figsize=(6, 4))
sns.histplot(data['age'].dropna(), bins=30, kde=True, color="#FFA500")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")
plt.tight_layout()
plt.show()
