# DADOS SEMI ESTRUTURADOS
# JSON

import pandas as pd

# Estrutura de dicionário
dados_json = {
    'Nome': ['Alice', 'Bob', 'Charlie'],
    'Idade': [25, 30, 35],
    'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte']
}

df_json = pd.DataFrame(dados_json)
print(df_json)

df_json.to_json('dadosSemi.json', orient='records', lines=False)