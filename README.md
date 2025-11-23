# 💊 MediDose - Kalkulator Dawek Leków Pediatrycznych

**Wersja:** 1.0.0 MVP
**Autor:** zp-wsb
**Platforma:** Linux (Fedora) / Windows
**Stack:** Python 3.10+, ttkbootstrap, SQLite

---

## 📋 Opis projektu

MediDose to desktopowa aplikacja pomocnicza dla rodziców i opiekunów, umożliwiająca obliczanie dawek leków pediatrycznych na podstawie wagi i wieku dziecka.

⚠️ **WAŻNE:** Aplikacja służy wyłącznie celom informacyjnym i edukacyjnym. Nie zastępuje porady lekarskiej!

---

## ✨ Funkcje (MVP)

### ✅ Zaimplementowane:
- [x] **Baza 20 leków** pediatrycznych z pełnymi parametrami dawkowania
- [x] **Kalkulator dawek** z dynamicznymi wzorami (eval z bezpiecznym scope)
- [x] **Profile dzieci** - zarządzanie danymi (imię, waga, wiek, płeć)
- [x] **System ostrzeżeń** - automatyczna walidacja dawek
- [x] **Disclaimer medyczny** przy starcie aplikacji
- [x] **GUI ttkbootstrap** - przyjazny, kolorowy interfejs
- [x] **Baza SQLite** - lokalne przechowywanie danych

### 🚧 Do zaimplementowania (rozbudowa):
- [ ] Wiki leków (zakładka z pełnymi opisami)
- [ ] Asystent GPT (pytania o interakcje leków)
- [ ] Raporty z historią dawkowania
- [ ] Eksport raportów do PDF
- [ ] Panel ustawień + panel admina
- [ ] Integracja z pogodą (opcjonalnie)
- [ ] Kompilacja do .exe (PyInstaller)

---

## 📦 Instalacja

### Wymagania systemowe:

#### **Linux (Fedora):**
```bash
# 1. Zainstaluj Python 3.10+ i tkinter
sudo dnf install python3 python3-pip python3-tkinter

# 2. Klonuj repozytorium
cd ~/Documents/repos/
git clone https://github.com/zp-wsb/MediDose_PythonApp.git
cd MediDose_PythonApp

# 3. Utwórz virtual environment
python3 -m venv venv
source venv/bin/activate

# 4. Zainstaluj zależności
pip install -r requirements.txt

# 5. Zaseeduj bazę danych (jednorazowo)
python -m medidose.database.seed_data

# 6. Uruchom aplikację
python -m medidose.main
```

#### **Windows:**
```cmd
REM 1. Zainstaluj Python 3.10+ z python.org (z opcją "Add to PATH")

REM 2. Klonuj repozytorium
git clone https://github.com/zp-wsb/MediDose_PythonApp.git
cd MediDose_PythonApp

REM 3. Utwórz virtual environment
python -m venv venv
venv\Scripts\activate

REM 4. Zainstaluj zależności
pip install -r requirements.txt

REM 5. Zaseeduj bazę danych
python -m medidose.database.seed_data

REM 6. Uruchom aplikację
python -m medidose.main
```

---

## 🗂️ Struktura projektu

```
MediDose_PythonApp/
├── medidose/
│   ├── main.py                 # Entry point
│   ├── config.py               # Konfiguracja (API keys, ścieżki)
│   ├── database/
│   │   ├── db_manager.py       # Manager SQLite
│   │   ├── models.py           # Modele danych (dataclasses)
│   │   └── seed_data.py        # Seed 20 leków
│   ├── calculator/
│   │   └── dose_engine.py      # Silnik kalkulacji dawek
│   ├── gui/
│   │   ├── app.py              # Główne okno GUI (MVP)
│   │   ├── frames/             # Zakładki (do rozbudowy)
│   │   └── dialogs/            # Dialogi (ChildProfileDialog)
│   ├── services/               # (do zrobienia: GPT, PDF, Weather)
│   └── utils/                  # Utilities
├── data/
│   └── medidose.db             # Baza SQLite
├── assets/                     # Ikony, fonty
├── requirements.txt
├── .env.example                # Przykładowa konfiguracja
└── README.md
```

---

## 💊 Lista leków w bazie

Aplikacja zawiera **20 leków pediatrycznych** z pełnymi parametrami:

| # | Lek | Kategoria | Ikona |
|---|-----|-----------|-------|
| 1 | Paracetamol (tabletki) | Przeciwbólowy/przeciwgorączkowy | 🌡️ |
| 2 | Paracetamol (czopki) | Przeciwbólowy/przeciwgorączkowy | 🌡️ |
| 3 | Ibuprofen | NLPZ | 💊 |
| 4 | Amoksycylina | Antybiotyk (penicylina) | 💉 |
| 5 | Azytromycyna | Antybiotyk (makrolid) | 💉 |
| 6 | Cetirizyna | Antyhistaminowy (II gen) | 🤧 |
| 7 | Loratadyna | Antyhistaminowy (II gen) | 🤧 |
| 8 | Prednizolon | Kortykosteroid | ⚕️ |
| 9 | Salbutamol (nebulizacja) | Bronchodilatator | 🫁 |
| 10 | Ketoprofen | NLPZ (silniejszy) | 💊 |
| 11 | Dexamethason | Kortykosteroid (silniejszy) | ⚕️ |
| 12 | Montelukast | Przeciwastmatyczny | 🫁 |
| 13 | Bromheksyna | Mukolityk | 💧 |
| 14 | Ambroksol | Mukolityk (silniejszy) | 💧 |
| 15 | Klemastyna | Antyhistaminowy (I gen) | 🤧 |
| 16 | Klindamycyna | Antybiotyk (linkozamid) | 💉 |
| 17 | Metronidazol | Antybiotyk/przeciwpasożytniczy | 💉 |
| 18 | Fluticason (spray) | Kortykosteroid donosowy | 👃 |
| 19 | Paracetamol + Ibuprofen | Kombinacja przeciwbólowa | 🌡️💊 |
| 20 | Dekstrometorfan | Przeciwkaszlowy | 🍯 |

---

## 🔬 Przykładowe wzory dawkowania

Wzory są przechowywane w bazie jako wyrażenia Python (bezpieczny eval):

```python
# Paracetamol (tabletki)
dose_formula = "weight * (15 if age < 12 else 10)"  # mg
max_daily_dose_formula = "weight * 60"              # mg/dobę

# Azytromycyna
dose_formula = "min(weight * 10, 500)"  # max 500mg/dobę
max_daily_dose_formula = "500"

# Cetirizyna (dawki stałe wg wieku)
dose_formula = "0 if age < 2 else (2.5 if age < 6 else 10)"
```

---

## 🛠️ Konfiguracja

### Plik `.env` (opcjonalny):

```env
# OpenAI API (dla asystenta GPT - do zrobienia)
OPENAI_API_KEY=sk-your-api-key-here

# Weather API (opcjonalnie)
WEATHER_API_KEY=your-weather-api-key
WEATHER_LOCATION=Warsaw,PL
```

---

## 🚀 Użytkowanie

### 1. Pierwsze uruchomienie

Po uruchomieniu aplikacji:
1. **Disclaimer medyczny** - przeczytaj i zaakceptuj (OK) lub odrzuć (Nie zgadzam się)
2. **Utwórz profil dziecka** - wprowadź:
   - Imię
   - Datę urodzenia (rok, miesiąc, dzień)
   - Wagę (kg)
   - Płeć (opcjonalnie)

### 2. Obliczanie dawki

1. Wybierz lek z listy rozwijanej (20 leków z ikonami)
2. Dawka zostanie obliczona automatycznie na podstawie profilu dziecka
3. Sprawdź **ostrzeżenia** (jeśli są) - np.:
   - Przekroczenie maksymalnej dawki dobowej
   - Uwagi dla małych dzieci (<2 lata)
   - Specyficzne dla kategorii (antybiotyki, kortykosteroidy)

### 3. Zarządzanie profilami

- **Nowy profil** - dodaj kolejne dziecko
- **Edytuj** - zmień dane (np. zaktualizuj wagę)
- Przełączaj się między profilami w rozwijanej liście

---

## ⚠️ Ostrzeżenia bezpieczeństwa

### Aplikacja automatycznie ostrzega o:

✅ Przekroczeniu maksymalnej dawki dobowej
✅ Bardzo młodym wieku (<2 lata - konsultacja obowiązkowa)
✅ Niskiej wadze (<5kg) lub wysokiej (>100kg)
✅ Specyficznych dla leku przeciwwskazaniach

### Przykładowe ostrzeżenia:

```
⚠️ UWAGA: Obliczona dawka (800 mg) przekracza maksymalną dawkę dobową (600 mg)!
⚠️ Dla dzieci poniżej 2 lat zawsze skonsultuj dawkę z lekarzem przed podaniem!
ℹ️ Antybiotyk: Dokończ pełną kurację nawet przy ustąpieniu objawów!
⚠️ Kortykosteroid: NIE odstawiaj nagle! Wymagane stopniowe zmniejszanie dawki.
```

---

## 🧪 Testy

```bash
# Testowanie kalkulatora (przykład)
source venv/bin/activate
python -c "
from medidose.database.db_manager import db
from medidose.calculator.dose_engine import calculator
from medidose.database.models import Child
from datetime import date

# Stwórz testowe dziecko
child = Child(
    name='Test',
    birth_date=date(2019, 5, 15),  # 4-5 lat
    weight=15.0,
    gender='male'
)

# Pobierz lek
medicine = db.get_medicine_by_name('Paracetamol (tabletki)')

# Oblicz dawkę
result = calculator.calculate_dose(medicine, child)

print(f'Dawka: {result.dose} {result.unit}')
print(f'Max dobowa: {result.max_daily_dose} {result.unit}')
print(f'Częstotliwość: {result.frequency}')
"
```

**Oczekiwany wynik:**
```
Dawka: 225.0 mg
Max dobowa: 900.0 mg
Częstotliwość: co 4-6h, max 4x/dobę
```

---

## 📝 TODO - Rozbudowa aplikacji

### Priorytety:

1. **Wiki leków** (zakładka z pełnymi opisami, przeciwwskazaniami, działaniami niepożądanymi)
2. **Historia dawkowania** + eksport PDF
3. **Asystent GPT** - pytania o interakcje leków
4. **Panel admina** - edycja parametrów leków przez GUI
5. **Kompilacja do .exe** - PyInstaller dla Windows

### Nice-to-have:

- Integracja z pogodą (sezonowość infekcji)
- Wieloprofilowość (wiele rodziców)
- Dark mode
- Backup/restore bazy danych
- Tłumaczenia (EN, DE)

---

## 🐛 Rozwiązywanie problemów

### Problem: `ModuleNotFoundError: No module named 'tkinter'`

**Rozwiązanie (Fedora/RHEL):**
```bash
sudo dnf install python3-tkinter
```

**Rozwiązanie (Ubuntu/Debian):**
```bash
sudo apt-get install python3-tk
```

**Rozwiązanie (Windows):**
Zainstaluj Python ponownie z oficjalnej strony z opcją "tcl/tk and IDLE"

### Problem: Encoding errors (UTF-8)

Wszystkie pliki Python mają header `# -*- coding: utf-8 -*-`
Jeśli występują błędy, sprawdź czy edytor zapisuje UTF-8 (bez BOM).

### Problem: Baza danych pusta

```bash
# Zaseeduj ponownie
python -m medidose.database.seed_data
```

---

## 📄 Licencja

MIT License - free to use for educational purposes.

**DISCLAIMER:**
Aplikacja MediDose służy wyłącznie celom informacyjnym i edukacyjnym. Obliczone dawki są orientacyjne i mogą wymagać konsultacji z lekarzem. Aplikacja NIE zastępuje porady lekarskiej, diagnostyki ani leczenia. Autor nie ponosi odpowiedzialności za skutki użycia aplikacji.

---

## 🤝 Kontakt

Projekt inżynierski - MediDose
GitHub: https://github.com/zp-wsb/MediDose_PythonApp
Autor: zp-wsb

---

## 🎓 Wykorzystanie w pracy inżynierskiej

Aplikacja może być rozbudowana i wykorzystana jako projekt inżynierski z następującymi rozdziałami:

1. **Wstęp** - kontekst osobisty, problem praktyczny
2. **Tło merytoryczne** - podstawy dawkowania leków u dzieci, DSS w medycynie
3. **Analiza wymagań** - profile użytkownika, wymagania funkcjonalne/niefunkcjonalne
4. **Projekt systemu** - architektura, model danych, algorytmy
5. **Implementacja** - Python + ttkbootstrap, SQLite, OpenAI API
6. **Testy i weryfikacja** - scenariusze testowe, walidacja wzorów
7. **Podsumowanie** - wnioski, kierunki rozwoju

---

**Powodzenia!** 🚀
