import streamlit as st
import pandas as pd

# Configuração visual para celular
st.set_page_config(page_title="Treino Graziela", layout="centered")

st.title("🏋️‍♀️ Treino da Graziela")

# Menu de Navegação
aba = st.sidebar.selectbox("Escolha a Rotina", ["Base 2", "Base 3"])

# --- DADOS DOS TREINOS (Extraídos dos PDFs) ---
dados_treino = {
    "Base 2": {
        "Inferiores 1": [
            {"Ex": "Agachamento Smith", "S": "3x 10-8-6", "C": "Progressão", "Obs": "Aquecimento leve antes"},
            {"Ex": "Elevação de Quadril (Solo)", "S": "3x 15-20", "C": "Halter", "Obs": "Intervalo 60s"},
            {"Ex": "Coice no Cabo", "S": "3x 12-15", "C": "Cabo", "Obs": "Foco na contração"}
        ],
        "Inferiores 2": [
            {"Ex": "Terra Sumô", "S": "3x 10-8-6", "C": "30/35/30kg", "Obs": "Progressão por lado"},
            {"Ex": "Recuo com Barra", "S": "3x 10-8-6", "C": "10/13/15kg", "Obs": "Subindo joelho"},
            {"Ex": "Adutor Máquina", "S": "3x 8-10", "C": "70kg", "Obs": "Intervalo 30s"}
        ],
        "Superiores 1": [
            {"Ex": "Supino Reto (Barra)", "S": "3x 8-10", "C": "0kg", "Obs": "Alternar com Prancha"},
            {"Ex": "Francês na Corda", "S": "3x 12-10-8", "C": "Cabo", "Obs": "Progressão de carga"}
        ],
        "Superiores 2": [
            {"Ex": "Puxada Alta (Aberta)", "S": "3x 12-15", "C": "Máquina", "Obs": "Intervalo 45s"},
            {"Ex": "Serrote no Banco", "S": "3x 12-10-8", "C": "Halter", "Obs": "Progressão de carga"}
        ]
    },
    "Base 3": {
        "Inferiores 1": [
            {"Ex": "Agachamento Tripla Extensão", "S": "3x 12-10-8", "C": "Frontal", "Obs": "Progressão de carga"},
            {"Ex": "Stiff Unilateral", "S": "3x 10-8-6", "C": "Halter", "Obs": "Subindo joelho"}
        ],
        "Inferiores 2": [
            {"Ex": "Afundo com Dumbbell", "S": "3x 12-10-8", "C": "Halter", "Obs": "Progressão de carga"},
            {"Ex": "Adutor Máquina", "S": "3x 10-8-6", "C": "Máquina", "Obs": "Intervalo 60s"}
        ],
        "Superiores 1": [
            {"Ex": "Puxada Alta Supinada", "S": "3x 12-10-8", "C": "Fechada", "Obs": "Progressão"},
            {"Ex": "Supino Reto Halteres", "S": "3x 10-8-6", "C": "Halter", "Obs": "Alternar com Remada"}
        ],
        "Superiores 2": [
            {"Ex": "Remada Baixa (Triângulo)", "S": "3x 12-10-8", "C": "Máquina", "Obs": "Intervalo 60s"},
            {"Ex": "Elevação Lateral (Em pé)", "S": "3x 12-10-8", "C": "Halter", "Obs": "Progressão de carga"}
        ]
    }
}

# Interface do Usuário
treino_selecionado = st.radio("Selecione o Treino do Dia:", list(dados_treino[aba].keys()))

st.subheader(f"📋 Detalhes: {treino_selecionado}")

for item in dados_treino[aba][treino_selecionado]:
    with st.expander(f"🔹 {item['Ex']}"):
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Séries:** {item['S']}")
            st.write(f"**Carga Sugerida:** {item['C']}")
        with col2:
            st.text_input("Peso usado hoje:", key=item['Ex'], placeholder="Ex: 20kg")
        
        st.info(f"💡 Dica: {item['Obs']}")

st.divider()
if st.button("Finalizar Treino ✅"):
    st.balloons()
    st.success("Treino concluído com sucesso!")
