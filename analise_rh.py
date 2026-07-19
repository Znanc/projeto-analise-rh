# %% [markdown]
# # Projeto de Análise de Dados com SQL e Python
# 
# ## Análise Exploratória de Dados de Recursos Humanos
# 
# **Aluno:** Zaira Nanci Zatelli Wendt
# 
# **Curso:** Visualização de Dados e Business Intelligence
# 
# **Ferramentas utilizadas:**
# - SQL (Oracle HR)
# - Python
# - Pandas
# - Matplotlib
# - Seaborn
# - Jupyter Notebook
# 
# ---
# 
# ### Objetivo
# 
# Este projeto tem como objetivo realizar uma análise exploratória de dados utilizando consultas SQL e Python, explorando informações sobre funcionários, departamentos e localização geográfica da base Oracle HR. 
# Foram aplicadas técnicas de estatística descritiva e visualização de dados para identificar padrões e gerar insights sobre a distribuição dos salários e dos colaboradores.

# %% [markdown]
# # Importação das Bibliotecas
# 
# Nesta etapa são importadas as bibliotecas necessárias para manipulação dos dados, cálculos estatísticos e construção das visualizações gráficas.

# %%
# Importação das bibliotecas

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Bibliotecas importadas com sucesso!")

# %% [markdown]
# # Carregamento da Base de Dados
# 
# Nesta etapa são carregados os arquivos CSV gerados a partir das consultas SQL. Esses dados serão utilizados em toda a análise exploratória desenvolvida no projeto.

# %%
# Carregando os arquivos CSV

query1 = pd.read_csv("dados/query_01.csv")
query2 = pd.read_csv("dados/query_02.csv")

print("Arquivos CSV carregados com sucesso!")

# %% [markdown]
# # Análise Exploratória dos Dados 
# 
# ## Visualização inicial da Base
# 
# ### Estrutura da Query 1 
# 
# Nesta etapa serão exibidas as primeiras linhas do dataset, ajudando a compreender a estrutura dos dados
# 
# 

# %%
query1.head()

# %% [markdown]
# ### Informações gerais da Base
# 
# 
# Nesta etapa serão analisados: números de registros, número de colunas, tipos de dados, valores nulos e duplicados.

# %%
# Exibe informações gerais da base
# Quantidade de linhas e colunas

print("Quantidade de linhas e colunas:")
print(f"Número de linhas: {query1.shape[0]}")
print(f"Número de colunas: {query1.shape[1]}")

print()

# Identifica nomes das colunas

print("Nomes das colunas:")
print(query1.columns)

print()

# Identifica tipos de dados

print("\nTipos de dados:")
print(query1.dtypes)

# Identifica valores nulos e duplicados

print("\nValores nulos:")
display(query1.isnull().sum())

print("\nDuplicados:")
print(query1.duplicated().sum())


# %% [markdown]
# ### Estatísticas Query 1
# 
# Análise de distribuição de salários por departamento e cargo

# %%
print("===== Medidas Estatísticas da Query 1 =====")

print("\nEstatísticas:")
display(query1.describe())

print(f"Média salarial: {query1['SALARY'].mean():.2f}")

print(f"Mediana salarial: {query1['SALARY'].median():.2f}")

print(f"Salário mínimo: {query1['SALARY'].min()}")

print(f"Salário máximo: {query1['SALARY'].max()}")

print()

print("Média salarial por departamento")

media_departamento = (
    query1.groupby("DEPARTMENT_NAME")["SALARY"]
          .mean()
          .sort_values(ascending=False)
          .round(2)
)

display(media_departamento)

print()

print("Média salarial por cargo")

media_cargo = (
    query1.groupby("JOB_TITLE")["SALARY"]
          .mean()
          .sort_values(ascending=False)
          .round(2)
)

display(media_cargo)

# %% [markdown]
# ## Visualização dos Dados — Query 1

# %% [markdown]
# ### Distribuição dos salários

# %%
# Define o tamanho da figura
plt.figure(figsize=(10, 6))

# Cria o histograma com a distribuição dos salários
sns.histplot(
    data=query1,
    x="SALARY",
    bins=10,            # Define o número de bins (intervalos) do histograma. Divide o salário em 10 intervalos
    kde=True,           # Adiciona a curva de densidade (Kernel Density Estimate) ao histograma. Exibe uma curva suave que representa a distribuição dos salários
    color="#4C72B0"   # Define a cor das barras e da curva
)

# Adiciona título e rótulos aos eixos
plt.title("Distribuição dos Salários", fontsize=16, fontweight="bold")
plt.xlabel("Salário", fontsize=12)
plt.ylabel("Quantidade de Funcionários", fontsize=12)

# Ajusta o layout para evitar sobreposição de elementos
plt.tight_layout()

# Salva o gráfico na pasta "imagens" em formato PNG com alta qualidade
plt.savefig("imagens/histograma_salarios.png",
            dpi=300,
            bbox_inches="tight")

# Exibe o gráfico
plt.show()

# %% [markdown]
# #### Interpretação
# 
# O histograma mostra que a maior parte dos funcionários está concentrada nas faixas salariais mais baixas. 
# 
# Também é possível observar poucos salários muito elevados, o que torna a distribuição assimétrica à direita. 
# 
# Esses valores mais altos podem ser analisados com maior detalhe por meio de um boxplot.

# %% [markdown]
# ### Distribuição dos salários e possíveis outliers

# %%
# Define o tamanho da figura
plt.figure(figsize=(10, 4))

# Cria o boxplot para identificar possíveis outliers
sns.boxplot(
    data=query1,
    x="SALARY",
    color="#4C72B0"
)

# Adiciona título 
plt.title("Distribuição dos Salários e Identificação de Possíveis Outliers", fontsize=16, fontweight="bold")
plt.xlabel("Salário", fontsize=12)

# Ajusta o layout para evitar sobreposição de elementos
plt.tight_layout()

# Exibe o gráfico
plt.show()

# %% [markdown]
# #### Interpretação
# 
# O boxplot mostra que a maior parte dos salários está concentrada aproximadamente entre R$ 3.000 e R$ 9.000. 
# 
# A mediana salarial encontra-se próxima de R$ 6.000. 
# 
# Também é possível observar um salário significativamente superior aos demais, identificado como um possível outlier, indicando um valor que foge do padrão da distribuição e que merece análise adicional.

# %% [markdown]
# ### Média salarial por departamento

# %%
plt.figure(figsize=(11, 6))

grafico = sns.barplot(
    x=media_departamento.values,
    y=media_departamento.index,
    hue=media_departamento.index,
    palette="Blues_r",
    legend=False
)

plt.title("Média Salarial por Departamento", fontsize=16, fontweight="bold")
plt.xlabel("Salário Médio", fontsize=12)
plt.ylabel("Departamento", fontsize=12)

# Adiciona os valores nas barras
for barra in grafico.patches:

    largura = barra.get_width()

    # Formata o número no padrão brasileiro, sem símbolo da moeda
    valor = f"{largura:,.2f}"
    valor = valor.replace(",", "X").replace(".", ",").replace("X", ".")

    # Se a barra for grande, escreve dentro
    if largura > 15000:
        grafico.text(
            largura - 300,
            barra.get_y() + barra.get_height()/2,
            valor,
            ha="right",
            va="center",
            color="white",
            fontsize=10,
            fontweight="bold"
        )

    # Caso contrário, escreve fora
    else:
        grafico.text(
            largura + 120,
            barra.get_y() + barra.get_height()/2,
            valor,
            ha="left",
            va="center",
            color="black",
            fontsize=10
        )

plt.xlim(0, media_departamento.max() * 1.15)

plt.tight_layout()

# Salva o gráfico na pasta "imagens" em formato PNG com alta qualidade
plt.savefig("imagens/media_departamento.png",
            dpi=300,
            bbox_inches="tight")

plt.show()

# %% [markdown]
# #### Interpretação
# 
# O gráfico mostra a média salarial de cada departamento da empresa. 
# 
# É possível identificar quais departamentos apresentam as maiores e menores remunerações médias, facilitando comparações entre as áreas e permitindo identificar diferenças na política salarial da organização.

# %% [markdown]
# ### Estrutura da Query 2
# 
# Nesta etapa serão exibidas as primeiras linhas do dataset, ajudando a compreender a estrutura dos dados
# 

# %%
query2.head()

# %% [markdown]
# ### Informações gerais da Base
# 
# Nesta etapa serão analisados: números de registros, número de colunas, tipos de dados, valores nulos e duplicados.

# %%

# Exibe informações gerais da base
# Quantidade de linhas e colunas

print("Quantidade de linhas e colunas:")
print(f"Número de linhas: {query2.shape[0]}")
print(f"Número de colunas: {query2.shape[1]}")

print()

# Identifica nomes das colunas

print("Nomes das colunas:")
print(query2.columns)

print()

# Identifica tipos de dados

print("\nTipos de dados:")
print(query2.dtypes)

# Identifica valores nulos e duplicados

print("\nValores nulos:")
display(query2.isnull().sum())

print("\nDuplicados:")
print(query2.duplicated().sum())


# %% [markdown]
# ## Estatísticas Query 2
# 
# Análise de salários e distribuição geográfica

# %%
print("===== Medidas Estatísticas da Query 2 =====")

print("\nEstatísticas:")                                        
display(query2.describe())

print(f"Média salarial: {query2['SALARY'].mean():.2f}")

print(f"Mediana salarial: {query2['SALARY'].median():.2f}")

print(f"Salário mínimo: {query2['SALARY'].min()}")

print(f"Salário máximo: {query2['SALARY'].max()}")

print()

print("Quantidade de funcionários por região")

# Agrupa os dados por região, conta a quantidade de funcionários
# e organiza o resultado do maior para o menor
funcionarios_regiao = (
    query2.groupby("REGION_NAME")["EMPLOYEE_ID"]
          .count()
          .sort_values(ascending=False)
)

display(funcionarios_regiao)

print()

print("Média salarial por região")

# Agrupa os dados por região, calcula a média salarial,
# organiza do maior para o menor e arredonda para duas casas decimais
media_regiao = (
    query2.groupby("REGION_NAME")["SALARY"]
          .mean()
          .sort_values(ascending=False)
          .round(2)
)

display(media_regiao)

print()


print("Quantidade de funcionários por país")

# Agrupa os dados por país, conta a quantidade de funcionários
# e organiza o resultado do maior para o menor
funcionarios_pais = (
    query2.groupby("COUNTRY_NAME")["EMPLOYEE_ID"]
          .count()
          .sort_values(ascending=False)
)

display(funcionarios_pais)

print()

print("Média salarial por país")

# Agrupa os dados por país, calcula a média salarial,
# organiza do maior para o menor e arredonda para duas casas decimais
media_pais = (
    query2.groupby("COUNTRY_NAME")["SALARY"]            
          .mean()       
          .sort_values(ascending=False)                 
          .head(10)
          .round(2)
)

display(media_pais) 

print()

print("Quantidade de funcionários por cidade")

# Agrupa os dados por cidade, conta a quantidade de funcionários
# e organiza o resultado do maior para o menor
funcionarios_cidade = (
    query2.groupby("CITY")["EMPLOYEE_ID"]
          .count()
          .sort_values(ascending=False)
)

display(funcionarios_cidade) 

print() 

print("Média salarial por cidade")

# Agrupa os dados por cidade, calcula a média salarial,
# organiza do maior para o menor e arredonda para duas casas decimais
media_cidade = (
    query2.groupby("CITY")["SALARY"]
          .mean()
          .sort_values(ascending=False)
          .round(2)
)

display(media_cidade)



# %% [markdown]
# ## Visualização dos Dados — Query 2

# %% [markdown]
# ### Funcionários por região

# %%
# Agrupa os funcionários por região
# Conta quantos funcionários existem em cada região
# Ordena do maior valor para o menor

func_regiao = (
    query2.groupby("REGION_NAME")["EMPLOYEE_ID"]  
          .count()                                
          .sort_values(ascending=False)           
)

# Define o tamanho da figura
plt.figure(figsize=(10, 5))

# Cria o gráfico de barras com a quantidade de funcionários por região
grafico = sns.barplot(
    x=func_regiao.values,
    y=func_regiao.index,
    hue=func_regiao.index,
    palette="Blues_r",
    legend=False
)

# Adiciona título e rótulos
plt.title("Quantidade de Funcionários por Região", fontsize=16, fontweight="bold")
plt.xlabel("Quantidade de Funcionários", fontsize=12)
plt.ylabel("Região", fontsize=12)

# Adiciona os valores nas barras
for barra in grafico.patches:

    largura = barra.get_width()

    grafico.text(
        largura + 0.5,
        barra.get_y() + barra.get_height()/2,
        f"{int(largura)}",
        va="center",
        fontsize=10
    )

# Cria espaço para os valores
plt.xlim(0, func_regiao.max() * 1.15)

# Ajusta o layout
plt.tight_layout()

# Exibe o gráfico
plt.show()

# %% [markdown]
# #### Interpretação
# 
# O gráfico mostra a quantidade de funcionários distribuídos por região. 
# 
# Observa-se que a América concentra um número significativamente maior de colaboradores, enquanto a Europa possui uma participação menor. 
# 
# Essas diferenças podem influenciar indicadores como média salarial, distribuição de cargos e estrutura organizacional.

# %% [markdown]
# ### Média salarial por região

# %%
# Define o tamanho da figura
plt.figure(figsize=(10, 5))

# Cria um gráfico de barras com a média salarial por região
grafico = sns.barplot(
    x=media_regiao.values,
    y=media_regiao.index,
    hue=media_regiao.index,
    palette="Blues_r",
    legend=False
)

# Adiciona um título ao gráfico
plt.title("Média Salarial por Região", fontsize=16, fontweight="bold")

# Define o nome dos eixos
plt.xlabel("Salário Médio", fontsize=12)
plt.ylabel("Região", fontsize=12)

# Adiciona os valores nas barras
for barra in grafico.patches:

    largura = barra.get_width()

    # Formata o valor no padrão brasileiro
    valor = f"{largura:,.2f}"
    valor = valor.replace(",", "X").replace(".", ",").replace("X", ".")

    grafico.text(
        largura + 80,
        barra.get_y() + barra.get_height()/2,
        valor,
        va="center",
        fontsize=10
    )

# Cria espaço à direita para os valores
plt.xlim(0, media_regiao.max() * 1.15)

# Ajusta automaticamente os espaços do gráfico
plt.tight_layout()

# Exibe o gráfico
plt.show()

# %% [markdown]
# #### Interpretação
# 
# O gráfico apresenta a média salarial dos funcionários em cada região. 
# 
# Observa-se que Europa possui uma média salarial superior à America, indicando possíveis diferenças na estrutura organizacional, nos cargos ocupados ou nas políticas de remuneração adotadas em cada localidade.

# %% [markdown]
# ### Funcionários por país

# %%
func_pais = (
    query2.groupby("COUNTRY_NAME")["EMPLOYEE_ID"]       # Agrupa os dados por país, conta a quantidade de funcionários
          .count()                                      # e organiza o resultado do maior para o menor
          .sort_values(ascending=False)
)

# Define o tamanho da figura
plt.figure(figsize=(10, 6))

# Cria um gráfico de barras com a quantidade de funcionários por país
grafico = sns.barplot(
    x=func_pais.values,
    y=func_pais.index,
    hue=func_pais.index,
    palette="Blues_r",
    legend=False
)

# Adiciona título e rótulos aos eixos
plt.title("Quantidade de Funcionários por País", fontsize=16, fontweight="bold")
plt.xlabel("Quantidade de Funcionários", fontsize=12)
plt.ylabel("País", fontsize=12)

# Adiciona os valores nas barras
for barra in grafico.patches:

    largura = barra.get_width()

    grafico.text(
        largura + 0.3,
        barra.get_y() + barra.get_height()/2,
        f"{int(largura)}",
        va="center",
        fontsize=10
    )

# Cria espaço para os valores
plt.xlim(0, func_pais.max() * 1.15)

# Ajusta o layout
plt.tight_layout()

# Exibe o gráfico
plt.show()

# %% [markdown]
# #### Interpretação
# 
# O gráfico apresenta a quantidade de funcionários por país. 
# 
# Observa-se que alguns países concentram um número maior de colaboradores, enquanto outros possuem poucos funcionários. 
# 
# Essa distribuição demonstra como a força de trabalho está organizada geograficamente na empresa.

# %% [markdown]
# ### Média salarial por país

# %%
# Define o tamanho da figura
plt.figure(figsize=(10, 5))

# Cria o gráfico de barras com a média salarial por país
grafico = sns.barplot(
    x=media_pais.values,
    y=media_pais.index,
    hue=media_pais.index,
    palette="Blues_r",
    legend=False
)

# Adiciona título e rótulos aos eixos
plt.title("Média Salarial por País", fontsize=16, fontweight="bold")
plt.xlabel("Salário Médio", fontsize=12)
plt.ylabel("País", fontsize=12)

# Adiciona os valores nas barras
for barra in grafico.patches:

    largura = barra.get_width()

    # Formata o valor no padrão brasileiro
    valor = f"{largura:,.2f}"
    valor = valor.replace(",", "X").replace(".", ",").replace("X", ".")

    grafico.text(
        largura + 80,
        barra.get_y() + barra.get_height()/2,
        valor,
        va="center",
        fontsize=10
    )

# Cria espaço para os valores
plt.xlim(0, media_pais.max() * 1.15)

# Ajusta automaticamente o layout
plt.tight_layout()

# Exibe o gráfico
plt.show()

# %% [markdown]
# #### Interpretação
# 
# O gráfico apresenta a média salarial dos funcionários por país. 
# 
# Observa-se que a Alemanha possui a maior média salarial entre os países analisados, seguida pelo Canadá e pelo Reino Unido. 
# 
# Os Estados Unidos apresentam a menor média salarial do conjunto de dados, indicando diferenças na remuneração média entre os países onde a empresa possui colaboradores.

# %% [markdown]
# ### Funcionários por cidade

# %%
# Define o tamanho da figura
plt.figure(figsize=(10, 6))

# Cria um gráfico de barras com a quantidade de funcionários por cidade
grafico = sns.barplot(
    x=funcionarios_cidade.values,
    y=funcionarios_cidade.index,
    hue=funcionarios_cidade.index,
    palette="Blues_r",
    legend=False
)

# Adiciona título e rótulos aos eixos
plt.title("Quantidade de Funcionários por Cidade", fontsize=16, fontweight="bold")
plt.xlabel("Quantidade de Funcionários", fontsize=12)
plt.ylabel("Cidade", fontsize=12)

# Adiciona os valores nas barras
for barra in grafico.patches:

    largura = barra.get_width()

    grafico.text(
        largura + 0.3,
        barra.get_y() + barra.get_height()/2,
        f"{int(largura)}",
        va="center",
        fontsize=10
    )

# Cria espaço para os valores
plt.xlim(0, funcionarios_cidade.max() * 1.15)

# Ajusta automaticamente os espaços do gráfico
plt.tight_layout()

# Exibe o gráfico
plt.show()

# %% [markdown]
# #### Interpretação
# 
# O gráfico mostra a distribuição dos funcionários por cidade. 
# 
# Observa-se que algumas cidades concentram um número maior de colaboradores, enquanto outras possuem poucos funcionários, evidenciando diferenças na distribuição geográfica da força de trabalho.

# %% [markdown]
# ### Média salarial por cidade

# %%
# Define o tamanho da figura
plt.figure(figsize=(10, 6))

# Cria um gráfico de barras com a média salarial por cidade
grafico = sns.barplot(
    x=media_cidade.values,
    y=media_cidade.index,
    hue=media_cidade.index,
    palette="Blues_r",
    legend=False
)

# Adiciona título e rótulos aos eixos
plt.title("Média Salarial por Cidade", fontsize=16, fontweight="bold")
plt.xlabel("Salário Médio", fontsize=12)
plt.ylabel("Cidade", fontsize=12)

# Adiciona os valores nas barras
for barra in grafico.patches:

    largura = barra.get_width()

    valor = f"{largura:,.2f}"
    valor = valor.replace(",", "X").replace(".", ",").replace("X", ".")

    grafico.text(
        largura + 80,
        barra.get_y() + barra.get_height()/2,
        valor,
        va="center",
        fontsize=10
    )

# Cria espaço para os valores
plt.xlim(0, media_cidade.max() * 1.15)

# Ajusta automaticamente os espaços do gráfico
plt.tight_layout()

# Salva o gráfico na pasta "imagens" em formato PNG com alta qualidade
plt.savefig("imagens/media_cidade.png",
            dpi=300,
            bbox_inches="tight")

# Exibe o gráfico
plt.show()

# %% [markdown]
# #### Interpretação
# 
# O gráfico apresenta a média salarial por cidade. 
# 
# É possível observar diferenças na remuneração média entre as localidades, indicando que algumas cidades concentram cargos com salários mais elevados ou possuem uma composição diferente de funções e níveis hierárquicos.

# %% [markdown]
# # Conclusão
# 
# A análise permitiu compreender melhor a distribuição dos salários e dos funcionários na base de dados de Recursos Humanos.
# 
# Na Query 1, foi possível observar a distribuição geral dos salários, identificar possíveis valores mais elevados por meio do boxplot e comparar a média salarial entre os departamentos. 
# 
# Os resultados mostraram diferenças importantes entre as áreas da empresa, com alguns departamentos apresentando médias salariais significativamente superiores.
# 
# Na Query 2, a análise foi ampliada para a distribuição geográfica dos funcionários. 
# 
# Foram avaliadas a quantidade de colaboradores e a média salarial por região, país e cidade. 
# 
# Os resultados indicaram que a distribuição dos funcionários e dos salários não ocorre de forma uniforme entre as localidades.
# 
# De modo geral, o projeto demonstrou como consultas SQL, análise exploratória com Pandas e visualizações com Seaborn podem ser utilizadas em conjunto para transformar dados em informações úteis para a tomada de decisão.


