import streamlit as st

st.header('🏥 Calculadora de Saúde Inteligente')
st.write('Analise seu estado físico e receba recomendações automáticas de saúde.')

col1, col2, col3 = st.columns(3)

with col1:
    idade = st.number_input('Idade (anos)', value=0)
    sexo = st.selectbox('Sexo',('Masculino','Feminino'))
with col2:
    peso = st.number_input('Peso (kg)')
    altura = st.number_input('Altura (cm)', value=100.00)
with col3:
    nvl_atividade = st.selectbox('Nível de atividade',('Sedentário','Levemente ativo', 'Moderadamente ativo', 'Muito ativo', 'Extremamente ativo'))

if(idade, sexo, peso, altura, nvl_atividade):
    col1, col2 = st.columns(2)

    IMC = peso/(altura/100)**2

    if(sexo == 'Masculino'):
        TMB = 88.362 + (13.397*peso) + (4.799*altura) - (5.677*idade)
    else:
        TMB = 447.593 + (9.247*peso) + (3.098*altura) - (4.330*idade)

    if(nvl_atividade == 'Sedentário'):
        fator = 1.2
    if(nvl_atividade == 'Levemente ativo'):
        fator = 1.375
    if(nvl_atividade == 'Moderadamente ativo'):
        fator = 1.55
    if(nvl_atividade == 'Muito ativo'):
        fator = 1.725
    if(nvl_atividade == 'Extremamente ativo'):
        fator = 1.9

    TMB = TMB*fator

    with col1:
        st.subheader('📊 Resultados')

        st.metric(label='IMC', value=f'{IMC:.2f}')
        st.metric(label='TMB(kcal/dia)', value=f'{TMB:.0f}')
        st.metric(label='Gasto Calórico Diário', value=f'{TMB*fator:.0f} kcal')

    with col2:
        if(IMC>=18.5 and IMC<=24.9):
            st.success('💡 ✅ Mantenha uma dieta equilibrada e continue com a atividade física.')
        else:
            st.warning('⚠️ Melhore a alimentação e realize mais atividades físicas.')