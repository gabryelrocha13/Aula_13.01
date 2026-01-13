import pandas as pd

data = {
    'Nome': ['Maria', 'João', 'Isabela'],
    'Idade': [20, 42, 39],
    'Gênero': ['F','M', 'F'],
    'Altura': [1.65, 1.74, 1.8]
}

print(data)
df = pd.DataFrame(data)

print(df)

print('\nVariável qualitativa nominal')
print(df['Nome'])

print('\nVariável quantitativa contínua')
print(df['Altura'])

print('\nVariável qualitativa ordinal')
print(df['Gênero'])

print('\nVariável quantitativa discreta')
print(df['Idade'])

