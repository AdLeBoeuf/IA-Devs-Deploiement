import pandas as pd
import io
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

with open('Dataset.csv', 'r') as f:
    lines = f.readlines()

clean_lines = []
for line in lines:
    line = line.strip()
    parts = line.replace('"', '').split(',')
    clean_parts = [p for p in parts[:7]]
    
    if len(clean_parts) == 7:
        clean_lines.append(",".join(clean_parts))

csv_content = "\n".join(clean_lines)
df = pd.read_csv(io.StringIO(csv_content))

df.to_csv('cleaned_dataset.csv', index=False)
df = df.dropna()

X = df[['nb_mots', 'nb_pieces_jointes', 'client_premium', 'incident_production', 'heure_ouvree']]
y = df['urgent']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

joblib.dump(model, 'model.pkl')
print("Model saved to model.pkl")
