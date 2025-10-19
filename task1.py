import pandas as pd
import matplotlib.pyplot as plt

# Sample population data (India, in millions)
data = {
    'Age Group': ['0-14', '15-24', '25-54', '55-64', '65+'],
    'Population': [373, 250, 600, 120, 80]
}

df = pd.DataFrame(data)

# Create figure
plt.figure(figsize=(10,6))

# Bar colors
colors = ['skyblue', 'lightgreen', 'orange', 'violet', 'salmon']

# Plot bar chart
bars = plt.bar(df['Age Group'], df['Population'], color=colors, edgecolor='black')

# Add text labels on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height + 5, f'{height}', ha='center', fontsize=12)

# Titles and labels
plt.title("Population Distribution by Age Group in India (Millions)", fontsize=16)
plt.xlabel("Age Group", fontsize=14)
plt.ylabel("Population (Millions)", fontsize=14)

# Show grid
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.show()
