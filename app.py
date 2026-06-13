import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Preditor de PIB municipal",  
    layout="centered"
)

st.title("Previsão de PIB dos municípios brasileiros")
st.markdown("""
    Esta aplicação utiliza um algoritmo de **Machine Learning (KNN)** treinado com dados socioeconômicos 
    para estimar o Produto Interno Bruto (PIB) de um município.
""")

@st.cache_resource
def carregar_modelos():
    modelo = joblib.load('modelo_knn_pib.joblib')
    scaler = joblib.load('scaler_pib.joblib')
    return modelo, scaler

try:
    modelo_knn, scaler = carregar_modelos()
except Exception as e:
    st.error("Erro ao carregar os arquivos do modelo. Certifique-se de que os arquivos 'modelo_knn_pib.joblib' e 'scaler_pib.joblib' estão no mesmo diretório deste script.")
    st.stop()

st.markdown("---")
st.header("Insira os dados do município")

col1, col2 = st.columns(2)

with col1:
    populacao = st.number_input("População Total", min_value=1, value=50000, step=1000)
    servidores = st.number_input("Quantidade de Servidores Públicos", min_value=0, value=1200, step=50)
    densidade_dem = st.number_input("Densidade Demográfica (hab/km²)", min_value=0.0, value=100.0, step=10.0)

with col2:
    idhm = st.number_input("IDHM (0 a 1.0)", min_value=0.0, max_value=1.0, value=0.720, step=0.005, format="%.3f")
    taxa_empreendedorismo = st.number_input("Taxa de Empreendedorismo (%)", value=12.5, step=0.5)
    capital = st.selectbox("O município é uma Capital?", options=["Não", "Sim"])

capital_binario = 1 if capital == "Sim" else 0

st.markdown("---")

if st.button("Calcular PIB estimado", use_container_width=True):
    
    dados_entrada = pd.DataFrame([{
        'populacao': populacao,
        'densidade_dem': densidade_dem,
        'servidores': servidores,
        'idhm': idhm,
        'taxa_empreendedorismo': taxa_empreendedorismo,
        'capital': capital_binario
    }])
    
    ordem_colunas = ['populacao', 'densidade_dem', 'servidores', 'idhm', 'taxa_empreendedorismo', 'capital']
    dados_entrada = dados_entrada[ordem_colunas]
    
    dados_entrada_escalados = scaler.transform(dados_entrada)
    
    pib_previsto = modelo_knn.predict(dados_entrada_escalados)[0]
    
    valor_formatado = f"R$ {pib_previsto:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    
    st.success("Cálculo realizado com sucesso!")
    st.subheader("Resultado Estimado:")
    st.metric(label="PIB do Município", value=valor_formatado)