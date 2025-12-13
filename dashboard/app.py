import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# Configuração da página
st.set_page_config(
    page_title="Previsão Dirosky",
    page_icon="⚽",
    layout="wide"
)

# CSS customizado
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
    }
    .jogo-card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        border-left: 5px solid #1E88E5;
    }
    </style>
""", unsafe_allow_html=True)

# Título
st.markdown('<h1 class="main-header">⚽ Previsão Dirosky</h1>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Configurações")
    
    # URL da API (configurável)
    api_url = st.text_input(
        "URL da API",
        value=st.secrets.get("API_URL", "https://previsao-dirosky-api.onrender.com")
    )
    
    # Data seleção
    data_selecionada = st.date_input(
        "Data dos jogos",
        value=datetime.now()
    )
    
    # Filtros
    st.subheader("Filtros")
    liga = st.multiselect(
        "Liga/Competição",
        ["Premier League", "La Liga", "Bundesliga", "Serie A", "Ligue 1"]
    )

# Conteúdo principal
tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "📈 Previsões", "ℹ️ Sobre"])

with tab1:
    st.header("Jogos do Dia")
    
    # Buscar dados da API
    try:
        response = requests.get(f"{api_url}/api/jogos")
        
        if response.status_code == 200:
            dados = response.json()
            
            if dados.get("success") and dados.get("count", 0) > 0:
                for jogo in dados["jogos"][:10]:  # Mostrar apenas 10 primeiros
                    with st.container():
                        st.markdown(f"""
                        <div class="jogo-card">
                            <h3>{jogo.get('time_casa', 'Time A')} vs {jogo.get('time_fora', 'Time B')}</h3>
                            <p><strong>Data:</strong> {jogo.get('data', 'N/A')}</p>
                            <p><strong>Status:</strong> {jogo.get('status', 'Agendado')}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Mostrar previsões
                        if 'previsoes' in jogo:
                            cols = st.columns(3)
                            for idx, prev in enumerate(jogo['previsoes'][:3]):
                                with cols[idx]:
                                    st.metric(
                                        label=f"Modelo {idx+1}",
                                        value=f"{prev.get('probabilidade', 0)*100:.1f}%"
                                    )
            else:
                st.info("Nenhum jogo encontrado para esta data.")
        else:
            st.error("Erro ao conectar com a API")
            
    except Exception as e:
        st.error(f"Erro: {e}")
        st.info("Verifique se a API está online")

with tab2:
    st.header("Análise de Previsões")
    
    # Gráfico de exemplo
    fig = go.Figure(data=[
        go.Bar(name='Modelo 1', x=['Vitória Casa', 'Empate', 'Vitória Fora'], y=[65, 20, 15]),
        go.Bar(name='Modelo 2', x=['Vitória Casa', 'Empate', 'Vitória Fora'], y=[55, 25, 20]),
        go.Bar(name='Modelo 3', x=['Vitória Casa', 'Empate', 'Vitória Fora'], y=[70, 15, 15])
    ])
    
    fig.update_layout(
        title="Comparativo de Previsões",
        barmode='group',
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.header("Sobre o Projeto")
    st.markdown("""
    ### Previsão Dirosky
    
    Sistema de análise e previsão de resultados esportivos usando:
    
    - **Modelos Ensemble**: 3 modelos de machine learning
    - **Dados em Tempo Real**: Atualização automática
    - **Interface Intuitiva**: Visualização clara das probabilidades
    
    ### 📞 Contato
    - Desenvolvido com Python, Flask e Streamlit
    - Hospedado no Render.com e Streamlit Cloud
    - Código fonte disponível sob demanda
    """)

# Footer
st.markdown("---")
st.caption(f"Última atualização: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")