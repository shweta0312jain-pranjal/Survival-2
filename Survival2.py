import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Titanic Dataset.csv')
print(data.head(5))

plt.figure()
sns.boxplot(data = data, x = 'Embarked', y = 'Age')
plt.title('Embarked vs Age')
plt.show()

plt.figure()
plt.scatter(x = data['Fare'], y = data['Survived'])
plt.ylabel('Survived')
plt.xlabel('Fare')
plt.show()

plt.figure()
plt.scatter(x = data['Parch'], y = data['Survived'])
plt.ylabel('Survived')
plt.xlabel('Parch')
plt.show()

plt.figure()
plt.scatter(x = data['SibSp'], y = data['Survived'])
plt.ylabel('Survived')
plt.xlabel('SibSp')
plt.show()

association_categorical = pd.crosstab(data['Gender'], data['Embarked'])
print(association_categorical)