# calculadora-do-pai
    # txaraaaaaaam!!!!
    
import streamlit as st
import re

st.set_page_config(page_title="Calculadora", page_icon="X")

st.title("Calculadora do Pai")
st.write("Digita ai embaixo a conta rei:")

expressao = st.text_input("Veja exemplo rei [EX: 12+5*4]:", "")

if expressao:
    if not re.match(r'^[0-9.+\-*/()\s]+$', expressao):
        st.error("Não seja burro, calculadora so usa numeros e +, -, *, /")
    else:
        try:
            resultado = eval(expressao)
            st.success(f"Resultado = {resultado}")
        except ZeroDivisionError:
            st.error("Erro: Não se divide por Zero, BURRO!")
        except Exception:
            st.error("Erro: Faz conta em condições, jovem")
