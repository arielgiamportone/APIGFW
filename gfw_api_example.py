"""
Script de ejemplo para conectar con Global Fishing Watch API
Este script muestra cómo conectar con la API real de GFW
(Requiere API key - solicitar en https://globalfishingwatch.org/our-apis/tokens)

La API key se lee de la variable de entorno GFW_API_KEY (o de un fichero
.env en el directorio del proyecto; ver .env.example).
Nunca escribas la clave directamente en el código.
"""

import os
import sys
import requests
import pandas as pd
from datetime import datetime, timedelta
import json

try:
    from dotenv import load_dotenv
except ImportError:  # python-dotenv es opcional: basta con exportar la variable
    load_dotenv = None


def get_api_key():
    """
    Obtiene la API key de GFW desde la variable de entorno GFW_API_KEY.

    Si existe un fichero .env junto a este script, se carga primero
    (requiere python-dotenv). Si la variable no está definida o está vacía,
    el script termina con un mensaje que explica cómo configurarla.
    Nunca se usa un valor por defecto.

    Returns:
        str: La API key.
    """
    if load_dotenv is not None:
        load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

    api_key = os.environ.get("GFW_API_KEY", "").strip()
    if not api_key:
        sys.exit(
            "\n❌ ERROR: no se encontró la variable de entorno GFW_API_KEY.\n"
            "\n"
            "   Este script necesita un token de la API de Global Fishing Watch.\n"
            "   1. Crea una cuenta y genera un token en:\n"
            "      https://globalfishingwatch.org/our-apis/tokens\n"
            "   2. Configúralo de una de estas formas:\n"
            "      • Variable de entorno:\n"
            "          Linux/Mac:   export GFW_API_KEY='tu_token'\n"
            "          Windows:     set GFW_API_KEY=tu_token\n"
            "      • Fichero .env: copia .env.example a .env y pega tu token\n"
            "        (requiere: pip install python-dotenv).\n"
            "\n"
            "   Nunca escribas el token directamente en el código.\n"
        )
    return api_key

class GlobalFishingWatchAPI:
    """
    Cliente para interactuar con la API de Global Fishing Watch
    """
    
    def __init__(self, api_key=None):
        """
        Inicializa el cliente de la API
        
        Args:
            api_key (str): Tu API key de GFW (opcional para algunos endpoints públicos)
        """
        self.api_key = api_key
        self.base_url = "https://gateway.api.globalfishingwatch.org/v3"
        
        # Headers base
        self.headers = {
            'Content-Type': 'application/json'
        }
        
        # Si hay API key, agregar autenticación
        if api_key:
            self.headers['Authorization'] = f'Bearer {api_key}'
    
    def get_vessel_info(self, vessel_id):
        """
        Obtiene información detallada de una embarcación específica
        
        Args:
            vessel_id (str): ID de la embarcación
        
        Returns:
            dict: Información de la embarcación
        """
        endpoint = f"{self.base_url}/vessels/{vessel_id}"
        
        params = {
            'datasets': 'public-global-fishing-vessels:latest'
        }
        
        try:
            response = requests.get(
                endpoint,
                headers=self.headers,
                params=params,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            print(f"Error obteniendo info de embarcación: {e}")
            if hasattr(response, 'text'):
                print(f"   Detalles: {response.text[:300]}")
            return None
    
    def search_vessels(self, query, datasets=None, limit=10):
        """
        Busca embarcaciones por nombre, MMSI, etc.
        
        Args:
            query (str): Término de búsqueda
            datasets (list): Lista de datasets a consultar
            limit (int): Número máximo de resultados
        
        Returns:
            dict: Resultados de búsqueda
        """
        endpoint = f"{self.base_url}/vessels/search"
        
        # Datasets por defecto si no se especifican
        if datasets is None:
            datasets = ['public-global-fishing-vessels:latest']
        
        params = {
            'query': query,
            'datasets': ','.join(datasets),
            'limit': limit
        }
        
        try:
            response = requests.get(
                endpoint,
                headers=self.headers,
                params=params,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            print(f"Error en búsqueda: {e}")
            if hasattr(response, 'text'):
                print(f"   Detalles: {response.text[:300]}")
            return None
    
    def get_vessel_events(self, vessel_id, start_date, end_date, 
                         event_types=None):
        """
        Obtiene eventos de una embarcación específica
        
        Args:
            vessel_id (str): ID de la embarcación
            start_date (str): Fecha inicio (YYYY-MM-DD)
            end_date (str): Fecha fin (YYYY-MM-DD)
            event_types (list): Tipos de eventos a filtrar
        
        Returns:
            dict: Eventos de la embarcación
        """
        endpoint = f"{self.base_url}/vessels/{vessel_id}/events"
        
        params = {
            'start-date': start_date,
            'end-date': end_date
        }
        
        if event_types:
            params['event-types'] = ','.join(event_types)
        
        try:
            response = requests.get(
                endpoint,
                headers=self.headers,
                params=params,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            print(f"Error obteniendo eventos: {e}")
            return None
    
    def search_vessels_by_area(self, bbox, start_date, end_date, 
                              vessel_types=None, flags=None):
        """
        Busca embarcaciones en un área geográfica usando eventos
        
        Args:
            bbox (dict): Bounding box {'min_lon', 'max_lon', 'min_lat', 'max_lat'}
            start_date (str): Fecha inicio (YYYY-MM-DD)
            end_date (str): Fecha fin (YYYY-MM-DD)
            vessel_types (list): Tipos de embarcación a filtrar
            flags (list): Banderas a filtrar
        
        Returns:
            dict: Embarcaciones encontradas en el área
        """
        endpoint = f"{self.base_url}/events"
        
        params = {
            'datasets': 'public-global-fishing-events:latest',
            'start-date': start_date,
            'end-date': end_date,
            'region': f"POLYGON(({bbox['min_lon']} {bbox['min_lat']}, {bbox['max_lon']} {bbox['min_lat']}, {bbox['max_lon']} {bbox['max_lat']}, {bbox['min_lon']} {bbox['max_lat']}, {bbox['min_lon']} {bbox['min_lat']}))"
        }
        
        if vessel_types:
            params['vessel-types'] = ','.join(vessel_types)
        
        if flags:
            params['flags'] = ','.join(flags)
        
        try:
            response = requests.get(
                endpoint,
                headers=self.headers,
                params=params,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            print(f"Error en búsqueda por área: {e}")
            if hasattr(response, 'text'):
                print(f"   Detalles: {response.text[:200]}")
            return None
    
    def get_fishing_effort(self, bbox, start_date, end_date, 
                          temporal_resolution='daily',
                          spatial_resolution=0.1):
        """
        Obtiene esfuerzo pesquero en un área usando 4Wings API
        
        Args:
            bbox (dict): Bounding box
            start_date (str): Fecha inicio
            end_date (str): Fecha fin
            temporal_resolution (str): Resolución temporal ('daily', 'monthly')
            spatial_resolution (float): Resolución espacial en grados
        
        Returns:
            dict: Datos de esfuerzo pesquero
        """
        endpoint = f"{self.base_url}/4wings/report"
        
        # Preparar el cuerpo de la solicitud
        request_body = {
            "datasets": ["public-global-fishing-effort:latest"],
            "date-range": [start_date, end_date],
            "region": {
                "type": "Polygon",
                "coordinates": [[
                    [bbox['min_lon'], bbox['min_lat']],
                    [bbox['max_lon'], bbox['min_lat']],
                    [bbox['max_lon'], bbox['max_lat']],
                    [bbox['min_lon'], bbox['max_lat']],
                    [bbox['min_lon'], bbox['min_lat']]
                ]]
            },
            "temporal-resolution": temporal_resolution,
            "spatial-resolution": spatial_resolution
        }
        
        try:
            response = requests.post(
                endpoint,
                headers=self.headers,
                json=request_body,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            print(f"Error obteniendo esfuerzo pesquero: {e}")
            if hasattr(response, 'text'):
                print(f"   Detalles: {response.text[:200]}")
            return None


# ==================== EJEMPLO DE USO ====================

def main():
    """
    Ejemplo de uso de la API de Global Fishing Watch
    """
    print("=" * 70)
    print("EJEMPLO DE USO: Global Fishing Watch API")
    print("=" * 70)
    
    # La API key se lee de la variable de entorno GFW_API_KEY (ver .env.example).
    # Si no está configurada, get_api_key() termina el script con instrucciones.
    # Solicítala en: https://globalfishingwatch.org/our-apis/tokens
    API_KEY = get_api_key()
    
    # Inicializar cliente
    gfw = GlobalFishingWatchAPI(api_key=API_KEY)
    
    # Definir zona de interés: ZEE de Argentina
    argentina_bbox = {
        'min_lon': -68.0,
        'max_lon': -53.0,
        'min_lat': -55.0,
        'max_lat': -34.0
    }
    
    # Definir periodo de análisis
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
    
    print(f"\n📍 Zona de análisis: ZEE de Argentina")
    print(f"📅 Periodo: {start_date} a {end_date}\n")
    
    print("=" * 70)
    print("⚠️  NOTA IMPORTANTE SOBRE LA API DE GFW")
    print("=" * 70)
    print("\n📚 La API de Global Fishing Watch ha cambiado:")
    print("   • Muchos endpoints requieren permisos especiales")
    print("   • Algunos endpoints públicos tienen limitaciones")
    print("   • La documentación oficial está en:")
    print("     https://globalfishingwatch.org/our-apis/documentation\n")
    
    # Ejemplo 1: Buscar embarcaciones por nombre/MMSI
    print("1️⃣  Buscando embarcaciones por nombre...\n")
    search_results = gfw.search_vessels(query="ARG", limit=5)
    
    if search_results:
        print("✅ Búsqueda completada")
        if 'entries' in search_results:
            print(f"   Resultados encontrados: {len(search_results['entries'])}")
            for i, vessel in enumerate(search_results['entries'][:3], 1):
                print(f"   {i}. {vessel.get('shipname', 'N/A')} (MMSI: {vessel.get('id', 'N/A')})")
        else:
            print(f"   Estructura de respuesta: {list(search_results.keys())}")
    else:
        print("❌ No se pudieron obtener resultados de búsqueda")
    
    # Ejemplo 2: Obtener información de una embarcación específica
    print("\n2️⃣  Obteniendo información de embarcación específica...\n")
    
    # Usar un MMSI de ejemplo (embarcación argentina conocida)
    example_vessel_id = "701000001"  # ID de ejemplo
    vessel_info = gfw.get_vessel_info(example_vessel_id)
    
    if vessel_info:
        print("✅ Información de embarcación obtenida")
        print(f"   Nombre: {vessel_info.get('shipname', 'N/A')}")
        print(f"   Bandera: {vessel_info.get('flag', 'N/A')}")
        print(f"   Tipo: {vessel_info.get('vesselType', 'N/A')}")
    else:
        print("❌ No se pudo obtener información de la embarcación")
        print("   (Esto es normal si el ID no existe en la base de datos)")
    
    # Información sobre limitaciones
    print("\n" + "=" * 70)
    print("💡 LIMITACIONES Y ALTERNATIVAS")
    print("=" * 70)
    print("\n🔒 Endpoints que requieren permisos especiales:")
    print("   • Búsqueda por área geográfica (events)")
    print("   • Esfuerzo pesquero agregado (4wings)")
    print("   • Acceso a datasets completos")
    print("\n✅ Para este proyecto educativo, puedes:")
    print("   1. Usar el notebook principal con datos sintéticos realistas")
    print("   2. Solicitar acceso completo a la API de GFW")
    print("   3. Usar los datos públicos disponibles en:")
    print("      https://globalfishingwatch.org/data-download/")
    print("   4. Explorar el mapa público en:")
    print("      https://globalfishingwatch.org/map/")
    
    print("\n" + "=" * 70)
    print("EJEMPLO COMPLETADO")
    print("=" * 70)
    print("\n� Próximos pasos recomendados:")
    print("   1. Usa el notebook 'analisis_pesca_argentina.ipynb' con datos sintéticos")
    print("   2. Explora la interfaz web de GFW para obtener datos manualmente")
    print("   3. Solicita acceso completo a la API contactando a GFW")
    print("   4. Descarga datasets públicos desde su portal de datos\n")


def example_data_processing():
    """
    Ejemplo de cómo procesar los datos de GFW con pandas
    """
    print("\n" + "=" * 70)
    print("EJEMPLO: Procesamiento de Datos con Pandas")
    print("=" * 70)
    
    # Datos de ejemplo (simulando respuesta de API)
    sample_vessels = {
        'entries': [
            {
                'id': 'vessel-001',
                'name': 'Barco Pesquero 1',
                'flag': 'ARG',
                'type': 'trawler',
                'length': 45.5,
                'tonnage': 320
            },
            {
                'id': 'vessel-002',
                'name': 'Barco Pesquero 2',
                'flag': 'CHN',
                'type': 'longliner',
                'length': 62.3,
                'tonnage': 580
            }
        ]
    }
    
    # Convertir a DataFrame
    df = pd.DataFrame(sample_vessels['entries'])
    
    print("\n📊 DataFrame de embarcaciones:\n")
    print(df)
    
    print("\n📈 Estadísticas básicas:\n")
    print(df.describe())
    
    print("\n🏴 Distribución por bandera:\n")
    print(df['flag'].value_counts())
    
    print("\n" + "=" * 70 + "\n")


if __name__ == "__main__":
    # Ejecutar ejemplo principal
    main()
    
    # Ejecutar ejemplo de procesamiento
    example_data_processing()
