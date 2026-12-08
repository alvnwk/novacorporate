"""Archè · Argentine. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_br import LATAM

D8 = ("8 décembre 2026", "8 December 2026")

AR = {
    "name": ("Argentine", "Argentina"),
    "date": D8,
    "region": LATAM,
    "desc": ("La vie politique argentine en clair : le président Javier Milei et La Libertad Avanza, le Congrès, le péronisme, les sessions extraordinaires de décembre 2026, l'élection de 2027 et les enjeux. Archè, une création Nova Civic.",
             "Argentine politics explained: President Javier Milei and La Libertad Avanza, Congress, Peronism, the December 2026 extraordinary sessions, the 2027 election and the issues. Archè, a Nova Civic creation."),
    "flag": ["#74acdf", "#ffffff", "#74acdf"],
    "lead": ("L'Argentine est une république fédérale présidentielle. Javier Milei, économiste ultralibéral, a été élu en 2023 en promettant de « tronçonner » l'État. Son parti, La Libertad Avanza, reste minoritaire au Congrès, ce qui l'oblige à négocier avec la droite traditionnelle et les gouverneurs. En décembre 2026, il a convoqué des sessions extraordinaires pour faire voter le budget 2027 et une réforme électorale, avant la présidentielle d'octobre 2027.",
             "Argentina is a federal presidential republic. Javier Milei, an ultra-liberal economist, was elected in 2023 promising to take a \"chainsaw\" to the state. His party, La Libertad Avanza, remains a minority in Congress, forcing him to negotiate with the traditional right and provincial governors. In December 2026 he called extraordinary sessions to pass the 2027 budget and an electoral reform, ahead of the October 2027 presidential election."),
    "facts": [
        (("Régime", "System"), ("République fédérale présidentielle", "Federal presidential republic"), ("Constitution de 1853, révisée en 1994", "1853 constitution, revised in 1994")),
        (("Président", "President"), ("Javier Milei (La Libertad Avanza)", "Javier Milei (La Libertad Avanza)"), ("Depuis le 10 décembre 2023", "Since 10 December 2023")),
        (("Vice-présidente", "Vice President"), ("Victoria Villarruel", "Victoria Villarruel"), ("Préside le Sénat", "Presides over the Senate")),
        (("Congrès", "Congress"), ("Chambre des députés (257) et Sénat (72)", "Chamber of Deputies (257) and Senate (72)"), ("Le parti du président y est minoritaire", "The president's party is in the minority")),
        (("Prochaine présidentielle", "Next presidential election"), ("Octobre 2027", "October 2027"), ("Mandat de quatre ans", "Four-year term")),
        (("Provinces", "Provinces"), ("23 et la ville de Buenos Aires", "23 plus the City of Buenos Aires"), ("Des gouverneurs puissants", "Powerful governors")),
        (("Capitale", "Capital"), ("Buenos Aires", "Buenos Aires"), ("Environ 46 millions d'habitants", "About 46 million people")),
        (("Dans le monde", "In the world"), ("Membre du G20 et du Mercosur", "Member of the G20 and Mercosur"), ("Revendique les Malouines", "Claims the Falklands")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("Jusqu'au 31 décembre 2026", "Until 31 December 2026"), "h": ("Sessions extraordinaires du Congrès", "Extraordinary sessions of Congress"), "p": ("Au programme : budget 2027, réforme électorale et loi sur les Malouines.", "On the agenda: 2027 budget, electoral reform and a Falklands bill."), "hot": True},
            {"d": ("Octobre 2027", "October 2027"), "h": ("Élections générales", "General election"), "p": ("Présidentielle et renouvellement partiel du Congrès.", "Presidential vote and partial renewal of Congress.")},
        ],
        "next_src": [("Buenos Aires Herald, décembre 2026", "https://buenosairesherald.com/")],
        "news": [
            {"d": ("Décembre 2026", "December 2026"), "h": ("Nouvelle charte de la Banque centrale", "New Central Bank charter"), "p": ("Adoptée par 144 voix contre 102, l'une des victoires législatives du gouvernement.", "Approved by 144 votes to 102, one of the government's legislative wins.")},
            {"d": ("Octobre 2025", "October 2025"), "h": ("Victoire aux législatives de mi-mandat", "Midterm win"), "p": ("La Libertad Avanza progresse nettement, sans obtenir la majorité.", "La Libertad Avanza makes clear gains, without winning a majority.")},
        ],
        "src": [("Rio Times, décembre 2026", "https://www.riotimesonline.com/"), ("Buenos Aires Herald", "https://buenosairesherald.com/")],
    },
    "regime": {
        "intro": ("Un président fort, un Congrès fragmenté et des provinces influentes.", "A strong president, a fragmented Congress and influential provinces."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Élu pour 4 ans", "Elected for 4 years"), "p": ("Chef de l'État et du gouvernement, rééligible une fois consécutivement. Il peut gouverner par décrets de nécessité et d'urgence.", "Head of state and government, eligible for one consecutive re-election. He can govern by decrees of necessity and urgency.")},
            {"k": ("La Chambre des députés", "The Chamber of Deputies"), "h": ("257 députés", "257 deputies"), "p": ("Renouvelée par moitié tous les deux ans.", "Half renewed every two years.")},
            {"k": ("Le Sénat", "The Senate"), "h": ("72 sénateurs", "72 senators"), "p": ("Trois par province, renouvelés par tiers tous les deux ans.", "Three per province, one third renewed every two years.")},
        ],
        "callout": ("Le péronisme, né dans les années 1940 autour de Juan Perón, domine la vie politique argentine depuis des décennies.", "Peronism, born in the 1940s around Juan Perón, has dominated Argentine politics for decades."),
        "src": [("Congrès argentin", "https://www.congreso.gob.ar/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la Nation", "President"), "name": "Javier Milei",
             "text": ("Économiste libertarien, ancien chroniqueur télévisé, député de 2021 à 2023.", "A libertarian economist and former TV pundit, deputy from 2021 to 2023."),
             "facts": [(("En fonction depuis", "In office since"), ("10 décembre 2023", "10 December 2023"))]},
            {"role": ("Secrétaire générale de la présidence", "Secretary General of the Presidency"), "name": "Karina Milei",
             "text": ("Sœur du président, considérée comme sa principale conseillère.", "The president's sister, seen as his main adviser."),
             "facts": []},
        ],
        "table": {"h": ("Les derniers présidents", "Recent presidents"), "head": [("Nom", "Name"), ("Période", "Period"), ("Courant", "Camp")],
                  "rows": [["Cristina Fernández de Kirchner", "2007 - 2015", ("Péroniste", "Peronist")], ["Mauricio Macri", "2015 - 2019", ("Centre droit", "Centre-right")],
                           ["Alberto Fernández", "2019 - 2023", ("Péroniste", "Peronist")], ["Javier Milei", ("depuis 2023", "since 2023"), ("Libertarien", "Libertarian")]]},
        "src": [("Casa Rosada", "https://www.casarosada.gob.ar/")],
    },
    "parties": {
        "intro": ("Trois grands blocs.", "Three big blocs."),
        "list": [
            (("La Libertad Avanza", "La Libertad Avanza"), "LLA", ("Droite libertarienne, au pouvoir", "Libertarian right, in power"), ("Le parti de Javier Milei, fondé en 2021.", "Javier Milei's party, founded in 2021.")),
            (("Fuerza Patria (péronisme)", "Fuerza Patria (Peronism)"), "PJ", ("Centre gauche, opposition", "Centre-left, opposition"), ("Coalition autour du Parti justicialiste.", "A coalition around the Justicialist Party.")),
            (("PRO", "PRO"), "PRO", ("Centre droit", "Centre-right"), ("Le parti de Mauricio Macri, souvent allié de Milei.", "Mauricio Macri's party, often allied with Milei.")),
            (("Union civique radicale", "Radical Civic Union"), "UCR", ("Centre", "Centre"), ("Le plus ancien parti du pays.", "The country's oldest party.")),
        ],
        "src": [("Buenos Aires Herald", "https://buenosairesherald.com/")],
    },
    "elections": {
        "intro": ("La dernière présidentielle.", "The latest presidential election."),
        "list": [
            {"k": ("Présidentielle, 19 novembre 2023 (second tour)", "Presidential, 19 November 2023 (run-off)"), "h": ("Victoire de Javier Milei", "Javier Milei wins"),
             "p": ("Il bat le ministre de l'Économie péroniste Sergio Massa.", "He defeats Peronist economy minister Sergio Massa."),
             "bars": [("Javier Milei", 55.65), ("Sergio Massa", 44.35)],
             "aria": ("Résultats du second tour de 2023", "2023 run-off results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2023_Argentine_general_election")]},
        ],
        "systems": [
            {"k": ("Président", "President"), "h": ("Deux tours", "Two rounds"), "p": ("Élu au premier tour avec 45 %, ou 40 % et dix points d'avance.", "Elected in the first round with 45%, or 40% and a ten-point lead.")},
            {"k": ("Primaires", "Primaries"), "h": ("PASO", "PASO"), "p": ("Des primaires obligatoires, que le gouvernement veut supprimer.", "Compulsory primaries, which the government wants to abolish.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'inflation", "Inflation"), ("Fortement réduite depuis 2023, au prix d'une austérité sévère.", "Sharply reduced since 2023, at the cost of severe austerity.")),
            (("La pauvreté", "Poverty"), ("Elle a bondi au début du mandat avant de reculer.", "It jumped early in the term before falling.")),
            (("La dette et le FMI", "Debt and the IMF"), ("L'Argentine est le premier débiteur du FMI.", "Argentina is the IMF's largest debtor.")),
            (("La réforme électorale", "Electoral reform"), ("Suppression des primaires obligatoires, débattue au Congrès.", "Abolishing compulsory primaries, debated in Congress.")),
            (("Les Malouines", "The Falklands"), ("Revendication de souveraineté face au Royaume-Uni.", "A sovereignty claim against the United Kingdom.")),
        ],
        "src": [("FMI, Argentine", "https://www.imf.org/en/Countries/ARG")],
    },
    "history": [
        ("1816", ("Indépendance.", "Independence.")),
        ("1946", ("Juan Perón président.", "Juan Perón becomes president.")),
        ("1976", ("Coup d'État ; dictature jusqu'en 1983.", "Coup; dictatorship until 1983.")),
        ("1982", ("Guerre des Malouines.", "Falklands War.")),
        ("1983", ("Retour de la démocratie.", "Return to democracy.")),
        ("2001", ("Crise économique et défaut de paiement.", "Economic crisis and default.")),
        ("2023", ("Élection de Javier Milei.", "Javier Milei elected.")),
    ],
    "lexicon": [
        (("Péronisme", "Peronism"), ("Mouvement politique né autour de Juan Perón.", "The political movement born around Juan Perón.")),
        (("DNU", "DNU"), ("Décret de nécessité et d'urgence.", "Decree of necessity and urgency.")),
        (("Casa Rosada", "Casa Rosada"), ("Siège de la présidence.", "Seat of the presidency.")),
    ],
    "sources": [
        (("Congrès argentin", "Argentine Congress"), "https://www.congreso.gob.ar/"),
        (("Casa Rosada", "Casa Rosada"), "https://www.casarosada.gob.ar/"),
        (("Buenos Aires Herald", "Buenos Aires Herald"), "https://buenosairesherald.com/"),
    ],
}
