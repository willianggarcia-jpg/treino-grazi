import streamlit as st

# Configuração para Mobile
st.set_page_config(page_title="Treino Graziela", layout="centered")

st.title("🏋️‍♀️ Treino da Graziela")
st.markdown("---")

# Seleção da Rotina Principal
rotina = st.sidebar.radio("Selecione a Rotina:", ["Base - 2", "Base - 3"])

# Estrutura de dados completa dos 8 PDFs
treinos = {
    "Base - 2": {
        "Inferiores - 1": [
            {"ex": "Agachamento Smith", "s": "3x 10-8-6", "obs": "Progressão de carga. Aquecimento leve antes."},
            {"ex": "Prancha lateral + Abdução de quadril", "s": "3x 10-15", "obs": "Cada lado."},
            {"ex": "Elevação de Quadril (Solo) com Halter", "s": "3x 15-20", "obs": "Intervalo 60s."},
            {"ex": "Hip Lock Kettlebell", "s": "3x 8-10", "obs": "Cada lado. Intervalo 30s."},
            {"ex": "Coice no cabo", "s": "3x 12-15", "obs": "Foco na contração."}
        ],
        "Inferiores - 2": [
            {"ex": "Levantamento Terra Sumô", "s": "3x 10-8-6", "obs": "Cargas: 30/35/30kg cada lado. Progressão."},
            {"ex": "Recuo com barra (subindo joelho)", "s": "3x 10-8-6", "obs": "Cargas: 10/13/15kg. Intervalo 60s."},
            {"ex": "Flexor máquina Sentado", "s": "3x 12-10-8", "obs": "Progressão de carga."},
            {"ex": "Adutor máquina", "s": "3x 8-10", "obs": "70kg. Intervalo 30s."},
            {"ex": "Abdução de quadril (caneleira)", "s": "3x 12-15", "obs": "Progressão de carga."}
        ],
        "Superiores/Core - 1": [
            {"ex": "Supino Reto - Barra", "s": "3x 8-10", "obs": "Alternar com Prancha."},
            {"ex": "Prancha baixa Rodando a bola", "s": "3x 30s", "obs": "Intervalo 90s."},
            {"ex": "Francês na corda", "s": "3x 12-10-8", "obs": "Intervalo 45s. Progressão."},
            {"ex": "Elevação Lateral Halteres Sentado", "s": "3x 12-15", "obs": "Foco no movimento."}
        ],
        "Superiores/Core - 2": [
            {"ex": "Puxada alta pegada aberta", "s": "3x 12-15", "obs": "Intervalo 45s."},
            {"ex": "Serrote no banco reto", "s": "3x 12-10-8", "obs": "Progressão de carga."},
            {"ex": "Rosca bíceps com halter (sentado)", "s": "3x 8-10", "obs": "Alternar com Prancha."},
            {"ex": "Posterior de ombro sentado", "s": "3x 12-10-8", "obs": "Progressão de carga."},
            {"ex": "Bíceps no Cross (com corda)", "s": "3x 12-10-8", "obs": "Progressão de carga."}
        ]
    },
    "Base - 3": {
        "Inferiores - 1": [
            {"ex": "Agachamento com Tripla Extensão", "s": "3x 12-10-8", "obs": "Pegada frontal. Progressão."},
            {"ex": "Cadeira Extensora (Excêntrica)", "s": "3x 10-8-6", "obs": "Cada lado. Intervalo 60s."},
            {"ex": "Stiff unilateral (subindo joelho)", "s": "3x 10-8-6", "obs": "Intervalo 30s. Progressão."},
            {"ex": "Abdutor máquina", "s": "3x 8-6-4", "obs": "Progressão de carga."},
            {"ex": "Glúteo no cabo (banco reto)", "s": "3x 15-12-10", "obs": "Cada lado. Progressão."}
        ],
        "Inferiores - 2": [
            {"ex": "Afundo com Dumbbell", "s": "3x 12-10-8", "obs": "Cada lado. Progressão de carga."},
            {"ex": "Adutor máquina", "s": "3x 10-8-6", "obs": "Intervalo 60s. Progressão."},
            {"ex": "Elevação de quadril Unilateral", "s": "3x 15", "obs": "Pode manter a mini band."},
            {"ex": "Estabilização de quadril unilateral", "s": "3x 20s", "obs": "Carga lado a lado."}
        ],
        "Superiores - 1": [
            {"ex": "Puxada Alta pegada fechada supinada", "s": "3x 12-10-8", "obs": "Intervalo 60s. Progressão."},
            {"ex": "Supino reto com halteres", "s": "3x 10-8-6", "obs": "Alternar com Remada."},
            {"ex": "Remada curvada fechada (halteres)", "s": "3x 10-8-6", "obs": "Progressão de carga."},
            {"ex": "Remada unilateral - Perdigueiro", "s": "3x 10-8", "obs": "Cada lado."},
            {"ex": "Elevação frontal em V (sentado)", "s": "3x 10-12", "obs": "Foco na postura."}
        ],
        "Superiores - 2": [
            {"ex": "Remada baixa fechada (triângulo)", "s": "3x 12-10-8", "obs": "Intervalo 60s."},
            {"ex": "Flexão de Braços (solo)", "s": "3x 12-15", "obs": "Alternar com Remada."},
            {"ex": "Elevação lateral em pé", "s": "3x 12-10-8", "obs": "Intervalo 60s. Progressão."},
            {"ex": "Complex: Prancha + Remada + Mobility", "s": "3x 5", "obs": "Combinação completa."}
        ]
    }
}

# Interface
categoria = st.radio("Selecione o Treino do Dia:", list(treinos[rotina].keys()))

st.subheader(f"📋 {categoria}")

for exercicio in treinos[rotina][categoria]:
    with st.expander(f"🔹 {exercicio['ex']}"):
        st.write(f"**Séries/Reps:** {exercicio['s']}")
        st.write(f"**Dica:** {exercicio['obs']}")
        st.text_input("Peso utilizado (kg):", key=exercicio['ex'], placeholder="Registrar carga...")

st.divider()
if st.button("Finalizar Treino ✅"):
    st.balloons()
    st.success("Parabéns, Graziela! Treino concluído.")
