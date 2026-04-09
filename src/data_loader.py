import pandas as pd
from pathlib import Path
from src.data_cleaner import clean_data

def load_data(file_path: str = None) -> tuple:
    """
    Carga el dataset de canciones de Spotify y aplica limpieza de datos.
    Retorna el DataFrame y las métricas de limpieza.
    """
    if file_path is None:
        file_path = Path(__file__).parent.parent / 'data' / 'spotify_tracks.csv'
    
    try:
        df = pd.read_csv(file_path)
        df_cleaned, cleaning_stats = clean_data(df)
        return df_cleaned, cleaning_stats
    except Exception as e:
        print(f"Error cargando o limpiando el archivo: {e}")
        return pd.DataFrame(), {}

def filter_data(df: pd.DataFrame, artists: list, artist_search: str, min_popularity: int, show_explicit: str, min_energy: float, max_energy: float, min_danceability: float, max_danceability: float) -> pd.DataFrame:
    """
    Filtra el DataFrame según las selecciones del usuario.
    """
    if df.empty:
        return df

    filtered_df = df.copy()

    if artists:
        filtered_df = filtered_df[filtered_df['artists'].isin(artists)]

    if artist_search:
        filtered_df = filtered_df[filtered_df['artists'].str.contains(artist_search, case=False, na=False)]

    filtered_df = filtered_df[filtered_df['popularity'] >= min_popularity]

    if show_explicit == "Sólo Explícitas":
        filtered_df = filtered_df[filtered_df['explicit'] == 1]
    elif show_explicit == "Sólo No Explícitas":
        filtered_df = filtered_df[filtered_df['explicit'] == 0]

    filtered_df = filtered_df[(filtered_df['energy'] >= min_energy) & (filtered_df['energy'] <= max_energy)]
    filtered_df = filtered_df[(filtered_df['danceability'] >= min_danceability) & (filtered_df['danceability'] <= max_danceability)]

    return filtered_df
