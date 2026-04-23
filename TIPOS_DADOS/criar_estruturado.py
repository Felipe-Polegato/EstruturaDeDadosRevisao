# DADOS ESTRUTURADOS
# CRIAÇÃO DE ARQUIVOS ESTRUTURADOS

# pip install pandas
# pip install openpyxl

import pandas as pd

# Estrutura de dicionário
dados_planilha = {
    'Nome': ['Alice', 'Bob', 'Charlie'],
    'Idade': [25, 30, 35],
    'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte']
}

# Criar um DataFrame a partir do dicionário
df_planilha = pd.DataFrame(dados_planilha)
print(df_planilha)

with pd.ExcelWriter('dados_estruturados.xlsx') as writer:
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturada", index=False)