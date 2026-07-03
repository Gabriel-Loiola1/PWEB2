import streamlit as st
import random

if 'palavra_atual' not in st.session_state:
    st.session_state.palavra_atual_str = ''
if 'pontuacao' not in st.session_state:
    st.session_state.pontuacao = 0
if 'jogo_iniciado' not in st.session_state:
    st.session_state.jogo_iniciado = False
if 'respostas_corretas' not in st.session_state:
    st.session_state.respostas_corretas = 0

lista_palavras = [
    'MUSICA',
    'CASA',
    'PAREDE',
    'GRADE'
]


st.title('Jogo de Palavras')
st.write('Para cada letra da palavra, pense em uma palavra que comece com ela.')

def iniciar():
    st.session_state.palavra_atual = random.choice(lista_palavras)
    st.session_state.pontuacao = 0
    st.session_state.jogo_iniciado = True
    st.session_state.respostas_corretas = 0

iniciar_jogo = st.button('Iniciar Jogo')

if iniciar_jogo:
    iniciar()

if st.session_state.jogo_iniciado:
    letras = list(st.session_state.palavra_atual)
    
    st.write(f'Palavra: {st.session_state.palavra_atual}')
    
    cont = 0
    for letra in letras:
        cont+=1
        st.session_state.palavra = st.text_input(f'Escreva uma palavra que comece com a letra {letra}', key=cont)
        letras_palavra_input = list(st.session_state.palavra)
        print(f'teste3 {letras_palavra_input}')
        if (st.session_state.palavra):
            if (letras_palavra_input[0] == letra):
                print(f'teste4 {letras_palavra_input[0]}')
                st.session_state.pontuacao += 20
                st.success('Palavra correta')
                st.session_state.respostas_corretas +=1
            else:
                st.warning('Palavra incorreta')
        
    enviar = st.button('->')

    if enviar:
        respostas_total = len(letras)
        st.write(f'{st.session_state.respostas_corretas}/{respostas_total} respostas corretas.')
        st.write(f'Pontuação final: {st.session_state.pontuacao}')
        st.success('Parabéns! Continue treinando seu vocabulário!')


        
