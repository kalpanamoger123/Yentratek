plt.figure(figsize=(6,4))
sns.countplot(x=df['target'])
plt.title("Target Distribution")
plt.show()

plt.figure(figsize=(8,6))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()