import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv('All_Diets.csv')

# Clean column names
df.columns = df.columns.str.strip()

# Handle missing values
numeric_cols = ['Protein(g)', 'Carbs(g)', 'Fat(g)']
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

print("=== Dataset Info ===")
print(df.head())
print(df.shape)

# 1. Average macronutrient content per diet type
avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()
print("\n=== Average Macronutrients per Diet Type ===")
print(avg_macros)

# 2. Top 5 protein-rich recipes per diet type
top_protein = df.sort_values('Protein(g)', ascending=False).groupby('Diet_type').head(5)
print("\n=== Top 5 Protein-Rich Recipes per Diet Type ===")
print(top_protein[['Diet_type', 'Recipe_name', 'Protein(g)']])

# 3. Diet type with highest protein
highest_protein_diet = avg_macros['Protein(g)'].idxmax()
print(f"\n=== Diet with Highest Protein: {highest_protein_diet} ===")

# 4. Most common cuisines per diet type
common_cuisines = df.groupby('Diet_type')['Cuisine_type'].agg(lambda x: x.value_counts().index[0])
print("\n=== Most Common Cuisine per Diet Type ===")
print(common_cuisines)

# 5. New metrics
df['Protein_to_Carbs_ratio'] = df['Protein(g)'] / (df['Carbs(g)'] + 0.001)
df['Carbs_to_Fat_ratio'] = df['Carbs(g)'] / (df['Fat(g)'] + 0.001)
print("\n=== New Metrics Added ===")
print(df[['Recipe_name', 'Protein_to_Carbs_ratio', 'Carbs_to_Fat_ratio']].head())

os.makedirs('visualizations', exist_ok=True)

# VISUALIZATION 1 - Bar chart
plt.figure(figsize=(12, 6))
avg_macros.plot(kind='bar', figsize=(12, 6))
plt.title('Average Macronutrient Content by Diet Type')
plt.ylabel('Amount (g)')
plt.xlabel('Diet Type')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('visualizations/bar_chart_macros.png')
plt.show()
print("Bar chart saved!")

# VISUALIZATION 2 - Heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(avg_macros, annot=True, fmt='.1f', cmap='YlOrRd')
plt.title('Macronutrient Heatmap by Diet Type')
plt.tight_layout()
plt.savefig('visualizations/heatmap_macros.png')
plt.show()
print("Heatmap saved!")

# VISUALIZATION 3 - Scatter plot
plt.figure(figsize=(12, 6))
sns.scatterplot(data=top_protein, x='Protein(g)', y='Carbs(g)',
                hue='Diet_type', s=100)
plt.title('Top 5 Protein-Rich Recipes Distribution')
plt.tight_layout()
plt.savefig('visualizations/scatter_protein.png')
plt.show()
print("Scatter plot saved!")

print("\n=== All Analysis Complete! ===")
