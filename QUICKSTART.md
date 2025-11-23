# 🚀 MediDose - Quick Start Guide

## Wymagania

Zainstaluj **tkinter** (wymagane dla GUI):

### Fedora/RHEL:
```bash
sudo dnf install python3-tkinter
```

### Ubuntu/Debian:
```bash
sudo apt-get install python3-tk
```

## Instalacja (3 kroki)

```bash
# 1. Przejdź do katalogu projektu
cd ~/Documents/repos/MediDose_PythonApp

# 2. Aktywuj venv
source venv/bin/activate

# 3. Uruchom aplikację
python -m medidose.main
```

## Pierwsze użycie

1. **Zaakceptuj disclaimer** medyczny (OK)
2. **Utwórz profil dziecka:**
   - Imię: np. "Kacper"
   - Rok: 2020
   - Miesiąc: 3
   - Dzień: 15
   - Waga: 15.0 kg
   - Płeć: Chłopiec
3. **Wybierz lek** z listy (np. "🌡️ Paracetamol (tabletki)")
4. **Sprawdź wynik** - dawka zostanie obliczona automatycznie

## Test bez GUI

Jeśli GUI nie działa (brak DISPLAY lub tkinter), przetestuj kalkulator:

```bash
python test_calculator.py
```

Wyświetli obliczenia dla 3 przykładowych profili dzieci.

---

**Gotowe!** 🎉

Więcej informacji w [README.md](README.md)
