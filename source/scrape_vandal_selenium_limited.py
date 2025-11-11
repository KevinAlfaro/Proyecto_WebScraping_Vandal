import os
import time
import csv
from urllib.parse import urljoin
from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# -------- CONFIG --------
# URL base de la sección noticias de videojuegos de Vandal
BASE_URL = "https://vandal.elespanol.com/noticias/videojuegos"

# Ruta donde se guardará el CSV generado (carpeta dataset del repositorio)
OUTPUT_CSV = "../PROYECTO1/vandal_noticias_2025_selenium.csv"

# Cuántas páginas recorrer del listado de noticias
PAGES_TO_SCRAPE = 5

# Límite de artículos totales para evitar scrapear de más
MAX_ARTICLES = 10

# Tiempo entre solicitudes para evitar bloquear el sitio
DELAY_BETWEEN_REQUESTS = 0.8

# Tiempo máximo que espero a que cargue un elemento dinámico
WAIT_TIMEOUT = 8

# Para que Selenium no abra ventana (modo headless)
HEADLESS = True
# ------------------------


def ensure_outdir(path):
    """Crea la carpeta si todavía no existe."""
    os.makedirs(os.path.dirname(path), exist_ok=True)


def start_driver(headless=True):
    """Configuro Selenium para iniciar Chrome automáticamente."""

    opts = Options()

    # Evito que abra ventana, así corre más rápido
    if headless:
        opts.add_argument("--headless=new")

    # Configuraciones recomendadas para contenedores / estabilidad
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--disable-blink-features=AutomationControlled")

    # webdriver-manager descarga automáticamente el driver actualizado
    service = Service(ChromeDriverManager().install())

    return webdriver.Chrome(service=service, options=opts)


def parse_article_html(html, url):
    """Extraigo la información del artículo usando BeautifulSoup."""

    soup = BeautifulSoup(html, "html.parser")

    # Busco el título principal del artículo
    title = soup.find("h1").get_text(strip=True) if soup.find("h1") else ""

    # Intento obtener el autor con varios selectores posibles
    author = (soup.select_one(".autor a") or
              soup.select_one(".autor") or
              soup.select_one(".byline"))
    author_text = author.get_text(strip=True) if author else ""

    # Obtengo la fecha desde <time datetime="">
    t = soup.find("time")
    date = t.get("datetime") if (t and t.has_attr("datetime")) else (t.get_text(strip=True) if t else "")

    # Categoría del artículo dentro del breadcrumb
    cat = soup.select_one(".migapan a:nth-of-type(3), .breadcrumb a:nth-of-type(3), .category")
    category = cat.get_text(strip=True) if cat else ""

    # Intento obtener el resumen desde meta description
    md = soup.select_one("meta[name='description'], meta[property='og:description']")
    summary = md["content"].strip() if (md and md.get("content")) else ""

    # Si no existe meta description, tomo el primer párrafo del artículo
    if not summary:
        p = soup.select_one("article p, .article-body p, p")
        summary = p.get_text(strip=True) if p else ""

    # Devuelvo los datos en formato diccionario (fila para el CSV)
    return {
        "title": title,
        "author": author_text,
        "date": date,
        "category": category,
        "summary": summary,
        "url": url
    }


def main():
    """Función principal del script."""
    ensure_outdir(OUTPUT_CSV)

    # Inicio el navegador configurado
    driver = start_driver(headless=HEADLESS)

    collected = []  # lista donde guardaré cada noticia scrapeada
    seen = set()    # para evitar guardar artículos duplicados

    try:
        # Recorro las páginas del listado de noticias
        for page in range(1, PAGES_TO_SCRAPE + 1):

            # Si ya llegué al máximo, corto
            if len(collected) >= MAX_ARTICLES:
                break

            list_url = f"{BASE_URL}/page/{page}/"
            print(f"➡️  Abriendo listado: {list_url}")
            driver.get(list_url)

            # Espero a que carguen los enlaces dinámicos (Selenium)
            try:
                WebDriverWait(driver, WAIT_TIMEOUT).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "article, a[href*='/noticia/']"))
                )
            except Exception:
                print("   ⚠️ Timeout esperando contenido dinámico (se continúa).")

            time.sleep(0.5)

            # Analizo el HTML de la página de listado
            page_html = driver.page_source
            soup = BeautifulSoup(page_html, "html.parser")

            # Busco enlaces de noticias válidas
            anchors = soup.select("a[href*='/noticia/'], a[href*='/noticias/']")

            for a in anchors:

                if len(collected) >= MAX_ARTICLES:
                    break

                href = a.get("href")

                # Ignoro enlaces que no llevan a una noticia
                if not href or href.startswith("javascript"):
                    continue

                # Convierto la ruta relativa en URL completa
                link = urljoin(BASE_URL, href)

                # Si ya lo vi, no lo vuelvo a procesar
                if link in seen:
                    continue

                seen.add(link)
                print(f"   - obteniendo artículo: {link}")

                driver.get(link)

                # Espero a que la página del artículo cargue
                try:
                    WebDriverWait(driver, WAIT_TIMEOUT).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, "h1, article"))
                    )
                except Exception:
                    print("     ⚠️ Timeout esperando artículo (se procede con lo que haya).")

                time.sleep(0.3)

                # Parseo el contenido del artículo
                art_html = driver.page_source
                art = parse_article_html(art_html, link)

                # Si no encontré título en el HTML, uso el del enlace
                if not art["title"]:
                    art["title"] = a.get_text(strip=True)

                collected.append(art)
                print(f"     ✅ recolectado ({len(collected)}/{MAX_ARTICLES})")

                time.sleep(DELAY_BETWEEN_REQUESTS)

            print(f"   -> encontrados en listado (únicos hasta ahora): {len(collected)}")
            time.sleep(0.5)

    finally:
        # Siempre cierro Selenium, aunque falle algo
        driver.quit()

    # Guardo los resultados en CSV
    fieldnames = ["title","author","date","category","summary","url"]
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for r in collected:
            writer.writerow(r)

    print(f"✅ CSV guardado en: {OUTPUT_CSV} (filas: {len(collected)})")


# Ejecuto el programa
if __name__ == "__main__":
    main()
