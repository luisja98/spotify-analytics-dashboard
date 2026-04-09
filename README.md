# Spotify Analytics Pro - Proyecto Final Académico

Bienvenido/a al repositorio oficial de **Spotify Analytics Pro**. Este es un proyecto final académico construido íntegramente en Python utilizando **Streamlit**, diseñado para extraer, procesar, analizar de forma visual y reportar conclusiones accionables a partir de los registros de Spotify.

El proyecto simula el ciclo de vida real del procesamiento de datos en el entorno del Big Data musical.

## Objetivo del Proyecto

El objetivo principal es demostrar habilidades avanzadas de análisis exploratorio (EDA) desarrollando un Dashboard analítico íntegramente interactivo. Este dashboard actúa como un panel de inteligencia de negocio (Business Intelligence) capaz de cruzar popularidad, demografía restrictiva (madurez de los temas) y arquitectura acústica (*Danceability* y *Energy*), guiando en la **toma de decisiones**.

## Tecnologías Utilizadas

- **Python 3.9+**: Base principal del procesamiento lógico.
- **Streamlit**: Framework de renderizado para crear el Dashboard Reactivo con arquitectura de "estado de sesión" y CSS Inyectado.
- **Pandas**: Para la aplicación del procesamiento ETL (Normalización, deduplicación, gestión de nulls).
- **Plotly**: Motor gráfico interactivo para las representaciones de agregación.

## Estructura del Proyecto

La solución ha sido modularizada bajo estándares de calidad para asegurar que las responsabilidades entre capas estén completamente aisladas (Front, Limpiadores, Cálculos):

```
/
├── app.py                       # Interfaz UI, inyecciones web y motor de reactividad en Streamlit.
├── requirements.txt             # Dependencias del entorno de servidor virtual.
├── README.md                    # Documentación formal.
├── data/
│   └── spotify_tracks.csv       # Corpus de datos musicales extraído y emulado localmente.
└── src/
    ├── data_loader.py           # Orquestador del flujo ETL que llama a Pandas e inyecta estadísticas.
    ├── data_cleaner.py          # Clase operadora para la sanidad del dato, conversiones métricas e imputaciones.
    ├── kpi_calculator.py        # Algorítmica encargada de condensar filas en variables de estado (KPI).
    ├── charts.py                # Fábrica de visualizaciones analíticas paramétricas.
    └── insights.py              # Redactor estandarizado para conclusiones estructuradas y analíticas.
```

## Instalación y Preparación (Paso a Paso)

1. Descarga del repositorio del alumnado en tu máquina local.
2. Posiciónate mediante consola dentro de este directorio raíz (`/Spotify`).
3. Instala los recursos y paquetes de validación:
   ```bash
   pip install -r requirements.txt
   ```
   
## Lanzamiento y Ejecución

Para iniciar el servidor interno del compilador:
1. Asegúrate de estar en tu entorno base y ejecuta el puente principal:
   ```bash
   streamlit run app.py
   ```
2. El visor iniciará su renderizado local bajo la ruta local estándar en tu navegador: `http://localhost:8501`.

## Entendiendo de los Indicadores Generados (KPIs)

Este modelo calcula al vuelo, basándose en filtros granulares, los siguientes indicadores clave:
1. **Acogida Promedio / Popularidad**: Una ponderación continua entre 0 y 100 de las veces que cada artista/pista interactúa en listas globales algorítmicas frente al total recolectado en tu filtro.
2. **Índice Restrictivo / Contenido Explícito**: El porcentaje total de canciones filtradas que exigen verificación parental o de edad. Decisivo para perfilar demográficamente la escucha.
3. **Bailabilidad Promedio (Danceability)**: Una magnitud provista que computa el tempo, precisión del beat y la regularidad matemática, definiendo qué capacidad pasiva o activa tiene un tramo.
4. **Carga de Energía (Energy)**: Refleja un trazo neuro-acústico en base a distorsión, rango dinámico amplificado, entropía sónica y fuerza. 

## Explicación del Ciclo del Flujo Analítico (ETL Pipeline)

1. **Obtención**: Lectura virtual asíncrona proveniente del CSV primario localizado bajo `/data/spotify_tracks.csv` configurado con métricas oficiales recientes.
2. **Preprocesamiento**: La capa `clean_data()` asimila el fichero crudo para homogenizar llaves, destilar repetidos indeseados, parchear con las medias a los registros *NaNs* (nulos omitidos) e igualar marcos temporales (ej: milisegundos a minutos formales). Todo unificando una trazabilidad clara arrojada visualmente sobre el Frontend para la evaluación formativa.
3. **Análisis**: El usuario actúa como controlador reconfigurando la variable a buscar (Slider de tempo, Madurez o nombre manual). Esto cruza todo y empuja la actualización visual instantánea.
4. **Visualizaciones**: Las matrices recalculadas se vierten y se entregan visualmente.

## El Valor del Dato e Inteligencia de Negocio

Dentro del ecosistema corporativo del entretenimiento actual, poseer estos algoritmos da lugar a las siguientes acciones reales en la toma de decisión:
* Identificación de la **curva productiva** (Se ha podido denotar la correlación lineal entre alta energía y mayor demanda de playlists de entreno o *clubs*).
* Reducciones sistemáticas de riesgo sobre campañas de publicidad al excluir instantáneamente el porcentaje de listas no tolerantes (contenido restrictivo / explícito).
* Definición científica de portafolios para productoras usando patrones y variables matemáticas claras (Energy vs Dance).

## Posibles Ampliaciones Futuras y API

> Nota Formativa: El dataset inicial de este marco opera localmente como medida base. En posteriores entregas y futuras evoluciones (Sprints venideros), el proyecto se halla completamente preparado, gracias a su arquitectura limpia y desacoplada de `data_loader.py`, para vincular un servicio como **Spotify Web Developer API (Spotipy)**. Esto transformaría el modelo, de consumir `unidades de datos locales`, a recolectar `JSON Streaming en tiempo real` de verdaderas listas de reproducción actuales y globales de manera autónoma.
