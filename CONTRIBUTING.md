# 🤝 Guía de Contribución

¡Gracias por tu interés en contribuir al proyecto de Análisis de Datos Pesqueros! Este documento te guiará en el proceso de contribución.

---

## 📋 Tabla de Contenidos

- [Código de Conducta](#código-de-conducta)
- [¿Cómo puedo contribuir?](#cómo-puedo-contribuir)
- [Proceso de Contribución](#proceso-de-contribución)
- [Guía de Estilo](#guía-de-estilo)
- [Reportar Bugs](#reportar-bugs)
- [Sugerir Mejoras](#sugerir-mejoras)

---

## 📜 Código de Conducta

### Nuestro Compromiso

Este proyecto está dedicado a proporcionar una experiencia libre de acoso para todos, independientemente de:
- Edad, tamaño corporal, discapacidad
- Etnia, identidad y expresión de género
- Nivel de experiencia, nacionalidad
- Apariencia personal, raza, religión
- Identidad y orientación sexual

### Nuestros Estándares

**Comportamientos que contribuyen a crear un ambiente positivo:**

✅ Usar lenguaje acogedor e inclusivo
✅ Respetar diferentes puntos de vista y experiencias
✅ Aceptar críticas constructivas con gracia
✅ Enfocarse en lo que es mejor para la comunidad
✅ Mostrar empatía hacia otros miembros

**Comportamientos inaceptables:**

❌ Uso de lenguaje o imágenes sexualizadas
❌ Comentarios insultantes o despectivos (trolling)
❌ Ataques personales o políticos
❌ Acoso público o privado
❌ Publicar información privada de otros sin permiso

---

## 🚀 ¿Cómo puedo contribuir?

### 1. Reportar Bugs 🐛

Si encuentras un bug, ayúdanos a mejorarlo:

1. **Verifica** que el bug no haya sido reportado antes
2. **Abre un Issue** con una descripción clara
3. **Incluye**:
   - Descripción del problema
   - Pasos para reproducirlo
   - Comportamiento esperado vs actual
   - Screenshots si es posible
   - Tu entorno (OS, Python version, etc.)

### 2. Sugerir Mejoras 💡

¿Tienes ideas para mejorar el proyecto?

1. **Abre un Issue** con el tag "enhancement"
2. **Describe claramente** tu sugerencia
3. **Explica por qué** sería útil para la comunidad
4. **Incluye ejemplos** si es posible

### 3. Contribuir con Código 💻

#### Tipos de contribuciones bienvenidas:

- 📊 **Nuevos análisis**: Agregar análisis adicionales al notebook
- 📈 **Visualizaciones**: Crear nuevos tipos de gráficos
- 🔧 **Mejoras de código**: Optimizar funciones existentes
- 📚 **Documentación**: Mejorar README, comentarios, tutoriales
- 🌍 **Traducción**: Traducir a otros idiomas
- 🧪 **Tests**: Agregar pruebas unitarias
- 🐛 **Fixes**: Corregir bugs

### 4. Mejorar Documentación 📖

La documentación es crucial:

- Corregir errores tipográficos
- Mejorar explicaciones
- Agregar ejemplos
- Traducir contenido
- Crear tutoriales

---

## 🔄 Proceso de Contribución

### Paso 1: Fork del Repositorio

```bash
# Clic en "Fork" en GitHub, luego:
git clone https://github.com/arielgiamportone/APIGFW.git
cd APIGFW
```

### Paso 2: Crear una Rama

```bash
# Crear rama descriptiva
git checkout -b feature/nueva-funcionalidad
# o
git checkout -b fix/correccion-bug
# o
git checkout -b docs/mejora-documentacion
```

**Convención de nombres:**
- `feature/` - Nueva funcionalidad
- `fix/` - Corrección de bug
- `docs/` - Cambios en documentación
- `refactor/` - Refactorización de código
- `test/` - Agregar o modificar tests
- `style/` - Cambios de formato

### Paso 3: Hacer tus Cambios

```bash
# Edita los archivos necesarios
# Asegúrate de seguir la guía de estilo
```

### Paso 4: Testear

```bash
# Activa el entorno virtual
source env/bin/activate  # Linux/Mac
# o
env\Scripts\activate  # Windows

# Ejecuta el notebook para verificar que funciona
jupyter notebook analisis_pesca_argentina.ipynb

# Si agregaste código nuevo, asegúrate de que funcione
```

### Paso 5: Commit

```bash
git add .
git commit -m "feat: agregar análisis de correlación de variables"
```

**Convención de commits:**
- `feat:` - Nueva funcionalidad
- `fix:` - Corrección de bug
- `docs:` - Cambios en documentación
- `style:` - Formato, punto y coma faltante, etc.
- `refactor:` - Refactorización de código
- `test:` - Agregar tests
- `chore:` - Actualizar dependencias, etc.

### Paso 6: Push y Pull Request

```bash
# Push a tu fork
git push origin feature/nueva-funcionalidad

# Luego en GitHub:
# 1. Ve a tu fork
# 2. Clic en "Pull Request"
# 3. Completa la descripción
# 4. Espera revisión
```

### Paso 7: Revisión

- Un mantenedor revisará tu PR
- Puede solicitar cambios
- Una vez aprobado, se hará merge

---

## 🎨 Guía de Estilo

### Python

Seguimos [PEP 8](https://pep8.org/) con algunas adaptaciones:

```python
# ✅ Bueno
def calcular_esfuerzo_pesquero(horas, embarcaciones):
    """
    Calcula el esfuerzo pesquero total.
    
    Args:
        horas (float): Horas de pesca
        embarcaciones (int): Número de embarcaciones
    
    Returns:
        float: Esfuerzo pesquero total
    """
    return horas * embarcaciones

# ❌ Malo
def calc(h,e):
    return h*e
```

**Reglas principales:**
- ✅ Nombres descriptivos en español
- ✅ Docstrings en todas las funciones
- ✅ Máximo 100 caracteres por línea
- ✅ Comentarios explicativos
- ✅ Imports ordenados (stdlib, third-party, local)

### Jupyter Notebooks

```python
# ✅ Estructura de celda
# Título descriptivo en markdown
# Explicación del código
# Código limpio y comentado
# Resultados visibles
```

**Reglas:**
- ✅ Una celda por concepto
- ✅ Celdas markdown para explicaciones
- ✅ Output visible después de cada celda importante
- ✅ Gráficos con títulos y etiquetas
- ✅ Limpiar outputs antes de commit (opcional)

### Documentación

```markdown
# ✅ Bueno
## Título Descriptivo

Explicación clara con ejemplos:

```python
# Código de ejemplo
resultado = funcion_ejemplo()
```

# ❌ Malo
hacer esto y aquello
```

---

## 🐛 Reportar Bugs

### Template de Issue para Bugs

```markdown
**Descripción del Bug**
Descripción clara y concisa del bug.

**Pasos para Reproducir**
1. Ir a '...'
2. Ejecutar '...'
3. Ver error

**Comportamiento Esperado**
Lo que esperabas que sucediera.

**Comportamiento Actual**
Lo que realmente sucede.

**Screenshots**
Si aplica, agrega screenshots.

**Entorno:**
 - OS: [e.g. Windows 10]
 - Python: [e.g. 3.9.5]
 - Jupyter: [e.g. 6.4.0]

**Contexto Adicional**
Cualquier otra información relevante.
```

---

## 💡 Sugerir Mejoras

### Template de Issue para Mejoras

```markdown
**¿Tu mejora está relacionada con un problema?**
Descripción clara del problema.

**Solución Propuesta**
Descripción de cómo solucionarlo.

**Alternativas Consideradas**
Otras soluciones que consideraste.

**Contexto Adicional**
Screenshots, ejemplos, etc.
```

---

## 📊 Contribuciones Especiales

### Datos y Análisis

Si contribuyes con nuevos análisis o datos:

1. **Documenta** la fuente de los datos
2. **Incluye** referencias bibliográficas
3. **Verifica** la licencia de los datos
4. **Explica** la metodología
5. **Agrega** visualizaciones

### Visualizaciones

Si creas nuevas visualizaciones:

1. **Usa** la paleta de colores del proyecto
2. **Incluye** títulos, etiquetas y leyendas
3. **Optimiza** el tamaño de las imágenes
4. **Documenta** el código

---

## ✅ Checklist Antes de Enviar PR

- [ ] El código funciona correctamente
- [ ] Agregué comentarios a código complejo
- [ ] Actualicé la documentación si es necesario
- [ ] El notebook se ejecuta sin errores
- [ ] Seguí la guía de estilo
- [ ] Mis commits tienen mensajes descriptivos
- [ ] Agregué mi nombre a CONTRIBUTORS.md (si aplica)

---

## 🎓 Recursos para Contribuidores

### Primera Vez Contribuyendo a Open Source?

- [How to Contribute to Open Source](https://opensource.guide/how-to-contribute/)
- [First Contributions](https://github.com/firstcontributions/first-contributions)
- [GitHub Flow](https://guides.github.com/introduction/flow/)

### Aprender Git

- [Git Handbook](https://guides.github.com/introduction/git-handbook/)
- [Learn Git Branching](https://learngitbranching.js.org/)
- [Pro Git Book](https://git-scm.com/book/es/v2)

---

## 🏆 Reconocimiento de Contribuidores

Todos los contribuidores serán reconocidos en:
- Archivo CONTRIBUTORS.md
- Releases notes
- README principal (contribuidores destacados)

---

## 📞 ¿Necesitas Ayuda?

Si tienes preguntas sobre cómo contribuir:

1. **Abre un Issue** con la etiqueta "question"
2. **Contacta** a los mantenedores
3. **Únete** a la comunidad Pesqueros en IA

---

## 📝 Licencia

Al contribuir, aceptas que tus contribuciones se licencien bajo la Licencia MIT del proyecto.

---

<div align="center">

**¡Gracias por contribuir! 🙏**

Cada contribución, por pequeña que sea, hace que este proyecto sea mejor.

</div>
