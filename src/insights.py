def generate_insights(kpis: dict, df_filtered) -> str:
    """
    Genera las conclusiones académicas a partir de los KPIs estructuradas para presentación formal.
    """
    if df_filtered is None or df_filtered.empty:
        return "No hay datos suficientes en el segmento activo para generar métricas analíticas. Ajuste los parámetros de filtrado."

    mean_pop = kpis['mean_popularity']
    explicit_pct = kpis['explicit_percentage']
    mean_dance = kpis['mean_danceability']
    mean_energy = kpis['mean_energy']

    insights = f"""
### Análisis y Conclusiones del Segmento Exploratorio

Esta sección desglosa el comportamiento algorítmico y musical de las canciones filtradas, aportando una visión basada en datos orientada a la toma de decisiones.

#### 1. Justificación de los KPI de Rendimiento
Para medir eficazmente el impacto de las canciones, se ha diseñado un cuadro de mando con las siguientes dimensiones primarias:
- **Popularidad (0-100)**: Métrica agregada dictaminada por el algoritmo de Spotify basada en las reproducciones acumuladas y la actualidad de las mismas. Constituye la medida fundamental del éxito comercial e interés de los oyentes.
- **Proporción de Contenido Explícito**: Clasificador restrictivo que define la elegibilidad de una canción en plataformas publicitarias convencionales o redes demográficas controladas.
- **Bailabilidad (Danceability) y Energía (Energy)**: Indicadores psicoacústicos que perfilan la textura de la playlist. Analizarlos permite cruzar el consumo con el estado de ánimo (sentiment analysis acústico).

#### 2. Interpretación Numérica de los Resultados
Al proyectar los datos actuales ({len(df_filtered)} canciones procesadas):
- La **popularidad media consolida un {mean_pop:.1f}/100**, posicionando el contenido dentro de su respectivo umbral (nicho vs. mainstream comercial).
- Se observa un **{explicit_pct:.1f}%** de marcado explícito. Si este porcentaje supera el 50%, indica un corpus auditivo decididamente enfocado a un target adulto o fuertemente arraigado en géneros urbanos.
- Desde una óptica sonora, la **bailabilidad promedia se cuantifica en un índice de {mean_dance:.2f}** frente a una **inyección enérgica de {mean_energy:.2f}**. El equilibrio entre ambos vectores indica la "intención social" primaria: relajación pasiva frente a consumo eufórico en clubs o rutinas deportivas.

#### 3. El Valor del Dato en las Plataformas Digitales
El rastreo local y limpieza de este dataset demuestra cómo la extracción de metadatos del consumo musical genera valiosos activos digitales. Modelar el ecosistema digital (flujo ETL) nos permite no solo observar retrospectivamente lo consumido, sino aislar patrones de lo que estadísticamente gusta y funciona; un proceso esencial hoy en la monetización musical y el diseño de la recomendación basada en Machine Learning.

#### 4. Aplicaciones y Toma de Decisiones
Los KPIs computados legitiman tácticas accionables:
- **Áreas Creativas (A&R / Músicos):** Comprender los rangos de *Energy* y *Danceability* que correlacionan con altas popularidades sirve para modelar maquetas y patrones de producción que aumenten probabilísticamente su aceptación comercial.
- **Estrategia Publicitaria:** Seleccionar pistas de elevado *Danceability* con clasificación restrictiva nula (0% Explícito) resulta idóneo para integrar en campañas publicitarias de consumo familiar sin riesgo de censura.
- **Curadores de Contenido y Broadcasting:** Permite ensamblar algoritmos que alimenten las listas dinámicas automatizadas para gimnasios o radio fórmulas comerciales con rigor estadístico.
"""
    return insights
