<img src="assets/banner.webp" width="100%" alt="APIGFW banner"/>

<p align="center"><a href="README.md">Español</a> · <b>English</b></p>

# 🐟 Fishing Data Analysis with Python and Global Fishing Watch

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)
![Status](https://img.shields.io/badge/Status-Activo-success)

**Educational project for analysing fishing data using Data Science techniques**

[Features](#-features) • [Installation](#-quick-installation) • [Usage](#-usage) • [Documentation](#-documentation) • [Community](#-community)

</div>

---

## 📖 Description

Educational project developed for the **"Pesqueros en IA"** community that shows how to apply Data Science techniques to the analysis of fishing activity in Argentina using **Global Fishing Watch** data.

### 🎯 What will you learn?

- ✅ **Consuming RESTful APIs** - Connect to and extract data from web services
- ✅ **ETL Pipeline** - Data extraction, transformation and loading
- ✅ **Exploratory Data Analysis (EDA)** - Discover patterns in fishing data
- ✅ **Data Visualisation** - Create professional charts with Matplotlib and Seaborn
- ✅ **Geospatial Analysis** - Work with coordinates and fishing zones
- ✅ **Best Practices** - Clean, documented and reproducible code

---

## 🌟 Features

### 📊 Complete Analysis

- Processing of fishing vessel data
- Temporal analysis of fishing activity
- Geospatial visualisations
- Descriptive statistics and patterns

### 🛠️ Tools Used
- **Python 3.8+** - Main language
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Matplotlib & Seaborn** - Visualisation
- **Jupyter Notebook** - Interactive analysis
- **Requests** - API consumption

### 📚 Educational Content
- Interactive notebook with step-by-step explanations
- Code commented in Spanish
- Realistic synthetic data for practice
- Suggested exercises
- References and additional resources

---

## 🚀 Quick Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional)

### Steps

1️⃣ **Clone the repository**
```bash
git clone https://github.com/arielgiamportone/APIGFW.git
cd APIGFW
```

2️⃣ **Create a virtual environment** (recommended)
```bash
# Windows
python -m venv env
env\Scripts\activate

# Linux/Mac
python3 -m venv env
source env/bin/activate
```

3️⃣ **Install dependencies**
```bash
pip install -r requirements_analisis_pesca.txt
```

4️⃣ **Start Jupyter Notebook**
```bash
jupyter notebook analisis_pesca_argentina.ipynb
```

---

## 💻 Usage

### Option 1: Interactive Notebook (Recommended for learning)

Open `analisis_pesca_argentina.ipynb` in Jupyter Notebook or VS Code:

```bash
jupyter notebook analisis_pesca_argentina.ipynb
```

The notebook includes:
- ✅ Ready-to-use synthetic data (no API key required)
- ✅ Detailed explanations of each step
- ✅ Automatic visualisations
- ✅ Complete end-to-end analysis

### Option 2: Script with the Real API (Requires an API key)

```bash
python gfw_api_example.py
```

The script reads the API key from the `GFW_API_KEY` environment variable. If it is not
set, it stops with an error message explaining how to set it.
**Never write the key in the code or push it to the repository.**

#### 🔑 How to get a Global Fishing Watch token

1. Create a free account at https://globalfishingwatch.org/ (or sign in).
2. Go to the token portal: https://globalfishingwatch.org/our-apis/tokens
3. Click **"Create new token"**, give it a name (for example `APIGFW`) and
   accept the terms of use.
4. Copy the generated token (a long string starting with `eyJ...`).
   Treat it like a password: if it leaks, revoke it from that same portal
   and generate a new one.

#### ⚙️ How to configure the token

**Option A – `.env` file** (recommended; requires `python-dotenv`, included in
`requirements_analisis_pesca.txt`):

```bash
cp .env.example .env        # Windows: copy .env.example .env
```

Edit `.env` and replace `tu_clave_aqui` with your token:

```
GFW_API_KEY=tu_clave_aqui
```

The `.env` file is in `.gitignore`, so it will not be pushed to Git.

**Option B – environment variable:**

```bash
# Linux/Mac
export GFW_API_KEY='tu_token'

# Windows (cmd)
set GFW_API_KEY=tu_token

# Windows (PowerShell)
$env:GFW_API_KEY = 'tu_token'
```

Then run `python gfw_api_example.py` (or `python apiV3.py`, which uses the
same variable). More information about the API and its limitations at
https://globalfishingwatch.org/our-apis/documentation

---

## 📂 Project Structure

```
APIGFW/
│
├── 📓 analisis_pesca_argentina.ipynb    # Main notebook ⭐
├── 🐍 gfw_api_example.py                # Example script using the API
├── 🐍 apiV3.py                          # API v3 examples
├── 📋 requirements_analisis_pesca.txt   # Python dependencies
├── 🔑 .env.example                      # Template for the API key (copy to .env)
│
├── 📖 README.md                         # This file
├── 📖 GUIA_INICIO_RAPIDO.md             # Quick start
├── 📖 README_ANALISIS_PESCA.md          # Detailed documentation
├── 📖 NOTA_API_GFW.md                   # Notes about the API
│
├── 📁 data/                             # Generated data (git-ignored)
│   ├── vessels_argentina.csv
│   ├── fishing_activity_argentina.csv
│   └── reporte_pesca_argentina.html
│
└── 📁 env/                              # Virtual environment (git-ignored)
```

---

## 📊 Analysis Examples

> Charts produced by the notebook `analisis_pesca_argentina.ipynb` with **synthetic data** based on real patterns, so you can practise without API credentials (labels in Spanish).

### Distribution of Vessels by Type
<img src="assets/example-vessels.webp" width="100%" alt="Vessels by type and flag"/>

### Fishing Activity by Geographic Zone
<img src="assets/example-map.webp" width="100%" alt="Map of fishing activity and activity by geographic zone"/>

### Time Series of Fishing Hours
<img src="assets/example-activity.webp" width="100%" alt="Fishing activity by month, zone, vessel type and weekday"/>

---

## 📚 Documentation

- **[GUIA_INICIO_RAPIDO.md](GUIA_INICIO_RAPIDO.md)** - Quick steps to get started
- **[README_ANALISIS_PESCA.md](README_ANALISIS_PESCA.md)** - Detailed documentation of the analysis
- **[NOTA_API_GFW.md](NOTA_API_GFW.md)** - Information about the Global Fishing Watch API

---

## 🎓 For Educators

This project is ideal for:

### Courses and Workshops
- Introduction to Python for Data Science
- Fishing Data Analysis
- Data Visualisation
- APIs and Web Scraping
- Geospatial Analysis

### Levels
- **Beginner**: Follow the notebook step by step
- **Intermediate**: Modify the analyses and create new visualisations
- **Advanced**: Connect to the real API and extend the analysis

### Suggested Exercises

1. **Additional Analysis**
   - Create new visualisations
   - Analyse correlations between variables
   - Identify outliers

2. **Data Expansion**
   - Add climate data
   - Include economic data
   - Cross-reference with data from the CFP (Consejo Federal Pesquero)

3. **Machine Learning**
   - Predict high-activity zones
   - Classify vessel types
   - Detect anomalies

---

## 🤝 Community

### Pesqueros en IA

This project is part of the **"Pesqueros en IA"** community, where fishing-sector professionals learn and apply Artificial Intelligence and Data Science.

### How to Contribute

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for more details.

1. Fork the project
2. Create a branch for your feature (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Reporting Issues

If you find a problem or have suggestions:
- Open an [Issue](https://github.com/arielgiamportone/APIGFW/issues)
- Describe the problem clearly
- Include steps to reproduce it

---

## 🧭 Integration with other projects

This client is an R&D line of the Fisheries Data Portal proposed to UTN, together with MarArg, CFP Audit Intelligence and Trawl Design Lab. [`portal.yaml`](portal.yaml) states its version, status and what it offers; a test checks it against the code.

---

## 📜 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for more details.

```
MIT License - You can freely use, modify and distribute this code.
```

---

## 👥 Authors

- **Ing. Pesquero Ariel Luján Giamportone** - *Project creator* - [GitHub](https://github.com/arielgiamportone)
- **Universidad Tecnológica Nacional FRCh y FRTDF - Argentina**
- **Comunidad Pesqueros en IA** - *Contributors*

---

## 🙏 Acknowledgements

- **Global Fishing Watch** for providing access to fishing data
- **Comunidad Pesqueros en IA** for their support and feedback
- All the contributors who make this project possible

---

## 📞 Contact

- **Author**: Ing. Pesquero Ariel Luján Giamportone
- **Institution**: Universidad Tecnológica Nacional FRCh y FRTDF - Argentina
- **Community**: Pesqueros en IA
- **Issues**: [GitHub Issues](https://github.com/arielgiamportone/APIGFW/issues)
- **LinkedIn**: https://www.linkedin.com/in/agiamportone/

---

## 🔗 Useful Links

### Global Fishing Watch Resources
- [Official Website](https://globalfishingwatch.org/)
- [API Documentation](https://globalfishingwatch.org/our-apis/documentation)
- [Data Portal](https://globalfishingwatch.org/data-download/)
- [Interactive Map](https://globalfishingwatch.org/map/)

### Learning Python and Data Science
- [Python.org](https://www.python.org/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/index.html)
- [Seaborn Tutorial](https://seaborn.pydata.org/tutorial.html)

### Argentine Fishing Data
- [Consejo Federal Pesquero](https://www.argentina.gob.ar/cfp)
- [Ministerio de Agricultura, Ganadería y Pesca](https://www.argentina.gob.ar/agroindustria)

---

<div align="center">

**⭐ If you find this project useful, consider giving it a star on GitHub ⭐**

Made with 💙 by the Pesqueros en IA community

[⬆ Back to top](#-fishing-data-analysis-with-python-and-global-fishing-watch)

</div>
