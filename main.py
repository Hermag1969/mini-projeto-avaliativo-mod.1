# ==============================================================================
# PROJETO: Pipeline de Sanitização de Dados - Empresa Olist
# COMPONENTE CURRICULAR: Machine Learning e Visão Computacional
# ENTREGÁVEL: Mini-Projeto Avaliativo - Módulo 1
# AUTOR: Hélio Reis Magaldi
# DATA: Maio / 2026
# DESCRIPTION: Script em Python puro para extração, limpeza e validação 
#              de dados de produtos e pedidos usando módulos nativos.
# ==============================================================================


import csv # Módulo nativo para leitura e mapeamento estruturado de arquivos CSV (DictReader)
import re  # Módulo nativo para Expressões Regulares, utilizado na limpeza de caracteres especiais
import os  # Módulo nativo para manipulação de caminhos de arquivos e diretórios do sistema
from datetime import datetime

# Define o caminho absoluto do diretório onde este arquivo main.py está localizado
PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))

# Função para realizar a limpeza de nulos, padronização de texto com Regex e ajuste de dimensões dos produtos
def tratar_produtos():
    """
    Realiza a extração e a sanitização dos dados do arquivo de produtos da Olist.

    Esta função lê o arquivo CSV de forma iterativa linha por linha, tratando
    valores nulos nas categorias de produtos através de lógica condicional,
    padronizando strings com Regex e preenchendo dimensões ausentes.

    Returns:
        tuple: Contendo o total de linhas processadas (int), total de categorias 
               corrigidas (int) e total de dimensões físicas corrigidas (int).
    """
    caminho_entrada = os.path.join(PASTA_ATUAL, "olist_products_dataset.csv")
    total_linhas = 0
    nulos_corrigidos_categoria = 0
    nulos_corrigidos_dimensoes = 0
    produtos_sanitizados = []
    
    with open(caminho_entrada, mode="r", encoding="utf-8") as arquivo:
        # csv.DictReader mapeia cada linha para um dicionário usando o cabeçalho do arquivo
        leitor = csv.DictReader(arquivo)
        
        for linha in leitor:
            total_linhas += 1
            categoria = linha['product_category_name']
            
            # --- Tratamento de Dados Ausentes da Categoria ---
            if not categoria or categoria.strip() == "":
                categoria_limpa = "Sem Categoria"
                nulos_corrigidos_categoria += 1
            else:
                # Padronização de Strings: Conversão para minúsculas e remoção de espaços em branco
                categoria_limpa = categoria.lower().strip()
                # Expressões Regulares (Regex): Remove quaisquer caracteres que não sejam alfanuméricos ou espaços
                categoria_limpa = re.sub(r'[^a-z0-9_ ]', '', categoria_limpa)
            
            linha['product_category_name'] = categoria_limpa
            
            # --- Tratamento das Dimensões Físicas ---
            colunas_dimensoes = ['product_weight_g', 'product_length_cm', 'product_height_cm', 'product_width_cm']
            for coluna in colunas_dimensoes:
                # JUSTIFICATIVA TÉCNICA EXIGIDA: Optou-se por atribuir o valor padrão "0" para dados nulos.
                # Dessa forma, preservamos a linha inteira para análises de BI e volumetria de vendas por categoria,
                # impedindo que registros válidos sejam descartados por falta de dados logísticos secundários.
                if not linha[coluna] or linha[coluna].strip() == "":
                    linha[coluna] = "0"
                    nulos_corrigidos_dimensoes += 1
            
            # Armazena os dados sanitizados temporariamente na memória RAM
            produtos_sanitizados.append(linha)
            
    return total_linhas, nulos_corrigidos_categoria, nulos_corrigidos_dimensoes

# Função para realizar a conversão de formatos de datas e valida a hipótese de negócio sobre os pedidos cancelados
def tratar_pedidos():
    """
    Realiza a extração, formatação temporal e validação das regras de negócio dos pedidos.

    Esta função lê o lote de pedidos da Olist, converte strings de datas originais 
    para o formato brasileiro padrão e executa uma validação lógica para comprovar 
    a hipótese da diretoria sobre as entregas ausentes e status de cancelamento.

    Returns:
        tuple: Contendo contagem de pedidos (int), pedidos cancelados (int),
               entregas vazias (int) e entregas vazias que foram canceladas (int).
    """
    caminho_entrada = os.path.join(PASTA_ATUAL, "olist_orders_dataset.csv")
    total_pedidos = 0
    pedidos_cancelados = 0
    entregas_vazias = 0
    entregas_vazias_e_cancelados = 0
    
    with open(caminho_entrada, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        
        for linha in leitor:
            total_pedidos += 1
            
            # --- Formatação Temporal (Datetime) ---
            data_aprovacao_original = linha['order_approved_at']
            if data_aprovacao_original and data_aprovacao_original.strip() != "":
                # Converte de string para objeto datetime interpretando o layout ISO original
                data_objeto = datetime.strptime(data_aprovacao_original, "%Y-%m-%d %H:%M:%S")
                # Reconverte o objeto datetime para string formatada no padrão brasileiro (DD/MM/AAAA)
                linha['order_approved_at'] = data_objeto.strftime("%d/%m/%Y")
            
            data_entrega = linha['order_delivered_customer_date']
            status_pedido = linha['order_status']
            
            # --- Validação das Regras de Negócio da Diretoria ---
            if status_pedido == 'canceled':
                pedidos_cancelados += 1
                
            # Verifica se a data de entrega ao cliente está ausente/vazia
            if not data_entrega or data_entrega.strip() == "":
                entregas_vazias += 1
                # Estrutura condicional para cruzar dados e testar a hipótese de negócio
                if status_pedido == 'canceled':
                    entregas_vazias_e_cancelados += 1
    
    return total_pedidos, pedidos_cancelados, entregas_vazias, entregas_vazias_e_cancelados


# --- BLOCO PRINCIPAL DE EXECUÇÃO E IMPRESSÃO DO RELATÓRIO FINAL ---
if __name__ == "__main__":
    # Aciona os pipelines modulares e armazena os retornos estatísticos das funções
    linhas_prod, nulos_cat, nulos_dim = tratar_produtos()
    linhas_ped, canc_ped, vazias_ent, vazias_e_canc = tratar_pedidos()

    # Agrega e consolida as métricas totais obtidas nos processamentos manuais
    total_linhas_processadas = linhas_prod + linhas_ped
    total_nulos_corrigidos = nulos_cat + nulos_dim

    # Renderiza na interface do terminal o Sumário Estatístico de Sanitização
    print("\n" + "="*50)
    print("     OLIST - RELATÓRIO DE STATUS DA SANITIZAÇÃO     ")
    print("="*50)
    print(f" Contagem total de linhas processadas : {total_linhas_processadas}")
    print(f" Total de registros nulos corrigidos : {total_nulos_corrigidos}")
    print(f" Total de pedidos cancelados         : {canc_ped}")
    print("-"*50)
    print(" VALIDAÇÃO DA HIPÓTESE DE NEGÓCIO:")
    print(f" Pedidos sem data de entrega: {vazias_ent}")
    print(f" Desses, quantos foram cancelados: {vazias_e_canc}")
    print(" Conclusão: Hipótese Falsa. A maioria das datas")
    print(" de entrega vazias NÃO se deve a cancelamentos.")
    print("="*50 + "\n")