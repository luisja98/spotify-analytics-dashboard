import streamlit as st
import pandas as pd

# 1. PAGE CONFIG MUST BE THE FIRST COMMMAND
st.set_page_config(
    page_title="Spotify Analytics Pro",
    page_icon="🟢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. INYECCIÓN CSS (Spotify Clone Theme)
st.markdown("""
<style>
/* Reset basic padding */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
    max-width: 100% !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
}

/* Background gradient mimic Spotify Playlist view */
.stApp {
    background-color: #121212 !important;
    background-image: linear-gradient(180deg, #2A3B2A 0%, #121212 400px) !important;
    background-repeat: no-repeat !important;
    background-attachment: fixed !important;
    font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif !important;
}

/* Sidebar puramente oscura */
[data-testid="stSidebar"] { background-color: #000000 !important; border-right: none !important; }
[data-testid="stSidebar"] * { color: #B3B3B3; }

/* Textos Headers */
h1 { font-size: 5.5rem !important; font-weight: 900 !important; letter-spacing: -2px !important; margin-bottom: 0px !important; color: #FFFFFF !important; }
h2, h3, h4 { color: #FFFFFF !important; font-weight: 700 !important; }

/* Customizing Tabs */
[data-baseweb="tab-list"] { gap: 20px; }
[data-baseweb="tab"] { background-color: transparent !important; color: #b3b3b3 !important; font-weight: 600 !important; border: none !important; }
[aria-selected="true"] { color: #fff !important; border-bottom: 2px solid #1DB954 !important; }

/* Dataframe Styling */
[data-testid="stDataFrame"] > div { background-color: transparent !important; border: none !important; }
div[data-testid="stMetricValue"] { font-size: 1.8rem !important; color: #1DB954 !important; font-weight: bold; }
div[data-testid="stMetricLabel"] { color: #b3b3b3 !important; }

/* Spotify Header Playlist Info */
.playlist-header { display: flex; align-items: flex-end; gap: 24px; margin-bottom: 2rem; }
.playlist-header img { width: 232px; height: 232px; box-shadow: 0 4px 60px rgba(0,0,0,.5); object-fit: cover; }
.playlist-info p { margin: 0; font-size: 0.9rem; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# 3. IMPORTACIONES
from src.data_loader import load_data, filter_data
from src.kpi_calculator import calculate_kpis
from src.insights import generate_insights
from src.charts import (
    create_popularity_chart, create_explicit_chart,
    create_danceability_chart, create_energy_chart,
)

# 4. CARGA DE DATOS (Sin cache para que soporte CSV mutaciones)
def get_data_and_stats():
    return load_data()

df_raw, cleaning_stats = get_data_and_stats()

if df_raw.empty:
    st.error("🚨 Dataset vacío. Compruebe la disponibilidad de los datos locales.")
    st.stop()

# 5. SIDEBAR
with st.sidebar:
    st.markdown('<div style="margin-bottom: 25px;"><svg height="40" viewBox="0 0 167.5 50" width="134"><path d="M23.7 0C10.6 0 0 10.6 0 23.7C0 36.8 10.6 47.4 23.7 47.4C36.8 47.4 47.4 36.8 47.4 23.7C47.4 10.6 36.8 0 23.7 0ZM34.5 34.1C34.1 34.8 33.2 35 32.5 34.6C26.9 31.2 19.8 30.4 11.6 32.3C10.8 32.5 10 32 9.8 31.2C9.6 30.4 10.1 29.6 10.9 29.4C19.9 27.3 27.8 28.3 34.1 32.1C34.7 32.5 34.9 33.4 34.5 34.1ZM37.4 27.6C36.9 28.5 35.8 28.8 34.9 28.2C28.4 24.2 18.8 23.1 11.3 25.4C10.3 25.7 9.2 25.1 8.9 24.1C8.6 23.1 9.2 22 10.2 21.7C18.8 19 29.4 20.3 36.8 24.9C37.7 25.5 38 26.6 37.4 27.6ZM37.7 20.9C30 16.3 17.4 15.9 10.1 18.1C8.9 18.5 7.6 17.8 7.2 16.6C6.8 15.4 7.5 14.1 8.7 13.7C17.1 11.2 31.1 11.7 39.8 16.9C40.9 17.5 41.2 18.9 40.6 20C39.9 21.1 38.5 21.4 37.7 20.9Z" fill="#FFFFFF"/></svg></div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div style="font-size: 14px; font-weight: bold; margin-bottom: 20px; color: #fff;">
        <p style="margin: 5px 0;">🏠 Inicio</p>
        <p style="margin: 5px 0;">🔍 Buscar</p>
        <p style="margin: 5px 0;">📚 Tu Biblioteca</p>
    </div>
    <hr style="border-color: #282828;">
    <p style='font-size: 11px; font-weight: bold; letter-spacing: 1px; color: #b3b3b3; margin-top:20px; text-transform: uppercase;'>Filtros de Análisis</p>
    """, unsafe_allow_html=True)

    artist_search = st.text_input("Buscar Canción/Artista", placeholder="Filtro rápido...")
    all_artists = sorted(df_raw['artists'].dropna().unique().tolist())
    selected_artists = st.multiselect("Filtrar por artistas", options=all_artists, default=[], placeholder="Elige opciones...")

    min_pop = st.slider("Popularidad mínima", int(df_raw['popularity'].min()), int(df_raw['popularity'].max()), int(df_raw['popularity'].min()))
    min_energy, max_energy = st.slider("Energy", 0.0, 1.0, (0.0, 1.0), 0.05)
    min_danceability, max_danceability = st.slider("Danceability", 0.0, 1.0, (0.0, 1.0), 0.05)
    show_explicit = st.selectbox("Madurez", ["Ambas", "Sólo Explícitas", "Sólo No Explícitas"])

# 6. FILTRADO
df_filtered = filter_data(df_raw, selected_artists, artist_search, min_pop, show_explicit, min_energy, max_energy, min_danceability, max_danceability)
kpis = calculate_kpis(df_filtered)

df_filtered['display_name'] = df_filtered['track_name'] + " - " + df_filtered['artists']

# 7. MAIN HEADER - ESTILO PLAYLIST
cover_image_url = "https://images.unsplash.com/photo-1614680376593-902f74cf0d41?q=80&w=500&auto=format&fit=crop"
st.markdown(f"""
<div class="playlist-header">
    <img src="{cover_image_url}" alt="Playlist Cover">
    <div class="playlist-info">
        <p style="text-transform: uppercase; font-size: 12px; margin-bottom: -5px; letter-spacing: 1px;">Proyecto Académico Público</p>
        <h1>Spotify Analysis Pro</h1>
        <p style="color: #b3b3b3; margin-top: 15px;">Exploración interactiva de analíticas en la industria musical local. • {len(df_filtered)} canciones procesadas</p>
    </div>
</div>
""", unsafe_allow_html=True)

# ---> MOSTRAR ESTADÍSTICAS DE LIMPIEZA CLARAMENTE <---
if cleaning_stats:
    with st.expander("🛠️ FPE (Flujo de Procesamiento y Limpieza de Datos ETL)", expanded=False):
        scol1, scol2, scol3, scol4 = st.columns(4)
        scol1.metric("1. Volumen de Extracción", f"{cleaning_stats.get('initial_rows', 0)} filas crudas", "Población Base", delta_color="off")
        scol2.metric("2. Entradas Desechadas", f"{cleaning_stats.get('duplicates_removed', 0)} duplicados", "Deduplicación completada")
        scol3.metric("3. Imputación de Nulos", f"{cleaning_stats.get('nulls_treated', 0)} registros", "Rellenos con Media Algorítmica", delta_color="off")
        scol4.metric("4. Transformación Numérica", "Exitosa", "duration_ms → duration_min", delta_color="normal" if cleaning_stats.get('ms_converted') else "off")
        
st.markdown("<br>", unsafe_allow_html=True)

# 8. PANEL DE ACCIONES E INTERACTIVIDAD (Desactivado/Decorativo)
st.markdown("""
<div style="display: flex; align-items: center; gap: 20px; margin-bottom: 30px;">
    <div style="background-color: #1DB954; color: black; border-radius: 50%; width: 56px; height: 56px; display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: bold; cursor: default; padding-left: 5px;">
        ▶
    </div>
    <div style="font-size: 32px; color: #b3b3b3;">♡</div>
    <div style="font-size: 32px; color: #b3b3b3;">⬇</div>
    <div style="font-size: 24px; color: #b3b3b3; letter-spacing: 2px;">•••</div>
</div>
""", unsafe_allow_html=True)


# 9. TABS (Lista de Canciones, Analytics, Insights)
st.markdown("<br>", unsafe_allow_html=True)
tab1, tab2, tab3 = st.tabs(["Lista de Canciones (Data)", "Tablero Dimensional (Visualización)", "Inteligencia & Conclusiones"])

with tab1:
    st.markdown("Tabla Maestra con los registros consolidados tras el preprocesamiento de características acústicas:")
    if 'display_name' in df_filtered.columns:
        show_df = df_filtered.drop(columns=['display_name'])
    else:
        show_df = df_filtered
        
    show_df.reset_index(drop=True, inplace=True)
    show_df.index = show_df.index + 1 
    
    st.dataframe(show_df, height=500, use_container_width=True)

with tab2:
    st.markdown("### Métricas Computadas (KPIs globales)")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Acogida Promedio", f"{kpis['mean_popularity']:.1f}")
    with col2:
        st.metric("Índice Restrictivo", f"{kpis['explicit_percentage']:.1f}%")
    with col3:
        st.metric("Bailabilidad / Vibe", f"{kpis['mean_danceability']:.3f}")
    with col4:
        st.metric("Carga Energética", f"{kpis['mean_energy']:.3f}")
        
    st.markdown("<hr style='border-color: #282828; margin: 30px 0;'>", unsafe_allow_html=True)
    
    if df_filtered.empty:
         st.warning("El subconjunto carece de observaciones suficientes para trazar correlaciones gráficas.")
    else:
         c1, c2 = st.columns(2)
         c1.plotly_chart(create_popularity_chart(df_filtered), use_container_width=True)
         c2.plotly_chart(create_explicit_chart(df_filtered), use_container_width=True)
         c3, c4 = st.columns(2)
         c3.plotly_chart(create_danceability_chart(df_filtered), use_container_width=True)
         c4.plotly_chart(create_energy_chart(df_filtered), use_container_width=True)

with tab3:
    st.markdown("<div style='color: #b3b3b3; line-height: 1.6;'>", unsafe_allow_html=True)
    st.markdown(generate_insights(kpis, df_filtered))
    st.markdown("</div>", unsafe_allow_html=True)

