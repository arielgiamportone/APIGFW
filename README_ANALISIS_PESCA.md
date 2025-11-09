# 🐟 Análisis de Datos Pesqueros de Argentina con Global Fishing Watch

## Descripción del Proyecto

Este proyecto educativo demuestra cómo realizar un análisis completo de datos pesqueros usando Python, desde la conexión con APIs hasta la generación de insights mediante análisis exploratorio de datos (EDA).

**Objetivo:** Enseñar técnicas de Ciencia de Datos aplicadas al sector pesquero argentino.

## 🎯 Objetivos de Aprendizaje

- ✅ **Conexión con APIs RESTful**: Consumir datos de Global Fishing Watch
- ✅ **ETL (Extract, Transform, Load)**: Pipeline completo de procesamiento de datos
- ✅ **EDA (Exploratory Data Analysis)**: Análisis exploratorio profundo
- ✅ **Visualización de Datos**: Gráficos informativos y profesionales
- ✅ **Datos Geoespaciales**: Manejo de coordenadas y zonas geográficas
- ✅ **Mejores Prácticas**: Código limpio, documentado y reproducible

## 📂 Estructura del Proyecto

```
proyecto-pesca-argentina/
│
├── analisis_pesca_argentina.ipynb    # Notebook principal
├── requirements_analisis_pesca.txt   # Dependencias
├── README.md                          # Este archivo
│
├── data/                              # Datos generados
│   ├── vessels_argentina.csv
│   ├── fishing_activity_argentina.csv
│   ├── vessels_argentina.parquet
│   ├── fishing_activity_argentina.parquet
│   └── reporte_pesca_argentina.html
│
└── .gitignore
```

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.8 o superior
- Visual Studio Code (recomendado)
- Extension de Jupyter para VS Code

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   cd tu-directorio
   ```

2. **Crear entorno virtual (recomendado)**
   ```bash
   # En Windows
   python -m venv venv
   venv\Scripts\activate

   # En macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements_analisis_pesca.txt
   ```

4. **Abrir el notebook en VS Code**
   ```bash
   code analisis_pesca_argentina.ipynb
   ```

5. **Seleccionar el kernel**
   - En VS Code, haz clic en "Select Kernel" (arriba a la derecha)
   - Elige el entorno virtual que creaste

## 📊 Contenido del Notebook

### Parte 1: Introducción y Setup
- Importación de bibliotecas
- Configuración del entorno
- Presentación del proyecto

### Parte 2: Conexión con API
- Configuración de Global Fishing Watch API
- Endpoints disponibles
- Autenticación (opcional)

### Parte 3: ETL Pipeline
- **Extract**: Obtención de datos de embarcaciones y actividad
- **Transform**: Limpieza y enriquecimiento de datos
- **Load**: Almacenamiento en formatos eficientes

### Parte 4: Análisis Exploratorio (EDA)
1. **Análisis de Embarcaciones**
   - Distribución por tipo y bandera
   - Características técnicas
   - Correlaciones

2. **Análisis de Actividad Pesquera**
   - Patrones temporales (diarios, mensuales, estacionales)
   - Distribución geográfica
   - Zonas de pesca

3. **Análisis Geoespacial**
   - Mapas de calor
   - Distancia desde la costa
   - Concentración de actividad

4. **Top Performers**
   - Embarcaciones más activas
   - Zonas más productivas
   - Patrones de comportamiento

### Parte 5: Insights y Conclusiones
- Resumen ejecutivo
- Hallazgos clave
- Recomendaciones

## 📈 Datos Utilizados

### Global Fishing Watch (GFW)

**¿Qué es GFW?**
Global Fishing Watch es una plataforma que utiliza datos de AIS (Automatic Identification System) para monitorear la actividad pesquera mundial en tiempo real.

**Fuentes de Datos:**
- Posiciones de embarcaciones (AIS)
- Características de embarcaciones
- Horas de pesca estimadas
- Banderas y tipos de embarcación

**Zona de Estudio:**
- Zona Económica Exclusiva (ZEE) de Argentina
- Latitud: -55° a -34° Sur
- Longitud: -68° a -53° Oeste

### Nota sobre Datos Sintéticos

Este notebook utiliza **datos sintéticos** con fines educativos. Los patrones están basados en características reales de la pesca argentina, pero los datos específicos son simulados.

Para usar datos reales:
1. Registrarse en [Global Fishing Watch](https://globalfishingwatch.org/our-apis/)
2. Obtener API key
3. Reemplazar las funciones de extracción con llamadas reales a la API

## 🛠️ Tecnologías Utilizadas

### Lenguajes y Bibliotecas Core
- **Python 3.8+**: Lenguaje principal
- **Pandas**: Manipulación de datos
- **NumPy**: Operaciones numéricas

### Visualización
- **Matplotlib**: Gráficos estáticos
- **Seaborn**: Visualizaciones estadísticas
- **Plotly**: Gráficos interactivos (opcional)

### Datos Geoespaciales
- **GeoPandas**: Datos geoespaciales
- **Folium**: Mapas interactivos
- **Shapely**: Operaciones geométricas

### APIs y Web
- **Requests**: Peticiones HTTP
- **JSON**: Manejo de datos JSON

## 📚 Conceptos Clave Explicados

### ETL (Extract, Transform, Load)
Proceso de:
1. **Extraer** datos de fuentes externas (APIs, bases de datos)
2. **Transformar** y limpiar los datos
3. **Cargar** los datos en formato utilizable

### EDA (Exploratory Data Analysis)
Análisis inicial de datos para:
- Entender la estructura
- Identificar patrones
- Detectar anomalías
- Generar hipótesis

### Datos Geoespaciales
Datos con componente geográfico (latitud, longitud) que permiten:
- Análisis espacial
- Mapas de calor
- Zonas de influencia

## 🎓 Para Estudiantes

### Ejercicios Propuestos

1. **Básico**: Modifica los rangos de fecha para analizar diferentes periodos
2. **Intermedio**: Agrega nuevas visualizaciones (boxplots, violin plots)
3. **Avanzado**: Integra datos reales de la API de GFW
4. **Desafío**: Crea un modelo de ML para predecir zonas de alta actividad

### Preguntas de Reflexión

1. ¿Qué patrones temporales observas en la actividad pesquera?
2. ¿Cómo se distribuye la actividad entre diferentes tipos de embarcaciones?
3. ¿Qué zonas geográficas tienen mayor concentración de pesca?
4. ¿Qué insights adicionales podrían obtenerse con más datos?

## 🔜 Próximos Pasos

### Extensiones Sugeridas

1. **Machine Learning**
   - Clasificación de tipos de embarcaciones
   - Predicción de zonas de pesca
   - Detección de actividad ilegal

2. **Integración de Datos**
   - Datos del CFP (actas, resoluciones)
   - Datos oceanográficos (NOAA)
   - Datos económicos (precios de pescado)

3. **Visualización Avanzada**
   - Dashboard interactivo con Streamlit
   - Mapas animados (actividad temporal)
   - Reportes automáticos

4. **Series Temporales**
   - Forecasting de actividad pesquera
   - Análisis de tendencias
   - Estacionalidad

## 📖 Recursos Adicionales

### Documentación Oficial
- [Global Fishing Watch API](https://globalfishingwatch.org/our-apis/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Tutorials](https://matplotlib.org/stable/tutorials/)
- [Seaborn Gallery](https://seaborn.pydata.org/examples/)

### Cursos y Tutoriales
- [Python for Data Science - Kaggle](https://www.kaggle.com/learn/python)
- [Pandas Tutorial - Real Python](https://realpython.com/pandas-python-explore-dataset/)
- [Geospatial Analysis with Python](https://automating-gis-processes.github.io/)

### Datasets Relacionados
- [Global Fishing Watch Data](https://globalfishingwatch.org/data-download/)
- [FAO Fisheries](http://www.fao.org/fishery/en)
- [NOAA Fisheries](https://www.fisheries.noaa.gov/data)

## 🤝 Contribuciones

Este es un proyecto educativo. Si tienes sugerencias o mejoras:

1. Abre un issue describiendo tu propuesta
2. Haz un fork del proyecto
3. Crea una rama para tu feature
4. Envía un pull request

## 📄 Licencia

Este proyecto es de uso libre para fines educativos.

Los datos de Global Fishing Watch están sujetos a su propia licencia. Ver: [GFW Terms of Use](https://globalfishingwatch.org/terms-of-use/)

## 👥 Autor

**Tu Nombre**
- Institución: Universidad Tecnológica Nacional FRCh y FRTDF
- Email: agiamportone@frtdf.utn.edu.ar
- LinkedIn: https://www.linkedin.com/in/agiamportone/

## 🙏 Agradecimientos

- Global Fishing Watch por proporcionar datos abiertos
- Consejo Federal Pesquero de Argentina
- Comunidad de Python y Data Science

---

## 📞 Contacto y Soporte

Si tienes preguntas sobre este proyecto:
- Abre un issue en el repositorio
- Contacta al autor directamente
- Consulta la documentación de las bibliotecas utilizadas

---

**Última actualización:** Noviembre 2025

**Versión:** 1.0
