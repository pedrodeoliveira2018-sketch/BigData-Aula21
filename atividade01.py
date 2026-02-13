import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt

ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

try:
    print('Obtendo dados...')
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    df_estelionato = df_ocorrencias[['mes_ano', 'estelionato']]

    df_estelionato = df_estelionato.groupby('mes_ano', as_index=False)['estelionato'].sum()
    print(df_estelionato.head(50))

    

except Exception as e:
    print(f'Erro ao obter dados {e}')




try:
    print('AS MEDIAS E MEDIANAS')
    array_estelionato = np.array(df_estelionato['estelionato'])
    
    media = np.mean(array_estelionato)
    mediana = np.median(array_estelionato)
    distancia_media_mediana = (media - mediana) / mediana

    print(F'\nMEDIA: {media}')
    print(f'\nMEDIANA: {mediana}')
    print(F'\nDISTANCIA ENTRE AS MEDIAS: {distancia_media_mediana}')

except Exception as e:
    print(f'Erro ao obter medidas estatísticas {e}')


try:

    q1 = np.quantile(array_estelionato, .25)
    q2 = np.quantile(array_estelionato, .50)
    q3 = np.quantile(array_estelionato, .75)

    print('\nMedidas de Posição:')
    print(30*'=')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')

except Exception as e:
    print(f'Erro ao obter medidas estatísticas {e}')















# try:
#     print('Visualizando os Dados')
#     import matplotlib.pyplot as plt



# plt.show()

# except Exception as e:
#     print(f'Erro na plotagem do painéml {e}')