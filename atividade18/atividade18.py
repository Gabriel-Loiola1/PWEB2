import streamlit as st

for key in ['py_vt', 'js_vt', 'jo_vt']:
    if key not in st.session_state:
        st.session_state[key] = 0

st.title('Enquete: Qual sua linguagem de programação favorita?')
escolha = st.radio('Escolha uma linguagem', ['Python', 'JavaScript', 'JavaOutro'])
botao = st.button('Enviar')

if (escolha and botao):
    if (escolha == 'Python'):
        st.session_state.py_vt += 1
    elif (escolha == 'JavaScript'):
        st.session_state.js_vt += 1
    elif (escolha == 'JavaOutro'):
        st.session_state.jo_vt += 1
    
    st.success(f'Você votou em: {escolha}')

mostrar = st.checkbox('Mostrar resultados da enquete')

if mostrar:
    total = st.session_state.py_vt + st.session_state.js_vt + st.session_state.jo_vt
    st.write('Resultados:')
    st.progress(st.session_state.py_vt / total, text = f'Python: {st.session_state.py_vt} votos ({(st.session_state.py_vt * 100) / total:.1f}%)')
    st.progress(st.session_state.js_vt / total, text = f'JavaScript: {st.session_state.js_vt} votos ({(st.session_state.js_vt * 100) / total:.1f}%)')
    st.progress(st.session_state.jo_vt / total, text = f'JavaOutro: {st.session_state.jo_vt} votos ({(st.session_state.jo_vt * 100) / total:.1f}%)')