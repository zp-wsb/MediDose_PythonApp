# 🐛 Bugfixes - 2025-11-22

## Wersja 2.1.0 - Bug Fix Release

### Naprawione problemy:

#### 1. ✅ Crash przy zamykaniu OnboardingWizard
**Problem**: `TclError: can't invoke "grab" command: application has been destroyed`
- Pojawiał się przy próbie zamknięcia wizarda przez X
- Multiple exception traces w konsoli

**Rozwiązanie**:
- Dodano flagę `_closing` do śledzenia stanu zamykania
- Dodano try-except i sprawdzenie `window.winfo_exists()` przed pokazaniem messagebox
- Zwiększono rozmiar okna wizarda: 600x500 → 700x600 (lepiej widoczne przyciski)

**Plik**: `medidose/gui/dialogs/onboarding_wizard.py:18,487-505`

---

#### 2. ✅ Wizard używany zamiast prostego dialogu
**Problem**: OnboardingWizard pojawiał się przy każdym dodawaniu nowego profilu dziecka
- Zbyt skomplikowany dla prostej operacji dodania dziecka
- Brak możliwości anulowania operacji

**Rozwiązanie**:
- Stworzono nowy `SimpleChildDialog` - prosty dialog 450x500px
- Tylko formularz z danymi dziecka
- Przyciski: "Zapisz" i "Anuluj"
- Tryby: create/edit (z pre-filled danymi)
- OnboardingWizard używany TYLKO przy pierwszym starcie aplikacji

**Nowe pliki**:
- `medidose/gui/dialogs/child_dialog.py` - SimpleChildDialog class

---

#### 3. ✅ Brak funkcji edycji profilu dziecka
**Problem**: W home_frame.py był tylko TODO stub

**Rozwiązanie**:
- Zaimplementowano pełną funkcję edycji
- `SimpleChildDialog` obsługuje tryb edit z pre-filled danymi
- Dodano metodę `update_child()` do DatabaseManager
- UPDATE SQL na istniejącym rekordzie

**Pliki**:
- `medidose/database/db_manager.py:249-266` - nowa metoda update_child
- `medidose/gui/frames/home_frame.py:319-333` - zaimplementowano edit_child()

---

#### 4. ✅ Kategorie leków niespójne w Wiki
**Problem**: Kategorie były zbyt szczegółowe i różne:
- "Antybiotyk (makrolid)"
- "Lek przeciwhistaminowy (II generacji)"
- "Mukolityk (rozrzedzający wydzielinę)"
- "Kortykosteroid (silniejszy)"
- etc. - 20 różnych kategorii dla 20 leków!

**Rozwiązanie**: Ujednolicono do 8 spójnych kategorii:
1. **Przeciwbólowe i przeciwgorączkowe** (4 leki)
2. **Leki przeciwzapalne (NLPZ)** (2 leki)
3. **Antybiotyki** (4 leki)
4. **Leki przeciwhistaminowe** (3 leki)
5. **Kortykosteroidy** (3 leki)
6. **Leki oddechowe** (2 leki)
7. **Leki mukolityczne** (2 leki)
8. **Leki przeciwkaszlowe** (1 lek)

**Plik**: `medidose/database/seed_data.py` - wszystkie 20 leków zaktualizowane

---

## Dodatkowe zmiany:

### Eksporty zaktualizowane
- `medidose/gui/dialogs/__init__.py` - dodano export SimpleChildDialog
- `medidose/gui/frames/home_frame.py` - zmieniono import z OnboardingWizard na SimpleChildDialog

### Baza danych
- Usunięto starą bazę i zreseedowano z nowymi kategoriami
- Wszystkie 20 leków z ujednoliconymi kategoriami

---

## Testowanie:

### Przed uruchomieniem:
```bash
# Upewnij się że masz czystą bazę
rm -f data/medidose.db

# Zreseeduj bazę
python -m medidose.database.seed_data
```

### Test flow:
1. ✅ Pierwsze uruchomienie → OnboardingWizard (5 kroków)
2. ✅ Dodawanie nowego dziecka → SimpleChildDialog (małe okno)
3. ✅ Edycja dziecka → SimpleChildDialog z pre-filled danymi
4. ✅ Anulowanie dodawania → dialog zamyka się bez zapisu
5. ✅ Wiki leków → kategorie czytelne i spójne (8 zamiast 20)
6. ✅ Zamykanie wizarda przez X → brak crashy

---

## Metryki zmian:

| Metryka | Przed | Po |
|---------|-------|-----|
| Liczba kategorii leków | 20 (niespójne) | 8 (spójne) |
| Rozmiar OnboardingWizard | 600x500 | 700x600 |
| Dialogi dla profili | 1 (wizard) | 2 (wizard + simple) |
| Funkcja edycji | ❌ TODO | ✅ Działa |
| Crash przy zamykaniu | ❌ Tak | ✅ Naprawiony |

---

---

#### 5. ✅ Date picker używał 3 oddzielnych pól tekstowych
**Problem**: Pola rok/miesiąc/dzień były:
- Trudne w użyciu (trzeba pamiętać format)
- Dzień był słabo widoczny
- Powodowało błędy walidacji ("zły miesiąc")

**Rozwiązanie**:
- Zamieniono na ttkbootstrap DateEntry widget
- Kalendarz popup z dropdownami
- Format: dd/mm/yyyy
- Automatyczna walidacja
- Metoda get_date() zwraca obiekt date

**Pliki**:
- `medidose/gui/dialogs/child_dialog.py:86-93` - DateEntry widget
- `medidose/gui/dialogs/onboarding_wizard.py:290-297` - DateEntry widget

---

#### 6. ✅ Brak okna powitalnego
**Problem**: Welcome screen zniknął, bezpośrednie wejście do wizarda było zbyt nagłe

**Rozwiązanie**:
- Stworzono `WelcomeDialog` - prosty welcome screen przed wizardem
- Logo, tytuł, opis aplikacji, disclaimer
- Przycisk "Rozpocznij konfigurację"
- Tylko przy pierwszym uruchomieniu

**Nowy plik**: `medidose/gui/dialogs/welcome_dialog.py`

---

#### 7. ✅ Admin panel był tylko stubem
**Problem**: Panel administracyjny miał hasło i listę leków, ale:
- Brak funkcji edycji leku
- Brak funkcji aktywacji/dezaktywacji
- Brak możliwości dodania nowego leku

**Rozwiązanie**:
- Stworzono pełny `MedicineEditorDialog` - edytor wszystkich pól leku:
  - Podstawowe info (nazwa, substancja, kategoria, ikona, forma)
  - Parametry dawkowania (wzór dawki, maks. dawka, częstotliwość)
  - Informacje medyczne (opis, przeciwwskazania, działania niepożądane)
  - Walidacja wzorów Python (compile check)
  - Tryby: create/edit
  - Przycisk usuwania (tylko edit mode)
  - Scrollable 800x900px dialog

- Zaimplementowano funkcje w settings_frame:
  - `edit_medicine()` - otwiera MedicineEditorDialog z wybranym lekiem
  - `toggle_medicine_active()` - aktywacja/dezaktywacja leku
  - `add_new_medicine()` - dodanie nowego leku do bazy

- Dodano metodę w db_manager:
  - `delete_medicine()` - usuwanie leku z bazy

**Pliki**:
- `medidose/gui/dialogs/medicine_editor_dialog.py` - nowy pełny edytor
- `medidose/gui/frames/settings_frame.py:595-656` - zaimplementowane metody
- `medidose/database/db_manager.py:330-336` - delete_medicine()

---

## Hasło admina (przypomnienie):
**admin123**

Panel admina dostępny w: Ustawienia → Panel Admina
