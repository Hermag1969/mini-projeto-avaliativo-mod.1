# Pipeline de Sanitização de Dados - Olist 

Este projeto foi desenvolvido como o Mini-Projeto Avaliativo do Módulo 1 do curso de Machine Learning e Visão Computacional. O objetivo principal é construir um pipeline de extração, tratamento e limpeza de dados (ETL) utilizando apenas recursos nativos do Python, sem o uso de bibliotecas externas como o Pandas.

## Descrição do Projeto

O script realiza a leitura e a sanitização de dois grandes lotes de dados da empresa Olist:

1. Produtos (`olist_products_dataset.csv`):
Tratamento de valores nulos em categorias (substituídos por "Sem Categoria");
Padronização de strings para letras minúsculas;
Remoção de espaços em branco e limpeza de caracteres especiais via Expressões Regulares (Regex).
Dimensões físicas nulas foram corrigidas para `0` para preservar a integridade dos registros para painéis de BI.

2. Pedidos (`olist_orders_dataset.csv`):
Conversão de strings de data para o formato brasileiro (`DD/MM/AAAA`) utilizando o módulo `datetime` e análise lógica de consistência nas datas de entrega.

## Guia de Execução
Para rodar este projeto localmente, siga os passos abaixo:

1. Certifique-se de ter o **Python 3.x** instalado em sua máquina.
2. Baixe os arquivos da base de dados (`olist_products_dataset.csv` e `olist_orders_dataset.csv`) e coloque-os na mesma pasta do arquivo `main.py`.
3. Abra o terminal ou prompt de comando na pasta do projeto.
4. Execute o seguinte comando: python main.py ou py main.py

## Reflexão Teórica: Qualidade de Dados e Machine Learning

No desenvolvimento de sistemas inteligentes, a etapa de preparação e limpeza de dados é fundamental, sustentada pelo clássico princípio computacional Garbage In, Garbage Out (Lixo Entra, Lixo Sai). Modelos de Machine Learning dependem diretamente da qualidade dos dados históricos para aprender padrões reais. Se injetarmos metadados brutos que contenham ruídos, strings mal formatadas ou múltiplos valores ausentes sem o devido tratamento, o modelo de Inteligência Artificial tenderá a aprender comportamentos erráticos ou irrelevantes.

Essa falta de padronização pode induzir os algoritmos ao fenômeno do Overfitting (sobreajuste), onde o modelo decora as imperfeições, ruídos e exceções da base de dados "suja" em vez de aprender a regra geral do negócio. Como consequência, a IA apresentará um ótimo desempenho nos dados de treino, mas falhará gravemente ao tentar prever situações do mundo real. Portanto, construir pipelines robustos de sanitização garante a consistência estatística necessária para que os futuros modelos preditivos sejam imparciais, precisos e seguros para a tomada de decisões automatizadas.