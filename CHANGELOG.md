# Changelog

Todos los cambios notables de este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

---

## [Sin publicar]

### Agregado

- `portal.yaml`: manifiesto que leen el Portal de datos pesqueros (UTN) y los demás proyectos: versión,
  estado (línea de investigación), clientes de Python y relación con MarArg. Una prueba en GitHub Actions
  comprueba que coincida con el código y con este registro.

## [1.0.1] - 2025-11-22

### 🔒 Seguridad

- `gfw_api_example.py` y `apiV3.py` leen la API key de Global Fishing Watch
  desde la variable de entorno `GFW_API_KEY` (o un fichero `.env`) en lugar de
  tenerla escrita en el código. Si falta, `gfw_api_example.py` termina con un
  mensaje que explica cómo configurarla.
- Nuevo `.env.example` como plantilla; `.env` está excluido en `.gitignore`.
- `python-dotenv` añadido a `requirements_analisis_pesca.txt`.
- README: instrucciones para obtener y configurar el token de GFW.

## [1.0.0] - 2025-11-09

### 🎉 Lanzamiento Inicial

Primer lanzamiento público del proyecto para la comunidad "Pesqueros en IA".

### ✨ Agregado

#### Notebooks
- Notebook principal `analisis_pesca_argentina.ipynb` con análisis completo
- Análisis exploratorio de datos (EDA) de actividad pesquera
- Visualizaciones con Matplotlib y Seaborn
- Pipeline ETL completo (Extract, Transform, Load)
- Datos sintéticos realistas para aprendizaje

#### Scripts
- `gfw_api_example.py` - Cliente para API de Global Fishing Watch
- `apiV3.py` - Ejemplos con API v3
- Clase `GlobalFishingWatchAPI` con métodos completos

#### Documentación
- `README.md` - Documentación principal del proyecto
- `CONTRIBUTING.md` - Guía de contribución
- `LICENSE` - Licencia MIT
- `LEEME_PRIMERO.md` - Guía rápida en español
- `GUIA_INICIO_RAPIDO.md` - Tutorial paso a paso
- `README_ANALISIS_PESCA.md` - Documentación técnica detallada
- `NOTA_API_GFW.md` - Notas sobre limitaciones de la API

#### Configuración
- `requirements_analisis_pesca.txt` - Dependencias de Python
- `.gitignore` - Archivos a ignorar en Git
- `.gitkeep` - Mantener estructura de carpetas

### 📊 Características de Análisis

- Análisis de embarcaciones pesqueras en ZEE Argentina
- Visualización geoespacial de actividad pesquera
- Análisis temporal por mes, trimestre, día de la semana
- Estadísticas descriptivas y correlaciones
- Top 10 embarcaciones más activas
- Distribución por tipo de embarcación y bandera
- Análisis de distancia desde la costa
- Patrones de velocidad y horas de pesca

### 🛠️ Tecnologías

- Python 3.8+
- Pandas para manipulación de datos
- NumPy para computación numérica
- Matplotlib y Seaborn para visualización
- Jupyter Notebook para análisis interactivo
- Requests para consumo de APIs

### 🎓 Contenido Educativo

- Explicaciones paso a paso en español
- Código comentado y documentado
- Ejercicios propuestos
- Referencias a recursos adicionales
- Mejores prácticas de Ciencia de Datos

---

## [Unreleased]

### Planeado para futuras versiones

#### Features
- [ ] Dashboard interactivo con Streamlit/Dash
- [ ] Mapas interactivos con Folium
- [ ] Machine Learning para predicción de zonas
- [ ] Integración con datos del CFP (Consejo Federal Pesquero)
- [ ] Análisis de series temporales con Prophet
- [ ] API propia para servir datos procesados
- [ ] Tests unitarios con pytest
- [ ] CI/CD con GitHub Actions
- [ ] Docker container para fácil deployment
- [ ] Versión en inglés de la documentación

#### Mejoras
- [ ] Optimización de código para grandes datasets
- [ ] Caché de datos de API
- [ ] Exportación a diferentes formatos (Excel, JSON, GeoJSON)
- [ ] Análisis de clustering de zonas de pesca
- [ ] Detección de anomalías en patrones de pesca
- [ ] Integración con datos oceanográficos
- [ ] Análisis económico de la actividad pesquera

---

## Tipos de Cambios

- `Added` - Nuevas características
- `Changed` - Cambios en funcionalidad existente
- `Deprecated` - Características que serán removidas
- `Removed` - Características removidas
- `Fixed` - Corrección de bugs
- `Security` - Mejoras de seguridad

---

## Links

- [Repositorio](https://github.com/arielgiamportone/APIGFW)
- [Issues](https://github.com/arielgiamportone/APIGFW/issues)
- [Pull Requests](https://github.com/arielgiamportone/APIGFW/pulls)
