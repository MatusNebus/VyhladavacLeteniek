import schedule
import time
from datetime import datetime
from flight_search import FlightSearcher
from email_notifier import EmailNotifier
from database import FlightDatabase
from config import (
    SOURCE_AIRPORTS, DESTINATION_AIRPORTS, MAX_PRICE,
    SEARCH_DAYS, SEARCH_INTERVAL_HOURS, EMAIL_SENDER,
    EMAIL_PASSWORD, EMAIL_RECIPIENT
)

class FlightMonitor:
    """Hlavný monitor, ktorý periodicky hľadá a hlási lacné letenky"""
    
    def __init__(self):
        self.searcher = FlightSearcher()
        self.notifier = EmailNotifier(EMAIL_SENDER, EMAIL_PASSWORD)
        self.database = FlightDatabase()
    
    def run_search(self):
        """Vykonaj vyhľadávanie letov"""
        print(f"\n{'='*60}")
        print(f"🔍 Spúšťam vyhľadávanie letov - {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}")
        print(f"{'='*60}")
        
        try:
            # Hľadaj letenky
            flights = self.searcher.search_all_routes(
                SOURCE_AIRPORTS,
                DESTINATION_AIRPORTS,
                MAX_PRICE,
                SEARCH_DAYS
            )
            
            if flights:
                # Filtruj len nové lety
                new_flights = []
                for flight in flights:
                    booking_token = flight.get("id", "")
                    
                    if not self.database.flight_already_found(booking_token):
                        new_flights.append(flight)
                        self.database.save_flight(flight)
                
                if new_flights:
                    print(f"✅ Nájdených nových letov: {len(new_flights)}")
                    # Pošli notifikáciu
                    self.notifier.send_notification(EMAIL_RECIPIENT, new_flights)
                else:
                    print(f"ℹ️  Žiadne nové lety (všetky boli už hlásené)")
            else:
                print("❌ Žiadne lety nenájdené v cenovom limite")
        
        except Exception as e:
            print(f"❌ Chyba pri vyhľadávaní: {str(e)}")
    
    def start_scheduler(self):
        """Spusti plánovač na beh 2x denne"""
        print("\n🚀 Plánovač je spustený!")
        print(f"⏱️  Hľadanie bude spustené každých {SEARCH_INTERVAL_HOURS} hodín")
        
        # Naplánuj úkol
        schedule.every(SEARCH_INTERVAL_HOURS).hours.do(self.run_search)
        
        # Spusti aj hneď
        self.run_search()
        
        # Nekonečný loop na beh plánovača
        while True:
            schedule.run_pending()
            time.sleep(60)  # Skontroluj každých 60 sekúnd

if __name__ == "__main__":
    monitor = FlightMonitor()
    monitor.start_scheduler()
