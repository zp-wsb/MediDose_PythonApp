"""
MediDose - Seed Database with 20 Medicines
Run this script once to populate the medicines table with all drug definitions
"""
from .db_manager import db
from .models import Medicine


def seed_medicines():
    """Seed database with 20 pediatric medicines"""

    medicines = [
        # 1. Paracetamol (tabletki)
        Medicine(
            name="Paracetamol (tabletki)",
            active_substance="Acetaminophen",
            category="Przeciwbólowe i przeciwgorączkowe",
            icon="🌡️",
            form="Tabletki 500mg, syrop 120mg/5ml",
            dose_formula="weight * (15 if age < 12 else 10)",
            max_daily_dose_formula="weight * 60",
            frequency="co 4-6h, max 4x/dobę",
            unit="mg",
            description="""Paracetamol to popularny lek przeciwbólowy i przeciwgorączkowy. Działa poprzez hamowanie syntezy prostaglandyn w ośrodkowym układzie nerwowym.

Stosowany w leczeniu:
• Bólu łagodnego do umiarkowanego
• Gorączki różnego pochodzenia
• Bólu głowy, zębów

Nie posiada działania przeciwzapalnego.""",
            contraindications="Niewydolność wątroby, nadwrażliwość na paracetamol",
            side_effects="Rzadko: wysypka skórna, nudności. Przedawkowanie może prowadzić do uszkodzenia wątroby.",
            is_active=True
        ),

        # 2. Paracetamol (czopki)
        Medicine(
            name="Paracetamol (czopki)",
            active_substance="Acetaminophen",
            category="Przeciwbólowe i przeciwgorączkowe",
            icon="🌡️",
            form="Czopki 80mg, 150mg, 250mg, 500mg",
            dose_formula="weight * (15 if age < 3 else 20)",
            max_daily_dose_formula="weight * 60",
            frequency="co 6-8h, max 4x/dobę",
            unit="mg",
            description="""Paracetamol w postaci czopków zapewnia lepsze wchłanianie u małych dzieci lub gdy podanie doustne nie jest możliwe (wymioty).

Zalety:
• Lepsze wchłanianie doodbytnicze
• Brak podrażnienia żołądka
• Wygodne dla małych dzieci

Dawka może być wyższa niż przy podaniu doustnym.""",
            contraindications="Biegunka, stany zapalne odbytnicy, niewydolność wątroby",
            side_effects="Rzadko: podrażnienie błony śluzowej odbytu",
            is_active=True
        ),

        # 3. Ibuprofen
        Medicine(
            name="Ibuprofen",
            active_substance="Ibuprofenum",
            category="Leki przeciwzapalne (NLPZ)",
            icon="💊",
            form="Tabletki 200mg, 400mg, syrop 100mg/5ml",
            dose_formula="weight * (5 if age < 12 else 10)",
            max_daily_dose_formula="weight * 30",
            frequency="co 6-8h, max 3x/dobę",
            unit="mg",
            description="""Ibuprofen to niesteroidowy lek przeciwzapalny (NLPZ) o działaniu przeciwbólowym, przeciwgorączkowym i przeciwzapalnym.

Stosowany w:
• Stanach zapalnych
• Bólu mięśniowo-szkieletowym
• Gorączce
• Bólu powysiłkowym

Silniejsze działanie przeciwzapalne niż paracetamol.""",
            contraindications="Choroba wrzodowa żołądka, astma, problemy z krzepnięciem krwi",
            side_effects="Podrażnienie żołądka, nudności, zawroty głowy. Przyjmować po jedzeniu.",
            is_active=True
        ),

        # 4. Amoksycylina
        Medicine(
            name="Amoksycylina",
            active_substance="Amoxicillinum",
            category="Antybiotyki",
            icon="💉",
            form="Zawiesina 125mg/5ml, 250mg/5ml, kapsułki 500mg",
            dose_formula="(weight * (25 if age < 12 else 30)) / 2",  # Dawka pojedyncza (dzielona na 2-3)
            max_daily_dose_formula="weight * 40",
            frequency="2x/dobę przez 7-10 dni",
            unit="mg",
            description="""Amoksycylina to antybiotyk β-laktamowy z grupy penicylin o szerokim spektrum działania.

Wskazania:
• Infekcje dróg oddechowych (angina, zapalenie oskrzeli)
• Zapalenie ucha środkowego
• Infekcje układu moczowego
• Zapalenie zatok

WAŻNE: Zakończyć kurację nawet przy ustąpieniu objawów!""",
            contraindications="Alergia na penicyliny, mononukleoza zakaźna",
            side_effects="Biegunka, wysypka, nudności. W razie alergii (wysypka, obrzęk) - natychmiast do lekarza!",
            is_active=True
        ),

        # 5. Azytromycyna
        Medicine(
            name="Azytromycyna",
            active_substance="Azithromycinum",
            category="Antybiotyki",
            icon="💉",
            form="Zawiesina 200mg/5ml, tabletki 500mg",
            dose_formula="min(weight * 10, 500)",  # max 500mg/dobę
            max_daily_dose_formula="500",
            frequency="1x/dobę przez 3 dni",
            unit="mg",
            description="""Azytromycyna to antybiotyk makrolidowy o przedłużonym działaniu.

Zalety:
• Krótka kuracja (3 dni)
• Podawanie 1x/dobę
• Alternatywa przy alergii na penicyliny

Wskazania:
• Infekcje dróg oddechowych
• Zapalenie ucha środkowego
• Zapalenie zatok
• Infekcje skóry""",
            contraindications="Ciężkie zaburzenia czynności wątroby",
            side_effects="Nudności, biegunka, ból brzucha. Rzadziej: zaburzenia rytmu serca.",
            is_active=True
        ),

        # 6. Cetirizyna
        Medicine(
            name="Cetirizyna",
            active_substance="Cetirizinum",
            category="Leki przeciwhistaminowe",
            icon="🤧",
            form="Krople 10mg/ml, tabletki 10mg",
            dose_formula="0 if age < 2 else (2.5 if age < 6 else 10)",  # Dawki stałe wg wieku
            max_daily_dose_formula="5 if age < 6 else 10",
            frequency="1-2x/dobę (dzieci <6 lat) lub 1x/dobę wieczorem",
            unit="mg",
            description="""Cetirizyna to lek przeciwhistaminowy II generacji o długim działaniu.

Wskazania:
• Alergiczny nieżyt nosa (katar sienny)
• Pokrzywka
• Swędzenie skóry
• Alergie sezonowe

Zaletą jest minimalne działanie uspokajające (mniej senności niż stara generacja).""",
            contraindications="Wiek poniżej 2 lat, ciężka niewydolność nerek",
            side_effects="Rzadko: senność, suchość w ustach, bóle głowy",
            is_active=True
        ),

        # 7. Loratadyna
        Medicine(
            name="Loratadyna",
            active_substance="Loratadinum",
            category="Leki przeciwhistaminowe",
            icon="🤧",
            form="Tabletki 10mg, syrop 5mg/5ml",
            dose_formula="5 if weight < 30 else 10",  # Zależne od wagi
            max_daily_dose_formula="5 if weight < 30 else 10",
            frequency="1x/dobę",
            unit="mg",
            description="""Loratadyna to lek przeciwhistaminowy II generacji, nie powodujący senności.

Zalety:
• Nie wywołuje senności
• Długie działanie (24h)
• Bezpieczny w długotrwałym stosowaniu

Wskazania:
• Alergiczny nieżyt nosa
• Objawy alergii (kichanie, swędzenie oczu)
• Pokrzywka

Idealny dla dzieci w wieku szkolnym (nie wpływa na koncentrację).""",
            contraindications="Wiek poniżej 2 lat, ciężkie choroby wątroby",
            side_effects="Bardzo rzadko: bóle głowy, zmęczenie",
            is_active=True
        ),

        # 8. Prednizolon
        Medicine(
            name="Prednizolon",
            active_substance="Prednisolonum",
            category="Kortykosteroidy",
            icon="⚕️",
            form="Tabletki 5mg, 10mg",
            dose_formula="min(weight * (1 if age < 12 else 1.5), 60)",
            max_daily_dose_formula="60",
            frequency="1-2x/dobę rano, stopniowe odstawianie",
            unit="mg",
            description="""Prednizolon to syntetyczny glikokortykosteroid o silnym działaniu przeciwzapalnym.

Wskazania:
• Astma oskrzelowa (zaostrzenia)
• Reakcje alergiczne
• Choroby autoimmunologiczne
• Stany zapalne

⚠️ UWAGA: NIE ODSTAWIAĆ NAGLE! Wymaga stopniowego zmniejszania dawki.
Stosować krótkotrwale pod kontrolą lekarza.""",
            contraindications="Infekcje bakteryjne/wirusowe nieleczone, choroba wrzodowa",
            side_effects="Przyrost masy ciała, zaburzenia snu, zwiększone łaknienie, osłabienie odporności przy długotrwałym stosowaniu",
            is_active=True
        ),

        # 9. Salbutamol
        Medicine(
            name="Salbutamol (nebulizacja)",
            active_substance="Salbutamolum",
            category="Leki oddechowe",
            icon="🫁",
            form="Aerozol do inhalacji, roztwór do nebulizacji 5mg/ml",
            dose_formula="2.5 if age < 12 else 5",  # Dawki stałe wg wieku
            max_daily_dose_formula="20",
            frequency="co 4-6h w razie potrzeby",
            unit="mg",
            description="""Salbutamol to lek rozszerzający oskrzela, stosowany w astmie i obturacyjnych chorobach płuc.

Mechanizm:
• Rozluźnia mięśnie gładkie oskrzeli
• Szybkie działanie (5-15 min)
• Ułatwia oddychanie

Wskazania:
• Astma oskrzelowa (zaostrzenia)
• Skurcz oskrzeli
• Zapalenie oskrzelików

Podawanie: inhalacyjnie (aerozol lub nebulizacja)""",
            contraindications="Nadczynność tarczycy, choroby serca",
            side_effects="Drżenie rąk, przyspieszone bicie serca, niepokój",
            is_active=True
        ),

        # 10. Ketoprofen
        Medicine(
            name="Ketoprofen",
            active_substance="Ketoprofenum",
            category="Leki przeciwzapalne (NLPZ)",
            icon="💊",
            form="Tabletki 100mg, żel 2.5%",
            dose_formula="weight * (1 if age < 15 else 2)",
            max_daily_dose_formula="weight * 3",
            frequency="co 8h, max 3x/dobę",
            unit="mg",
            description="""Ketoprofen to NLPZ o silniejszym działaniu przeciwbólowym niż ibuprofen.

Stosowany w:
• Silnych bólach mięśniowo-szkieletowych
• Urazach sportowych
• Stanach zapalnych stawów

Dostępny również w formie żelu (aplikacja miejscowa przy urazach).

UWAGA: Silniejsze działanie = więcej działań niepożądanych.""",
            contraindications="Choroba wrzodowa, astma, wiek poniżej 15 lat (tabletki)",
            side_effects="Podrażnienie żołądka, nudności, zawroty głowy. Przyjmować po posiłku!",
            is_active=True
        ),

        # 11. Dexamethason
        Medicine(
            name="Dexamethason",
            active_substance="Dexamethasonum",
            category="Kortykosteroidy",
            icon="⚕️",
            form="Tabletki 0.5mg, 4mg, iniekcje",
            dose_formula="weight * 0.15",
            max_daily_dose_formula="10",
            frequency="1x/dobę rano",
            unit="mg",
            description="""Dexamethason to syntetyczny kortykosteroid o bardzo silnym działaniu (25x silniejszy niż prednizolon).

Wskazania:
• Obrzęk mózgu
• Ciężkie reakcje alergiczne
• Krup (zapalenie krtani)
• Nudności po chemioterapii

Przewaga: małe dawki, długie działanie (36-54h).

⚠️ Tylko pod ścisłą kontrolą lekarza!""",
            contraindications="Infekcje grzybicze, szczepienia żywymi szczepionkami",
            side_effects="Zaburzenia snu, wzrost ciśnienia, retencja płynów, osłabienie odporności",
            is_active=True
        ),

        # 12. Montelukast
        Medicine(
            name="Montelukast",
            active_substance="Montelukastum",
            category="Leki oddechowe",
            icon="🫁",
            form="Tabletki do żucia 4mg, 5mg, tabletki 10mg",
            dose_formula="4 if age < 6 else (5 if age < 15 else 10)",
            max_daily_dose_formula="4 if age < 6 else (5 if age < 15 else 10)",
            frequency="1x/dobę wieczorem",
            unit="mg",
            description="""Montelukast to lek zapobiegający napadom astmy poprzez blokowanie leukotrienów (mediatorów zapalnych).

Wskazania:
• Profilaktyka astmy oskrzelowej
• Alergiczny nieżyt nosa
• Astma wysiłkowa

Zalety:
• Przyjmowanie raz dziennie
• Brak kortykosteroidów
• Bezpieczny w długotrwałej terapii

NIE stosować w ostrym napadzie astmy (to lek profilaktyczny)!""",
            contraindications="Wiek poniżej 6 miesięcy",
            side_effects="Bóle głowy, bóle brzucha. Rzadko: zaburzenia nastroju",
            is_active=True
        ),

        # 13. Bromheksyna
        Medicine(
            name="Bromheksyna",
            active_substance="Bromhexinum",
            category="Leki mukolityczne",
            icon="💧",
            form="Syrop 4mg/5ml, tabletki 8mg",
            dose_formula="weight * 0.5",
            max_daily_dose_formula="weight * 1.5",
            frequency="3x/dobę",
            unit="mg",
            description="""Bromheksyna to lek mukolityczny, rozrzedzający wydzielinę oskrzelową i ułatwiający odkrztuszanie.

Mechanizm działania:
• Rozrzedza śluz w oskrzelach
• Ułatwia odkrztuszanie
• Poprawia drożność dróg oddechowych

Wskazania:
• Produktywny kaszel z gęstą wydzieliną
• Zapalenie oskrzeli
• Infekcje dróg oddechowych

WAŻNE: Pić dużo płynów podczas kuracji!""",
            contraindications="I trymestr ciąży, choroba wrzodowa w fazie aktywnej",
            side_effects="Nudności, wymioty, biegunka (rzadko)",
            is_active=True
        ),

        # 14. Ambroksol
        Medicine(
            name="Ambroksol",
            active_substance="Ambroxolum",
            category="Leki mukolityczne",
            icon="💧",
            form="Syrop 15mg/5ml, 30mg/5ml, tabletki 30mg",
            dose_formula="weight * 0.5",
            max_daily_dose_formula="weight * 1.2",
            frequency="2-3x/dobę",
            unit="mg",
            description="""Ambroksol to aktywny metabolit bromheksyny o silniejszym działaniu mukolitycznym.

Zalety:
• Silniejsze rozrzedzanie śluzu
• Szybsze działanie
• Dodatkowo działa przeciwzapalnie

Wskazania:
• Mokry kaszel z trudno odkrztuszaną wydzieliną
• Zapalenie oskrzeli
• Astma oskrzelowa (jako wsparcie)

Można łączyć z antybiotykami (poprawia ich wnikanie do tkanki płucnej).""",
            contraindications="I trymestr ciąży",
            side_effects="Bardzo rzadko: nudności, reakcje alergiczne",
            is_active=True
        ),

        # 15. Klemastyna
        Medicine(
            name="Klemastyna",
            active_substance="Clemastinum",
            category="Leki przeciwhistaminowe",
            icon="🤧",
            form="Syrop 0.5mg/5ml, tabletki 1mg",
            dose_formula="weight * 0.025",
            max_daily_dose_formula="weight * 0.05",
            frequency="2x/dobę",
            unit="mg",
            description="""Klemastyna to lek przeciwhistaminowy I generacji o działaniu uspokajającym.

Wskazania:
• Reakcje alergiczne
• Swędzenie skóry
• Pokrzywka
• Jako wsparcie przy przeziębieniu (działa na objawy)

Zaleta: Działanie uspokajające pomaga dziecku zasnąć przy nocnym świądzie.

Wada: Senność (nie podawać przed szkołą!).""",
            contraindications="Astma oskrzelowa, wiek poniżej 1 roku",
            side_effects="Senność, suchość w ustach, zagęszczenie wydzieliny",
            is_active=True
        ),

        # 16. Klindamycyna
        Medicine(
            name="Klindamycyna",
            active_substance="Clindamycinum",
            category="Antybiotyki",
            icon="💉",
            form="Kapsułki 75mg, 150mg, zawiesina 75mg/5ml",
            dose_formula="weight * 5",  # Dawka pojedyncza (3-4x/dobę)
            max_daily_dose_formula="weight * 25",
            frequency="3-4x/dobę",
            unit="mg",
            description="""Klindamycyna to antybiotyk z grupy linkozamidów, skuteczny w infekcjach skóry i tkanek miękkich.

Wskazania:
• Infekcje skóry (ropnie, zapalenie tkanki podskórnej)
• Zakażenia bakteriami beztlenowymi
• Alternatywa przy alergii na penicyliny

Dobra penetracja do kości i stawów.

UWAGA: Ryzyko biegunki poantybiotykowej - probiotyki!""",
            contraindications="Ciężkie choroby jelit, alergia na linkozamidy",
            side_effects="Biegunka (nawet ciężka - CDAD), nudności, wysypka",
            is_active=True
        ),

        # 17. Metronidazol
        Medicine(
            name="Metronidazol",
            active_substance="Metronidazolum",
            category="Antybiotyki",
            icon="💉",
            form="Tabletki 250mg, 500mg, zawiesina 125mg/5ml",
            dose_formula="weight * 7.5",  # Dawka pojedyncza (2-3x/dobę)
            max_daily_dose_formula="weight * 30",
            frequency="2-3x/dobę przez 7-10 dni",
            unit="mg",
            description="""Metronidazol to lek o działaniu przeciwbakteryjnym (bakterie beztlenowe) i przeciwpasożytniczym.

Wskazania:
• Lamblioza (pasożyty jelitowe)
• Amebioza
• Infekcje bakteriami beztlenowymi
• Zapalenie jelit (C. difficile)

Bardzo skuteczny w infekcjach przewodu pokarmowego.

UWAGA: NIE łączyć z alkoholem (efekt antabusopodobny)!""",
            contraindications="I trymestr ciąży, choroby krwi",
            side_effects="Metaliczny smak w ustach, nudności, ciemne zabarwienie moczu (nieszkodliwe)",
            is_active=True
        ),

        # 18. Fluticason (spray donosowy)
        Medicine(
            name="Fluticason (spray donosowy)",
            active_substance="Fluticasonum",
            category="Kortykosteroidy",
            icon="👃",
            form="Aerozol donosowy 50µg/dawkę",
            dose_formula="1 if age < 12 else 2",  # Dawka w spryskaniach (każde = 50µg)
            max_daily_dose_formula="2 if age < 12 else 4",
            frequency="1-2x/dobę do każdego nozdrza",
            unit="spryskania",
            description="""Fluticason to kortykosteroid stosowany miejscowo w nozdrza w leczeniu alergicznego nieżytu nosa.

Zalety:
• Działanie miejscowe (minimalny wpływ ogólnoustrojowy)
• Skuteczny w przewlekłych stanach zapalnych nosa
• Bezpieczny w długotrwałej terapii

Wskazania:
• Alergiczny nieżyt nosa (katar sienny)
• Obrzęk błony śluzowej nosa
• Polipy nosa

Wymaga regularnego stosowania (efekt po 2-3 dniach).""",
            contraindications="Nieleczone infekcje nosa, tuberkuloza",
            side_effects="Krwawienia z nosa, pieczenie, suchość błony śluzowej",
            is_active=True
        ),

        # 19. Paracetamol + Ibuprofen (kombinacja)
        Medicine(
            name="Paracetamol + Ibuprofen",
            active_substance="Acetaminophen + Ibuprofenum",
            category="Przeciwbólowe i przeciwgorączkowe",
            icon="🌡️💊",
            form="Tabletki (paracetamol 250mg + ibuprofen 200mg)",
            dose_formula="min(weight * 7.5, 500)",  # Paracetamol component
            max_daily_dose_formula="weight * 30",
            frequency="co 6h, max 3x/dobę",
            unit="mg",
            description="""Połączenie paracetamolu i ibuprofenu w jednej tabletce zapewnia synergiczne działanie przeciwbólowe.

Zalety kombinacji:
• Silniejsze działanie przeciwbólowe
• Różne mechanizmy działania uzupełniają się
• Możliwa mniejsza dawka każdego składnika

Wskazania:
• Umiarkowany do silnego ból
• Gorączka oporna na monoterapię
• Bóle pooperacyjne

UWAGA: Zawiera oba leki - nie dodawać osobnych dawek!""",
            contraindications="Przeciwwskazania do ibuprofenu lub paracetamolu",
            side_effects="Suma działań niepożądanych obu leków",
            is_active=True
        ),

        # 20. Dekstrometorfan (syrop na kaszel)
        Medicine(
            name="Dekstrometorfan (syrop na kaszel)",
            active_substance="Dextromethorphanum",
            category="Leki przeciwkaszlowe",
            icon="🍯",
            form="Syrop 15mg/5ml",
            dose_formula="weight * 0.5",
            max_daily_dose_formula="weight * 2",
            frequency="3-4x/dobę",
            unit="mg",
            description="""Dekstrometorfan to lek przeciwkaszlowy działający ośrodkowo, hamujący odruch kaszlu.

Mechanizm:
• Hamuje ośrodek kaszlu w mózgu
• Szybkie działanie (30 min)
• Długie działanie (6h)

Wskazania:
• Suchy, męczący kaszel
• Kaszel nocny uniemożliwiający sen
• Kaszel w przebiegu infekcji górnych dróg oddechowych

⚠️ NIE stosować przy mokrym kaszlu z wydzieliną! (utrudni odkrztuszanie)""",
            contraindications="Astma, przewlekła obturacyjna choroba płuc, przyjmowanie inhibitorów MAO",
            side_effects="Senność, zawroty głowy, nudności",
            is_active=True
        ),

        # 21. ACC (Acetylcysteina) - Mukolityk
        Medicine(
            name="ACC",
            active_substance="Acetylcysteinum",
            category="Leki mukolityczne",
            icon="💊",
            form="Saszetki 100mg, 200mg",
            dose_formula="min(weight * 10, 600)" if False else "100 if age < 6 else 200",
            max_daily_dose_formula="600",
            frequency="2-3x/dobę",
            unit="mg",
            description="""ACC (acetylcysteina) to mukolityk - lek rozrzedzający wydzielinę oskrzelową.

Mechanizm działania:
• Rozrzedza gęsty śluz
• Ułatwia odkrztuszanie
• Właściwości przeciwutleniające

Wskazania:
• Kaszel z gęstą wydzieliną
• Zapalenie oskrzeli
• Zapalenie zatok

⚠️ Podawać z dużą ilością płynów!""",
            contraindications="Wrzody żołądka, krwioplucie",
            side_effects="Nudności, wymioty, biegunka (rzadko)",
            is_active=True
        ),

        # 22. Espumisan (Simeticon) - Na kolkę
        Medicine(
            name="Espumisan",
            active_substance="Simeticonum",
            category="Leki na kolkę i wzdęcia",
            icon="🫧",
            form="Krople 25mg/ml",
            dose_formula="25 if age < 1 else 50",
            max_daily_dose_formula="250",
            frequency="3-5x/dobę",
            unit="mg (1 kropla = 2.5mg)",
            description="""Espumisan (simeticon) to lek przeciwwzdęciowy, rozbijający pęcherzyki gazu w jelitach.

Mechanizm:
• Zmniejsza napięcie powierzchniowe pęcherzyków gazu
• Ułatwia wydalanie gazów
• Działa tylko lokalnie (nie wchłania się)

Wskazania:
• Kolka niemowlęca
• Wzdęcia
• Ból brzucha spowodowany gazami

Bardzo bezpieczny - można stosować długotrwale.""",
            contraindications="Niedrożność jelit",
            side_effects="Praktycznie brak (lek miejscowy)",
            is_active=True
        ),

        # 23. Smecta (Diosmektyt) - Biegunka
        Medicine(
            name="Smecta",
            active_substance="Diosmectitum",
            category="Leki przeciwbiegunkowe",
            icon="💧",
            form="Saszetki 3g",
            dose_formula="1" if False else "3 if age < 1 else 6",
            max_daily_dose_formula="9",
            frequency="3x/dobę",
            unit="g (saszetki)",
            description="""Smecta (diosmektyt) to naturalny minerał absorbujący toksyny i bakterie z przewodu pokarmowego.

Działanie:
• Wiąże toksyny bakteryjne
• Osłania błonę śluzową jelit
• Nie hamuje perystaltyki (bezpieczny)

Wskazania:
• Ostre biegunki
• Zatrucia pokarmowe
• Dolegliwości żołądkowo-jelitowe

⚠️ Podawać z dużą ilością płynów! (Rehydratacja!)""",
            contraindications="Niedrożność jelit, ciężkie zaparcia",
            side_effects="Zaparcia (przy długotrwałym stosowaniu)",
            is_active=True
        ),

        # 24. Rehydron (Elektrolity)
        Medicine(
            name="Rehydron",
            active_substance="Natrii chloridum + Kalii chloridum + Glucosum",
            category="Leki nawadniające",
            icon="💧",
            form="Saszetki (NaCl 2.6g + KCl 1.5g + glukoza 13.5g)",
            dose_formula="50 * weight" if False else "200",
            max_daily_dose_formula="2000",
            frequency="Małymi porcjami co 10-15 min",
            unit="ml",
            description="""Rehydron to preparat elektrolitów do nawodnienia przy biegunce i wymiotach.

Skład:
• Sód i chlor (uzupełnia straty)
• Potas (zapobiega hipokaliemii)
• Glukoza (ułatwia wchłanianie sodu)

Wskazania:
• Odwodnienie przy biegunce
• Wymioty
• Gorączka z poceniem

⚠️ KRYTYCZNE przy biegunce! Może zapobiec hospitalizacji.""",
            contraindications="Cukrzyca (zawiera glukozę), niewydolność nerek",
            side_effects="Praktycznie brak",
            is_active=True
        ),

        # 25. Enterol (Probiotyk)
        Medicine(
            name="Enterol",
            active_substance="Saccharomyces boulardii",
            category="Probiotyki",
            icon="🦠",
            form="Kapsułki 250mg",
            dose_formula="250" if False else "250",
            max_daily_dose_formula="500",
            frequency="1-2x/dobę",
            unit="mg",
            description="""Enterol to probiotyk zawierający drożdże Saccharomyces boulardii.

Działanie:
• Wypiera bakterie chorobotwórcze
• Odbudowuje florę jelitową
• Skuteczny w biegunce po antybiotykach

Wskazania:
• Biegunka podróżna
• Biegunka po antybiotykach
• Zespół jelita drażliwego

Można stosować równocześnie z antybiotykami (odporny na nie).""",
            contraindications="Cewnik centralny (ryzyko zakażenia grzybiczego)",
            side_effects="Wzdęcia, gazy (przejściowo)",
            is_active=True
        ),

        # 26. Lacidofil (Probiotyk)
        Medicine(
            name="Lacidofil",
            active_substance="Lactobacillus rhamnosus + Lactobacillus helveticus",
            category="Probiotyki",
            icon="🦠",
            form="Kapsułki 340mg",
            dose_formula="340" if False else "340",
            max_daily_dose_formula="680",
            frequency="1-2x/dobę",
            unit="mg",
            description="""Lacidofil to probiotyk zawierający bakterie kwasu mlekowego.

Skład:
• Lactobacillus rhamnosus
• Lactobacillus helveticus

Wskazania:
• Biegunka infekcyjna
• Profilaktyka biegunek po antybiotykach
• Odbudowa flory jelitowej

Szczepy odporne na większość antybiotyków - można podawać równocześnie.""",
            contraindications="Ciężka immunosupresja",
            side_effects="Praktycznie brak",
            is_active=True
        ),

        # 27. Augmentin (Amoksycylina + Klawulanian)
        Medicine(
            name="Augmentin",
            active_substance="Amoxicillinum + Acidum clavulanicum",
            category="Antybiotyki",
            icon="💊",
            form="Zawiesina 400mg+57mg/5ml",
            dose_formula="weight * 40",  # Dawka amoksycyliny
            max_daily_dose_formula="weight * 90",
            frequency="2-3x/dobę",
            unit="mg",
            description="""Augmentin to kombinacja amoksycyliny z kwasem klawulanowym.

Przewaga nad amoksycyliną:
• Skuteczny przeciw bakteriom wytwarzającym beta-laktamazy
• Szersze spektrum działania
• Skuteczniejszy w opornych infekcjach

Wskazania:
• Zapalenie ucha środkowego
• Zapalenie zatok
• Zapalenie płuc
• Infekcje skóry

⚠️ Podawać z jedzeniem (zmniejsza działania niepożądane).""",
            contraindications="Uczulenie na penicyliny",
            side_effects="Biegunka (częściej niż przy samej amoksycylinie), nudności",
            is_active=True
        ),

        # 28. Cefuroksym
        Medicine(
            name="Cefuroksym",
            active_substance="Cefuroximum",
            category="Antybiotyki",
            icon="💊",
            form="Zawiesina 125mg/5ml",
            dose_formula="weight * 20",
            max_daily_dose_formula="weight * 500",
            frequency="2x/dobę",
            unit="mg",
            description="""Cefuroksym to antybiotyk z grupy cefalosporyn II generacji.

Zalety:
• Szeroki zakres działania
• Alternatywa dla penicylin
• Skuteczny w infekcjach OUN

Wskazania:
• Zapalenie ucha środkowego
• Zapalenie oskrzeli
• Zapalenie płuc
• Infekcje układu moczowego

Często stosowany gdy penicyliny nieskuteczne.""",
            contraindications="Uczulenie na cefalosporyny, noworodki <3 miesiące",
            side_effects="Biegunka, wysypka, nudności",
            is_active=True
        ),

        # 29. Olynth (Oksymetazolina) - Krople do nosa
        Medicine(
            name="Olynth",
            active_substance="Oxymetazolinum",
            category="Leki na katar",
            icon="👃",
            form="Krople do nosa 0.01% (niemowlęta), 0.025% (dzieci)",
            dose_formula="1 if age < 6 else 2",
            max_daily_dose_formula="3",
            frequency="2-3x/dobę",
            unit="krople do każdego nozdrza",
            description="""Olynth (oksymetazolina) to lek obkurczający naczynia w nosie, udrażniający.

Działanie:
• Szybkie udrożnienie nosa (5-10 min)
• Długie działanie (do 12h)
• Zmniejsza obrzęk błony śluzowej

Wskazania:
• Ostry nieżyt nosa
• Alergiczny nieżyt nosa
• Zapalenie zatok

⚠️ NIE stosować dłużej niż 5-7 dni! (ryzyko zatokowego nieżytu).""",
            contraindications="Jaskra z wąskim kątem, atroficzne zapalenie błony śluzowej nosa",
            side_effects="Suchość nosa, pieczenie, uzależnienie (przy długim stosowaniu)",
            is_active=True
        ),

        # 30. Vigantol (Witamina D3)
        Medicine(
            name="Vigantol",
            active_substance="Cholecalciferolum (Vit. D3)",
            category="Witaminy i suplementy",
            icon="☀️",
            form="Krople 667 IU/kropla",
            dose_formula="1" if False else "1 if age < 1 else 2",
            max_daily_dose_formula="4",
            frequency="1x/dobę",
            unit="krople (1 kropla = 667 IU)",
            description="""Vigantol to preparat witaminy D3 stosowany profilaktycznie u dzieci.

Znaczenie witaminy D:
• Prawidłowa mineralizacja kości
• Zapobiega krzywicy
• Wspiera układ odpornościowy

Dawkowanie:
• Niemowlęta: 1 kropla (667 IU)
• Dzieci starsze: 1-2 krople (667-1334 IU)

⚠️ Stosować codziennie przez cały rok (szczególnie jesień-zima).""",
            contraindications="Hiperkalcemia, kamica nerkowa",
            side_effects="Przedawkowanie: nudności, bóle głowy, osłabienie",
            is_active=True
        ),

        # 31. Prospan (Wyciąg z bluszczu)
        Medicine(
            name="Prospan",
            active_substance="Hederae helicis folii extractum",
            category="Leki mukolityczne",
            icon="🍃",
            form="Syrop 7mg/5ml",
            dose_formula="5" if False else "2.5 if age < 1 else 5",
            max_daily_dose_formula="15",
            frequency="3x/dobę",
            unit="ml",
            description="""Prospan to roślinny lek mukolityczny z ekstraktu liści bluszczu.

Działanie:
• Rozrzedza wydzielinę
• Rozszerza oskrzela
• Łagodzi kaszel

Zalety:
• Naturalny (ziołowy)
• Bezpieczny dla dzieci
• Przyjemny smak

Wskazania:
• Kaszel produktywny (z wydzieliną)
• Zapalenie oskrzeli

Popularny wybór rodziców preferujących preparaty naturalne.""",
            contraindications="Uczulenie na bluszcz",
            side_effects="Rzadko: nudności, biegunka",
            is_active=True
        ),

        # 32. Nurofen dla dzieci
        Medicine(
            name="Nurofen dla dzieci",
            active_substance="Ibuprofenum",
            category="Leki przeciwzapalne (NLPZ)",
            icon="🌡️",
            form="Zawiesina 100mg/5ml (smak truskawkowy/pomarańczowy)",
            dose_formula="weight * 10",
            max_daily_dose_formula="weight * 30",
            frequency="co 6-8h, max 3x/dobę",
            unit="mg",
            description="""Nurofen dla dzieci to ibuprofen w postaci smacznej zawiesiny.

Zalety wersji dziecięcej:
• Przyjemny smak (łatwiej podać)
• Łatwe dozowanie (strzykawka/miareczka)
• Szybkie działanie (30 min)

Identyczne działanie jak zwykły ibuprofen:
• Obniża gorączkę
• Zmniejsza ból
• Działa przeciwzapalnie

Wskazania:
• Gorączka
• Ból (głowy, zębów, ucha)
• Stany zapalne

UWAGA: To ten sam ibuprofen - nie łączyć z innymi preparatami ibuprofenu!""",
            contraindications="Wrzody żołądka, astma aspirynowa, < 6 miesięcy",
            side_effects="Ból brzucha, nudności, wysypka",
            is_active=True
        ),
    ]

    print("🔄 Seedowanie bazy danych lekami...")

    for medicine in medicines:
        try:
            # Check if medicine already exists
            existing = db.get_medicine_by_name(medicine.name)
            if existing:
                print(f"  ⏭️  {medicine.name} - już istnieje, pomijam")
            else:
                db.create_medicine(medicine)
                print(f"  ✅ {medicine.name} - dodano")
        except Exception as e:
            print(f"  ❌ {medicine.name} - błąd: {e}")

    print(f"\n✅ Seedowanie zakończone! Dodano {len(medicines)} leków do bazy.")
    print(f"📊 Lokalizacja bazy: {db.db_path}")


if __name__ == "__main__":
    seed_medicines()
