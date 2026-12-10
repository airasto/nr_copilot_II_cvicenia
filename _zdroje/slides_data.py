# -*- coding: utf-8 -*-
S = []
def a(**k): S.append(k)

a(t="title", title="Microsoft 365 Copilot v MS Office a v Teams",
  sub="Praktická práca s Copilotom vo Worde, Exceli, PowerPointe, Outlooku a Teams", lector="Ing. Rastislav Kozlík",
  note="Privítanie. Kurz je celý praktický. Predpokladá základy z úvodného kurzu Microsoft 365 Copilot a licenciu Microsoft 365 Copilot. "
       "Nejde o všeobecný úvod do AI ani o tvorbu agentov. Agentov len predstavím na konci ako ďalší krok.")

a(t="agenda", title="Program dňa",
  rows=[("9:00", "01 Úvod a príprava prostredia"), ("9:20", "02 Copilot Chat"), ("9:45", "03 Copilot vo Worde"),
        ("10:20", "04 Copilot v Exceli"), ("11:00", "Prestávka"), ("11:10", "05 Copilot v PowerPointe"),
        ("11:40", "Obed"), ("12:40", "06 Copilot v Outlooku"), ("13:10", "07 Copilot v Teamse"),
        ("13:40", "08 Prepojenie aplikácií"), ("14:15", "09 Bezpečnosť"), ("14:35", "10 Agenti a ďalší krok"), ("15:00", "Koniec")],
  note="Prestávka 11:00, obed 11:40 - 12:40, koniec o 15:00. Najviac času venujeme Wordu a Excelu. Popoludní Outlook, Teams a komplexné cvičenie, ktoré spojí všetky aplikácie.")

a(t="cards", title="Ako budeme pracovať", cols=2,
  items=[("Každý modul = cvičenie", "Krátka ukážka lektora a hneď vlastná práca"),
         ("Licencia M365 Copilot", "Bez nej je pri cvičeniach náhradný postup"),
         ("Jedna fiktívna firma", "Danubex s.r.o., distribúcia kancelárskych potrieb, Nitra"),
         ("Podklady v OneDrive", "Word, Excel a e-maily zo stránky s cvičeniami")],
  note="Ukážem stránku s cvičeniami. Každý si stiahne ZIP a nahrá podklady do OneDrivu do priečinka Kurz Copilot. Copilot v Exceli a PowerPointe potrebuje súbory v cloude. "
       "Kto nemá licenciu, pracuje cez Copilot Chat a agentov. Pri každom cvičení je náhradný postup.")

# ---------------- 01
a(t="section", num="01", title="Úvod a príprava pracovného prostredia", sub="Krátke zopakovanie a kontrola prístupu", time="9:00 - 9:20")

a(t="cards", title="Krátke zopakovanie", cols=2,
  items=[("Ako Copilot funguje", "Jazykový model, vaše firemné údaje a aplikácie Microsoft 365"),
         ("Dobrý prompt", "Úloha, kontext, cieľ, formát, obmedzenia, príklad"),
         ("Obmedzenia", "Funkcie sa líšia podľa licencie, aplikácie a nastavení firmy"),
         ("Najčastejšie chyby", "Stručné zadanie, prvá verzia bez kontroly, citlivé údaje")],
  note="Rýchle zopakovanie z úvodného kurzu. Copilot s licenciou vidí to, k čomu má prístup používateľ: e-maily, schôdze, chaty a súbory. "
       "Bezpečnosť v skratke: osobné a dôverné údaje len vtedy, keď ich úloha naozaj potrebuje, a výstup vždy kontroluje človek.")

a(t="table", title="Aplikácie, v ktorých dnes budeme pracovať",
  head=["Aplikácia", "Čo s Copilotom", "Podklad"],
  rows=[["Word", "tvorba, úprava, sumarizácia", "smernica, výročná správa"],
        ["Excel", "údaje, vzorce, analýza", "predaj 2026, cenník"],
        ["PowerPoint", "prezentácia z dokumentu", "výročná správa"],
        ["Outlook", "e-maily, vlákna, odpovede", "reklamácia, dopyt"],
        ["Teams", "schôdze, chaty, úlohy", "prepis porady, chat"]],
  note="Všetky podklady sú vymyslené a patria fiktívnej firme Danubex. Môžeme ich bez obáv nahrávať, zdieľať a upravovať.")

a(t="exercise", ex="1.1",
  note="Prejdem medzi účastníkmi. Najčastejšie problémy: súbory nie sú v OneDrive, vypnuté automatické ukladanie, firma Copilota v niektorej aplikácii nepovolila.")

# ---------------- 02
a(t="section", num="02", title="Microsoft 365 Copilot Chat", sub="Jedno miesto pre web, firemné údaje a súbory", time="9:20 - 9:45")

a(t="compare", title="Firemné údaje a web",
  left=("Práca (Work)", ["E-maily, schôdze, chaty, súbory", "Len to, k čomu máte prístup", "Otázky typu „Čo sme dohodli s…?“"]),
  right=("Web", ["Aktuálne verejné informácie", "Odpovede s odkazmi na zdroje", "Zdroje vždy otvorte a overte", "Bez firemných dokumentov"]),
  note="Copilot Chat s licenciou má prepínač medzi prácou s firemnými údajmi a webom. Dostupnosť prepínača závisí od nastavenia firmy. "
       "Ukážka: otázka „Aké úlohy mi pridelili tento týždeň?“ v režime Work a otázka na aktuálnu novinku v režime Web.")

a(t="cards", title="Súbory, Pages a ďalšia práca s obsahom", cols=2,
  items=[("Odkaz cez „/“", "Napíšte lomku a vyberte súbor, e-mail alebo schôdzu"),
         ("Nahratie súboru", "Ikona + alebo spinka, aj zo zariadenia"),
         ("Copilot Pages", "Odpoveď sa zmení na upraviteľnú stránku na zdieľanie"),
         ("Generovanie a úprava textov", "Koncept, preformulovanie, zhrnutie")],
  note="Copilot Pages: odpoveď z chatu otvoríte ako stránku, ktorú môžete ďalej upravovať s Copilotom a zdieľať s kolegami. Dostupnosť podľa nastavenia firmy. "
       "Ukážem Pages naživo na výstupe z cvičenia 2.2.")

a(t="exercise", ex="2.1",
  note="Zámerne zvolená téma, ktorá sa v roku 2026 menila (Digital Omnibus). Dobrý test, či Copilot pracuje s aktuálnymi zdrojmi a či zdroje sedia.")

a(t="exercise", ex="2.2",
  note="Po cvičení ukážem zdieľanie stránky Pages. Upozorním: kto dostane odkaz, vidí obsah stránky.")

# ---------------- 03
a(t="section", num="03", title="Copilot vo Worde", sub="Tvorba a úprava dokumentov", time="9:45 - 10:20")

a(t="cards", title="Copilot vo Worde v skratke", cols=3,
  items=[("Nový dokument", "Návrh zo zadania a podkladov"), ("Bočný panel", "Otázky a pokyny k celému dokumentu"),
         ("Označený text", "Prepísať, skrátiť, zmeniť tón"), ("Zhrnutie", "Hlavné body s odkazmi na text"),
         ("Odkazy na súbory", "Cez „/“ až z viacerých podkladov"), ("Kontrola", "Porovnať verzie, overiť fakty")],
  note="Ukážka: prázdny dokument, okno Copilota, odkaz na súbor cez lomku. Potom označený odsek a prepísanie. "
       "Copilot vo Worde pracuje s celým dokumentom, pri veľmi dlhých dokumentoch je dobré pýtať sa na konkrétne kapitoly.")

a(t="exercise", ex="3.1",
  note="Pri porovnaní s originálom ukážem funkciu Porovnať (Review). Častá chyba: Copilot pri skracovaní vynechá niektorú sumu alebo lehotu.")

a(t="exercise", ex="3.2",
  note="Zdôrazním postup najprv osnova, potom text. Pokyn [DOPLNIŤ] je jednoduchá poistka proti vymýšľaniu.")

a(t="exercise", ex="3.3",
  note="Vo výročnej správe je zámerná nezrovnalosť: tržby 14,2 mil. € v úvode a 13,9 mil. € v kapitole o hospodárení. Percentuálne najrýchlejšie rástla skupina Ostatné (+22 %), najväčší absolútny rast mala hygiena a čistiace prostriedky (+18 %, +0,7 mil. €). Dobrá otázka na diskusiu, ako Copilot odpovie.")

# ---------------- 04
a(t="section", num="04", title="Copilot v Exceli", sub="Práca s údajmi a ich analýza", time="10:20 - 11:00")

a(t="cards", title="Ako Copilot v Exceli pracuje", cols=2,
  items=[("Súbor v cloude", "OneDrive alebo SharePoint, zapnuté automatické ukladanie"),
         ("Prehľadné údaje", "Tabuľka alebo rozsah s jedným riadkom hlavičiek"),
         ("Čo zvládne", "Vzorce, zvýraznenie, triedenie, kontingenčné tabuľky, grafy"),
         ("Funkcia COPILOT", "AI priamo v bunke, napr. kategorizácia textu")],
  note="Najviac problémov v praxi spôsobujú zlé údaje: zlúčené bunky, viac riadkov hlavičiek, prázdne stĺpce. "
       "Funkcia =COPILOT() a režim agenta v Exceli sú dostupné podľa licencie a nastavení firmy. Výsledky AI v bunkách sa môžu pri prepočte zmeniť, na finálne čísla ich nepoužívame.")

a(t="exercise", ex="4.1",
  note="V údajoch je región Západ zapísaný 4 spôsobmi, kategória Hygiena 2 spôsobmi, 6 prázdnych buniek v stĺpci Obchodník, 3 záporné množstvá (vratky) a jedna hodnota 9 999.")

a(t="exercise", ex="4.2",
  note="Záporné množstvá sú vratky, marža vyjde záporná a je to správne. Diskusia: chceme vratky v marži, alebo ich filtrovať?")

a(t="exercise", ex="4.3",
  note="Kľúčový bod: aspoň jedno číslo vždy overiť ručne. Copilot pri analýze niekedy ignoruje filtre alebo chybné riadky.")


a(t="exercise", ex="4.4",
  note='Oddeľovač parametrov závisí od jazykových nastavení Excelu: bodkočiarka alebo čiarka. Funkcia COPILOT sa pri prepočte môže zmeniť, preto výsledky po kontrole skopírujeme ako hodnoty.')
a(t="break", title="Prestávka", sub="10 minút", note="")

# ---------------- 05
a(t="section", num="05", title="Copilot v PowerPointe", sub="Tvorba prezentácií z dokumentov a zadaní", time="11:10 - 11:40")

a(t="steps", title="Od dokumentu k prezentácii",
  items=[("Podklad", "Dokument alebo jasné zadanie"), ("Osnova", "Skontrolujte pred vytvorením"),
         ("Obsah snímok", "Krátke nadpisy, málo textu"), ("Úprava", "Údaje, grafy, poznámky")],
  foot="Začnite z firemnej šablóny, Copilot potom použije jej dizajn.",
  note="Copilot v PowerPointe vytvorí prezentáciu z dokumentu, z promptu alebo upraví existujúcu. Ukážka: osnova pred vytvorením, skrátenie snímky, poznámky pre rečníka. "
       "Copilot čísla len preberá, overiť ich musí človek.")

a(t="exercise", ex="5.1",
  note="Ak sa niekomu prezentácia nevytvorí, zvyčajne ide o súbor mimo OneDrivu alebo chýbajúcu licenciu.")

a(t="exercise", ex="5.2",
  note="Súčet skupín v prompte dáva 14,2 mil. €, sedí s úvodom výročnej správy.")

a(t="break", title="Obed", sub="Pokračujeme o 12:40", note="")

# ---------------- 06
a(t="section", num="06", title="Copilot v Outlooku", sub="Efektívna e-mailová komunikácia", time="12:40 - 13:10")

a(t="cards", title="Copilot v Outlooku", cols=3,
  items=[("Návrh e-mailu", "Podľa účelu a adresáta"), ("Úprava tónu a dĺžky", "Formálnejšie, kratšie, priamejšie"),
         ("Koučing", "Spätná väzba na tón a jasnosť"), ("Zhrnutie vlákna", "Kto čo chce a čo zostalo otvorené"),
         ("Návrh odpovede", "Na základe celej komunikácie"), ("Dôležité úlohy", "Požiadavky a ďalšie kroky")],
  note="Outlook je jediná aplikácia, kde má Copilota aj bezplatný Copilot Chat. S licenciou Copilot pracuje aj s celou schránkou a kalendárom. "
       "Ukážka: zhrnutie dlhého vlákna a návrh odpovede.")

a(t="exercise", ex="6.1",
  note="Koučing býva užitočný hlavne pri citlivých e-mailoch: odmietnutie, sťažnosť, eskalácia.")

a(t="exercise", ex="6.2",
  note="Vo vlákne zákazník žiada výmenu, dobropis a vysvetlenie oneskorenia. Firma dohodla len výmenu do piatku a dopravu zdarma. Dobropis ešte nie je schválený.")

# ---------------- 07

a(t="exercise", ex="6.3",
  note='Cvičenie pracuje s vlastnou schránkou účastníka. Upozorním, aby výsledky nezdieľali na plátne.')
a(t="section", num="07", title="Copilot v Teamse", sub="Efektívnejšia tímová spolupráca", time="13:10 - 13:40")

a(t="cards", title="Copilot pred, počas a po stretnutí", cols=2,
  items=[("Pred stretnutím", "Podklady, e-maily a otvorené body k téme"),
         ("Počas stretnutia", "„Čo som zmeškal?“ a otázky k diskusii"),
         ("Po stretnutí", "Zhrnutie, rozhodnutia, úlohy so zodpovednými"),
         ("Chaty a kanály", "Zhrnutie konverzácie a vyhľadanie informácie")],
  note="Copilot v schôdzach potrebuje zapnutý prepis. Bez prepisu Copilot po skončení schôdze nič nezhrnie. "
       "Na začiatku schôdze je dobré oznámiť, že prepis a Copilot sú zapnuté.")

a(t="exercise", ex="7.1",
  note="V prepise sa termín spustenia akcie nedohodol: padlo 17. 11., 1. 12. aj 24. 11., Hudec to len preverí s konateľkou. Zľavy 8 % a 4 % schválené. Úlohy: FAQ Simona do štvrtka, otázky Lenka do pondelka, kalkulácia a objemy Juraj do stredy, oslovenie obchodníkov Hudec na pondelkovej porade. Otvorené: termín, ekologické prostriedky na letáku.")

a(t="exercise2", ex=["7.2", "7.3"],
  note='7.2: V súbore chatu potvrdila termín spustenia e-shopu Simona Vargová v utorok o 14:12. Copilot ho niekedy zamení s pôvodným návrhom. 7.3: Ak účastník nemá v kalendári vhodné stretnutie, použije prepis porady z cvičenia 7.1 a pripraví sa na nadväzujúce stretnutie.')

a(t="section", num="08", title="Prepojenie aplikácií", sub="Jeden pracovný tok naprieč Microsoft 365", time="13:40 - 14:15")

a(t="steps", title="Typický pracovný tok s Copilotom",
  items=[("E-mail", "Zhrnúť dopyt"), ("Tabuľka", "Kalkulácia"), ("Dokument", "Ponuka"),
         ("Prezentácia", "Snímky na stretnutie"), ("Teams", "Schválenie")],
  foot="Výstup jednej aplikácie je vstupom do ďalšej.",
  note="Pri každom kroku kontrolujeme výstup skôr, ako ho pošleme ďalej. Chyba v kalkulácii by sa inak preniesla do ponuky aj prezentácie.")

a(t="exercise", ex="8.1",
  note="Komplexné cvičenie, 25 minút. Kto nestihne všetko, dokončí krok 1 až 3. Na konci dvaja ukážu výslednú ponuku.")

# ---------------- 09
a(t="section", num="09", title="Bezpečnosť", sub="Údaje, AI Act a zodpovednosť používateľa", time="14:15 - 14:35")

a(t="cards", title="Zásady práce s citlivými informáciami", cols=2,
  items=[("Osobné údaje", "Len ak ich úloha naozaj potrebuje, podľa pravidiel firmy"),
         ("Oprávnenia", "Copilot ukáže všetko, k čomu máte prístup, aj omylom"),
         ("Výstupy von z firmy", "Číta a schvaľuje človek"),
         ("Podozrenie na únik", "Nahláste IT, nič nepreposielajte ďalej")],
  note="Firemné a osobné údaje chráni podniková ochrana údajov. Riziko je hlavne na strane človeka: čo vloží, čo pošle ďalej a či skontroluje výstup.")

a(t="timeline", title="AI Act: čo platí a čo príde",
  items=[("2. 2. 2025", "AI gramotnosť a zakázané praktiky"), ("2. 8. 2025", "Pravidlá pre poskytovateľov modelov"),
         ("2. 12. 2027", "Vysokorizikové použitia, napr. nábor a hodnotenie ľudí"), ("2. 8. 2028", "AI v regulovaných výrobkoch")],
  dim=[],
  foot="Zodpovednosť za kontrolu a použitie výstupu AI nesie používateľ.",
  note="Termíny podľa Digital Omnibus z roku 2026, ktorý posunul pravidlá pre vysokorizikové systémy z augusta 2026 na 2. 12. 2027 a 2. 8. 2028. "
       "Zakázané praktiky od 2. 2. 2025: napr. rozpoznávanie emócií na pracovisku. Pre bežného používateľa Copilota sú dôležité AI gramotnosť a kontrola výstupov.")

a(t="exercise", ex="9.1",
  note="A: upraviť a overiť, číslo faktúry opraviť. B: nepoužiť, mzdy sú citlivé osobné údaje. C: nahlásiť IT, zlé oprávnenia. "
       "D: použiť po kontrole čísel a obsahu. E: nepoužiť, hodnotenie ľudí AI je vysokorizikové použitie a rozhodnutie patrí človeku.")

# ---------------- 10
a(t="section", num="10", title="Agenti v Microsoft Copilot", sub="Prehľad a ďalšie vzdelávanie", time="14:35 - 15:00")

a(t="compare", title="Copilot a agent",
  left=("Copilot", ["Univerzálny asistent", "Odpovedá na vaše zadanie", "Pracuje so všetkým, k čomu máte prístup"]),
  right=("Agent", ["Asistent na jednu úlohu", "Má pokyny a vybrané zdroje", "Môže robiť kroky v procesoch", "Používa ho celý tím"]),
  note="Agent je Copilot nastavený na konkrétnu úlohu: má vlastné pokyny, znalosti a niekedy aj akcie. Príklad: agent, ktorý odpovedá na otázky k interným smerniciam.")

a(t="cards", title="Príklady agentov vo firme", cols=3,
  items=[("Researcher", "Hĺbková rešerš z webu a firemných údajov"), ("Analyst", "Analýza údajov a tabuliek"),
         ("Agent nad SharePointom", "Odpovede z dokumentov tímu"), ("FAQ agent", "Smernice, HR, IT otázky"),
         ("Agent pre zákazníkov", "Produkty, cenník, podmienky"), ("Vlastný agent", "Vytvoríte bez programovania")],
  note="Researcher a Analyst sú súčasťou licencie Microsoft 365 Copilot. Vlastného agenta vytvorí aj bežný používateľ v Copilot Chat bez programovania. Ukážem jedného pripraveného agenta naživo.")

a(t="checklist", title="Kedy sa oplatí nasadiť agenta",
  items=["Rovnaká otázka sa opakuje každý týždeň", "Odpoveď je v dokumentoch, ktoré sa dajú pripojiť",
         "Úlohu robí viac ľudí rovnakým spôsobom", "Viete, kto bude agenta spravovať a aktualizovať",
         "Ďalší krok: kurz o agentoch, automatizácii a pokročilých scenároch"], bold=4, fs=42,
  note="Odporúčané pokračovanie: kurz zameraný na agentov, automatizáciu a pokročilé scenáre. Pozvem účastníkov, aby si do ďalšieho týždňa zapísali 3 opakujúce sa otázky vo svojom tíme.")

a(t="end", title="Ďakujem", lector="Ing. Rastislav Kozlík", contact="Cvičenia a podklady nájdete na stránke kurzu",
  note="Otázky. Pripomeniem stránku s cvičeniami a knižnicu promptov. Poprosím o vyplnenie hodnotenia kurzu.")
