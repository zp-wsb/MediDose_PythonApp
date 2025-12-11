# 💊 MediDose – Kalkulator Dawek Leków Pediatrycznych

**Wersja:** 2.2.7  
**Autor:** zp-wsb  
**Platforma:** Linux (Fedora) / Windows  
**Stack:** Python 3.10+, Tkinter + ttkbootstrap, SQLite, ReportLab, OpenAI API

---

## 📋 Opis projektu

MediDose to desktopowa aplikacja pomocnicza dla rodziców i opiekunów, umożliwiająca:

- obliczanie dawek leków pediatrycznych na podstawie **wagi** i **wieku** dziecka,
- prowadzenie **historii podawania leków**, z możliwością filtrowania,
- generowanie **raportów PDF** z historią dawkowania (z disclaimerem medycznym),
- przeglądanie informacji o lekach w zakładce **Wiki leków**,
- zadawanie ogólnych pytań edukacyjnych w zakładce **Asystent AI**.

⚠️ **WAŻNE:** Aplikacja służy wyłącznie celom **informacyjnym i edukacyjnym**.  
Nie zastępuje porady lekarskiej, diagnostyki ani leczenia.

---

## ✨ Funkcje

### ✅ Zaimplementowane

- [x] **Baza leków pediatrycznych** z pełnymi parametrami dawkowania (≥ 20 pozycji)
- [x] **Kalkulator dawek** z dynamicznymi wzorami (bezpieczny eval z ograniczonym scope)
- [x] **Profile dzieci** – zarządzanie danymi (imię, data urodzenia, waga, wzrost, płeć)
- [x] **System ostrzeżeń** – automatyczna walidacja dawek i warunków brzegowych
- [x] **Disclaimer medyczny** przy starcie aplikacji
- [x] **Historia dawkowania** – zapis każdej dawki do bazy, filtry po dacie i dziecku
- [x] **Raporty z historią dawkowania** – eksport do **PDF** z użyciem ReportLab
- [x] **Obsługa polskich znaków w PDF** (font **DejaVuSans** z `assets/fonts`)
- [x] **Wiki leków** (zakładka z opisami i parametrami leków)
- [x] **Asystent GPT/AI** (pytania edukacyjne, integracja z OpenAI API)
- [x] **Panel ustawień** – konfiguracja klucza API, ustawienia aplikacji, informacje o wersji
- [x] **Panel admina** – edycja parametrów leków przez GUI (po haśle)
- [x] **GUI Tkinter + ttkbootstrap** – przyjazny, „bootstrapowy” interfejs
- [x] **Baza SQLite** – lokalne przechowywanie danych w jednym pliku

### 🚧 Do zaimplementowania (rozbudowa)

- [ ] Kompilacja do pliku `.exe` (PyInstaller)
- [ ] Mechanizm backup/restore bazy danych
- [ ] Dodatkowe języki interfejsu (EN, DE)
- [ ] Tryb ciemny (dark mode)
- [ ] Bardziej rozbudowane testy automatyczne

---

## 📦 Instalacja

### Wymagania systemowe

- Python 3.10+
- Zainstalowany moduł `tkinter`
- Git (do sklonowania repozytorium)

#### **Linux (Fedora / inne)**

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

#### **Windows**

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

```text
MediDose_PythonApp/
├── medidose/
│   ├── main.py                 # Entry point
│   ├── config.py               # Konfiguracja (ścieżki, tekst disclaimera itd.)
│   ├── database/
│   │   ├── db_manager.py       # Manager SQLite
│   │   ├── models.py           # Modele danych (dataclasses)
│   │   └── seed_data.py        # Seed (leki, ustawienia domyślne)
│   ├── calculator/
│   │   └── dose_engine.py      # Silnik kalkulacji dawek i ostrzeżeń
│   ├── gui/
│   │   ├── app.py              # Główne okno GUI
│   │   ├── frames/             # Zakładki (Kalkulator, Wiki, Raporty, Asystent, Ustawienia)
│   │   └── dialogs/            # Dialogi (ChildProfileDialog, edycja leku itp.)
│   ├── services/
│   │   ├── pdf_service.py      # Generowanie raportów PDF (DejaVuSans, disclaimer)
│   │   └── gpt_service.py      # Integracja z OpenAI API (asystent AI)
│   └── utils/                  # Utilities (walidacja, helpery)
├── data/
│   └── medidose.db             # Baza SQLite
├── assets/
│   └── fonts/                  # Czcionki dla PDF (DejaVuSans)
│       ├── DejaVuSans.ttf
│       └── DejaVuSans-Bold.ttf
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

### Plik `.env` (opcjonalny)

```env
# OpenAI API (dla asystenta GPT/AI)
OPENAI_API_KEY=sk-your-api-key-here

# (opcjonalnie) inny model, jeśli będzie obsługiwany
# OPENAI_MODEL=gpt-4.1-mini
```

Jeśli klucz nie zostanie ustawiony, zakładka **Asystent** wyświetli odpowiedni komunikat i nie będzie próbowała łączyć się z API.

---

## 🚀 Użytkowanie

### 1. Pierwsze uruchomienie

Po uruchomieniu aplikacji:

1. Pojawi się **disclaimer medyczny** – przeczytaj i zaakceptuj (OK) lub zamknij aplikację.
2. Utwórz **profil dziecka** – wprowadź:
   - Imię
   - Datę urodzenia (rok, miesiąc, dzień)
   - Wagę (kg)
   - Wzrost (cm)
   - Płeć (opcjonalnie)

### 2. Obliczanie dawki

1. W zakładce **Kalkulator** wybierz profil dziecka z listy.
2. Wybierz lek z listy rozwijanej (20 leków z ikonami).
3. Kliknij **Oblicz dawkę** – dawka zostanie obliczona automatycznie na podstawie profilu dziecka i parametrów leku.
4. Sprawdź **ostrzeżenia** (jeśli są), np.:
   - Przekroczenie maksymalnej dawki dobowej
   - Uwagi dla małych dzieci (<2 lata)
   - Specyficzne dla kategorii (antybiotyki, kortykosteroidy)
5. Kliknij **Zapisz do historii**, aby zapisać dawkę w bazie.

### 3. Historia dawkowania i raporty PDF

- Przejdź do zakładki **Raporty**:
  - ustaw **zakres dat** oraz filtr dziecka,
  - wyświetl historię zapisanych dawek,
  - zobacz podsumowanie (łączna liczba dawek, najczęściej podawany lek).
- Kliknij **Eksportuj do PDF**, aby wygenerować raport:
  - raport zawiera dane pacjenta, tabelę dawek oraz disclaimer bezpieczeństwa,
  - PDF wykorzystuje czcionki DejaVuSans (pełne wsparcie polskich znaków).

### 4. Wiki leków

- W zakładce **Wiki Leków**:
  - przeglądasz listę leków z bazy,
  - możesz filtrować po nazwie,
  - dla wybranego leku zobaczysz parametry dawkowania i opis tekstowy.

### 5. Asystent AI

- W zakładce **Asystent** możesz zadawać pytania edukacyjne, np.:
  - „Jaka jest różnica między paracetamolem a ibuprofenem u dzieci?”
  - „Na co uważać przy podawaniu antybiotyków?”
- Asystent:
  - działa tylko, gdy skonfigurujesz **OPENAI_API_KEY**,
  - nie ma automatycznego dostępu do danych dziecka – to Ty decydujesz, co wpisujesz,
  - przypomina o konieczności konsultacji z lekarzem w razie wątpliwości.

### 6. Zarządzanie profilami

- **Nowy profil** – dodanie kolejnego dziecka.
- **Edytuj** – zmiana danych (np. aktualizacja wagi).
- Przełączanie między profilami w rozwijanej liście w nagłówku aplikacji.

---

## ⚠️ Ostrzeżenia bezpieczeństwa

### Aplikacja automatycznie ostrzega o:

✅ Przekroczeniu maksymalnej dawki dobowej  
✅ Bardzo młodym wieku (<2 lata – konsultacja obowiązkowa)  
✅ Niskiej wadze (<5 kg) lub bardzo wysokiej (>100 kg)  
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

```text
Dawka: 225.0 mg
Max dobowa: 900.0 mg
Częstotliwość: co 4-6h, max 4x/dobę
```

---

## 📝 TODO – Rozbudowa aplikacji

### Priorytety

1. **Kompilacja do .exe** – wygodna dystrybucja dla Windows (PyInstaller)
2. **Backup/restore bazy danych** – eksport/import pliku SQLite
3. **Tryb dark mode** w GUI
4. **Dodatkowe języki interfejsu** (min. EN/DE)

### Nice-to-have

- Integracja z pogodą (np. sezonowość infekcji – osobna zakładka)  
- Wieloprofilowość rodziców (np. kilku użytkowników na jednym komputerze)  
- Automatyczne testy jednostkowe i integracyjne  
- Zaawansowane filtrowanie historii i raporty statystyczne  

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
Zainstaluj Python ponownie z oficjalnej strony z opcją „tcl/tk and IDLE”.

---

### Problem: Encoding errors (UTF-8)

Wszystkie pliki Python są zapisane w UTF-8.  
Jeśli edytor zgłasza błędy:

- upewnij się, że pliki są zapisywane jako **UTF-8 (bez BOM)**,
- unikaj mieszania różnych kodowań w jednym projekcie.

---

### Problem: „Baza danych pusta”

```bash
# Zaseeduj ponownie
python -m medidose.database.seed_data
```

---

### Problem: błąd przy generowaniu PDF  
`'usedforsecurity' is an invalid keyword argument for openssl_md5()`

To znany problem kompatybilności niektórych wersji OpenSSL/ReportLab na Windows.  
W `pdf_service.py` zastosowano obejście polegające na użyciu kompatybilnej wersji funkcji MD5.  
Jeśli mimo to błąd występuje, upewnij się, że korzystasz z aktualnego kodu z repozytorium.

---

### Problem: „krzaczki” zamiast polskich znaków w PDF

Upewnij się, że w katalogu `assets/fonts` znajdują się pliki:

- `DejaVuSans.ttf`
- `DejaVuSans-Bold.ttf`

Jeśli brakuje plików, skopiuj je ponownie lub pobierz z oficjalnego pakietu fontów DejaVu.

---

## 📄 Licencja

MIT License – free to use for educational purposes.

**DISCLAIMER:**  
Aplikacja MediDose służy wyłącznie celom informacyjnym i edukacyjnym.  
Obliczone dawki są orientacyjne i mogą wymagać konsultacji z lekarzem.  
Aplikacja NIE zastępuje porady lekarskiej, diagnostyki ani leczenia.  
Autor nie ponosi odpowiedzialności za skutki użycia aplikacji.

---

## 🤝 Kontakt

Projekt inżynierski – MediDose  
GitHub: https://github.com/zp-wsb/MediDose_PythonApp  
Autor: zp-wsb

---

## 🎓 Wykorzystanie w pracy inżynierskiej

Aplikacja może być rozbudowana i wykorzystana jako projekt inżynierski z następującymi rozdziałami:

1. **Wstęp** – kontekst osobisty, problem praktyczny  
2. **Tło merytoryczne** – podstawy dawkowania leków u dzieci, DSS w medycynie  
3. **Analiza wymagań** – profile użytkownika, wymagania funkcjonalne/niefunkcjonalne  
4. **Projekt systemu** – architektura, model danych, algorytmy  
5. **Implementacja** – Python + Tkinter/ttkbootstrap, SQLite, ReportLab, OpenAI API  
6. **Testy i weryfikacja** – scenariusze testowe, walidacja wzorów  
7. **Podsumowanie** – wnioski, kierunki rozwoju

---

**Powodzenia!** 🚀
