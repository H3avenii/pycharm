import pandas as pd

data = {

    "name": ["Amy", "Bob", "Cathy"],

    "age": [23, 25, 22],

    "score": [88, 92, 79]

}

df = pd.DataFrame(data)

print(df)