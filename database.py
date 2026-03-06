import sqlite3
from datetime import datetime
import json

class FlightDatabase:
    """Ukladá históriu hľadaných letov (aby sa neposielali duplicitné notifikácie)"""
    
    def __init__(self, db_path="flights_history.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Vytvorí tabuľku, ak neexistuje"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS found_flights (
                    id INTEGER PRIMARY KEY,
                    fly_from TEXT,
                    fly_to TEXT,
                    price REAL,
                    booking_token TEXT UNIQUE,
                    found_date TEXT,
                    notified INTEGER DEFAULT 0
                )
            """)
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Chyba pri inicializácii DB: {str(e)}")
    
    def flight_already_found(self, booking_token):
        """Skontroluje, či bol let už nájdený skôr"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute(
                "SELECT id FROM found_flights WHERE booking_token = ?",
                (booking_token,)
            )
            
            result = cursor.fetchone()
            conn.close()
            
            return result is not None
        except Exception as e:
            print(f"Chyba pri kontrole DB: {str(e)}")
            return False
    
    def save_flight(self, flight):
        """Uloží nájdený let do databázy"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            booking_token = flight.get("id", "")
            fly_from = flight.get("flyFrom", "")
            fly_to = flight.get("flyTo", "")
            price = flight.get("price", 0)
            
            cursor.execute("""
                INSERT OR IGNORE INTO found_flights 
                (fly_from, fly_to, price, booking_token, found_date)
                VALUES (?, ?, ?, ?, ?)
            """, (fly_from, fly_to, price, booking_token, datetime.now().isoformat()))
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Chyba pri ukladaní letu: {str(e)}")
