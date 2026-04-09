import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Paleta de colores personalizada (estilo Spotify)
SPOTIFY_GREEN = '#1DB954'
VIBRANT_PURPLE = '#9B4DCA'
SOFT_GRAY = '#B3B3B3'
BG_TRANSPARENT = 'rgba(0,0,0,0)'

def apply_custom_theme(fig, is_pie=False):
    """Aplica un estilo premium unificado a todas las gráficas."""
    fig.update_layout(
        plot_bgcolor=BG_TRANSPARENT,
        paper_bgcolor=BG_TRANSPARENT,
        font=dict(color='#FFFFFF', size=13),
        title_font=dict(size=18, color='#1DB954', family="sans-serif"),
        margin=dict(l=30, r=30, t=60, b=30),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor='rgba(0,0,0,0)'
        )
    )
    
    if not is_pie:
        fig.update_xaxes(showgrid=False, zeroline=False, color='#A7A7A7', title_font=dict(color='#B3B3B3'))
        fig.update_yaxes(showgrid=True, gridcolor='#282828', gridwidth=1, zeroline=False, color='#A7A7A7', title_font=dict(color='#B3B3B3'))
        
    return fig

def create_popularity_chart(df: pd.DataFrame):
    if df.empty:
        return go.Figure()
    
    artist_pop = df.groupby('artists')['popularity'].mean().reset_index()
    # Tomar los top 15 para evitar sobrecarga si hay muchos
    artist_pop = artist_pop.sort_values('popularity', ascending=False).head(15)
    
    fig = px.bar(
        artist_pop, 
        x='artists', 
        y='popularity', 
        title='🎖️ Popularidad Media por Artista (Top 15)',
        color='popularity',
        color_continuous_scale=[[0, VIBRANT_PURPLE], [1, SPOTIFY_GREEN]],
        text_auto='.1f'
    )
    
    fig.update_traces(textfont_size=12, textangle=0, textposition="outside", cliponaxis=False, marker_line_width=0, opacity=0.9)
    fig.update_coloraxes(showscale=False)
    return apply_custom_theme(fig)

def create_explicit_chart(df: pd.DataFrame):
    if df.empty:
        return go.Figure()
    
    explicit_counts = df['explicit'].value_counts().reset_index()
    explicit_counts.columns = ['explicit', 'count']
    explicit_counts['explicit'] = explicit_counts['explicit'].map({1: 'Explícita', 0: 'No Explícita'})
    
    fig = px.pie(
        explicit_counts, 
        values='count', 
        names='explicit', 
        title='🔞 Proporción de Contenido Explícito',
        hole=0.6,
        color='explicit',
        color_discrete_map={'Explícita': '#E22134', 'No Explícita': SPOTIFY_GREEN}
    )
    
    fig.update_traces(textposition='inside', textinfo='percent+label', marker=dict(line=dict(color='#000000', width=2)))
    return apply_custom_theme(fig, is_pie=True)

def create_danceability_chart(df: pd.DataFrame):
    if df.empty:
        return go.Figure()
    
    fig = px.histogram(
        df, 
        x='danceability', 
        title='🕺 Distribución de Bailabilidad (Danceability)',
        nbins=15,
        color_discrete_sequence=[SPOTIFY_GREEN],
        marginal='box' # Añade un boxplot encima para mayor premium feel
    )
    fig.update_traces(opacity=0.8, marker_line_width=1, marker_line_color='#000000')
    return apply_custom_theme(fig)

def create_energy_chart(df: pd.DataFrame):
    if df.empty:
        return go.Figure()
    
    fig = px.scatter(
        df, 
        x='danceability', 
        y='energy', 
        color='artists',
        title='⚡ Energy vs Danceability',
        size='popularity',
        size_max=35,
        color_discrete_sequence=px.colors.qualitative.Bold,
        hover_data=['track_name'],
        opacity=0.8
    )
    fig.update_traces(marker=dict(line=dict(width=1, color='Black')))
    
    # Hacer la leyenda transparente e integrada
    fig = apply_custom_theme(fig)
    fig.update_layout(legend=dict(orientation="v", y=1, x=1.02))
    return fig
