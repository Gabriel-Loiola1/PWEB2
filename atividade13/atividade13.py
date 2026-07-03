import streamlit as st
import requests

st.title("⛅ Consulta de Clima - API Open - Meteo")
st.write("Digite o nome de uma cidade para ver o clima atual e previsão para os próximos dias.")

cidade = st.text_input("🌍 Nome da cidade:")
botao = st.button("🔎 Buscar Clima")
url = f'https://geocoding-api.open-meteo.com/v1/search?name={cidade}'
response = requests.get(url)

if cidade and botao:
    if response.status_code == 200:
        st.title(cidade)
        dados = response.json()
        resultados = dados.get('results')

        if resultados:
            arr = resultados[0]
            lat = arr['latitude']
            lon = arr ['longitude']

            url2 = f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=America%2FBahia'
            response2 = requests.get(url2)

            if response2.status_code == 200:
                dados2 = response2.json()
                resultados2 = dados2.get('daily')

                if resultados2:
                    st.subheader = ('Previsão')
                    for cont in range(len(resultados2['time'])):
                        st.header(f'📅 Previsão: {resultados2['time'][cont]}')
                        st.markdown(f'☀️ Máx: {resultados2['temperature_2m_max'][cont]}')
                        st.markdown(f'❄️ Min: {resultados2['temperature_2m_min'][cont]}')
                        st.markdown(f'☁️ Precipitação: {resultados2['precipitation_sum'][cont]}')

                else: st.warning('Erro na busca dos dados metereólogicos.')
            else: st.warning(f'Erro na requisão da url de dados metereólogicos. (Código de Erro: {response2.status_code})')
        else: st.warning('Erro na busca dos dados latitudinais e longitudinais.')
    else: st.warning(f'Erro na requisão da url de dados latitudinais e longitudinais. (Código de Erro: {response.status_code})')