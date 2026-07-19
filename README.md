# Projeto de Análise de Dados com SQL e Python

## Aluna

**Nome:** Zaira Nanci Zatelli Wendt

**Turma:** Visualização de Dados e Business Intelligence

---

# Objetivo do trabalho

Este projeto tem como objetivo aplicar conceitos de Banco de Dados, SQL e Análise Exploratória de Dados (EDA) utilizando a base HR.

Inicialmente foram desenvolvidas consultas SQL para extrair informações do banco de dados. Em seguida, os resultados foram importados para o Python, onde foram realizadas análises estatísticas e construídas visualizações gráficas para facilitar a interpretação dos dados.

O trabalho demonstra a integração entre SQL e Python como ferramenta para transformar dados em informações úteis para apoio à tomada de decisão.

---

# Explicação das tabelas utilizadas

O projeto utiliza dados da base Oracle HR, um banco de dados utilizado para fins educacionais que representa informações de Recursos Humanos.

As principais informações utilizadas foram:

- Funcionários (Employees)
- Departamentos (Departments)
- Cargos (Jobs)
- Localizações (Locations)
- Países (Countries)
- Regiões (Regions)

Essas tabelas foram relacionadas por meio de comandos SQL para permitir análises sobre salários, departamentos e distribuição geográfica dos colaboradores.

---

# Resumo das consultas SQL

## Query 1

A primeira consulta realiza a união das tabelas de funcionários, departamentos e cargos.

Seu objetivo é disponibilizar informações para análise salarial dos colaboradores, permitindo identificar:

- departamento de cada funcionário;
- cargo ocupado;
- salário;
- comparação salarial entre departamentos.

---

## Query 2

A segunda consulta amplia a análise adicionando informações de localização.

São relacionadas as tabelas de funcionários, departamentos, localidades, países e regiões.

Essa consulta permite analisar:

- quantidade de funcionários por região;
- quantidade de funcionários por país;
- quantidade de funcionários por cidade;
- média salarial por localização.

---

# Explicação da análise feita em Python

Após a execução das consultas SQL, os resultados foram exportados em formato CSV e analisados utilizando Python.

Durante a análise foram utilizadas as bibliotecas:

- Pandas para manipulação dos dados;
- Matplotlib para criação dos gráficos;
- Seaborn para visualizações estatísticas.

As seguintes etapas foram realizadas:

- carregamento dos arquivos;
- visualização dos dados;
- informações gerais e verificação de valores ausentes e duplicados;
- cálculo de estatísticas descritivas;
- agrupamentos por departamento, região, país e cidade;
- construção de gráficos para facilitar a interpretação dos resultados.

---

# Principais resultados encontrados

A análise permitiu compreender como os funcionários da base HR estão distribuídos em relação aos salários, departamentos e localidades.

Na primeira consulta foi possível identificar a distribuição salarial dos colaboradores, calcular medidas estatísticas (média, mediana, mínimo e máximo) e comparar a média dos salários entre os diferentes departamentos. Os gráficos também permitiram visualizar a dispersão dos salários e identificar possíveis valores atípicos.

Na segunda consulta foi analisada a distribuição geográfica dos funcionários. Foram identificadas a quantidade de colaboradores por região, país e cidade, além da média salarial em cada uma dessas localidades. Os gráficos facilitaram a comparação entre as diferentes unidades da empresa e mostraram como os salários variam conforme a localização.

Os resultados demonstram como a combinação entre SQL e Python possibilita transformar dados em informações organizadas e de fácil interpretação, auxiliando análises gerenciais e processos de tomada de decisão.

---

# Exemplos de gráficos

## Distribuição dos salários

![Distribuição dos salários](imagens/histograma_salarios.png)

## Média salarial por departamento

![Média salarial por departamento](imagens/media_departamento.png)

## Média salarial por cidade

![Média salarial por cidade](imagens/media_cidade.png)

# Como executar o projeto

## 1. Clonar o repositório

```bash
git clone https://github.com/Znanc/projeto-analise-rh.git
```

## 2. Instalar as bibliotecas

```bash
pip install pandas matplotlib seaborn
```

## 3. Abrir o projeto

Abra o arquivo `analise_rh.ipynb` no Visual Studio Code ou Jupyter Notebook.

## 4. Executar o notebook

Execute todas as células em sequência para reproduzir as análises e gráficos.

---

# Sugestões de melhoria

Algumas melhorias que podem ser implementadas em versões futuras:

- incluir novas consultas SQL com indicadores de Recursos Humanos;
- desenvolver dashboards interativos utilizando Power BI;
- adicionar filtros dinâmicos para facilitar as análises;
- automatizar a atualização dos dados diretamente do banco de dados;
- ampliar as análises utilizando mais tabelas da base Oracle HR.

---

# Tecnologias utilizadas

- SQL
- Python
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook
- Visual Studio Code
- Git
- GitHub