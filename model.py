import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Sample training data
data = {
    'BMI': [16, 18, 22, 27, 30, 35],
    'Category': ['Underweight', 'Normal', 'Normal', 'Overweight', 'Obese', 'Obese']
}

df = pd.DataFrame(data)

X = df[['BMI']]
y = df['Category']

model = DecisionTreeClassifier()
model.fit(X, y)

def predict_bmi_category(bmi):
    return model.predict([[bmi]])[0]
