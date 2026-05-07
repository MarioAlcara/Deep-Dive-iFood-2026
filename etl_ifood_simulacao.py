import pandas as pd
import random
from datetime import datetime, timedelta

# 1. Configuração dos dados simulados
categorias = ['Pizza', 'Lanches', 'Japonesa', 'Brasileira', 'Doces & Bolos']
status_opcoes = ['Concluído', 'Cancelado', 'Em preparo']
cidades = ['Santo André', 'São Bernardo do Campo', 'São Caetano do Sul', 'São Paulo']

data_inicial = datetime(2025, 1, 1)
registros = []

# 2. Gerando 500 pedidos aleatórios
for i in range(500):
    data_pedido = data_inicial + timedelta(days=random.randint(0, 500)) # Espalha entre 2025 e 2026
    categoria = random.choice(categorias)
    valor = round(random.uniform(25.0, 150.0), 2)
    tempo = random.randint(20, 60)
    status = random.choices(status_opcoes, weights=[85, 10, 5])[0] # 85% concluídos
    unidade = random.choice(cidades)
    
    registros.append([data_pedido, categoria, valor, tempo, status, unidade])

# 3. Criando o DataFrame (Tabela no Python)
df_ifood = pd.DataFrame(registros, columns=['data_pedido', 'categoria_comida', 'valor_pedido', 'tempo_entrega_minutos', 'status_pedido', 'unidade_atendimento'])

# EXIBIR OS PRIMEIROS DADOS
print("Dados gerados com sucesso!")
print(df_ifood.head())

# 4. SALVAR EM CSV (Para importar no Power BI caso não queira conectar o SQL direto agora)
df_ifood.to_csv('dados_ifood_2026.csv', index=False, sep=';', encoding='latin1')
print("Arquivo CSV criado para o Power BI!")