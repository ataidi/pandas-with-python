import pandas as pd

data = {
    "Nom": ["Jean", "Paul", "Marie"],
    "Age": [25, 30, 22],
    "Ville": ["Kinshasa", "Goma", "Nairobi"]
}

df = pd.DataFrame(data)

print(df)