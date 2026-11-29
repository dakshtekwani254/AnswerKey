"""
Experiment 4: Four Visual Variables (Titanic Dataset)
Demonstrates multi-variable encoding in a single scatter plot:
1. Position (X: age, Y: fare)
2. Color / Hue (sex_alive: compound status of sex and alive)
3. Style / Marker (embark_town: embarkation port)
4. Size (sibsp: number of siblings/spouses aboard)
"""

import seaborn as sns
import matplotlib.pyplot as plt

# Load titanic dataset
titanic = sns.load_dataset("titanic")
titanic['sex_alive'] = titanic['sex'] + '_' + titanic['alive']

plt.figure(figsize=(14, 8))
sns.scatterplot(
    x='age',
    y='fare',
    hue='sex_alive',
    style='embark_town',
    size='sibsp',
    data=titanic,
    sizes=(20, 400),
    alpha=0.7
)

plt.xlabel('Age')
plt.ylabel('Fare')
plt.title('Age vs Fare with Sex, Alive Status, Embark Town, and Siblings Aboard')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
