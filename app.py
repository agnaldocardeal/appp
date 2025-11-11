import streamlit as st

# Configuração da página
st.set_page_config(page_title="Calculadora", layout="wide")

# Navegação correta usando st.navigation
paginas = (
    st.Page("pages/principal.py", title="Página Principal"),
    st.Page("pages/soma.py", title="Soma"),
    st.Page("pages/subtrair.py", title="Subtrair"),
    st.Page("pages/multiplicar.py", title="Multiplicar"),
    st.Page("pages/dividir.py", title="Dividir")
)

# Aplicar a navegação
pg = st.navigation(paginas)
pg.run()