import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt

# Conectando ao dados
try:
    print('Obtendo dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # 'utf-8', 'iso-8859-1', latin1, cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    # Delimitando as variáveis
    df_estelionato = df_ocorrencias[['mes_ano', 'estelionato']]

    df_estelionato = df_estelionato.groupby(['mes_ano']).sum(['estelionato']).reset_index()
    print(df_estelionato.head())

except Exception as e:
    print(f'Erro ao obter dados {e}')


try:
    print('Obtendo informações do padrão de estelionato no Estado do Rio De Janeiro')

    array_171 = np.array(df_estelionato['estelionato'])

    # medidads de tendência central
    media = np.mean(array_171)
    mediana = np.median(array_171)
    distancia_media_mediana = (media - mediana) / mediana


    print(f'\nMédia: {media:.3f}')
    print(f'Mediana: {mediana}')
    print(f'Distância Média e Mediana: {distancia_media_mediana:.3f}')

except Exception as e:
    print(f'Erro ao obter informações... {e}')

try:

    q1 = np.quantile(array_171, .25)
    q2 = np.quantile(array_171, .50)
    q3 = np.quantile(array_171, .75)

    print('\nMedidas de Posição:')
    print(30*'=')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')

    # menores
    df_estelionato_menores = df_estelionato[df_estelionato['estelionato'] < q1]

    # maiores
    df_estelionato_maiores = df_estelionato[df_estelionato['estelionato'] > q3]

    print('\nMenores')
    print(30*'=')
    print(df_estelionato_menores.sort_values(by='estelionato'))
    
    print('\nMaiores')
    print(30*'=')
    print(df_estelionato_maiores.sort_values(by='estelionato', ascending=False))


    # Mdidas de Dispersão
    maximo = np.max(array_171)
    minimo = np.min(array_171)
    amplitude_total = maximo - minimo

    print('\nPrintando Medidas de Dispersão:')
    print(30*'=')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude Total: {amplitude_total}')


    # Intervalo interquartil
    iqr = q3 - q1
    

    # Limite Inferior
    limite_inferior = q1 - (1.5 * iqr)

    # Limite superior
    limite_superior = q3 + (1.5 * iqr)

    print('\nMedidas de Dispersão')
    print(30*'=')
    print(f'IQR: {iqr}')
    print(f'Limite Inferior {limite_inferior}')
    print(f'Limite Superior {limite_superior}')

except Exception as e:
    print(f'Erro ao obter informações... {e}')