import requests
from datetime import datetime, timedelta
import json

class FlightSearcher:
    """Hľadá letenky cez Kiwi.com API (zadarmo bez kľúča)"""
    
    def __init__(self):
        self.base_url = "https://api.skypicker.com/flights"
    
    def search_flights(self, source, destination, date_from, max_price):
        """
        Hľadá letenky pre danú trasu
        
        Args:
            source: Kód mestnosti (VIE, BUD, BTS)
            destination: Kód mestnosti (DEL, CCU)
            date_from: Dátum odletu (string: DDMMYYYY)
            max_price: Maximálna cena
        
        Returns:
            List letov nižších ako max_price
        """
        try:
            params = {
                "fly_from": source,
                "fly_to": destination,
                "date_from": date_from,
                "date_to": date_from,
                "ret_from": "",
                "ret_to": "",
                "limit": 1,  # Len najlacnejší let
                "price_from": 0,
                "price_to": max_price,
                "curr": "EUR"
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            flights = data.get("data", [])
            
            return flights
        
        except Exception as e:
            print(f"Chyba pri hľadaní letov {source}->{destination}: {str(e)}")
            return []
    
    def search_all_routes(self, sources, destinations, max_price, search_days):
        """
        Hľadá letenky pre všetky kombinácie trás
        
        Returns:
            List všetkých nájdených levných letov
        """
        all_flights = []
        
        # Generuj dátumy pre ďalších X dní
        for day_offset in range(search_days):
            search_date = (datetime.now() + timedelta(days=day_offset)).strftime("%d%m%Y")
            
            # Všetky kombinácie mestností
            for source in sources:
                for destination in destinations:
                    print(f"Hľadám: {source} -> {destination} ({search_date})")
                    
                    flights = self.search_flights(
                        source, 
                        destination, 
                        search_date, 
                        max_price
                    )
                    
                    if flights:
                        all_flights.extend(flights)
        
        return all_flights
