import requests
import streamlit as st
import pandas as pd
from pprint import pprint

def fazer_request(url, params=None):
    resposta = requests.get(url=url, params=params)
    try:
        resposta.raise_for_status()
    except requests.HTTPError as e:
        print(f"Erro no request: {e}")
        resultado = None
    else:
        resultado = resposta.json()
    return resultado


def pegar_frequencia_nome_por_decada(nome):
    url = f"https://servicodados.ibge.gov.br/api/v2/censos/nomes/{nome}"
    dados_decadas = fazer_request(url=url)
    dict_decadas = {}
    if not dados_decadas:
        return {}
    for dados in dados_decadas[0]['res']:
        decadas = dados['periodo']
        quantidade = dados['frequencia']
        dict_decadas[decadas] = quantidade
    return dict_decadas

def main():
    st.title('Consulta de Nomes')
    st.write('Dados do IBGE (Fonte: https://servicodados.ibge.gov.br/api/docs/nomes?versao=2 )')

    nome = st.text_input('Consulte seu Nome:')
    if not nome:
        st.stop()

    dict_decadas =  pegar_frequencia_nome_por_decada(nome)
    if not dict_decadas:
        st.warning(f'Nenhum dado encontrado para o nome {nome}')
        st.stop()
    df =  pd.DataFrame.from_dict(dict_decadas, orient='index')
    df = df.rename(columns={0: 'Qtde'})
    df.index.name = 'Decadas'

    col1,col2 = st.columns([0.4,0.6])
    with col1:
        st.write('Frequência por Decada')
        st.dataframe(df)
    with col2:
        st.write('Evolução por Década')
        st.line_chart(df)


if __name__ == '__main__':
    main()
