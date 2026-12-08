"""Archè · Palestine. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_ir import ME

D8 = ("8 décembre 2026", "8 December 2026")

PS = {
    "name": ("Palestine", "Palestine"),
    "date": D8,
    "region": ME,
    "desc": ("La vie politique palestinienne en clair : l'Autorité palestinienne de Mahmoud Abbas, le Fatah et le Hamas, Gaza après le cessez-le-feu, le Conseil de la paix, les élections promises pour 2027 et les enjeux. Archè, une création Nova Civic.",
             "Palestinian politics explained: Mahmoud Abbas's Palestinian Authority, Fatah and Hamas, Gaza after the ceasefire, the Board of Peace, the elections promised for 2027 and the issues. Archè, a Nova Civic creation."),
    "flag": ["#000000", "#ffffff", "#007a3d"],
    "lead": ("L'État de Palestine, reconnu par une large majorité des pays du monde, n'exerce qu'un pouvoir limité. En Cisjordanie, l'Autorité palestinienne de Mahmoud Abbas administre une partie du territoire, sous occupation israélienne. À Gaza, ravagée par deux ans de guerre, un cessez-le-feu tient depuis octobre 2025 : un comité technocratique doit prendre le relais du Hamas, sous la supervision d'un « Conseil de la paix » international. Mahmoud Abbas a promis des élections générales pour septembre 2027.",
             "The State of Palestine, recognised by a large majority of the world's countries, exercises only limited power. In the West Bank, Mahmoud Abbas's Palestinian Authority runs part of the territory, under Israeli occupation. In Gaza, devastated by two years of war, a ceasefire has held since October 2025: a technocratic committee is to take over from Hamas, under the oversight of an international \"Board of Peace\". Mahmoud Abbas has promised general elections for September 2027."),
    "facts": [
        (("Statut", "Status"), ("État observateur à l'ONU", "UN observer state"), ("Reconnu par plus de 150 pays", "Recognised by over 150 countries")),
        (("Président", "President"), ("Mahmoud Abbas (Fatah)", "Mahmoud Abbas (Fatah)"), ("Élu en 2005", "Elected in 2005")),
        (("Premier ministre", "Prime Minister"), ("Mohammad Mustafa", "Mohammad Mustafa"), ("Depuis mars 2024", "Since March 2024")),
        (("Vice-président", "Vice President"), ("Hussein al-Cheikh", "Hussein al-Sheikh"), ("Nommé en avril 2025", "Appointed in April 2025")),
        (("Prochaines élections", "Next elections"), ("11 septembre 2027", "11 September 2027"), ("Présidentielle et législatives", "Presidential and legislative")),
        (("Territoires", "Territories"), ("Cisjordanie, Jérusalem-Est, Gaza", "West Bank, East Jerusalem, Gaza"), ("Occupés par Israël depuis 1967", "Occupied by Israel since 1967")),
        (("Siège de l'Autorité", "Seat of the Authority"), ("Ramallah", "Ramallah"), ("Environ 5,5 millions d'habitants", "About 5.5 million people")),
        (("Dernières législatives", "Last legislative election"), ("2006", "2006"), ("Victoire du Hamas", "Hamas victory")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("Janvier 2027", "January 2027"), "h": ("Déploiement possible de la force internationale", "Possible deployment of the international force"), "p": ("Le cabinet de sécurité israélien a approuvé un premier déploiement pilote de la force de stabilisation, avec des soldats marocains et ougandais.", "Israel's security cabinet has approved a first pilot deployment of the stabilisation force, with Moroccan and Ugandan troops."), "hot": True},
            {"d": ("11 septembre 2027", "11 September 2027"), "h": ("Élections présidentielle et législatives", "Presidential and legislative elections"), "p": ("Annoncées par Mahmoud Abbas ; il n'y a pas eu d'élection nationale depuis 2006.", "Announced by Mahmoud Abbas; there has been no national election since 2006."), "hot": True},
        ],
        "next_src": [("Times of Israel, décembre 2026", "https://www.timesofisrael.com/"), ("Al Jazeera", "https://www.aljazeera.com/where/palestine/")],
        "news": [
            {"d": ("10 octobre 2026", "10 October 2026"), "h": ("Report des législatives", "Legislative elections postponed"), "p": ("Mahmoud Abbas renonce au scrutin prévu le 28 novembre et fixe des élections générales au 11 septembre 2027.", "Mahmoud Abbas drops the vote planned for 28 November and sets general elections for 11 September 2027.")},
            {"d": ("Octobre 2025", "October 2025"), "h": ("Cessez-le-feu à Gaza", "Gaza ceasefire"), "p": ("Libération des otages israéliens et de prisonniers palestiniens ; Israël garde le contrôle d'une grande partie de la bande derrière la « ligne jaune ». Le Hamas refuse de désarmer.", "Release of Israeli hostages and Palestinian prisoners; Israel keeps control of much of the Strip behind the \"Yellow Line\". Hamas refuses to disarm.")},
        ],
        "src": [("Middle East Institute", "https://www.mei.edu/"), ("+972 Magazine", "https://www.972mag.com/")],
    },
    "regime": {
        "intro": ("Des institutions nées des accords d'Oslo, divisées depuis 2007 entre le Fatah et le Hamas.", "Institutions born of the Oslo Accords, split since 2007 between Fatah and Hamas."),
        "cards": [
            {"k": ("L'OLP", "The PLO"), "h": ("Représentant du peuple palestinien", "Representative of the Palestinian people"), "p": ("Elle représente les Palestiniens à l'international ; Mahmoud Abbas la préside.", "It represents Palestinians internationally; Mahmoud Abbas chairs it.")},
            {"k": ("L'Autorité palestinienne", "The Palestinian Authority"), "h": ("Créée en 1994", "Created in 1994"), "p": ("Elle administre une partie de la Cisjordanie ; elle a perdu Gaza au profit du Hamas en 2007.", "It runs part of the West Bank; it lost Gaza to Hamas in 2007.")},
            {"k": ("Le Conseil législatif", "The Legislative Council"), "h": ("Dissous en 2018", "Dissolved in 2018"), "p": ("Élu en 2006, il ne siégeait plus depuis 2007.", "Elected in 2006, it had not sat since 2007.")},
            {"k": ("Gaza", "Gaza"), "h": ("Administration de transition", "Transitional administration"), "p": ("La résolution 2803 du Conseil de sécurité prévoit un Conseil de la paix, dont le haut représentant est Nickolay Mladenov, et un comité technocratique palestinien présidé par Ali Shaath, basé au Caire.", "UN Security Council Resolution 2803 provides for a Board of Peace, whose high representative is Nickolay Mladenov, and a Palestinian technocratic committee led by Ali Shaath, based in Cairo.")},
        ],
        "callout": ("Mahmoud Abbas, 91 ans, gouverne par décrets depuis la fin de son mandat théorique en 2009.", "Mahmoud Abbas, 91, has ruled by decree since his term formally ended in 2009."),
        "src": [("Résolution 2803, ONU", "https://press.un.org/"), ("Middle East Institute", "https://www.mei.edu/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de l'État de Palestine", "President of the State of Palestine"), "name": "Mahmoud Abbas",
             "text": ("Successeur de Yasser Arafat, président de l'OLP et du Fatah.", "Yasser Arafat's successor, chairman of the PLO and Fatah."),
             "facts": [(("En fonction depuis", "In office since"), ("Janvier 2005", "January 2005"))]},
            {"role": ("Vice-président", "Vice President"), "name": "Hussein al-Cheikh",
             "text": ("Successeur désigné en cas de vacance de la présidence.", "Designated successor if the presidency falls vacant."),
             "facts": [(("Nommé en", "Appointed"), ("Avril 2025", "April 2025"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Mohammad Mustafa",
             "text": ("Économiste, ancien dirigeant du Fonds d'investissement palestinien.", "An economist, former head of the Palestine Investment Fund."),
             "facts": [(("En fonction depuis", "In office since"), ("Mars 2024", "March 2024"))]},
        ],
        "table": {"h": ("Les présidents", "Presidents"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Yasser Arafat", "1994 - 2004"], ["Mahmoud Abbas", ("depuis 2005", "since 2005")]]},
        "src": [("Wikipédia, Mahmoud Abbas", "https://en.wikipedia.org/wiki/Mahmoud_Abbas")],
    },
    "parties": {
        "intro": ("Deux mouvements rivaux.", "Two rival movements."),
        "list": [
            (("Fatah", "Fatah"), "Fatah", ("Nationaliste laïque", "Secular nationalist"), ("Fondé par Yasser Arafat, il domine l'OLP et l'Autorité palestinienne.", "Founded by Yasser Arafat, it dominates the PLO and the Palestinian Authority.")),
            (("Hamas", "Hamas"), "Hamas", ("Islamiste", "Islamist"), ("Il a gouverné Gaza de 2007 à 2025 ; responsable de l'attaque du 7 octobre 2023, il est classé terroriste par l'UE et les États-Unis.", "It ruled Gaza from 2007 to 2025; responsible for the 7 October 2023 attack, it is listed as a terrorist group by the EU and the United States.")),
            (("Front populaire de libération de la Palestine", "Popular Front for the Liberation of Palestine"), "FPLP", ("Gauche marxiste", "Marxist left"), ("Membre de l'OLP.", "A PLO member.")),
            (("Initiative nationale palestinienne", "Palestinian National Initiative"), "PNI", ("Centre gauche", "Centre-left"), ("Le mouvement de Moustafa Barghouti.", "Mustafa Barghouti's movement.")),
        ],
        "src": [("ECFR, cartographie des acteurs palestiniens", "https://ecfr.eu/special/mapping_palestinian_politics/")],
    },
    "elections": {
        "intro": ("Les dernières élections nationales remontent à 2005 et 2006.", "The last national elections date back to 2005 and 2006."),
        "list": [
            {"k": ("Présidentielle, 9 janvier 2005", "Presidential, 9 January 2005"), "h": ("Mahmoud Abbas élu", "Mahmoud Abbas elected"),
             "p": ("Le Hamas boycotte le scrutin.", "Hamas boycotts the vote."),
             "bars": [("Mahmoud Abbas", 62.52), ("Moustafa Barghouti", 19.48)],
             "aria": ("Résultats de la présidentielle de 2005", "2005 presidential election results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2005_Palestinian_presidential_election")]},
            {"k": ("Législatives, 25 janvier 2006", "Legislative, 25 January 2006"), "h": ("Victoire du Hamas", "Hamas wins"),
             "p": ("74 sièges sur 132 pour le Hamas, 45 pour le Fatah ; elle mène à la division de 2007.", "74 of 132 seats for Hamas, 45 for Fatah; it led to the 2007 split."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2006_Palestinian_legislative_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le désarmement du Hamas", "Disarming Hamas"), ("Condition israélienne au retrait ; le Hamas refuse.", "Israel's condition for withdrawing; Hamas refuses.")),
            (("La reconstruction de Gaza", "Rebuilding Gaza"), ("Un territoire largement détruit, une crise humanitaire durable.", "A largely destroyed territory and a lasting humanitarian crisis.")),
            (("La Cisjordanie", "The West Bank"), ("Expansion des colonies, violences de colons et opérations militaires.", "Settlement expansion, settler violence and military operations.")),
            (("La succession d'Abbas", "Abbas's succession"), ("Un président âgé, sans légitimité électorale récente.", "An elderly president without a recent electoral mandate.")),
            (("La réforme de l'Autorité", "Reforming the Authority"), ("Exigée par les partenaires internationaux avant tout rôle à Gaza.", "Demanded by international partners before any role in Gaza.")),
        ],
        "src": [("OCHA", "https://www.ochaopt.org/")],
    },
    "history": [
        ("1948", ("Création d'Israël et exode palestinien, la Nakba.", "Creation of Israel and the Palestinian exodus, the Nakba.")),
        ("1964", ("Création de l'OLP.", "PLO founded.")),
        ("1967", ("Occupation de la Cisjordanie et de Gaza.", "Occupation of the West Bank and Gaza.")),
        ("1993", ("Accords d'Oslo.", "Oslo Accords.")),
        ("2007", ("Le Hamas prend le contrôle de Gaza.", "Hamas takes control of Gaza.")),
        ("2012", ("État observateur à l'ONU.", "UN observer state.")),
        ("2023", ("Attaque du 7 octobre et guerre à Gaza.", "7 October attack and war in Gaza.")),
        ("2025", ("Cessez-le-feu et reconnaissances par plusieurs pays occidentaux.", "Ceasefire and recognition by several Western countries.")),
    ],
    "lexicon": [
        (("Ligne jaune", "Yellow Line"), ("Ligne derrière laquelle l'armée israélienne s'est repliée à Gaza.", "The line behind which the Israeli army withdrew in Gaza.")),
        (("Conseil de la paix", "Board of Peace"), ("Organe international chargé de superviser la transition à Gaza.", "International body overseeing Gaza's transition.")),
        (("Zones A, B, C", "Areas A, B, C"), ("Découpage de la Cisjordanie issu d'Oslo.", "The West Bank's division under Oslo.")),
    ],
    "sources": [
        (("OCHA, territoire palestinien", "OCHA, Palestinian territory"), "https://www.ochaopt.org/"),
        (("Commission électorale centrale", "Central Elections Commission"), "https://www.elections.ps/"),
        (("Al Jazeera, Palestine", "Al Jazeera, Palestine"), "https://www.aljazeera.com/where/palestine/"),
    ],
}
