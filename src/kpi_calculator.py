import pandas as pd

def calculate_kpis(df: pd.DataFrame) -> dict:
    """
    Calcula los KPIs clave sobre el dataset filtrado.
    """
    if df.empty:
        return {
            'mean_popularity': 0.0,
            'explicit_percentage': 0.0,
            'mean_danceability': 0.0,
            'mean_energy': 0.0
        }

    mean_pop = df['popularity'].mean()
    
    if len(df) > 0:
        explicit_pct = (df['explicit'].sum() / len(df)) * 100
    else:
        explicit_pct = 0.0
        
    mean_dance = df['danceability'].mean()
    mean_energy = df['energy'].mean()

    return {
        'mean_popularity': mean_pop,
        'explicit_percentage': explicit_pct,
        'mean_danceability': mean_dance,
        'mean_energy': mean_energy
    }
