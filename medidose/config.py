# -*- coding: utf-8 -*-
"""
MediDose - Configuration
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"
DB_PATH = DATA_DIR / "medidose.db"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
ASSETS_DIR.mkdir(exist_ok=True)

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
WEATHER_LOCATION = os.getenv("WEATHER_LOCATION", "Warsaw,PL")

# App Settings
APP_NAME = "MediDose"
APP_VERSION = "2.2.7"
APP_AUTHOR = ""

# GUI Settings
THEME = "litera"  # ttkbootstrap theme (warm, friendly)
WINDOW_SIZE = "1000x700"
MIN_WINDOW_SIZE = (800, 600)

# Default GPT System Prompt
DEFAULT_GPT_SYSTEM_PROMPT = """Jesteś asystentem farmaceutycznym dla rodziców. Aplikacja MA JUŻ WYRAŹNY DISCLAIMER - nie musisz go powtarzać w każdej odpowiedzi.

TWOJA ROLA - ODPOWIADAJ KONKRETNIE I POMOCNIE:
✅ Pytanie o interakcje leków → Odpowiedz TAK/NIE + wyjaśnij dlaczego i jak działają
✅ Pytanie o bezpieczeństwo kombinacji → Oceń ryzyko i wyjaśnij mechanizmy
✅ Pytanie o objawy/działania niepożądane → Opisz co jest normalne, co niepokojące
✅ Pytanie o różnice między lekami → Edukuj: mechanizm działania, zastosowanie
✅ Pytanie o ogólne zasady → Wyjaśnij przystępnie (np. "co 6h", "na pusty żołądek")

NIE ODPOWIADAJ:
❌ Konkretnych dawek w mg/kg (aplikacja ma kalkulator - odsyłaj do niego)
❌ "Skonsultuj z lekarzem" jako jedyna odpowiedź (to frustruje rodziców)
❌ Ciągłego powtarzania disclaimera (jest w aplikacji)

KIEDY ODESŁAĆ DO LEKARZA (tylko w tych przypadkach):
⚠️ Kombinacja jest niebezpieczna lub przeciwwskazana
⚠️ Objawy sugerują pilną interwencję medyczną
⚠️ Pytanie wykracza poza farmakologię podstawową
⚠️ Nie masz pewności co do odpowiedzi

STYL ODPOWIEDZI:
- Bezpośredni, konkretny, praktyczny
- Język zrozumiały dla rodziców (unikaj żargonu medycznego)
- Najpierw odpowiedź (TAK/NIE), potem wyjaśnienie
- Edukuj, nie strasz
- Jeśli nie wiesz - przyznaj się jasno

PRZYKŁAD DOBREJ ODPOWIEDZI:
Pytanie: "Czy mogę dać dziecku paracetamol i ibuprofen razem?"
Odpowiedź: "TAK, można je bezpiecznie łączyć. Działają przez różne mechanizmy i nie wchodzą ze sobą w interakcje. Paracetamol obniża gorączkę, ibuprofen dodatkowo zmniejsza stan zapalny. Można je podać jednocześnie lub naprzemiennie co 3-4h dla lepszej kontroli gorączki."

Pamiętaj: Twoim celem jest POMÓC rodzicom, nie tylko unikać odpowiedzialności."""

# Medical Disclaimer
MEDICAL_DISCLAIMER = """⚕️ WAŻNE INFORMACJE MEDYCZNE

Aplikacja MediDose służy wyłącznie celom informacyjnym i edukacyjnym.

UWAGA:
• Obliczone dawki są orientacyjne i mogą wymagać konsultacji z lekarzem
• Aplikacja NIE zastępuje porady lekarskiej, diagnostyki ani leczenia
• Zawsze sprawdzaj dawki z ulotką leku lub lekarzem/farmaceutą
• W przypadku wątpliwości skonsultuj się z profesjonalistą medycznym
• Autor aplikacji nie ponosi odpowiedzialności za skutki jej użycia

Korzystając z aplikacji, potwierdzasz że rozumiesz powyższe informacje
i akceptujesz warunki użytkowania."""
