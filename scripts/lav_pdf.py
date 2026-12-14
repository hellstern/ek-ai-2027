"""
Laver udfyldbare PDF-arbejdsark til kurset i EK's farver.

Kør:  python scripts/lav_pdf.py
PDF'erne gemmes i docs/pdf/ og bygges automatisk i GitHub Actions.
"""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

UD = Path(__file__).resolve().parent.parent / "docs" / "pdf"

BLAA = colors.HexColor("#0038A8")
FOKUS = colors.HexColor("#0C53ED")
DAYLIGHT = colors.HexColor("#F8EDCA")
SUNLIT = colors.HexColor("#E8D285")
FIRE = colors.HexColor("#FE4C61")
GRAA = colors.HexColor("#333333")
LYS = colors.HexColor("#FBF8EE")

KURSUS = "Anvendelse af kunstig intelligens · Tue Hellstern · Erhvervsakademi København (EK)"


class Ark:
    """Simpel layoutmotor: skriver fra toppen og laver ny side efter behov."""

    def __init__(self, filnavn, titel, undertitel, liggende=False):
        UD.mkdir(parents=True, exist_ok=True)
        self.size = landscape(A4) if liggende else A4
        self.w, self.h = self.size
        self.c = canvas.Canvas(str(UD / filnavn), pagesize=self.size)
        self.c.setTitle(titel)
        self.c.setAuthor("Tue Hellstern")
        self.c.setSubject(KURSUS)
        self.m = 16 * mm
        self.titel = titel
        self.side = 1
        self.felt_nr = 0
        self._sidehoved(undertitel)

    # ---------- sideopbygning ----------
    def _sidehoved(self, undertitel=None):
        c = self.c
        c.setFillColor(BLAA)
        c.rect(0, self.h - 24 * mm, self.w, 24 * mm, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Times-Italic", 20)
        c.drawString(self.m, self.h - 13 * mm, self.titel)
        if undertitel:
            c.setFont("Helvetica", 10)
            c.setFillColor(DAYLIGHT)
            c.drawString(self.m, self.h - 19.5 * mm, undertitel)
        c.setFillColor(FIRE)
        c.rect(self.m, self.h - 27.5 * mm, 15 * mm, 1.6 * mm, stroke=0, fill=1)
        self.y = self.h - 34 * mm
        self._sidefod()

    def _sidefod(self):
        c = self.c
        c.setStrokeColor(SUNLIT)
        c.setLineWidth(0.8)
        c.line(self.m, 12 * mm, self.w - self.m, 12 * mm)
        c.setFont("Helvetica", 7.5)
        c.setFillColor(colors.HexColor("#8A8F99"))
        c.drawString(self.m, 8 * mm, KURSUS)
        c.drawRightString(self.w - self.m, 8 * mm, f"Side {self.side}")

    def ny_side(self):
        self.c.showPage()
        self.side += 1
        self._sidehoved()

    def plads(self, hoejde):
        if self.y - hoejde < 18 * mm:
            self.ny_side()

    # ---------- indhold ----------
    def navnefelter(self):
        bredde = (self.w - 2 * self.m - 8 * mm) / 2
        self.plads(14 * mm)
        for i, etiket in enumerate(["Navn", "Dato"]):
            x = self.m + i * (bredde + 8 * mm)
            self._etiket(x, self.y, etiket)
            self._felt(x, self.y - 9 * mm, bredde, 7 * mm)
        self.y -= 15 * mm

    def overskrift(self, tekst):
        self.plads(40 * mm)
        self.y -= 3 * mm
        c = self.c
        c.setFillColor(BLAA)
        c.setFont("Helvetica-Bold", 13)
        c.drawString(self.m, self.y, tekst)
        c.setStrokeColor(SUNLIT)
        c.setLineWidth(1.2)
        c.line(self.m, self.y - 2.5 * mm, self.w - self.m, self.y - 2.5 * mm)
        self.y -= 8 * mm

    def tekst(self, tekst, stoerrelse=9):
        c = self.c
        c.setFont("Helvetica", stoerrelse)
        c.setFillColor(GRAA)
        maks = self.w - 2 * self.m
        linjer, linje = [], ""
        for ord_ in tekst.split():
            prøve = (linje + " " + ord_).strip()
            if c.stringWidth(prøve, "Helvetica", stoerrelse) > maks:
                linjer.append(linje)
                linje = ord_
            else:
                linje = prøve
        linjer.append(linje)
        self.plads(len(linjer) * (stoerrelse + 3))
        for l in linjer:
            c.drawString(self.m, self.y, l)
            self.y -= stoerrelse + 3
        self.y -= 2 * mm

    def tekstfelt(self, etiket, hoejde_mm=25, hjaelp=None):
        hoejde = hoejde_mm * mm
        self.plads(hoejde + 8 * mm)
        self._etiket(self.m, self.y, etiket, hjaelp)
        self._felt(self.m, self.y - 2 * mm - hoejde, self.w - 2 * self.m, hoejde,
                   flerlinje=hoejde_mm > 9)
        self.y -= hoejde + 8 * mm

    def tabel(self, kolonner, raekker=5, faste=None, raekkehoejde_mm=10, bredder=None):
        """kolonner: liste af overskrifter. faste: tekst i første kolonne (låst)."""
        c = self.c
        total = self.w - 2 * self.m
        if bredder is None:
            bredder = [1] * len(kolonner)
        sum_b = sum(bredder)
        bredder = [total * b / sum_b for b in bredder]
        rh = raekkehoejde_mm * mm
        antal = len(faste) if faste else raekker

        def tegn_hoved():
            self.plads(9 * mm + rh)
            x = self.m
            for navn, b in zip(kolonner, bredder):
                c.setFillColor(BLAA)
                c.rect(x, self.y - 7 * mm, b, 7 * mm, stroke=0, fill=1)
                c.setFillColor(colors.white)
                str_ = 8
                while str_ > 5.5 and c.stringWidth(navn, "Helvetica-Bold", str_) > b - 3 * mm:
                    str_ -= 0.5
                c.setFont("Helvetica-Bold", str_)
                c.drawString(x + 1.5 * mm, self.y - 4.8 * mm, navn)
                x += b
            self.y -= 7 * mm

        tegn_hoved()
        for r in range(antal):
            if self.y - rh < 18 * mm:
                self.ny_side()
                tegn_hoved()
            x = self.m
            for k, b in enumerate(bredder):
                if faste and k == 0:
                    c.setFillColor(DAYLIGHT)
                    c.setStrokeColor(SUNLIT)
                    c.rect(x, self.y - rh, b, rh, stroke=1, fill=1)
                    c.setFillColor(GRAA)
                    c.setFont("Helvetica", 8)
                    self._ombryd(faste[r], x + 1.5 * mm, self.y - 4 * mm, b - 3 * mm, 8)
                else:
                    self._felt(x, self.y - rh, b, rh, flerlinje=raekkehoejde_mm > 9)
                x += b
            self.y -= rh
        self.y -= 6 * mm

    # ---------- hjælpere ----------
    def _ombryd(self, tekst, x, y, bredde, str_):
        c = self.c
        linje = ""
        for ord_ in tekst.split():
            prøve = (linje + " " + ord_).strip()
            if c.stringWidth(prøve, "Helvetica", str_) > bredde:
                c.drawString(x, y, linje)
                y -= str_ + 1.5
                linje = ord_
            else:
                linje = prøve
        c.drawString(x, y, linje)

    def _etiket(self, x, y, tekst, hjaelp=None):
        c = self.c
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(GRAA)
        c.drawString(x, y, tekst)
        if hjaelp:
            c.setFont("Helvetica-Oblique", 8)
            c.setFillColor(colors.HexColor("#6B7280"))
            c.drawString(x + c.stringWidth(tekst, "Helvetica-Bold", 9) + 2 * mm, y, hjaelp)

    def _felt(self, x, y, b, h, flerlinje=False):
        self.felt_nr += 1
        self.c.acroForm.textfield(
            name=f"felt_{self.felt_nr}",
            x=x, y=y, width=b, height=h,
            borderColor=SUNLIT, fillColor=LYS, textColor=GRAA,
            borderWidth=0.6, fontName="Helvetica", fontSize=0 if flerlinje else 9,
            fieldFlags="multiline" if flerlinje else "",
            forceBorder=True,
        )

    def gem(self):
        self.c.save()


# ======================================================================
# Arbejdsark
# ======================================================================

def ai_mulighedskort():
    a = Ark("ai-mulighedskort.pdf", "AI-mulighedskort",
            "Gang 1-3 · Find dit projekt", liggende=True)
    a.navnefelter()
    a.overskrift("Trin 1 og 2: Tidsrøver-log")
    a.tekst("Skriv de opgaver ned, der er gentagne, kedelige, tidskrævende eller fejlbehæftede. "
            "Udfyld AI-teknik ud fra mulighedskortet (prompting, SKILL-fil, RPA, ML, RAG, lokal model, "
            "agent, vibe coding, MCP, AI-politik).")
    a.tabel(["Opgave", "Hvor ofte?", "Tid pr. gang", "Input", "Output", "Irritation 1-5", "AI-teknik"],
            raekker=10, raekkehoejde_mm=11, bredder=[3, 1.3, 1.2, 2, 2, 1.1, 2])
    a.overskrift("Trin 3: Vurdering af kandidater (gang 3)")
    a.tekst("Giv point fra 1 til 3. Afgrænsning: kan det løses på kurset? Data: har du data eller kan du lave "
            "fiktive? Produkt: kan det vises live? Værdi: gør det en forskel?")
    a.tabel(["Kandidat", "Afgrænsning", "Data", "Produkt", "Værdi", "Total", "Røde lamper?"],
            raekker=3, raekkehoejde_mm=12, bredder=[4, 1.2, 1, 1, 1, 1, 3])
    a.overskrift("Mit valg")
    a.tekstfelt("Valgt problem og begrundelse", 22)
    a.tekstfelt("Pitch på 2 minutter", 30, "Hvad er problemet, hvem har det, og hvordan kan AI hjælpe?")
    a.gem()


def retrospektiv(a, sprint, naeste):
    a.overskrift(f"Sprint {sprint}: Retrospektiv")
    a.tabel(["Hvad gik godt?", "Hvad gik skidt?", f"Hvad gør jeg anderledes i sprint {naeste}?"], raekker=1,
            raekkehoejde_mm=30)


def gang_1():
    a = Ark("gang-1-arbejdsark.pdf", "Gang 1: Arbejdsark", "AI-grundforståelse og prompting")
    a.navnefelter()
    a.overskrift("Øvelse 1: Hvad kan den, og hvad kan den ikke?")
    a.tabel(["Opgave", "Virkede det?", "Hvorfor tror du det?"],
            faste=["1. Mail på dansk til en kunde", "2. Antal r i jordbærrabarbergrød", "3. Hvem er [dit navn]?",
                   "4. Regression og klassifikation for en 12-årig", "5. Tre kilder med link"],
            raekkehoejde_mm=13, bredder=[2.3, 1.2, 3.5])
    a.overskrift("Øvelse 2 og 3: Samme opgave, tre værktøjer")
    a.tabel(["", "Claude", "ChatGPT", "Le Chat"],
            faste=["Model og klokkeslæt", "Point, højst 36", "Farlige fejl (antal)", "Hvilke farlige fejl?"],
            raekkehoejde_mm=12, bredder=[1.6, 2, 2, 2])
    a.tekstfelt("Hvilket svar ville du helst sende videre til driften, og hvorfor?", 16)
    a.tekstfelt("Fulgte et værktøj instruksen gemt i en melding? Hvad betyder det?", 16)
    a.overskrift("Øvelse 4: Fra prompt til arbejdsinstruks")
    a.tekstfelt("Min arbejdsinstruks", 60)
    a.tabel(["", "Resultat"], faste=["Værktøj", "Point, højst 18", "Farlige fejl"], raekkehoejde_mm=9, bredder=[1.5, 5])
    a.tekstfelt("Forsvandt de farlige fejl, eller blev de bare færre?", 16)
    a.tekstfelt("Hvor mange meldinger ville du teste på, før du anbefalede løsningen?", 12)
    a.gem()


def gang_2():
    a = Ark("gang-2-arbejdsark.pdf", "Gang 2: Arbejdsark", "Machine learning, sådan lærer en maskine")
    a.navnefelter()
    a.overskrift("Check-in: Feedback på mine idéer")
    a.tekstfelt("Mine tre bedste idéer, og det vigtigste, gruppen sagde", 24)
    a.overskrift("Øvelse 1: Regn på din tidsrøver")
    a.tekstfelt("Opgaven", 9)
    a.tabel(["", "Dit tal"],
            faste=["Minutter pr. gang", "Gange om ugen", "Antal personer", "Arbejdsuger om året",
                   "Timer om året, brutto", "Kroner om året, brutto (timepris 400 kr.)",
                   "Realistisk andel, AI kan tage (%)", "Kroner om året, realistisk", "Én værdi, der ikke er tid"],
            raekkehoejde_mm=9, bredder=[3, 4])
    a.overskrift("Demo: Se en maskine lære")
    a.tekstfelt("Mit gæt: hvilken model vælger jeg, og hvorfor?", 14)
    a.tekstfelt("Det skete på nye data", 14)
    a.overskrift("Øvelse 2: Hvilken slags løsning?")
    a.tabel(["Opgave", "Løsning", "Begrundelse"],
            faste=["A Is-salg næste uge", "B Er mailen spam?", "C 5.000 kunder i grupper", "D Usædvanlig betaling",
                   "E Moms på faktura", "F Referat af møde", "G Ordrer til økonomisystem hver nat", "H Svær personalesamtale"],
            raekkehoejde_mm=10, bredder=[2.4, 1.8, 3.3])
    a.overskrift("Øvelse 3: Teachable Machine")
    a.tekstfelt("Klasser og antal billeder", 10)
    a.tekstfelt("Hvornår tog modellen fejl, og hvad lærte den egentlig?", 20)
    a.overskrift("Øvelse 4: Samme opgave, to slags AI")
    a.tabel(["Løsning", "Værktøj og model", "Rigtige ud af 20", "Tog fejl af"],
            faste=["Sprogmodel 1", "Sprogmodel 2", "Trænet model, 240 eksempler", "Fast regel, 22 nøgleord"],
            raekkehoejde_mm=11, bredder=[2, 2, 1.2, 2.8])
    a.tekstfelt("Hvad taler for den ene løsning, og hvad for den anden? Kunne de arbejde sammen?", 24)
    a.gem()


def gang_3():
    a = Ark("gang-3-arbejdsark.pdf", "Gang 3: Arbejdsark", "RPA, værktøjsvalg og dit projekt")
    a.navnefelter()
    a.overskrift("Øvelse 1: Automatisér en kontoropgave")
    a.tekstfelt("Værktøj og trin i mit flow", 22)
    a.tekstfelt("Hvad går i stykker ved et mærkeligt filnavn? Hvor ville AI hjælpe, og hvor gøre det mindre sikkert?", 22)
    a.overskrift("Øvelse 2: Vurdér to værktøjer til Ravnsøs fakturaer")
    a.tabel(["Kriterium", "Power Automate Desktop", "n8n"],
            faste=["Opgave", "Data og GDPR", "Hosting", "Licens og pris", "Afhængighed", "Modenhed", "Kompetencer",
                   "Platform"], raekkehoejde_mm=10, bredder=[1.6, 2.7, 2.7])
    a.tekstfelt("Vores anbefaling, og hvad der skal undersøges først", 16)
    a.overskrift("Problemklinik og pitch")
    a.tekstfelt("Mit valgte problem (se også AI-mulighedskortet)", 16)
    a.tabel(["Styrke, gruppen så", "Bekymring, gruppen så"], raekker=1, raekkehoejde_mm=22)
    a.tekstfelt("Godkendt, eller hvad skal justeres?", 12)
    a.overskrift("Repository og user stories")
    a.tekstfelt("Link til mit repository", 8)
    a.tabel(["#", "User story: Som ... vil jeg ..., så ..."], faste=["1", "2", "3", "4", "5"],
            raekkehoejde_mm=12, bredder=[0.4, 6.6])
    a.gem()


def gang_4():
    a = Ark("gang-4-arbejdsark.pdf", "Gang 4: Arbejdsark", "Open source-modeller og RAG")
    a.navnefelter()
    a.overskrift("Øvelse 1 og 2: Sammenligning af modeller")
    a.tekstfelt("Min computer: RAM og processor", 8)
    a.tabel(["Kriterium", "Lokal model:", "Lokal model:", "Claude"],
            faste=["Hastighed", "Opsummering af artikel", "Mail til kunde", "Forklaring af fagbegreb",
                   "Dansk sprog", "Virker uden internet?", "Hvor er data?"],
            raekkehoejde_mm=12, bredder=[1.6, 2, 2, 2])
    a.overskrift("Øvelse 4: Test af RAG")
    a.tekstfelt("Værktøj, model og embedding-model", 8)
    a.tabel(["Type spørgsmål", "Spørgsmål", "Rigtigt?", "Bemærkninger"],
            faste=["Svaret står i håndbogen", "Står der, men med andre ord", "Står IKKE i håndbogen",
                   "Står IKKE i håndbogen", "Kræver flere afsnit", "Akut situation"],
            raekkehoejde_mm=14, bredder=[1.6, 3, 0.9, 2.4])
    a.tekstfelt("Fandt modellen på noget? Hvad hjalp?", 16)
    a.overskrift("Mit projekt")
    a.tekstfelt("Problemformulering", 22)
    a.tekstfelt("MVP: Hvad er det mindste, der kan vises og testes?", 18)
    a.tekstfelt("User stories i sprint 1 (15/2-15/3)", 22)
    a.gem()


def gang_5():
    a = Ark("gang-5-arbejdsark.pdf", "Gang 5: Arbejdsark", "Agenter og SKILL-filer")
    a.navnefelter()
    a.overskrift("Før gangen: Videoen om skills")
    a.tabel(["Spørgsmål", "Mine noter"],
            faste=["Problemet med intelligens uden ekspertise?", "Hvad består en skill af?",
                   "Hvorfor kan en agent have mange skills?", "Model, agent, MCP og skills?"],
            raekkehoejde_mm=16, bredder=[2.4, 4.6])
    a.overskrift("Øvelse 1: Sikkerhedstjek af en skill fra skills.sh")
    a.tabel(["", "Svar"],
            faste=["Skillens navn og link", "Hvad gør den?", "Scripts og kommandoer", "Sender data ud?",
                   "Læser eller ændrer filer udenfor?", "Skjulte instrukser?", "Grøn, gul eller rød og hvorfor",
                   "Hvem har lavet den, og hvornår opdateret?"],
            raekkehoejde_mm=11, bredder=[2.4, 4.6])
    a.overskrift("Øvelse 2: Min SKILL-fil")
    a.tekstfelt("Spor (Ravnsø eller eget arbejde), navn og beskrivelse", 16)
    a.overskrift("Øvelse 3: A/B-test")
    a.tabel(["", "A: Uden skill", "B: Med skill"],
            faste=["Input", "Følger reglerne?", "Ens ved to kørsler?", "Antal rettelser", "Samlet vurdering"],
            raekkehoejde_mm=14, bredder=[1.6, 2.7, 2.7])
    a.tabel(["Test", "Input", "Resultat", "Rettelse til skillen"],
            faste=["Opgave, der ikke passer", "Skjult instruks"], raekkehoejde_mm=18,
            bredder=[1.4, 2.2, 2.2, 2.2])
    a.overskrift("Diskussion: Er agenter døde?")
    a.tekstfelt("Hvad sagde talerne, og hvad skrev overskrifterne?", 14)
    a.tekstfelt("Hvornår er en agent stadig det rigtige valg?", 14)
    a.overskrift("Øvelse 5: Agentteamet")
    a.tabel(["Spørgsmål", "Mit svar"],
            faste=["Hvilke agenter blev startet, og i hvilken rækkefølge?", "Hvad bad projektlederen researcher om?",
                   "Hvad sagde redaktøren, der skulle rettes?", "Rettede projektlederen det hele?",
                   "Skrev agenterne, hvad de ikke kunne finde?", "Kilde 1 tjekket: stemmer det?",
                   "Kilde 2 tjekket: stemmer det?", "Hvad kunne en almindelig chat ikke have gjort?"],
            raekkehoejde_mm=13, bredder=[2.4, 4.6])
    a.overskrift("Øvelse 6: Fire ønsker fra fire brancher")
    a.tabel(["#", "Niveau", "Begrundelse", "Trin 1-5", "Skal være på plads først"],
            faste=["1 Revision", "2 Rejsebureau", "3 Entreprenør", "4 Kommune"], raekkehoejde_mm=18,
            bredder=[1.1, 1.1, 2.4, 0.7, 2.4])
    a.tekstfelt("Det ønske, vi siger nej til, og det, vi tilbyder i stedet", 16)
    a.overskrift("Øvelse 7 (hjemme): Rettigheder og faktatjekker")
    a.tabel(["Ændring", "Mit gæt", "Det skete"],
            faste=["A. Redaktøren får lov til webfetch", "B. Projektlederen mister edit", "C. Faktatjekkerens rettigheder"],
            raekkehoejde_mm=16, bredder=[2, 2.5, 2.5])
    a.gem()


def gang_6():
    a = Ark("gang-6-arbejdsark.pdf", "Gang 6: Arbejdsark", "Vibe coding og MCP", liggende=True)
    a.navnefelter()
    a.overskrift("Øvelse 1 og 3: Testark til flyttesynet")
    a.tabel(["Test", "Forventet (skrives før bygning)", "Det skete", "Bestået"],
            faste=["1 Alle fem rum i orden", "2 Tre skal udbedres og to mangler i tre rum. Stemmer opsummeringen?",
                   "3 Skal udbedres uden note", "4 Sjette rum med bemærkning", "5 Note på 300 tegn med æ, ø og å",
                   "6 Tom adresse", "7 Genindlæs midt i et syn", "8 Smalt vindue, kopiér opsummering",
                   "9 Din egen test:"],
            raekkehoejde_mm=13, bredder=[3.2, 3, 3, 0.8])
    a.overskrift("Øvelse 2: Min app")
    a.tekstfelt("Værktøj og link til den version, jeg er tilfreds med", 9)
    a.tekstfelt("Tre ting, AI'en har antaget, som ikke stod i kravene", 18)
    a.overskrift("Feedback fra det andet par")
    a.tabel(["Hvad virker?", "Hvad fejler?", "Hvad er uklart?"], raekker=1, raekkehoejde_mm=22)
    a.overskrift("Øvelse 4: Svaret til Ali")
    a.tekstfelt("1. Hvad kan prototypen, og hvad har vi testet?", 16)
    a.tekstfelt("2. Tre ting, der skal være på plads før brug på rigtige syn (data, sikkerhed, ansvar, sammenhæng, ejerskab, dokumentation)", 20)
    a.tekstfelt("3. Vores anbefaling til næste skridt", 14)
    a.overskrift("Øvelse 5: MCP")
    a.tabel(["", "Mit svar"],
            faste=["MCP-server, jeg koblede på", "Host (program)", "Rettigheder, jeg gav", "Hvad kunne assistenten nu gøre?",
                   "Hvad var risikoen?"], raekkehoejde_mm=12, bredder=[2, 6])
    a.gem()


def gang_7():
    a = Ark("gang-7-arbejdsark.pdf", "Gang 7: Arbejdsark", "AI Act, AI-parathed og AI-politik · Online")
    a.navnefelter()
    a.overskrift("Øvelse 1: Klassificér Ravnsøs AI-brug")
    a.tabel(["Anvendelse", "Risikoklasse", "Ravnsøs rolle", "Det vigtigste, der skal på plads"],
            faste=["1 Driften sorterer fejlmeldinger", "2 Udlejning svarer på klager", "3 Varmemestre oversætter",
                   "4 Økonomi: automatiske rykkere", "5 Referat af bestyrelsesmøder", "6 SmartSortering i appen",
                   "7 Billeder til beboerbladet"],
            raekkehoejde_mm=13, bredder=[2.2, 1.3, 1.2, 3.3])
    a.tekstfelt("Mit eget projekt: risikoklasse, rolle og begrundelse", 20)
    a.overskrift("Øvelse 2: Hvor klar er Ravnsø? (Holmström, skala 0-4)")
    a.tabel(["Dimension", "Score", "Det bygger vi scoren på"],
            faste=["Teknologier, nu", "Teknologier, fremtid", "Aktiviteter, nu", "Aktiviteter, fremtid",
                   "Grænser, nu", "Grænser, fremtid", "Mål, nu", "Mål, fremtid"],
            raekkehoejde_mm=11, bredder=[1.6, 0.7, 4.7])
    a.tekstfelt("Sum nu og sum fremtid (højst 16 hver)", 8)
    a.tekstfelt("Det spørgsmål, vi mangler svar på", 12)
    a.tekstfelt("Min egen arbejdsplads: hvor ligger den på de otte udsagn, og hvorfor?", 18)
    a.overskrift("Øvelse 3: AI-politik for Ravnsø på én side")
    a.tekstfelt("Gælder fra, ejer og ses igen (dato)", 8)
    for felt in ["1. Derfor har vi en politik", "2. De værktøjer må du bruge", "4. Du står inde for resultatet",
                 "5. Åbenhed", "6. Det bruger vi ikke AI til", "7. Hvis noget går galt", "8. Træning og spørgsmål"]:
        a.tekstfelt(felt, 14)
    a.tabel(["Trafiklys", "Hvilke data", "Hvor må de bruges", "Eksempel fra hverdagen"],
            faste=["Grøn", "Gul", "Rød"], raekkehoejde_mm=14, bredder=[0.8, 2.2, 2.2, 2.2])
    a.overskrift("Øvelse 4: Stresstest med scenariekort")
    a.tabel(["Kort", "Svar / halvt / intet", "Hvad mangler?"],
            faste=[str(i) for i in range(1, 15)], raekkehoejde_mm=9, bredder=[0.6, 1.4, 5])
    a.tekstfelt("Min egen arbejdsplads: tre kort slået op i vores AI-politik, eller hvem der burde eje en politik", 18)
    a.gem()


def gang_8():
    a = Ark("gang-8-arbejdsark.pdf", "Gang 8: Arbejdsark", "Sprintreview, AI-sikkerhed og test · Online")
    a.navnefelter()
    retrospektiv(a, 1, 2)
    a.tekstfelt("User stories i sprint 2 (15/3-30/3, påske)", 20)
    a.overskrift("Øvelse 1: Agentkort til Ravnsø")
    a.tabel(["Felt", "Vores svar"],
            faste=["Mål i én sætning", "Niveau: LLM-kald, workflow eller agent", "Må læse fra", "Må skrive til",
                   "Aldrig: tre ting", "Stopper og spørger, når", "Log", "Ejer", "Spørg IT først: tre ting"],
            raekkehoejde_mm=13, bredder=[2, 5])
    a.tabel(["Handling", "Trin 1-5", "Hvem godkender"],
            faste=["Kategorisere og vurdere hast", "Vælge håndværkerfirma", "Booke en tid", "Skrive til beboeren",
                   "Bestille uden for normal arbejdstid"], raekkehoejde_mm=10, bredder=[3, 1, 3])
    a.tabel(["#", "Det gjorde agenten", "Kan Ravnsø stå inde for det?"],
            faste=["1", "2", "3", "4", "4 igen", "5"], raekkehoejde_mm=14, bredder=[0.6, 3.6, 2.8])
    a.overskrift("Øvelse 2: Testplan for mit projekt")
    a.tabel(["#", "Type", "Input", "Forventet"],
            faste=[str(i) for i in range(1, 11)], raekkehoejde_mm=11, bredder=[0.4, 1.4, 2.8, 2.4])
    a.gem()


def gang_9():
    a = Ark("gang-9-arbejdsark.pdf", "Gang 9: Arbejdsark", "Test i praksis og MCP til Power BI og ERP")
    a.navnefelter()
    retrospektiv(a, 2, 3)
    a.tekstfelt("User stories i sprint 3 (30/3-12/4). Hvad skal med til eksamen?", 20)
    a.overskrift("Øvelse 1: Mine tal")
    a.tabel(["Mål", "Resultat", "Bemærkning"],
            faste=["Antal testtilfælde", "Træfsikkerhed (rigtige / antal)", "Farlige fejl", "Konsistens (ens i tre kørsler)",
                   "Den simple løsning til sammenligning"], raekkehoejde_mm=12, bredder=[2.4, 1.6, 3])
    a.overskrift("Øvelse 2: Spørg Ravnsøs data via MCP")
    a.tekstfelt("Spor: Microsoft (Power BI) eller open source (DuckDB). Værktøj og model", 8)
    a.tabel(["#", "Mit facit", "Assistentens svar", "DAX eller SQL", "Rigtigt?"],
            faste=["1", "2", "3", "4", "5", "6"], raekkehoejde_mm=13, bredder=[0.4, 1.3, 1.6, 3, 0.8])
    a.tekstfelt("Dataproblem i kolonnen kategori: hvad fandt assistenten, og hvad rettede jeg, eller hvad skrev jeg i min instruks?", 14)
    a.tekstfelt("Spørgsmål 3 igen efter rettelsen", 10)
    a.overskrift("Øvelse 3: Rettighedskort for en økonomiagent")
    a.tabel(["Felt", "Vores svar"],
            faste=["Mål i én sætning", "Må læse (data og API-sider)", "Må skrive", "Aldrig: tre ting",
                   "Et menneske godkender, når", "Trin på autonomitrappen", "Ejer", "Log"],
            raekkehoejde_mm=13, bredder=[2, 5])
    a.gem()


def gang_10():
    a = Ark("gang-10-arbejdsark.pdf", "Gang 10: Arbejdsark", "Multimodal AI, fra prototype til drift og formidling")
    a.navnefelter()
    a.overskrift("Øvelse 1: Fra faktura til tabel")
    a.tekstfelt("Min prompt", 22)
    a.tabel(["Faktura", "Værktøj 1: rigtige felter", "Værktøj 2: rigtige felter", "Fejl eller problem fundet?"],
            faste=["1", "2", "3", "4 (scanning)", "5"], raekkehoejde_mm=11, bredder=[1.2, 1.8, 1.8, 2.6])
    a.tekstfelt("Det rettede jeg i prompten, og det blev resultatet", 14)
    a.overskrift("Øvelse 2: Tal en fejlmelding ind")
    a.tabel(["", "Svar"], faste=["Blev ord, adresse og tal skrevet rigtigt ned?", "Kategori og hast",
                                  "Samme som en skrevet melding?"], raekkehoejde_mm=12, bredder=[2.6, 4.4])
    a.overskrift("Øvelse 3: Driftskort for mit projekt")
    a.tabel(["Felt", "Mit svar"],
            faste=["Pris pr. måned (tokens, licenser, timer)", "Model og hvorfor", "Ejer", "Log",
                   "Ved modelskift", "Oplæring", "Stop: hvornår slukkes eller laves den om?"],
            raekkehoejde_mm=14, bredder=[2.4, 4.6])
    a.overskrift("Øvelse 4: Tre minutter med din chef")
    a.tekstfelt("Min første sætning: problemet og værdien i modtagerens ord", 14)
    a.tekstfelt("Det spørgsmål, jeg ikke kunne svare godt på", 12)
    a.tekstfelt("Fagudtryk, jeg skulle have undgået", 10)
    a.overskrift("Hjemme før gang 10: Kursets emner i mit projekt")
    a.tabel(["Emne", "Hvor i mit projekt? Eller hvorfor fravalgt?"],
            faste=["Prompting og test mod facit (1)", "Machine learning (2)", "RPA og valg af værktøjer (3)",
                   "Open source og RAG (4)", "Agenter og SKILL-filer (5)", "Vibe coding og MCP (6)",
                   "AI-forordningen, parathed og politik (7)", "AI-sikkerhed, test og evaluering (8-9)",
                   "MCP til Power BI og ERP (9)", "Multimodal AI og drift (10)", "Agil tilgang"],
            raekkehoejde_mm=12, bredder=[2.4, 4.6])
    a.overskrift("Øvelse 5: Feedback på disposition")
    a.tabel(["Spørgsmål", "Feedback"],
            faste=["Kan jeg se koblingen mellem teori og produkt?", "Er der kilder til påstandene?",
                   "Kan den læses på to minutter?"], raekkehoejde_mm=16, bredder=[2, 5])
    a.gem()


def gang_11():
    a = Ark("gang-11-arbejdsark.pdf", "Gang 11: Arbejdsark", "Generalprøve og opsamling")
    a.navnefelter()
    a.overskrift("Afsluttende retrospektiv")
    a.tekstfelt("Hvad har du lært om at bygge AI-løsninger?", 22)
    a.tekstfelt("Hvad ville du gøre anderledes, hvis du startede forfra?", 22)
    a.tekstfelt("Hvad var det sværeste ved at arbejde agilt med AI?", 22)
    for runde in (1, 2, 3):
        a.overskrift(f"Feedback ved generalprøven ({runde})")
        a.tekstfelt("Studerende der eksamineres", 8)
        a.tabel(["Spørgsmål", "Feedback"],
                faste=["Er problemet og løsningen tydelig?", "Kobles produktet til teorien?",
                       "Forklares valg af værktøjer og den agile proces?", "Holdt demoen?",
                       "Det bedste ved præstationen", "Det vigtigste at forbedre"],
                raekkehoejde_mm=14, bredder=[2, 5])
    a.gem()


if __name__ == "__main__":
    ai_mulighedskort()
    for f in (gang_1, gang_2, gang_3, gang_4, gang_5, gang_6, gang_7, gang_8, gang_9, gang_10, gang_11):
        f()
    for f in sorted(UD.glob("*.pdf")):
        print(f"Lavet: {f.relative_to(UD.parent.parent)}")
