import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, classification_report
from sklearn.preprocessing import StandardScaler

# Generate synthetic data
np.random.seed(42)
n_samples = 1000
data = {
    'credit_score': np.random.randint(300, 850, n_samples),
    'income': np.random.normal(50000, 20000, n_samples),
    'loan_amount': np.random.normal(20000, 10000, n_samples),
    'age': np.random.randint(20, 70, n_samples),
    'defaulted': np.random.choice([0, 1], n_samples, p=[0.8, 0.2])  # 20% default rate
}
df = pd.DataFrame(data)

# Data preprocessing
scaler = StandardScaler()
df[['credit_score', 'income', 'loan_amount', 'age']] = scaler.fit_transform(df[['credit_score', 'income', 'loan_amount', 'age']])

# Split data into training and testing sets
X = df.drop('defaulted', axis=1)
y = df['defaulted']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train a logistic regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:\n", cm)
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# Visualization 1: Pairplot of features with default status
sns.pairplot(df, hue='defaulted', vars=['credit_score', 'income', 'loan_amount', 'age'])
plt.suptitle("Pairplot of Features with Default Status", y=1.02)
plt.savefig('pairplot.png') # Save the figure
plt.close()

# Visualization 2: Distribution of Credit Score by Default Status
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='credit_score', hue='defaulted', kde=True)
plt.title('Distribution of Credit Score by Default Status')
plt.xlabel('Credit Score (Scaled)')
plt.ylabel('Frequency')
plt.savefig('credit_score_distribution.png') # Save the figure
plt.close()

# Visualization 3: Boxplot of Loan Amount by Default Status
plt.figure(figsize=(8, 6))
sns.boxplot(x='defaulted', y='loan_amount', data=df)
plt.title('Boxplot of Loan Amount by Default Status')
plt.xlabel('Defaulted (0: No, 1: Yes)')
plt.ylabel('Loan Amount (Scaled)')
plt.savefig('loan_amount_boxplot.png') # Save the figure
plt.close()

# Visualization 4: Correlation heatmap
correlation_matrix = df.corr()
plt.figure(figsize=(8, 6))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm')
plt.title('Correlation Matrix of Features')
plt.savefig('correlation_heatmap.png') # Save the figure
plt.close()

print("Visualizations saved as pairplot.png, credit_score_distribution.png, loan_amount_boxplot.png, and correlation_heatmap.png")