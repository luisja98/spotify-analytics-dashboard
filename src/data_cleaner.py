import pandas as pd

def clean_data(df: pd.DataFrame) -> tuple:
    """
    Realiza la limpieza de datos cargados del CSV y genera métricas de tratamiento.
    - Normaliza columnas.
    - Valida obligatorias.
    - Elimina duplicados.
    - Gestiona nulos.
    - Convierte duration_ms a duration_min.
    
    Retorna: (DataFrame Limpio, Diccionario con estadísticas de limpieza)
    """
    stats = {
        'initial_rows': len(df),
        'duplicates_removed': 0,
        'nulls_treated': 0,
        'ms_converted': False
    }

    # 1. Normalización de columnas
    df.columns = df.columns.str.lower().str.strip()
    if 'artist' in df.columns:
        df.rename(columns={'artist': 'artists'}, inplace=True)
    
    # 2. Validación de columnas obligatorias
    required_cols = ['artists', 'popularity', 'explicit', 'danceability', 'energy']
    missing_cols = [col for col in required_cols if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Faltan columnas obligatorias en el dataset: {missing_cols}")
    
    # 3. Eliminar duplicados y tracks no reproducibles
    initial_len = len(df)
    if 'track_id' in df.columns:
        df.dropna(subset=['track_id'], inplace=True)
        df['track_id'] = df['track_id'].astype(str).str.strip()
        df = df[df['track_id'] != 'nan']
        df = df[df['track_id'] != '']
        df.drop_duplicates(subset=['track_id'], inplace=True)
    else:
        df.drop_duplicates(inplace=True)
    stats['duplicates_removed'] = initial_len - len(df)
    
    # 4. Gestionar nulos
    null_count_before = df.isnull().sum().sum()
    df.dropna(subset=['artists', 'track_name'], inplace=True)
    if 'popularity' in df.columns:
        df['popularity'] = df['popularity'].fillna(df['popularity'].mean()).astype(int)
    if 'danceability' in df.columns:
        df['danceability'] = df['danceability'].fillna(df['danceability'].mean())
    if 'energy' in df.columns:
        df['energy'] = df['energy'].fillna(df['energy'].mean())
    
    null_count_after = df.isnull().sum().sum()
    stats['nulls_treated'] = null_count_before - null_count_after if null_count_before > null_count_after else null_count_before
        
    # 5. Convertir duration_ms a duration_min
    if 'duration_ms' in df.columns:
        df['duration_min'] = df['duration_ms'] / 60000.0
        df.drop(columns=['duration_ms'], inplace=True)
        stats['ms_converted'] = True
        
    stats['final_rows'] = len(df)
        
    return df, stats
