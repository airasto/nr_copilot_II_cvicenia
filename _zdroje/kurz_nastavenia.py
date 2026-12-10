# -*- coding: utf-8 -*-
COURSE = "Microsoft 365 Copilot v MS Office a v Teams"
SLUG = "Copilot_II"
FN = {"00_Danubex_profil_firmy.docx": "Profil firmy Danubex",
      "01_Smernica_pracovne_cesty_NAVRH.docx": "Smernica o pracovných cestách (návrh)",
      "02_Podklady_prirucka_obchodnika.docx": "Podklady k príručke obchodníka",
      "03_Vyrocna_sprava_2025_Danubex.docx": "Výročná správa 2025",
      "04_Predaj_2026_Danubex.xlsx": "Predaj 2026 (Excel)",
      "05_Vlakno_reklamacia.eml": "E-mailové vlákno: reklamácia (.eml)",
      "05_Vlakno_reklamacia.docx": "E-mailové vlákno: reklamácia (Word)",
      "06_Prepis_porady_Teams.docx": "Prepis porady z Teams",
      "07_Chat_projekt_eshop.docx": "Chat projektového tímu",
      "08_Dopyt_zakaznika.eml": "Dopyt zákazníka (.eml)",
      "08_Dopyt_zakaznika.docx": "Dopyt zákazníka (Word)",
      "09_Cennik_Danubex.xlsx": "Cenník Danubex (Excel)"}
WEB_SUB = "Cvičenia, prompty a podklady ku kurzu · fiktívna firma Danubex s.r.o. · lektor Ing. Rastislav Kozlík"
WEB_BTNS = [("Stiahnuť všetky podklady (ZIP)", "podklady_Copilot_II.zip"),
            ("Knižnica promptov (Word)", "subory/Kniznica_promptov_Copilot_II.docx")]
WEB_RULE = ("Na kurze pracujeme s fiktívnou firmou Danubex s.r.o. Podklady nahrajte do svojho OneDrivu. "
            "Do Copilota nevkladajte osobné údaje ani dôverné informácie, ktoré na úlohu nepotrebujete, a výstupy pred použitím vždy skontrolujte.")
WEB_EXTRA = ('<div class="req"><b>Čo potrebujete</b><ul>'
             '<li>Pracovný účet s licenciou <b>Microsoft 365 Copilot</b> (označenie Premium). Dostupnosť funkcií sa môže líšiť podľa nastavení vašej firmy.</li>'
             '<li>Podklady si stiahnite (ZIP), rozbaľte a nahrajte do OneDrivu do priečinka <b>Kurz Copilot</b>. Copilot v Exceli a PowerPointe pracuje so súbormi uloženými v cloude.</li>'
             '<li>Bez licencie robte cvičenia cez Copilot Chat na <b>m365.cloud.microsoft/chat</b> a agentov Word, Excel a PowerPoint. Pri cvičeniach je uvedený náhradný postup.</li></ul></div>')
# skrátené kroky pre snímky s dvoma cvičeniami (plné znenie je na stránke s cvičeniami)
SHORT = {
 "7.2": ["Otvorte chat v Teams alebo súbor s chatom.", "Nechajte si zhrnúť posledný týždeň.", "Nájdite, kto potvrdil termín e-shopu."],
 "7.3": ["Vyberte si stretnutie z kalendára.", "V prompte ho označte cez „/“.", "Vypýtajte si 3 otázky na stretnutie."],
}
