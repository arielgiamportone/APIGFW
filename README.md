<img src="assets/banner.webp" width="100%" alt="Banner de APIGFW"/>

<p align="center"><b>Español</b> · <a href="README.en.md">English</a></p>

# 🐟 Análisis de Datos Pesqueros con Python y Global Fishing Watch

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)
![Status](https://img.shields.io/badge/Status-Activo-success)

**Proyecto educativo para análisis de datos pesqueros utilizando técnicas de Ciencia de Datos**

[Características](#-características) • [Instalación](#-instalación-rápida) • [Uso](#-uso) • [Documentación](#-documentación) • [Comunidad](#-comunidad)

</div>

---

## 📖 Descripción

Proyecto educativo desarrollado para la comunidad **"Pesqueros en IA"** que demuestra cómo aplicar técnicas de Ciencia de Datos al análisis de la actividad pesquera en Argentina utilizando datos de **Global Fishing Watch**.

### 🎯 ¿Qué aprenderás?

- ✅ **Consumo de APIs RESTful** - Conectar y extraer datos de servicios web
- ✅ **ETL Pipeline** - Extracción, transformación y carga de datos
- ✅ **Análisis Exploratorio (EDA)** - Descubrir patrones en datos pesqueros
- ✅ **Visualización de Datos** - Crear gráficos profesionales con Matplotlib y Seaborn
- ✅ **Análisis Geoespacial** - Trabajar con coordenadas y zonas de pesca
- ✅ **Mejores Prácticas** - Código limpio, documentado y reproducible

---

## 🌟 Características

### 📊 Análisis Completo
- Procesamiento de datos de embarcaciones pesqueras
- Análisis temporal de actividad pesquera
- Visualizaciones geoespaciales
- Estadísticas descriptivas y patrones

### 🛠️ Herramientas Utilizadas
- **Python 3.8+** - Lenguaje principal
- **Pandas** - Manipulación de datos
- **NumPy** - Computación numérica
- **Matplotlib & Seaborn** - Visualización
- **Jupyter Notebook** - Análisis interactivo
- **Requests** - Consumo de APIs

### 📚 Contenido Educativo
- Notebook interactivo con explicaciones paso a paso
- Código comentado en español
- Datos sintéticos realistas para practicar
- Ejercicios propuestos
- Referencias y recursos adicionales

---

## 🚀 Instalación Rápida

### Prerrequisitos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional)

### Pasos

1️⃣ **Clonar el repositorio**
```bash
git clone https://github.com/arielgiamportone/APIGFW.git
cd APIGFW
```

2️⃣ **Crear entorno virtual** (recomendado)
```bash
# Windows
python -m venv env
env\Scripts\activate

# Linux/Mac
python3 -m venv env
source env/bin/activate
```

3️⃣ **Instalar dependencias**
```bash
pip install -r requirements_analisis_pesca.txt
```

4️⃣ **Iniciar Jupyter Notebook**
```bash
jupyter notebook analisis_pesca_argentina.ipynb
```

---

## 💻 Uso

### Opción 1: Notebook Interactivo (Recomendado para aprendizaje)

Abre `analisis_pesca_argentina.ipynb` en Jupyter Notebook o VS Code:

```bash
jupyter notebook analisis_pesca_argentina.ipynb
```

El notebook incluye:
- ✅ Datos sintéticos listos para usar (no requiere API key)
- ✅ Explicaciones detalladas de cada paso
- ✅ Visualizaciones automáticas
- ✅ Análisis completo de principio a fin

### Opción 2: Script con API Real (Requiere API key)

```bash
python gfw_api_example.py
```

El script lee la API key de la variable de entorno `GFW_API_KEY`. Si no está
configurada, se detiene con un mensaje de error explicando cómo hacerlo.
**Nunca escribas la clave en el código ni la subas al repositorio.**

#### 🔑 Cómo obtener un token de Global Fishing Watch

1. Crea una cuenta gratuita en https://globalfishingwatch.org/ (o inicia sesión).
2. Entra en el portal de tokens: https://globalfishingwatch.org/our-apis/tokens
3. Pulsa **"Create new token"**, ponle un nombre (por ejemplo `APIGFW`) y
   acepta los términos de uso.
4. Copia el token generado (es un texto largo que empieza por `eyJ...`).
   Trátalo como una contraseña: si se filtra, revócalo desde ese mismo portal
   y genera uno nuevo.

#### ⚙️ Cómo configurar el token

**Opción A – fichero `.env`** (recomendado; requiere `python-dotenv`, incluido en
`requirements_analisis_pesca.txt`):

```bash
cp .env.example .env        # Windows: copy .env.example .env
```

Edita `.env` y sustituye `tu_clave_aqui` por tu token:

```
GFW_API_KEY=tu_clave_aqui
```

El fichero `.env` está en `.gitignore`, así que no se subirá a Git.

**Opción B – variable de entorno:**

```bash
# Linux/Mac
export GFW_API_KEY='tu_token'

# Windows (cmd)
set GFW_API_KEY=tu_token

# Windows (PowerShell)
$env:GFW_API_KEY = 'tu_token'
```

Después ejecuta `python gfw_api_example.py` (o `python apiV3.py`, que usa la
misma variable). Más información sobre la API y sus limitaciones en
https://globalfishingwatch.org/our-apis/documentation

---

## 📂 Estructura del Proyecto

```
APIGFW/
│
├── 📓 analisis_pesca_argentina.ipynb    # Notebook principal ⭐
├── 🐍 gfw_api_example.py                # Script de ejemplo con API
├── 🐍 apiV3.py                          # Ejemplos API v3
├── 📋 requirements_analisis_pesca.txt   # Dependencias Python
├── 🔑 .env.example                      # Plantilla para la API key (copiar a .env)
│
├── 📖 README.md                         # Este archivo
├── 📖 GUIA_INICIO_RAPIDO.md             # Inicio rápido
├── 📖 README_ANALISIS_PESCA.md          # Documentación detallada
├── 📖 NOTA_API_GFW.md                   # Notas sobre la API
│
├── 📁 data/                             # Datos generados (git ignorado)
│   ├── vessels_argentina.csv
│   ├── fishing_activity_argentina.csv
│   └── reporte_pesca_argentina.html
│
└── 📁 env/                              # Entorno virtual (git ignorado)
```

---

## 📊 Ejemplos de Análisis

> Gráficos generados por el notebook `analisis_pesca_argentina.ipynb` con **datos sintéticos** basados en patrones reales, para practicar sin credenciales de la API.

### Distribución de Embarcaciones por Tipo
<img src="assets/example-vessels.webp" width="100%" alt="Distribución de embarcaciones por tipo y bandera"/>

### Actividad Pesquera por Zona Geográfica
<img src="assets/example-map.webp" width="100%" alt="Mapa de la actividad pesquera y actividad por zona geográfica"/>

### Serie Temporal de Horas de Pesca
<img src="assets/example-activity.webp" width="100%" alt="Actividad pesquera por mes, zona, tipo de embarcación y día de la semana"/>

---

## 📚 Documentación

- **[GUIA_INICIO_RAPIDO.md](GUIA_INICIO_RAPIDO.md)** - Pasos rápidos para comenzar
- **[README_ANALISIS_PESCA.md](README_ANALISIS_PESCA.md)** - Documentación detallada del análisis
- **[NOTA_API_GFW.md](NOTA_API_GFW.md)** - Información sobre la API de Global Fishing Watch

---

## 🎓 Para Educadores

Este proyecto es ideal para:

### Cursos y Talleres
- Introducción a Python para Ciencia de Datos
- Análisis de Datos Pesqueros
- Visualización de Datos
- APIs y Web Scraping
- Análisis Geoespacial

### Niveles
- **Principiante**: Sigue el notebook paso a paso
- **Intermedio**: Modifica los análisis y crea nuevas visualizaciones
- **Avanzado**: Conecta con la API real y expande el análisis

### Ejercicios Propuestos

1. **Análisis Adicional**
   - Crear nuevas visualizaciones
   - Analizar correlaciones entre variables
   - Identificar outliers

2. **Expansión de Datos**
   - Agregar datos climáticos
   - Incluir datos económicos
   - Cruzar con datos del CFP (Consejo Federal Pesquero)

3. **Machine Learning**
   - Predecir zonas de alta actividad
   - Clasificar tipos de embarcaciones
   - Detectar anomalías

---

## 🤝 Comunidad

### Pesqueros en IA

Este proyecto es parte de la comunidad **"Pesqueros en IA"**, donde profesionales del sector pesquero aprenden y aplican Inteligencia Artificial y Ciencia de Datos.

### Cómo Contribuir

¡Las contribuciones son bienvenidas! Ver [CONTRIBUTING.md](CONTRIBUTING.md) para más detalles.

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### Reportar Problemas

Si encuentras algún problema o tienes sugerencias:
- Abre un [Issue](https://github.com/arielgiamportone/APIGFW/issues)
- Describe el problema claramente
- Incluye pasos para reproducirlo

---

## 🧭 Integración con otros proyectos

Este cliente es una línea de I+D del Portal de datos pesqueros que se propone a la UTN, junto con MarArg, CFP Audit Intelligence y Trawl Design Lab. [`portal.yaml`](portal.yaml) declara su versión, su estado y qué ofrece; una prueba comprueba que coincida con el código.

---

## 📜 Licencia

Este proyecto está bajo la Licencia MIT. Ver [LICENSE](LICENSE) para más detalles.

```
MIT License - Puedes usar, modificar y distribuir libremente este código.
```

---

## 👥 Autores

- **Ing. Pesquero Ariel Luján Giamportone** - *Creador del proyecto* - [GitHub](https://github.com/arielgiamportone)
- **Universidad Tecnológica Nacional FRCh y FRTDF - Argentina**
- **Comunidad Pesqueros en IA** - *Colaboradores*

---

## 🙏 Agradecimientos

- **Global Fishing Watch** por proporcionar acceso a datos pesqueros
- **Comunidad Pesqueros en IA** por el apoyo y feedback
- Todos los contribuidores que hacen posible este proyecto

---

## 📞 Contacto

- **Autor**: Ing. Pesquero Ariel Luján Giamportone
- **Institución**: Universidad Tecnológica Nacional FRCh y FRTDF - Argentina
- **Comunidad**: Pesqueros en IA
- **Issues**: [GitHub Issues](https://github.com/arielgiamportone/APIGFW/issues)
- **Linked in**: https://www.linkedin.com/in/agiamportone/

---

## 🔗 Enlaces Útiles

### Recursos de Global Fishing Watch
- [Sitio Web Oficial](https://globalfishingwatch.org/)
- [Documentación de API](https://globalfishingwatch.org/our-apis/documentation)
- [Portal de Datos](https://globalfishingwatch.org/data-download/)
- [Mapa Interactivo](https://globalfishingwatch.org/map/)

### Aprendizaje de Python y Data Science
- [Python.org](https://www.python.org/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/index.html)
- [Seaborn Tutorial](https://seaborn.pydata.org/tutorial.html)

### Datos Pesqueros Argentina
- [Consejo Federal Pesquero](https://www.argentina.gob.ar/cfp)
- [Ministerio de Agricultura, Ganadería y Pesca](https://www.argentina.gob.ar/agroindustria)

---

<div align="center">

**⭐ Si este proyecto te resulta útil, considera darle una estrella en GitHub ⭐**

Hecho con 💙 por la comunidad Pesqueros en IA

[⬆ Volver arriba](#-análisis-de-datos-pesqueros-con-python-y-global-fishing-watch)

</div>
