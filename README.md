# Universitat Oberta de Catalunya (UOC)

## Título del trabajo  
### Dataset de noticias sobre videojuegos en Vandal (2025)

## Autor  
Kevin Alfaro


## Asignatura  
Tipología y ciclo de vida de los datos



# 📄 Memoria — Dataset de noticias sobre videojuegos en Vandal (2025)

## 1. Contexto

En la actualidad, el sector de los videojuegos constituye una de las principales áreas del entretenimiento digital a nivel mundial, generando una gran cantidad de contenido informativo en medios especializados. Analizar esta información permite comprender las tendencias, los lanzamientos, la popularidad de los títulos y el comportamiento de las audiencias en torno a las novedades del mercado.

Para la recolección de datos se seleccionó el sitio web **Vandal**, un medio español especializado en noticias, análisis y avances del mundo de los videojuegos. Este portal forma parte del grupo *El Español*, lo que garantiza su fiabilidad y rigor informativo. Además, Vandal es una fuente ampliamente reconocida dentro del sector, con presencia activa desde finales de la década de 1990 y una estructura web estable que facilita la identificación y extracción de información estructurada.

El dataset resultante se compone de noticias recientes publicadas en la sección *Videojuegos* del sitio, abarcando datos como el título de la noticia, el enlace, el resumen, el autor, la fecha y la categoría. Estos datos se han recopilado con el objetivo de construir una base de información útil para futuros análisis de tendencias, frecuencia de publicaciones y temas recurrentes dentro del ámbito de los videojuegos.

---

## 2. Título

**Dataset de noticias sobre videojuegos en Vandal (2025)**

---

## 3. Descripción del dataset

El dataset *“Noticias sobre videojuegos en Vandal (2025)”* recopila información estructurada obtenida a partir de la sección de noticias del sitio web Vandal, un medio especializado en el sector de los videojuegos.

Cada registro del conjunto de datos corresponde a una noticia publicada en la plataforma e incluye campos relevantes como:

- título del artículo,
- autor,
- fecha de publicación,
- categoría o temática,
- un breve resumen del contenido,
- y el enlace al artículo original.

La recolección de datos se realizó mediante un script en Python, que navega automáticamente por las distintas páginas de la sección y extrae la información visible y pública de cada noticia.

El objetivo del dataset es ofrecer una base de datos actualizada que permita analizar las tendencias informativas en la industria de los videojuegos durante el año 2025, tales como la frecuencia de publicación, las temáticas más abordadas o los títulos más mencionados.

Este conjunto de datos constituye un recurso potencialmente útil para estudios de minería de texto, análisis de sentimiento o exploración de la evolución del mercado de los videojuegos en medios digitales especializados.

---

## 5. Contenido del dataset

El dataset generado contiene información estructurada de las noticias publicadas en la sección Videojuegos de Vandal.

| Campo     | Descripción |
|-----------|-------------|
| `titulo`  | Título completo de la noticia publicada en la web. Identifica el tema principal del artículo. |
| `autor`   | Nombre del redactor o colaborador responsable de la noticia (cuando está disponible). |
| `fecha`   | Fecha de publicación en formato ISO (`AAAA-MM-DD`). |
| `categoria` | Clasificación temática asociada a la noticia (ej.: "PlayStation", "Nintendo Switch", "PC", etc.). |
| `resumen` | Breve sinopsis del contenido de la noticia. |
| `enlace`  | URL directa hacia la publicación original en Vandal. |

### 🕒 Período temporal de los datos
Los datos corresponden a noticias publicadas durante el **año 2025**, recolectadas en **noviembre de 2025** mediante un script automatizado de web scraping.

El dataset refleja la actividad informativa del sitio en ese período, proporcionando una instantánea de las tendencias y temáticas tratadas en el entorno de los videojuegos.

---

## 6. Propietario del dataset

El propietario del conjunto de datos original es el portal digital **Vandal**  
👉 https://vandal.elespanol.com

Vandal pertenece al **Grupo El Español**, uno de los conglomerados mediáticos más reconocidos en España, lo que garantiza:

- fiabilidad de los contenidos,
- actualización frecuente,
- legitimidad de los datos publicados.

---

### Aspectos éticos y legales del scraping

Durante el proceso se consideraron principios de ética digital:

1. **Respeto al sitio web**
   - Se revisó `robots.txt` para verificar que la sección es pública.
   - Solo se extrajeron datos visibles y accesibles sin autenticación.

2. **Carga mínima sobre el servidor**
   - El script incorpora *delays* entre solicitudes para evitar sobrecarga.

3. **Propiedad intelectual**
   - No se copia contenido completo de los artículos, solo metadatos.

4. **Transparencia y uso académico**
   - Proyecto sin fines comerciales, destinado únicamente a fines educativos.

---

## 7. Inspiración

Este dataset es interesante porque ofrece una visión estructurada y actualizada del panorama informativo sobre videojuegos, una industria con crecimiento constante y alto impacto cultural.

### Posibles análisis:

- **Tendencias informativas** → temas más recurrentes.
- **Análisis temporal** → picos de publicación en torno a eventos como *The Game Awards* o *Gamescom*.
- **Comparación por plataforma** → ¿se habla más de PlayStation, Nintendo o Xbox?
- **Minería de texto** → palabras clave más frecuentes en títulos y resúmenes.

### Preguntas de investigación:

- ¿Qué categorías de videojuegos concentran mayor atención en Vandal durante 2025?
- ¿Qué autores publican más artículos?
- ¿Cómo varía la frecuencia de publicaciones durante el año?
- ¿Qué plataformas reciben mayor cobertura mediática?

---

## 8. Licencia

📄 **Licencia: CC BY-NC-SA 4.0**  
(Atribución – No Comercial – Compartir Igual)

### Justificación

| Condición | Motivo |
|----------|--------|
| **BY (Atribución)** | Se debe citar a Vandal como fuente original. |
| **NC (No Comercial)** | El dataset se usa solo con fines académicos. |
| **SA (Compartir Igual)** | Garantiza que versiones futuras del dataset sigan siendo abiertas. |

Esta licencia se ajusta a los principios del proyecto: uso académico, reutilización responsable y respeto a los autores originales.

---
## 9. Código utilizado para la obtención del dataset

El script desarrollado en Python automatiza la extracción de noticias desde el sitio web Vandal (https://vandal.elespanol.com/noticias/videojuegos).
El código se encuentra dentro de la carpeta /source del repositorio.

###  Librerías utilizadas

- selenium → permite controlar el navegador automáticamente.

- webdriver-manager → descarga el navegador ChromeDriver sin configuraciones manuales.

- beautifulsoup4 → analiza el HTML de cada noticia para extraer la información (título, fecha, autor, etc.).

- csv → guarda los datos obtenidos en formato .csv.

### ¿Cómo funciona el script?

El proceso se puede resumir en tres pasos principales:

1. Abrir el navegador de forma automática (Selenium)
	El script inicia un navegador Chrome en modo "headless" (sin ventana visible), navega a la sección de noticias y carga el contenido dinámitamente.

2. Buscar enlaces de artículos
	En cada página se identifican los enlaces mediante selectores CSS:
	```python
	anchors = soup.select("a[href*='/noticia/']")
	```

3. Solo se guardan enlaces únicos, evitando duplicados.

	Extraer información de cada noticia (BeautifulSoup)
	Una vez abierto el artículo, se toma la información principal desde el HTML:

	- Título de la noticia (``` <h1> ```)
	
	- Nombre del autor
	
	- Fecha de publicación (```<time>```)
	
	- Categoría de la noticia
	
	- Resumen del contenido (primer párrafo)
	
	- Cada noticia se guarda como un registro en una lista de Python y luego se exporta a un archivo .csv.
###  Dificultades y soluciones

| Dificultad encontrada | Solución aplicada |
|------------------------|-------------------|
| El contenido de la página se carga dinámicamente (no aparece al usar `requests`). | Se usó **Selenium** para cargar el sitio como un navegador real. |
| Algunos enlaces contenían `javascript:void(0)` y no eran artículos reales. | Se filtraron los enlaces descartando los que no apuntaban a una noticia real. |
| El sitio podría bloquear muchas solicitudes seguidas. | Se aplicó un pequeño **delay** entre peticiones (`time.sleep()`). |

### 🗂 Resultado

El script genera automáticamente un archivo:
```/dataset/vandal_noticias_2025.csv```

## 📄 Campos del dataset

| Campo     | Descripción              |
|------------|--------------------------|
| **title**  | Título de la noticia     |
| **author** | Autor del artículo       |
| **date**   | Fecha de publicación     |
| **category** | Categoría de la noticia |
| **summary** | Resumen corto            |
| **url**    | Enlace a la noticia      |

```
┌──────────────────────────┐
│ 1. Página web: Vandal    │
│    (Listado de noticias) │
└─────────────┬────────────┘
              ↓
┌──────────────────────────┐
│ 2. Selenium inicia un     │
│    navegador (Chrome)     │
└─────────────┬────────────┘
              ↓
┌──────────────────────────┐
│ 3. Selenium recorre       │
│    enlaces de noticias    │
│    en la página           │
└─────────────┬────────────┘
              ↓
┌──────────────────────────┐
│ 4. BeautifulSoup analiza  │
│    el HTML de cada enlace │
│    (título, fecha, autor) │
└─────────────┬────────────┘
              ↓
┌──────────────────────────┐
│ 5. Los datos extraídos    │
│    se guardan en campos   │
│    (title, author, date…) │
└─────────────┬────────────┘
              ↓
┌──────────────────────────┐
│ 6. Se guarda todo en un   │
│    archivo CSV final      │
└──────────────────────────┘
```