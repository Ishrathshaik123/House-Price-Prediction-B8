import pandas as pd
import numpy as np
import pickle

from sklearn.preprocessing import OrdinalEncoder
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction import DictVectorizer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from xgboost import XGBRegressor


# -------------------- Load Data --------------------
df = pd.read_csv("data/india_housing_prices.csv")

# -------------------- Drop Irrelevant Columns --------------------
df.drop(['ID', 'Locality'], axis=1, inplace=True)

# -------------------- Ordinal Encoding --------------------
ordinal_columns = [
    'Property_Type',
    'Furnished_Status',
    'Public_Transport_Accessibility',
    'Facing',
    'Security'
]

categories = [
    ['Apartment', 'Independent House', 'Villa'],
    ['Unfurnished', 'Semi-furnished', 'Furnished'],
    ['Low', 'Medium', 'High'],
    ['South', 'East', 'West', 'North'],
    ['No', 'Yes']
]

encoder = OrdinalEncoder(categories=categories)
df[ordinal_columns] = encoder.fit_transform(df[ordinal_columns])

# -------------------- Lowercase categorical text --------------------
categorical_cols = df.select_dtypes(include='object').columns
for col in categorical_cols:
    df[col] = df[col].str.lower()

# -------------------- Reduce data size (optional) --------------------
df_sampled = df.sample(frac=0.4, random_state=1)

# -------------------- TARGET & FEATURES --------------------
# Target
y = df_sampled['Price_in_Lakhs']

# Features
X = df_sampled.drop('Price_in_Lakhs', axis=1)

# DictVectorizer
train_dicts = X_train.to_dict(orient='records')
test_dicts = X_test.to_dict(orient='records')

dv = DictVectorizer(sparse=False)
X_train = dv.fit_transform(train_dicts)
X_test = dv.transform(test_dicts)

# Train XGBoost
model = XGBRegressor(
    n_estimators=150,
    max_depth=8,
    learning_rate=0.1,
    random_state=1,
    objective='reg:squarederror'
)

model.fit(X_train, y_train)

# Save model
with open("model.bin", "wb") as f:
    pickle.dump((dv, model), f)

print("Model saved successfully")
