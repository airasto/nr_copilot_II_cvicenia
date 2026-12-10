# -*- coding: utf-8 -*-
# Generuje cvičné podklady fiktívnej firmy Danubex s.r.o. pre Copilot I a II
import os, sys, random, datetime
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo

SLATE, SKY, INK = RGBColor(0x5C, 0x69, 0x70), RGBColor(0x1E, 0x86, 0xAE), RGBColor(0x2D, 0x36, 0x3B)
OUT1, OUT2 = sys.argv[1], sys.argv[2]
for d in (OUT1, OUT2): os.makedirs(d, exist_ok=True)

def doc(title, sub=None):
    D = Document()
    st = D.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11); st.font.color.rgb = INK
    for s in D.sections: s.left_margin = s.right_margin = Cm(2.2)
    p = D.add_paragraph(); r = p.add_run("Danubex s.r.o. · fiktívna firma pre účely školenia"); r.font.size = Pt(9); r.font.color.rgb = SLATE
    h = D.add_paragraph(); r = h.add_run(title); r.bold = True; r.font.size = Pt(20); r.font.color.rgb = INK
    if sub:
        p = D.add_paragraph(); r = p.add_run(sub); r.font.color.rgb = SKY; r.font.size = Pt(12)
    return D

def H(D, t, lvl=1):
    p = D.add_paragraph(); r = p.add_run(t); r.bold = True; r.font.size = Pt(14 if lvl == 1 else 12)
    r.font.color.rgb = SKY if lvl == 1 else INK
    p.paragraph_format.space_before = Pt(12)

def Pp(D, t): D.add_paragraph(t)
def B(D, items, style="List Bullet"):
    for t in items: D.add_paragraph(t, style=style)
def TBL(D, rows):
    t = D.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Light Grid Accent 1"
    for i, r in enumerate(rows):
        for j, c in enumerate(r):
            t.cell(i, j).text = str(c)
            if i == 0:
                for rr in t.cell(i, j).paragraphs[0].runs: rr.bold = True

# ------------------------------------------------------------------ profil (obe)
def profil(path):
    D = doc("Profil firmy Danubex s.r.o.", "Základné informácie pre zamestnancov a partnerov")
    TBL(D, [["Údaj", "Hodnota"], ["Názov", "Danubex s.r.o."], ["Sídlo", "Priemyselná 12, 949 01 Nitra"],
            ["Založenie", "2009"], ["Činnosť", "veľkoobchod a distribúcia kancelárskych potrieb, papiera, hygienických a čistiacich prostriedkov pre firmy a školy"],
            ["Počet zamestnancov", "86"], ["Tržby 2025", "14,2 mil. €"], ["Zákazníci", "približne 2 300 firiem, škôl a úradov na západnom a strednom Slovensku"],
            ["Sortiment", "4 800 položiek"], ["Sklad", "6 000 m² v Nitre, 3 vlastné dodávky a externý dopravca"],
            ["Dodacie lehoty", "do 24 hodín v okrese Nitra, do 48 hodín na zvyšok územia, ktoré obsluhujeme"],
            ["Certifikáty", "ISO 9001 od roku 2017"], ["B2B e-shop", "spustený v marci 2026"]])
    H(D, "Vedenie a kontakty")
    TBL(D, [["Meno", "Funkcia"], ["Ing. Katarína Mészárosová", "konateľka"], ["Martin Hudec", "obchodný riaditeľ"],
            ["Ing. Juraj Tóth", "finančný manažér"], ["Lenka Bartošová", "vedúca zákazníckeho servisu"],
            ["Peter Kollár", "vedúci skladu a logistiky"], ["Zuzana Benková", "personalistka"], ["Simona Vargová", "marketing a e-shop"]])
    H(D, "Obchodný tím")
    Pp(D, "14 obchodných zástupcov v troch regiónoch: Západ (Nitra, Trnava), Bratislava a Stred (Banská Bystrica, Zvolen). "
          "Každý zástupca má pridelených 120 až 200 zákazníkov a minimálne 8 osobných návštev týždenne.")
    H(D, "Hodnoty a štýl komunikácie")
    B(D, ["Spoľahlivosť: dodáme, čo sľúbime, a keď nie, povieme to včas.", "Ľudský prístup: zákazníkom vykáme, píšeme vecne a zrozumiteľne.",
          "Žiadne prázdne frázy a prehnané sľuby v marketingu."])
    D.save(path)

# ------------------------------------------------------------------ COPILOT I
def c1():
    profil(f"{OUT1}/00_Danubex_profil_firmy.docx")
    D = doc("Poznámky z porady obchodu", "Pondelok, porada obchodného tímu, 9:00 - 10:15 (písal M. Hudec, nekorigované)")
    for t in ["prítomní: Hudec, Bartošová, Kollár, obchodníci Západ + Stred, Bratislava cez Teams (Ondrej mal výpadok)",
              "október predaj cca 1,18 mil, plán 1,25 mil, chýba hlavne papier, školy odkladajú objednávky do januára",
              "reklamácie: 23 za mesiac, z toho 9 zlá dodávka (zámena položiek) - Kollár preverí vychystávanie, do 15.11.",
              "e-shop: zákazníci sa sťažujú na prihlasovanie, Simona rieši s dodávateľom, termín zatiaľ nevieme",
              "nový cenník hygieny od 1.1. - treba poslať zákazníkom info, kto to spraví? (asi marketing)",
              "Tomáš navrhol zľavovú akciu pre školy v decembri 10 %, Hudec chce najprv čísla marže, Tomáš pošle do piatku",
              "Bartošová: zákaznícky servis preťažený, 2 ľudia na PN, žiada dočasnú výpomoc z obchodu",
              "veľtrh Kancelária 2027 v Bratislave - ideme? rozhodnúť do konca novembra, Hudec + konateľka",
              "Kollár: od decembra zmena rozvozu Stred na utorok a piatok, obchodníci musia informovať zákazníkov",
              "ďalšia porada o 2 týždne"]:
        Pp(D, "- " + t)
    D.save(f"{OUT1}/01_Poznamky_z_porady_obchod.docx")

    D = doc("Text do newslettera na kontrolu", "Tento text pripravil AI nástroj. Pred zverejnením ho treba skontrolovať.")
    H(D, "Danubex: spoľahlivé dodávky pre vašu kanceláriu")
    for t in ["Danubex s.r.o. pôsobí na trhu od roku 2005 a dodáva kancelárske a hygienické potreby firmám na západnom a strednom Slovensku. "
              "Náš tím 120 zamestnancov sa stará o viac ako 2 300 zákazníkov z firiem, škôl a úradov.",
              "Z nášho skladu v Nitre s rozlohou 6 000 m² doručujeme objednávky do 12 hodín po celom Slovensku. "
              "Kvalitu našich procesov potvrdzuje certifikát ISO 14001.",
              "„Naším cieľom je, aby zákazník nemusel na nič myslieť. Objedná, a o zvyšok sa postaráme my,“ hovorí konateľ spoločnosti Martin Hudec.",
              "Podľa nezávislého prieskumu je s našimi službami spokojných 98 % zákazníkov. Od marca 2026 môžete objednávať aj cez náš nový B2B e-shop "
              "s ponukou 4 800 položiek."]:
        Pp(D, t)
    D.save(f"{OUT1}/02_Text_na_kontrolu_newsletter.docx")

    D = doc("Semafor údajov", "Ku každej situácii priraďte farbu: zelená, oranžová alebo červená.")
    TBL(D, [["Legenda", "Význam"], ["Zelená", "môžem vložiť aj do verejného AI nástroja"],
            ["Oranžová", "len do firemného Copilota s ochranou údajov a podľa pravidiel firmy"], ["Červená", "do AI nevkladám"]])
    D.add_paragraph()
    items = ["Tlačová správa firmy, ktorá je zverejnená na webe", "Text inzerátu na pozíciu skladníka, zverejnený na pracovnom portáli",
             "Koncept e-mailu zákazníkovi bez mien, čísiel objednávok a cien", "Interná smernica o pracovných cestách",
             "Mesačný report predaja s maržami podľa zákazníkov", "Zmluva s veľkým zákazníkom vrátane dohodnutých cien",
             "Zoznam zamestnancov s rodnými číslami a adresami", "Hodnotenie výkonu konkrétneho kolegu od jeho vedúceho",
             "Lekárska správa zamestnanca k dlhodobej PN", "Prihlasovacie meno a heslo do účtovného systému",
             "Prepis porady vedenia o plánovanom prepúšťaní", "Výpis z obchodného registra dodávateľa"]
    TBL(D, [["Č.", "Situácia", "Farba"]] + [[str(i + 1), t, ""] for i, t in enumerate(items)])
    D.save(f"{OUT1}/03_Semafor_udajov.docx")

    D = doc("Šablóna promptu", "Vyplňte, otestujte, vylepšite a uložte si na opakované použitie.")
    TBL(D, [["Prvok", "Otázka", "Váš text"], ["Úloha", "Čo má Copilot urobiť?", ""], ["Kontext", "Kto som, pre koho to je, aká je situácia?", ""],
            ["Cieľ", "Čo má výsledok dosiahnuť?", ""], ["Formát", "Dĺžka, štruktúra, tabuľka, body?", ""],
            ["Obmedzenia", "Čo nepoužiť, aký tón, vykanie?", ""], ["Príklad", "Ukážka štýlu alebo vzoru (voliteľné)", ""]])
    H(D, "Hotový prompt")
    Pp(D, "Úloha: …\nKontext: …\nCieľ: …\nFormát: …\nObmedzenia: …\nPríklad: …")
    H(D, "Kontrolné otázky")
    B(D, ["Neobsahuje prompt osobné alebo dôverné údaje?", "Funguje prompt aj v novom chate?", "Ktoré časti nahradím [hranatými zátvorkami] pri ďalšom použití?"])
    D.save(f"{OUT1}/04_Sablona_promptu.docx")

    D = doc("Zápis z rozhovoru so zamestnancom", "Interný záznam vedúceho skladu (fiktívne údaje na cvičenie anonymizácie)")
    for t in ["Dátum: 28. 10. 2026, kancelária vedúceho skladu",
              "Prítomní: Peter Kollár (vedúci skladu), Jozef Mrázik, skladník, nar. 14. 3. 1988, rodné číslo 880314/5521, bytom Dlhá 18, Nitra, tel. 0905 123 456",
              "Pán Mrázik sa za posledný mesiac trikrát oneskoril na rannú zmenu, v priemere o 25 minút. Ako dôvod uviedol, že sa stará o chorú matku "
              "a že sám je od septembra v liečbe pre problémy s chrbticou, pre ktoré bol 2 týždne na PN.",
              "Dohodli sme sa na skúšobnej zmene začiatku zmeny z 6:00 na 7:00 na obdobie 2 mesiacov. Pán Mrázik zároveň požiadal o presun z vychystávania "
              "ťažkých balení na príjem tovaru.",
              "Ďalšie kroky: P. Kollár prekonzultuje zmenu zmeny so Zuzanou Benkovou z HR do 5. 11. Kontrolné stretnutie 15. 12. 2026.",
              "Pán Mrázik je jediný skladník na zmene, ktorý má oprávnenie na vysokozdvižný vozík s vysokým zdvihom."]:
        Pp(D, t)
    D.save(f"{OUT1}/05_Text_s_osobnymi_udajmi.docx")

# ------------------------------------------------------------------ COPILOT II
def eml(path, subject, msgs):
    body = "\n\n".join(f"Od: {f}\nKomu: {t}\nDátum: {d}\n\n{b}\n" + "-" * 40 for f, t, d, b in msgs)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(f"From: {msgs[-1][0]}\nTo: {msgs[-1][1]}\nSubject: {subject}\nDate: Tue, 04 Nov 2026 09:12:00 +0100\n"
                 "MIME-Version: 1.0\nContent-Type: text/plain; charset=utf-8\nContent-Transfer-Encoding: 8bit\n\n" + body)
    D = doc(subject, "E-mailové vlákno (rovnaký obsah ako súbor .eml)")
    for f, t, d, b in msgs:
        p = D.add_paragraph(); r = p.add_run(f"Od: {f}\nKomu: {t}\nDátum: {d}"); r.font.color.rgb = SLATE; r.font.size = Pt(10)
        Pp(D, b); D.add_paragraph("_" * 60)
    D.save(path.replace(".eml", ".docx"))

def c2():
    profil(f"{OUT2}/00_Danubex_profil_firmy.docx")
    # 01 smernica
    D = doc("Smernica o pracovných cestách", "NÁVRH na pripomienkovanie, verzia 0.3")
    for t in [
        "Táto smernica sa vydáva za účelom toho, aby bolo jasne a jednoznačne stanovené, akým spôsobom sa v spoločnosti Danubex s.r.o. postupuje v prípadoch, keď zamestnanec "
        "vykonáva pracovnú cestu, pričom sa vzťahuje na všetkých zamestnancov bez ohľadu na to, či ide o obchodných zástupcov, ktorí cestujú pravidelne, alebo o ostatných zamestnancov, "
        "ktorí cestujú len občas, a zároveň platí, že ak niečo v tejto smernici nie je upravené, postupuje sa podľa zákona o cestovných náhradách v platnom znení.",
        "Pokiaľ ide o schvaľovanie, je potrebné, aby zamestnanec pred tým, ako pracovnú cestu nastúpi, požiadal svojho priameho nadriadeného o jej schválenie, a to tak, že vyplní "
        "cestovný príkaz v systéme, kde uvedie miesto, účel, predpokladaný čas trvania a dopravný prostriedok, pričom nadriadený je povinný príkaz schváliť alebo zamietnuť najneskôr "
        "do 2 pracovných dní, a v prípade, že ide o zahraničnú cestu, musí ju okrem nadriadeného schváliť aj konateľka spoločnosti, a to najneskôr 5 pracovných dní pred začiatkom cesty.",
        "Cestovné náhrady: Zamestnancovi patrí stravné podľa trvania cesty, ktoré je pri ceste trvajúcej 5 až 12 hodín vo výške 8,30 €, pri ceste trvajúcej nad 12 do 18 hodín vo výške 12,30 € "
        "a pri ceste trvajúcej nad 18 hodín vo výške 19,10 €, pričom ak má zamestnanec počas cesty zabezpečené bezplatné jedlo, stravné sa primerane kráti. Pri použití súkromného motorového "
        "vozidla, ktoré musí byť vopred schválené, patrí zamestnancovi základná náhrada 0,313 € za každý km a náhrada za spotrebované palivo podľa technického preukazu.",
        "Ubytovanie si zamestnanec zabezpečuje sám alebo prostredníctvom recepcie, pričom cena za noc by nemala prekročiť 90 € na Slovensku, a ak je to nevyhnutné, je možné túto sumu "
        "prekročiť len so súhlasom nadriadeného, ktorý to musí potvrdiť písomne, e-mail sa považuje za písomnú formu.",
        "Vyúčtovanie pracovnej cesty je zamestnanec povinný predložiť najneskôr do 10 pracovných dní po skončení cesty spolu so všetkými dokladmi, ako sú bločky za parkovanie, ubytovanie, "
        "lístky na verejnú dopravu a podobne, pričom ak zamestnanec vyúčtovanie nepredloží včas, náhrady mu budú vyplatené až v nasledujúcom výplatnom termíne.",
        "Táto smernica nadobúda účinnosť dňom 1. 1. 2027 a ruší sa ňou predchádzajúci pokyn k pracovným cestám z roku 2019. Za aktualizáciu smernice zodpovedá finančný manažér."]:
        Pp(D, t)
    D.save(f"{OUT2}/01_Smernica_pracovne_cesty_NAVRH.docx")

    # 02 podklady prirucka
    D = doc("Podklady k príručke obchodníka", "Poznámky obchodného riaditeľa, neusporiadané")
    for t in ["nový obchodník: prvé 2 týždne chodí s mentorom (služobne starší obchodník v regióne)",
              "CRM = Pipedrive, každú návštevu zapísať v ten istý deň, inak sa nepočíta do KPI",
              "KPI: min. 8 osobných návštev týždenne, 3 nové ponuky týždenne, plnenie plánu tržieb mesačne",
              "zľavy: do 5 % môže dať obchodník sám, 5-10 % schvaľuje obchodný riaditeľ, nad 10 % konateľka",
              "služobné auto: Škoda Octavia, kniha jázd cez aplikáciu, súkromné jazdy len so súhlasom",
              "porada obchodu každý pondelok 9:00, raz mesačne osobne v Nitre",
              "vzorky a katalógy si berie zo skladu u p. Kollára, vždy podpísať výdajku",
              "reklamácie nerieši obchodník sám, posiela na zákaznícky servis (Bartošová), ale zákazníka informuje",
              "provízia: mesačne podľa tabuľky na hárku Provízie, vypláca sa s výplatou nasledujúci mesiac",
              "najčastejšie chyby nováčikov: sľubujú dodanie, ktoré sklad nestihne, a nedávajú zľavy cez systém"]:
        Pp(D, "- " + t)
    D.save(f"{OUT2}/02_Podklady_prirucka_obchodnika.docx")

    # 03 vyrocna sprava
    D = doc("Výročná správa 2025", "Danubex s.r.o., Nitra")
    H(D, "1 Slovo konateľky")
    Pp(D, "Rok 2025 bol pre Danubex rokom rastu aj zmien. Tržby dosiahli 14,2 mil. €, čo je medziročne o 6,8 % viac. Získali sme 310 nových zákazníkov, "
          "pripravili spustenie B2B e-shopu a zmodernizovali sklad. Ďakujem všetkým 86 kolegyniam a kolegom za ich prácu.")
    H(D, "2 Firma v skratke")
    Pp(D, "Danubex s.r.o. je veľkoobchod a distribútor kancelárskych potrieb, papiera, hygienických a čistiacich prostriedkov. Zásobujeme približne 2 300 firiem, škôl a úradov "
          "na západnom a strednom Slovensku zo skladu v Nitre s rozlohou 6 000 m². Ponúkame 4 800 položiek. Systém manažérstva kvality je certifikovaný podľa ISO 9001.")
    H(D, "3 Hospodárenie")
    Pp(D, "Celkové tržby za rok 2025 dosiahli 13,9 mil. €. Hrubá marža sa zvýšila na 24,1 % (2024: 23,4 %). Prevádzkový zisk (EBITDA) dosiahol 1,32 mil. €. "
          "Náklady na dopravu vzrástli o 11 % pre vyššie ceny pohonných hmôt a externého dopravcu.")
    TBL(D, [["Produktová skupina", "Tržby 2024 (mil. €)", "Tržby 2025 (mil. €)", "Zmena"],
            ["Kancelárske potreby", "5,9", "6,1", "+3 %"], ["Hygiena a čistiace prostriedky", "4,1", "4,8", "+18 %"],
            ["Papier", "2,4", "2,2", "-8 %"], ["Ostatné", "0,9", "1,1", "+22 %"], ["Spolu", "13,3", "14,2", "+6,8 %"]])
    Pp(D, "Najväčší podiel na raste mala skupina hygiena a čistiace prostriedky, kde sme získali nové zákazky od škôl a nemocníc. Skupina Ostatné rástla percentuálne rýchlejšie, "
          "jej objem je však malý. Predaj papiera klesá druhý rok po sebe, zákazníci tlačia menej.")
    H(D, "4 Zákazníci a obchod")
    Pp(D, "Obchodný tím tvorí 14 obchodných zástupcov v troch regiónoch. Región Západ vytvoril 46 % tržieb, Bratislava 31 % a Stred 23 %. Získali sme 310 nových zákazníkov, "
          "stratili sme 95 zákazníkov, najmä menšie firmy, ktoré prešli k online predajcom. Priemerná objednávka vzrástla na 412 €.")
    Pp(D, "Spokojnosť zákazníkov meriame raz ročne krátkym dotazníkom. V roku 2025 odpovedalo 412 zákazníkov a priemerná známka bola 4,3 z 5. "
          "Najčastejšie výhrady sa týkali presnosti dodávok a dostupnosti zákazníckeho servisu v špičke.")
    H(D, "5 Sklad a logistika")
    Pp(D, "V roku 2025 sme investovali 380 000 € do modernizácie skladu: nové regály, čítačky čiarových kódov a skladový systém. Chybovosť vychystávania klesla z 1,9 % na 1,2 %. "
          "Prevádzkujeme 3 vlastné dodávky a spolupracujeme s externým dopravcom. Dodacie lehoty: do 24 hodín v okrese Nitra, do 48 hodín na zvyšnom území.")
    H(D, "6 Ľudia")
    Pp(D, "K 31. 12. 2025 sme mali 86 zamestnancov (2024: 82). Fluktuácia dosiahla 11 %, najviac v sklade. Zaviedli sme adaptačný program pre nových zamestnancov "
          "a školenia pre obchodníkov. V roku 2026 plánujeme školenie všetkých administratívnych zamestnancov v práci s Microsoft 365 Copilot.")
    H(D, "7 Riziká na rok 2026")
    B(D, ["Ďalší pokles dopytu po papieri a tlačovom materiáli.", "Tlak online predajcov na ceny pri menších zákazníkoch.",
          "Rast nákladov na dopravu a mzdy.", "Závislosť od dvoch hlavných dodávateľov papiera.", "Nedostatok skladníkov na trhu práce v Nitre."])
    H(D, "8 Plány na rok 2026")
    B(D, ["Spustiť B2B e-shop a preniesť naň 30 % objednávok do konca roka.", "Zvýšiť tržby na 15,0 mil. €.",
          "Rozšíriť sortiment ekologických čistiacich prostriedkov.", "Znížiť chybovosť vychystávania pod 1 %.",
          "Zaviesť Microsoft 365 Copilot v administratíve a obchode."])
    H(D, "9 Poďakovanie")
    Pp(D, "Ďakujeme zákazníkom za dôveru, dodávateľom za spoluprácu a zamestnancom za nasadenie. Ing. Katarína Mészárosová, konateľka.")
    D.save(f"{OUT2}/03_Vyrocna_sprava_2025_Danubex.docx")

    # 04 predaj xlsx
    random.seed(7)
    wb = Workbook(); ws = wb.active; ws.title = "Predaj"
    head = ["Dátum", "Číslo dokladu", "Región", "Obchodník", "Zákazník", "Kategória", "Produkt", "Množstvo", "Jednotková cena", "Nákupná cena", "Tržba"]
    ws.append(head)
    obch = {"Západ": ["Tomáš Lukáč", "Eva Horváthová", "Marek Šimko", "Ivana Kováčová", "Rastislav Bielik"],
            "Bratislava": ["Ondrej Pavlík", "Jana Mikulová", "Filip Novotný", "Petra Szabóová", "Michal Ďurica"],
            "Stred": ["Lucia Hrušková", "Juraj Kmeť", "Zdenka Adamcová", "Pavol Gregor"]}
    prod = {"Kancelárske potreby": [("Zakladač A4 8 cm", 2.9, 1.9), ("Pero guľôčkové modré 50 ks", 14.5, 9.2), ("Zošívačka kovová", 11.9, 7.1), ("Samolepiace bločky 12 ks", 6.4, 3.8)],
            "Papier": [("Kancelársky papier A4 80 g, balík", 4.6, 3.7), ("Papier A3 80 g, balík", 9.8, 7.6), ("Kopírovací papier recyklovaný A4", 4.9, 3.9)],
            "Hygiena": [("Toaletný papier 3-vrstvový 8 ks", 5.2, 3.6), ("Papierové utierky ZZ 4000 ks", 24.9, 17.3), ("Tekuté mydlo 5 l", 12.4, 7.9), ("Dezinfekcia na ruky 1 l", 8.9, 5.1)],
            "Čistiace prostriedky": [("Čistič podláh 5 l", 15.8, 10.1), ("Prostriedok na riad 5 l", 11.2, 7.0), ("Vrecia na odpad 120 l, 25 ks", 6.9, 4.2)]}
    zak = ["ZŠ Hlboká Nitra", "Mestský úrad Šaľa", "Agrofarm Trnava", "Nemocnica Topoľčany", "Autoservis Kráľ", "Gymnázium Zvolen", "Logistika Sever s.r.o.",
           "Hotel Tatra Banská Bystrica", "Advokátska kancelária Mráz", "ZŠ Sereď", "Pekáreň Novák", "Obecný úrad Lehota", "SPŠ Bratislava", "Účtovníctvo Plus"]
    reg_var = {"Západ": ["Západ", "Zapad", "ZÁPAD", "západ "]}
    rows = []; n = 0
    for m in range(1, 10):
        for k in range(42):
            reg = random.choices(["Západ", "Bratislava", "Stred"], [46, 31, 23])[0]
            cat = random.choices(list(prod), [40, 22, 24, 14 + m])[0]
            p, cena, nak = random.choice(prod[cat])
            q = random.randint(5, 120) * (2 if cat == "Papier" else 1)
            day = random.randint(1, 28)
            n += 1
            rows.append([datetime.date(2026, m, day), f"FA2026{n:05d}", reg, random.choice(obch[reg]), random.choice(zak), cat, p, q, cena, nak])
    rows.sort(key=lambda r: r[0])
    # chyby v údajoch
    for i in random.sample(range(len(rows)), 22):
        if rows[i][2] == "Západ": rows[i][2] = random.choice(reg_var["Západ"][1:])
    for i in random.sample(range(len(rows)), 9):
        if rows[i][5] == "Hygiena": rows[i][5] = "hygiena"
    for i in random.sample(range(len(rows)), 6): rows[i][3] = None
    for i in random.sample(range(len(rows)), 3): rows[i][7] = -random.randint(2, 10)
    rows[150][7] = 9999
    for i, r in enumerate(rows, start=2):
        ws.append(r + [f"=H{i}*I{i}"])
        ws.cell(i, 1).number_format = "DD.MM.YYYY"
    last = len(rows) + 1
    for c, w in zip("ABCDEFGHIJK", [12, 15, 12, 18, 28, 20, 34, 10, 15, 14, 12]): ws.column_dimensions[c].width = w
    for c in ws[1]: c.font = Font(bold=True)
    tb = Table(displayName="Predaj", ref=f"A1:K{last}"); tb.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True); ws.add_table(tb)
    ws.freeze_panes = "A2"
    ws2 = wb.create_sheet("Provízie")
    ws2.append(["Obchodník", "Región", "Tržba 1-9/2026", "Plán 1-9/2026", "Plnenie %", "Provízia €"])
    sadzby = wb.create_sheet("Sadzby")
    sadzby.append(["Plnenie od %", "Sadzba provízie"])
    for a_, b_ in [(0, 0), (80, 0.01), (100, 0.02), (115, 0.03)]: sadzby.append([a_, b_])
    r = 2
    for reg, lst in obch.items():
        for o in lst:
            ws2.append([o, reg, f'=SUMIFS(Predaj!$K$2:$K${last},Predaj!$D$2:$D${last},A{r})', random.choice([16000, 18000, 20000]), f"=IFERROR(C{r}/D{r}*100,0)",
                        f"=IF(E{r}<80,0,ROUND(C{r}*_xlfn.XLOOKUP(E{r},Sadzby!$A$2:$A$5,Sadzby!$B$2:$B$5,0,-1),2))"])
            r += 1
    for c in ws2[1]: c.font = Font(bold=True)
    for c, w in zip("ABCDEF", [20, 12, 16, 15, 11, 12]): ws2.column_dimensions[c].width = w
    wb.save(f"{OUT2}/04_Predaj_2026_Danubex.xlsx")

    # 05 vlakno
    eml(f"{OUT2}/05_Vlakno_reklamacia.eml", "RE: Reklamácia dodávky - objednávka 2026/4471", [
        ("Mgr. Pavol Krajčí <krajci@zshlboka.example.sk>", "objednavky@danubex.example.sk", "pondelok 3. 11. 2026, 8:05",
         "Dobrý deň,\nv piatok sme dostali dodávku k objednávke 2026/4471. Namiesto 40 balíkov papiera A4 80 g sme dostali 40 balíkov papiera A3. "
         "Papier A4 potrebujeme najneskôr tento týždeň, máme pred sebou polročné testy.\nZároveň prosím o vysvetlenie, prečo prišla dodávka o 2 dni neskôr, než bolo potvrdené.\n"
         "S pozdravom\nPavol Krajčí, zástupca riaditeľky, ZŠ Hlboká Nitra"),
        ("Lenka Bartošová <bartosova@danubex.example.sk>", "Mgr. Pavol Krajčí", "pondelok 3. 11. 2026, 10:41",
         "Dobrý deň, pán Krajčí,\nďakujem za informáciu a ospravedlňujem sa. Preverujem situáciu so skladom a do zajtra sa ozvem s riešením.\nS pozdravom\nLenka Bartošová, zákaznícky servis"),
        ("Peter Kollár <kollar@danubex.example.sk>", "Lenka Bartošová", "pondelok 3. 11. 2026, 14:20",
         "Lenka, potvrdzujem zámenu pri vychystávaní. A4 vieme naložiť na štvrtkový rozvoz, najneskôr piatok. Papier A3 si šofér vezme späť. "
         "Dopravu by som im nefakturoval. Meškanie minulý týždeň bolo kvôli poruche dodávky, len jeden deň, druhý deň bol sviatok."),
        ("Mgr. Pavol Krajčí <krajci@zshlboka.example.sk>", "Lenka Bartošová", "utorok 4. 11. 2026, 7:55",
         "Dobrý deň,\nzatiaľ som od Vás nedostal odpoveď. Ešte otázka: faktúra FA202604471 je vystavená na papier A4, ktorý sme nedostali. "
         "Budete posielať dobropis, alebo ju máme zaplatiť? Splatnosť je 10. 11. Ak by bola výmena do piatku problém, potrebujeme to vedieť dnes, zabezpečíme papier inde.\nPavol Krajčí"),
        ("Martin Hudec <hudec@danubex.example.sk>", "Lenka Bartošová", "utorok 4. 11. 2026, 8:30",
         "Lenka, súhlasím s výmenou do piatku a dopravou zdarma. K faktúre: dobropis zatiaľ nesľubujme, faktúra je na A4 a A4 im dodáme. "
         "Ak by chcel kompenzáciu, daj mi vedieť, poriešim. Prosím ozvi sa mu dnes dopoludnia.")])

    # 06 prepis
    D = doc("Prepis porady: Spustenie zimnej akcie pre školy", "Teams schôdza, štvrtok 30. 10. 2026, 10:00 - 10:32. Prepis vytvorený automaticky.")
    lines = [("00:00:12", "Martin Hudec", "Dobrý deň, začneme. Dnes potrebujeme dotiahnuť zimnú akciu pre školy. Simona, kde sme?"),
             ("00:00:31", "Simona Vargová", "Máme pripravený leták a zoznam 640 škôl. Navrhujem zľavu 8 % na hygienu a papier, spustiť od 17. novembra."),
             ("00:01:05", "Ing. Juraj Tóth", "Pri papieri je marža nízka, 8 % by sme tam nedávali. Na hygienu áno, na papier maximálne 4 %."),
             ("00:01:40", "Martin Hudec", "Dobre, to znie rozumne. Takže hygiena 8 %, papier 4 %. Platí."),
             ("00:02:02", "Simona Vargová", "Ok. A termín 17. novembra?"),
             ("00:02:10", "Peter Kollár", "Ja by som skôr počkal do decembra, v novembri máme inventúru a sklad bude preťažený. Čo tak 1. decembra?"),
             ("00:02:35", "Martin Hudec", "Hm, december je pre školy neskoro, rozpočty míňajú do polovice decembra. Možno 24. novembra? Pozriem si to s konateľkou."),
             ("00:03:01", "Lenka Bartošová", "Pre zákaznícky servis potrebujeme FAQ k akcii a jasné pravidlá, aké objednávky spadajú pod zľavu."),
             ("00:03:20", "Simona Vargová", "FAQ pripravím ja, do budúceho štvrtka. Lenka, pošleš mi otázky, ktoré sa najčastejšie opakujú?"),
             ("00:03:31", "Lenka Bartošová", "Pošlem do pondelka."),
             ("00:04:10", "Ing. Juraj Tóth", "Ešte potrebujeme odhad, koľko nás akcia bude stáť. Pripravím kalkuláciu dopadu na maržu, do stredy."),
             ("00:05:02", "Martin Hudec", "Výborne. A kto osloví obchodníkov, aby akciu spomínali pri návštevách?"),
             ("00:05:15", "Simona Vargová", "To by mal asi niekto z obchodu, nie?"),
             ("00:05:20", "Martin Hudec", "Dobre, pošlem to na pondelkovej porade."),
             ("00:06:40", "Peter Kollár", "Ešte jedna vec: ak bude akcia, potrebujem vedieť objemy aspoň dva týždne vopred, objednať tovar od dodávateľa."),
             ("00:07:02", "Martin Hudec", "Juraj, daj Petrovi odhad objemov spolu s kalkuláciou."),
             ("00:07:10", "Ing. Juraj Tóth", "Dobre."),
             ("00:29:50", "Simona Vargová", "A ešte, mám na leták použiť aj ekologické čistiace prostriedky? Je to novinka."),
             ("00:30:05", "Martin Hudec", "To nechajme na budúce, nemám teraz názor. Ďakujem všetkým, končíme.")]
    for t, s, x in lines:
        p = D.add_paragraph(); r = p.add_run(f"{t}  {s}"); r.bold = True; r.font.color.rgb = SLATE
        Pp(D, x)
    D.save(f"{OUT2}/06_Prepis_porady_Teams.docx")

    # 07 chat
    D = doc("Chat: Projekt B2B e-shop", "Export skupinového chatu v Teams, 27. 10. - 31. 10. 2026")
    msgs = [("pondelok 9:14", "Simona Vargová", "Ahojte, dodávateľ e-shopu posunul opravu prihlasovania. Nový návrh termínu nasadenia je 10. 11."),
            ("pondelok 9:30", "Martin Hudec", "10. 11. je zlé, v ten týždeň spúšťame akciu pre školy. Dá sa skôr?"),
            ("pondelok 11:02", "Rastislav Bielik", "Zákazníci mi to pripomínajú pri každej návšteve, prosím aspoň info, kedy to bude."),
            ("utorok 10:45", "Simona Vargová", "Dodávateľ vie nasadiť 6. 11. večer, potrebuje od nás test do 5. 11."),
            ("utorok 13:58", "Lenka Bartošová", "Test môžeme urobiť my zo servisu, máme testovacie účty."),
            ("utorok 14:12", "Simona Vargová", "Super. Potvrdzujem teda: test 5. 11. robí servis, nasadenie opravy 6. 11. večer. Dodávateľovi som to poslala."),
            ("streda 8:20", "Ing. Juraj Tóth", "Nezabudnite, že 6. 11. je uzávierka fakturácie, nech nám e-shop neposiela objednávky dvakrát ako minule."),
            ("streda 9:01", "Simona Vargová", "Dobrá pripomienka, preverím s dodávateľom."),
            ("štvrtok 15:33", "Martin Hudec", "Kto napíše zákazníkom info o oprave? Navrhujem krátky e-mail po nasadení."),
            ("štvrtok 15:40", "Simona Vargová", "Pripravím text, ale potrebujem, aby ho niekto z obchodu skontroloval. Tomáš, môžeš?"),
            ("piatok 8:05", "Tomáš Lukáč", "Jasné, pošli v pondelok."),
            ("piatok 10:12", "Simona Vargová", "Ešte otvorené: od dodávateľa nemáme odpoveď na tú duplicitnú fakturáciu. Ozvem sa v pondelok.")]
    for t, s, x in msgs:
        p = D.add_paragraph(); r = p.add_run(f"{s}, {t}"); r.bold = True; r.font.color.rgb = SLATE
        Pp(D, x)
    D.save(f"{OUT2}/07_Chat_projekt_eshop.docx")

    # 08 dopyt
    eml(f"{OUT2}/08_Dopyt_zakaznika.eml", "Dopyt: hygienické potreby na rok 2027", [
        ("Ing. Andrea Šimková <simkova@logistikasever.example.sk>", "hudec@danubex.example.sk", "pondelok 3. 11. 2026, 13:22",
         "Dobrý deň, pán Hudec,\nod januára 2027 hľadáme nového dodávateľa hygienických potrieb pre naše 2 sklady (Nitra a Šaľa, spolu 180 zamestnancov). "
         "Prosím o cenovú ponuku na štvrťročnú dodávku:\n- toaletný papier 3-vrstvový 8 ks: 300 balení\n- papierové utierky ZZ 4000 ks: 120 kartónov\n"
         "- tekuté mydlo 5 l: 60 ks\n- dezinfekcia na ruky 1 l: 80 ks\n- vrecia na odpad 120 l, 25 ks: 150 balení\n"
         "Dodanie potrebujeme vždy do 5. dňa v mesiaci, rozdelené na oba sklady. Zaujíma nás aj možnosť zľavy pri ročnej zmluve a splatnosť faktúr 30 dní.\n"
         "Ponuku prosím do 14. 11. 2026. Ak by to bolo možné, radi by sme ju prebrali osobne.\nS pozdravom\nAndrea Šimková, vedúca prevádzky, Logistika Sever s.r.o.")])

    # 09 cennik
    wb = Workbook(); ws = wb.active; ws.title = "Cenník"
    ws.append(["Kód", "Názov", "Kategória", "Jednotka", "Cena bez DPH €"])
    i = 0
    for cat, lst in prod.items():
        for p, cena, _ in lst:
            i += 1; ws.append([f"DX{1000 + i}", p, cat, "ks" if "balík" not in p else "balík", cena])
    for c in ws[1]: c.font = Font(bold=True)
    for c, w in zip("ABCDE", [10, 38, 22, 10, 15]): ws.column_dimensions[c].width = w
    tb = Table(displayName="Cennik", ref=f"A1:E{i + 1}"); tb.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True); ws.add_table(tb)
    z = wb.create_sheet("Zľavy")
    z.append(["Hodnota objednávky bez DPH od €", "Zľava", "Kto schvaľuje"])
    for row in [(0, 0, "-"), (1000, 0.03, "obchodník"), (3000, 0.05, "obchodník"), (6000, 0.08, "obchodný riaditeľ"), (10000, 0.10, "obchodný riaditeľ")]: z.append(list(row))
    z.append([]); z.append(["Ročná zmluva: dodatočne +2 % zľavy, schvaľuje konateľka."])
    for c in z[1]: c.font = Font(bold=True)
    z.column_dimensions["A"].width = 32; z.column_dimensions["C"].width = 20
    k = wb.create_sheet("Kalkulácia"); k["A1"] = "Kalkulácia ponuky - vyplňte s Copilotom"; k["A1"].font = Font(bold=True, size=13)
    wb.save(f"{OUT2}/09_Cennik_Danubex.xlsx")

c1(); c2(); print("podklady ok")
