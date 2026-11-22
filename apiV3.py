"""
Global Fishing Watch API v3 - Cliente completo
Documentación: https://globalfishingwatch.org/our-apis/documentation
"""

import os
import requests
import pandas as pd
import json
from datetime import datetime, timedelta
from typing import Optional, Dict, List, Union
import time

try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
except ImportError:  # python-dotenv es opcional: basta con exportar la variable
    pass


class GFWAPIv3:
    """
    Cliente para Global Fishing Watch API Version 3
    
    APIs disponibles:
    1. 4Wings API - Visualización de mapas (esfuerzo pesquero, presencia)
    2. Vessel API - Búsqueda e identidad de embarcaciones
    3. Events API - Encuentros, loitering, visitas a puerto, eventos de pesca
    4. Insights API - Indicadores de riesgo IUU
    5. Datasets API - Detecciones de infraestructura
    6. Bulk Download API - Descargas masivas
    """
    
    def __init__(self, api_token: Optional[str] = None):
        """
        Inicializa el cliente de GFW API v3
        
        Args:
            api_token (str, optional): Token de API de GFW
            Obtener en: https://globalfishingwatch.org/our-apis/tokens
        """
        self.api_token = api_token
        self.base_url = "https://gateway.api.globalfishingwatch.org/v3"
        
        # Headers
        self.headers = {
            'Content-Type': 'application/json'
        }
        
        if api_token:
            self.headers['Authorization'] = f'Bearer {api_token}'
        
        # ZEE de Argentina
        self.argentina_bbox = {
            'min_lon': -68.0,
            'max_lon': -53.0,
            'min_lat': -55.0,
            'max_lat': -34.0
        }
    
    # ==================== VESSEL API ====================
    
    def search_vessels(self, 
                       query: Optional[str] = None,
                       where: Optional[str] = None,
                       datasets: Optional[List[str]] = None,
                       limit: int = 100,
                       offset: int = 0) -> Dict:
        """
        Busca embarcaciones en la Vessel API
        
        Args:
            query (str): Texto de búsqueda (nombre, MMSI, IMO, etc.)
            where (str): Condición SQL para filtrar
            datasets (list): IDs de datasets a consultar
            limit (int): Número máximo de resultados
            offset (int): Offset para paginación
        
        Returns:
            dict: Resultados de búsqueda
        
        Ejemplo:
            gfw.search_vessels(
                query="argentina",
                datasets=["public-global-fishing-vessels:latest"],
                limit=50
            )
        """
        endpoint = f"{self.base_url}/vessels/search"
        
        params = {
            'limit': limit,
            'offset': offset
        }
        
        if query:
            params['query'] = query
        
        if where:
            params['where'] = where
        
        if datasets:
            params['datasets'] = datasets
        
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
            print(f"❌ Error en búsqueda de embarcaciones: {e}")
            return None
    
    def get_vessel_info(self, vessel_id: str, dataset: str = None) -> Dict:
        """
        Obtiene información detallada de una embarcación
        
        Args:
            vessel_id (str): ID de la embarcación
            dataset (str): Dataset específico (opcional)
        
        Returns:
            dict: Información de la embarcación
        """
        endpoint = f"{self.base_url}/vessels/{vessel_id}"
        
        params = {}
        if dataset:
            params['dataset'] = dataset
        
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
            print(f"❌ Error obteniendo info de embarcación: {e}")
            return None
    
    # ==================== EVENTS API ====================
    
    def get_vessel_events(self,
                          vessel_id: str,
                          start_date: str,
                          end_date: str,
                          event_types: Optional[List[str]] = None,
                          datasets: Optional[List[str]] = None) -> Dict:
        """
        Obtiene eventos de una embarcación
        
        Args:
            vessel_id (str): ID de la embarcación
            start_date (str): Fecha inicio (YYYY-MM-DD)
            end_date (str): Fecha fin (YYYY-MM-DD)
            event_types (list): Tipos de eventos ['ENCOUNTER', 'PORT_VISIT', 'FISHING', 'LOITERING']
            datasets (list): Datasets a consultar
        
        Returns:
            dict: Eventos de la embarcación
        
        Tipos de eventos:
            - ENCOUNTER: Encuentros con otras embarcaciones
            - PORT_VISIT: Visitas a puerto
            - FISHING: Eventos de pesca
            - LOITERING: Navegación lenta/sospechosa
        """
        endpoint = f"{self.base_url}/vessels/{vessel_id}/events"
        
        params = {
            'start-date': start_date,
            'end-date': end_date
        }
        
        if event_types:
            params['event-types'] = ','.join(event_types)
        
        if datasets:
            params['datasets'] = datasets
        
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
            print(f"❌ Error obteniendo eventos: {e}")
            return None
    
    def search_events(self,
                      start_date: str,
                      end_date: str,
                      event_types: List[str],
                      bbox: Optional[Dict] = None,
                      vessel_types: Optional[List[str]] = None,
                      flags: Optional[List[str]] = None,
                      limit: int = 1000) -> Dict:
        """
        Busca eventos en un área y periodo
        
        Args:
            start_date (str): Fecha inicio
            end_date (str): Fecha fin
            event_types (list): Tipos de eventos
            bbox (dict): Bounding box opcional
            vessel_types (list): Tipos de embarcación
            flags (list): Banderas
            limit (int): Límite de resultados
        
        Returns:
            dict: Eventos encontrados
        """
        endpoint = f"{self.base_url}/events"
        
        params = {
            'start-date': start_date,
            'end-date': end_date,
            'event-types': ','.join(event_types),
            'limit': limit
        }
        
        # Usar bbox de Argentina si no se especifica
        if bbox is None:
            bbox = self.argentina_bbox
        
        if bbox:
            params.update({
                'min-lon': bbox['min_lon'],
                'max-lon': bbox['max_lon'],
                'min-lat': bbox['min_lat'],
                'max-lat': bbox['max_lat']
            })
        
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
            print(f"❌ Error buscando eventos: {e}")
            return None
    
    # ==================== 4WINGS API ====================
    
    def get_fishing_effort(self,
                           start_date: str,
                           end_date: str,
                           bbox: Optional[Dict] = None,
                           datasets: Optional[List[str]] = None,
                           vessel_types: Optional[List[str]] = None,
                           flags: Optional[List[str]] = None,
                           temporal_aggregation: str = 'day',
                           spatial_aggregation: str = '0.1') -> Dict:
        """
        Obtiene datos de esfuerzo pesquero (4Wings API)
        
        Args:
            start_date (str): Fecha inicio (YYYY-MM-DD)
            end_date (str): Fecha fin (YYYY-MM-DD)
            bbox (dict): Bounding box
            datasets (list): Datasets de esfuerzo pesquero
            vessel_types (list): Tipos de embarcación
            flags (list): Banderas
            temporal_aggregation (str): 'hour', 'day', 'month', 'year'
            spatial_aggregation (str): Resolución espacial en grados
        
        Returns:
            dict: Datos de esfuerzo pesquero
        """
        endpoint = f"{self.base_url}/4wings"
        
        # Usar bbox de Argentina si no se especifica
        if bbox is None:
            bbox = self.argentina_bbox
        
        params = {
            'start-date': start_date,
            'end-date': end_date,
            'temporal-aggregation': temporal_aggregation,
            'spatial-aggregation': spatial_aggregation,
            'min-lon': bbox['min_lon'],
            'max-lon': bbox['max_lon'],
            'min-lat': bbox['min_lat'],
            'max-lat': bbox['max_lat']
        }
        
        if datasets:
            params['datasets'] = datasets
        else:
            # Dataset por defecto de esfuerzo pesquero
            params['datasets'] = ['public-global-fishing-effort:latest']
        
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
            print(f"❌ Error obteniendo esfuerzo pesquero: {e}")
            return None
    
    # ==================== INSIGHTS API ====================
    
    def get_vessel_insights(self, vessel_id: str) -> Dict:
        """
        Obtiene insights (indicadores de riesgo) de una embarcación
        
        Los insights ayudan a identificar características que pueden indicar
        mayor potencial de pesca IUU (Ilegal, No reportada, No regulada)
        
        Args:
            vessel_id (str): ID de la embarcación
        
        Returns:
            dict: Insights de la embarcación
        """
        endpoint = f"{self.base_url}/vessels/{vessel_id}/insights"
        
        try:
            response = requests.get(
                endpoint,
                headers=self.headers,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            print(f"❌ Error obteniendo insights: {e}")
            return None
    
    # ==================== UTILIDADES ====================
    
    def get_argentina_fishing_data(self,
                                    days_back: int = 30,
                                    vessel_types: Optional[List[str]] = None,
                                    include_events: bool = True) -> Dict:
        """
        Función helper para obtener datos de pesca en Argentina
        
        Args:
            days_back (int): Días hacia atrás desde hoy
            vessel_types (list): Tipos de embarcación a filtrar
            include_events (bool): Incluir eventos
        
        Returns:
            dict: Datos consolidados
        """
        end_date = datetime.now().strftime('%Y-%m-%d')
        start_date = (datetime.now() - timedelta(days=days_back)).strftime('%Y-%m-%d')
        
        print(f"🔍 Obteniendo datos de Argentina: {start_date} a {end_date}")
        
        result = {
            'period': {'start': start_date, 'end': end_date},
            'bbox': self.argentina_bbox,
            'vessels': None,
            'fishing_effort': None,
            'events': None
        }
        
        # 1. Buscar embarcaciones en el área
        print("   📍 Buscando embarcaciones...")
        vessels = self.search_vessels(
            where=f"lat BETWEEN {self.argentina_bbox['min_lat']} AND {self.argentina_bbox['max_lat']} "
                  f"AND lon BETWEEN {self.argentina_bbox['min_lon']} AND {self.argentina_bbox['max_lon']}",
            limit=1000
        )
        result['vessels'] = vessels
        
        # 2. Obtener esfuerzo pesquero
        print("   🎣 Obteniendo esfuerzo pesquero...")
        fishing_effort = self.get_fishing_effort(
            start_date=start_date,
            end_date=end_date,
            vessel_types=vessel_types
        )
        result['fishing_effort'] = fishing_effort
        
        # 3. Obtener eventos (si se solicita)
        if include_events:
            print("   📋 Obteniendo eventos...")
            events = self.search_events(
                start_date=start_date,
                end_date=end_date,
                event_types=['FISHING', 'PORT_VISIT', 'ENCOUNTER'],
                vessel_types=vessel_types
            )
            result['events'] = events
        
        print("   ✅ Datos obtenidos exitosamente")
        return result
    
    def to_dataframe(self, data: Dict, data_type: str = 'vessels') -> pd.DataFrame:
        """
        Convierte respuesta de API a DataFrame de pandas
        
        Args:
            data (dict): Datos de la API
            data_type (str): Tipo de datos ('vessels', 'events', 'effort')
        
        Returns:
            pd.DataFrame: Datos en formato DataFrame
        """
        if not data:
            return pd.DataFrame()
        
        if data_type == 'vessels':
            if 'entries' in data:
                return pd.DataFrame(data['entries'])
            elif 'vessels' in data:
                return pd.DataFrame(data['vessels'])
        
        elif data_type == 'events':
            if 'entries' in data:
                return pd.DataFrame(data['entries'])
            elif 'events' in data:
                return pd.DataFrame(data['events'])
        
        elif data_type == 'effort':
            # El esfuerzo pesquero tiene estructura más compleja
            if 'data' in data:
                return pd.DataFrame(data['data'])
        
        return pd.DataFrame(data)


# ==================== EJEMPLO DE USO ====================

def ejemplo_completo():
    """
    Ejemplo completo de uso de la API v3 de GFW
    """
    print("=" * 70)
    print("GLOBAL FISHING WATCH API v3 - EJEMPLO DE USO")
    print("=" * 70)
    
    # El token se lee de la variable de entorno GFW_API_KEY (ver .env.example).
    # Obtenerlo en: https://globalfishingwatch.org/our-apis/tokens
    # Nunca escribas el token directamente en el código.
    API_TOKEN = os.environ.get("GFW_API_KEY", "").strip() or None
    
    if not API_TOKEN:
        print("\n⚠️  NOTA: Para usar la API real, necesitas un token")
        print("   Obtenerlo en: https://globalfishingwatch.org/our-apis/tokens")
        print("   Configúralo en la variable de entorno GFW_API_KEY (ver .env.example)")
        print("\n   Algunos endpoints públicos pueden funcionar sin token.\n")
    
    # Inicializar cliente
    gfw = GFWAPIv3(api_token=API_TOKEN)
    
    print(f"\n📍 Zona de análisis: ZEE de Argentina")
    print(f"   Lat: {gfw.argentina_bbox['min_lat']}° a {gfw.argentina_bbox['max_lat']}°")
    print(f"   Lon: {gfw.argentina_bbox['min_lon']}° a {gfw.argentina_bbox['max_lon']}°")
    
    # Ejemplo 1: Buscar embarcaciones
    print("\n" + "=" * 70)
    print("1️⃣  BÚSQUEDA DE EMBARCACIONES")
    print("=" * 70)
    
    vessels = gfw.search_vessels(
        query="argentina",
        datasets=["public-global-fishing-vessels:latest"],
        limit=10
    )
    
    if vessels and 'entries' in vessels:
        df_vessels = pd.DataFrame(vessels['entries'])
        print(f"\n✅ Embarcaciones encontradas: {len(df_vessels)}")
        print(f"\nPrimeras 5 embarcaciones:")
        print(df_vessels[['id', 'shipname', 'flag', 'geartypes']].head())
    else:
        print("\n⚠️  No se obtuvieron resultados (puede requerir token)")
    
    # Ejemplo 2: Obtener esfuerzo pesquero
    print("\n" + "=" * 70)
    print("2️⃣  ESFUERZO PESQUERO (4Wings API)")
    print("=" * 70)
    
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    
    print(f"\nPeriodo: {start_date} a {end_date}")
    
    effort = gfw.get_fishing_effort(
        start_date=start_date,
        end_date=end_date,
        temporal_aggregation='day'
    )
    
    if effort:
        print("\n✅ Datos de esfuerzo pesquero obtenidos")
        print(f"   Estructura: {list(effort.keys())}")
    else:
        print("\n⚠️  No se obtuvieron datos de esfuerzo pesquero")
    
    # Ejemplo 3: Buscar eventos
    print("\n" + "=" * 70)
    print("3️⃣  EVENTOS DE PESCA")
    print("=" * 70)
    
    events = gfw.search_events(
        start_date=start_date,
        end_date=end_date,
        event_types=['FISHING', 'PORT_VISIT'],
        limit=50
    )
    
    if events and 'entries' in events:
        df_events = pd.DataFrame(events['entries'])
        print(f"\n✅ Eventos encontrados: {len(df_events)}")
        print(f"\nTipos de eventos:")
        print(df_events['type'].value_counts())
    else:
        print("\n⚠️  No se obtuvieron eventos")
    
    # Ejemplo 4: Helper function para Argentina
    print("\n" + "=" * 70)
    print("4️⃣  FUNCIÓN HELPER: DATOS DE ARGENTINA")
    print("=" * 70)
    
    print("\nObteniendo datos consolidados de los últimos 7 días...")
    
    argentina_data = gfw.get_argentina_fishing_data(
        days_back=7,
        include_events=False  # Cambiar a True para incluir eventos
    )
    
    print(f"\n✅ Datos consolidados obtenidos")
    print(f"   Periodo: {argentina_data['period']}")
    print(f"   Embarcaciones: {'Sí' if argentina_data['vessels'] else 'No'}")
    print(f"   Esfuerzo pesquero: {'Sí' if argentina_data['fishing_effort'] else 'No'}")
    print(f"   Eventos: {'Sí' if argentina_data['events'] else 'No'}")
    
    print("\n" + "=" * 70)
    print("EJEMPLO COMPLETADO")
    print("=" * 70)
    print("\n💡 Próximos pasos:")
    print("   1. Obtén tu token de API en GFW")
    print("   2. Modifica los ejemplos según tus necesidades")
    print("   3. Explora los diferentes endpoints disponibles")
    print("   4. Analiza los datos con pandas y visualiza resultados\n")


if __name__ == "__main__":
    ejemplo_completo()