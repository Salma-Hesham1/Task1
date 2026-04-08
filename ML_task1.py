import matplotlib.pyplot as plt
import seaborn as sns
df=sns.load_dataset("iris")
print(df.head())
print(df.info())
print(df.describe())

sns.boxplot(data=df, x='species', y='petal_length', hue='species')
plt.title("Sepal length distribution by species")
plt.show()
plt.figure()


sns.lineplot(data=df,x='sepal_length',y='petal_length',hue='species')
plt.title("Relation between sepal length and petal length ")
plt.show()