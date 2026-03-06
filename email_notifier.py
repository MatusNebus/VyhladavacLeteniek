import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

class EmailNotifier:
    """Odosiela upozornenia na email"""
    
    def __init__(self, sender_email, app_password):
        self.sender_email = sender_email
        self.app_password = app_password
    
    def send_notification(self, recipient_email, flights):
        """
        Posiela email s nájdenými letenkami
        
        Args:
            recipient_email: Email adresa príjemcu
            flights: List letov s dobrými cenami
        """
        if not flights:
            return False
        
        try:
            # Príprava správy
            subject = f"🎫 Nájdené lacné letenky! ({len(flights)} ponúk)"
            
            # HTML telo emailu
            html_body = f"""
            <html>
                <body style="font-family: Arial, sans-serif;">
                    <h2>✈️ Nájdené lacné letenky!</h2>
                    <p>Čas vyhľadávania: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}</p>
                    <p>Počet ponúk: <strong>{len(flights)}</strong></p>
                    <hr>
                    <table border="1" cellpadding="10" cellspacing="0" style="width:100%; border-collapse: collapse;">
                        <tr style="background-color: #4CAF50; color: white;">
                            <th>Z</th>
                            <th>Do</th>
                            <th>Cena (EUR)</th>
                            <th>Aerolinky</th>
                            <th>Doba letu</th>
                            <th>Odkaz</th>
                        </tr>
            """
            
            # Pridaj riadky pre jednotlivé lety
            for flight in flights[:20]:  # Max 20 letov na zobrazenie
                price = flight.get("price", "N/A")
                airline = flight.get("airlines", ["Neznáma"])[0]
                duration = flight.get("duration", {}).get("total", 0)
                hours = duration // 3600
                minutes = (duration % 3600) // 60
                fly_from = flight.get("flyFrom", "?")
                fly_to = flight.get("flyTo", "?")
                deep_link = flight.get("deep_link", "#")
                
                html_body += f"""
                        <tr>
                            <td>{fly_from}</td>
                            <td>{fly_to}</td>
                            <td style="color: green; font-weight: bold;">{price} €</td>
                            <td>{airline}</td>
                            <td>{hours}h {minutes}m</td>
                            <td><a href="{deep_link}" target="_blank">Pozri</a></td>
                        </tr>
                """
            
            html_body += """
                    </table>
                    <hr>
                    <p style="color: #666;">Rýchlo si to prezri! Ceny sa menia veľmi rýchlo.</p>
                </body>
            </html>
            """
            
            # Vytvor email
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.sender_email
            message["To"] = recipient_email
            
            # Pripoj HTML
            message.attach(MIMEText(html_body, "html"))
            
            # Pošli email cez Gmail SMTP
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(self.sender_email, self.app_password)
                server.sendmail(
                    self.sender_email, 
                    recipient_email, 
                    message.as_string()
                )
            
            print(f"✅ Email poslal úspešne ({len(flights)} letov)")
            return True
        
        except Exception as e:
            print(f"❌ Chyba pri posielaní emailu: {str(e)}")
            return False
