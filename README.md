# Hľadač Letienok

Program, ktorý automaticky hľadá lacné letenky 2x denne a upozorní ťa na email.

## 📋 Požiadavky

- Python 3.8+
- Windows, Mac alebo Linux
- Gmail účet (pre odoslanie emailov)

## 🚀 Inštalácia

### 1. Nainštaluj Python
Stiahni a nainštaluj z: https://www.python.org/downloads/

### 2. Nainštaluj potrebné balíčky
Otvor príkazový riadok v priečinku `HladacLeteniek` a spusti:

```bash
pip install -r requirements.txt
```

### 3. Nastav Gmail pre odoslanie emailov

Gmail vyžaduje **App Password** (nie normálne heslo).

**Kroky:**
1. Vojdi na https://myaccount.google.com/
2. Klikni **Bezpečnosť** v ľavom menu
3. Nájdi **App passwords** (musíš mať zapnutú 2-faktorovú autentifikáciu)
4. Vyber **Mail** a **Windows**
5. Skopíruj vygenerované heslo

### 4. Nastav konfiguráciu

Otvor `config.py` a zmeň:
- `EMAIL_SENDER` → tvoj Gmail
- `EMAIL_PASSWORD` → vygenerované App password
- `EMAIL_RECIPIENT` → kam chceš dostávať upozornenia
- `SOURCE_AIRPORTS` → mestnosti odletu (VIE, BUD, BTS)
- `DESTINATION_AIRPORTS` → mestnosti určenia (DEL, CCU)
- `MAX_PRICE` → maximálna cena v EUR (napr. 500)

**Príklad:**
```python
EMAIL_SENDER = "moj.email@gmail.com"
EMAIL_PASSWORD = "abcd efgh ijkl mnop"
EMAIL_RECIPIENT = "moj.email@gmail.com"
MAX_PRICE = 500
```

## ▶️ Spustenie

### Na Windows:

**Možnosť 1 - Normálne spustenie (vidíš okno):**
```bash
python main.py
```

**Možnosť 2 - Beží na pozadí (odporúčané):**

Vytvor súbor `run_background.vbs` v priečinku HladacLeteniek:

```vbs
Set objShell = CreateObject("WScript.Shell")
objShell.Run "python main.py", 0, False
```

Potom dvojklik na `run_background.vbs` - program pobeží na pozadí.

### Spustenie pri štarte počítača:

1. Stlač `Win + R`
2. Napíš: `shell:startup`
3. Skopíruj `run_background.vbs` do tohto priečinku
4. Program sa automaticky spustí pri reštarte

## 📧 Čo budeš dostávať

E-mail s tabuľkou s:
- ✈️ Z ktorého mesta odletáš a kam
- 💰 Cena letenky
- 🛫 Aerolinky
- ⏱️ Doba letu
- 🔗 Priamý odkaz na nákup

## 🔧 Úprava nastavenímaž

Veci, ktoré môžeš zmeniť v `config.py`:

- **SEARCH_INTERVAL_HOURS** = ako často hľadať (12 = 2x denne)
- **MAX_PRICE** = maximálna cena za let
- **SEARCH_DAYS** = koľko dní dopredu hľadať (7 dní)
- **SOURCE_AIRPORTS** = mestnosti odletu
- **DESTINATION_AIRPORTS** = mestnosti určenia

## 🆓 Je to zadarmo?

Áno! 
- ✅ Python - zadarmo
- ✅ API pre letenky (Kiwi.com) - zadarmo
- ✅ Gmail - zadarmo
- ✅ Bez nunútenia VPN alebo povolení

## ⚠️ Pozory

- Program musí bežať nepretržite, aby hľadal
- Ceny letov sa menia veľmi rýchlo
- Negarantuje najlacnejšie letenky, len tí lacnejšie ako tvoj limit
- Skyscanner/Kiwi API sú zadarmo, ale majú limity (nevypršia, ale sú pomalé)

## 🐛 Problémy?

Ak sa objaví chyba:
1. Skontroluj, či je internet
2. Skontroluj, či je správne `EMAIL_SENDER` a `EMAIL_PASSWORD`
3. Skontroluj kódy mestností (VIE = Vienna, BUD = Budapest, BTS = Bratislava)

## 📝 Licencia

Voľne použiteľný a upravovateľný.
