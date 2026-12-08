"""Archè · Venezuela. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_br import LATAM

D8 = ("8 décembre 2026", "8 December 2026")

VE = {
    "name": ("Venezuela", "Venezuela"),
    "date": D8,
    "region": LATAM,
    "desc": ("La vie politique vénézuélienne en clair : la capture de Nicolás Maduro par les États-Unis en janvier 2026, la présidence par intérim de Delcy Rodríguez, le retour de María Corina Machado, les négociations sur les élections et les enjeux. Archè, une création Nova Civic.",
             "Venezuelan politics explained: the US capture of Nicolás Maduro in January 2026, Delcy Rodríguez's interim presidency, María Corina Machado's return, the talks on elections and the issues. Archè, a Nova Civic creation."),
    "flag": ["#ffcc00", "#00247d", "#cf142b"],
    "lead": ("Le 3 janvier 2026, une opération militaire américaine a capturé Nicolás Maduro, au pouvoir depuis 2013, pour le juger aux États-Unis. Sa vice-présidente, Delcy Rodríguez, assure depuis la présidence par intérim sur décision du Tribunal suprême. Elle promet des élections, sans date. Depuis août, le pouvoir négocie avec l'opposition sur les institutions et le calendrier. Revenue au pays le 25 octobre, María Corina Machado, prix Nobel de la paix 2025, mobilise de grandes foules.",
             "On 3 January 2026, a US military operation captured Nicolás Maduro, in power since 2013, to stand trial in the United States. His vice-president, Delcy Rodríguez, has since been acting president by order of the Supreme Court. She promises elections, without a date. Since August, the government has been negotiating with the opposition on institutions and the timetable. Back in the country since 25 October, María Corina Machado, the 2025 Nobel Peace laureate, draws large crowds."),
    "facts": [
        (("Régime", "System"), ("Transition incertaine", "Uncertain transition"), ("Constitution de 1999", "1999 constitution")),
        (("Présidente par intérim", "Acting President"), ("Delcy Rodríguez", "Delcy Rodríguez"), ("Investie le 5 janvier 2026", "Sworn in on 5 January 2026")),
        (("Ancien président", "Former president"), ("Nicolás Maduro", "Nicolás Maduro"), ("Détenu et poursuivi aux États-Unis", "Detained and prosecuted in the United States")),
        (("Opposition", "Opposition"), ("María Corina Machado", "María Corina Machado"), ("Prix Nobel de la paix 2025", "2025 Nobel Peace Prize")),
        (("Prochaine présidentielle", "Next presidential election"), ("Non fixée", "Not set"), ("En négociation", "Under negotiation")),
        (("Parlement", "Parliament"), ("Assemblée nationale, monocamérale", "National Assembly, unicameral"), ("Élue en 2025, dominée par le chavisme", "Elected in 2025, dominated by chavismo")),
        (("Capitale", "Capital"), ("Caracas", "Caracas"), ("Environ 28 millions d'habitants", "About 28 million people")),
        (("Pétrole", "Oil"), ("Premières réserves prouvées du monde", "World's largest proven reserves"), ("Membre de l'OPEP", "OPEC member")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("Non fixée", "Not set"), "h": ("Élections régionales puis présidentielle", "Regional then presidential elections"), "p": ("Les négociations portent sur le renouvellement du Tribunal suprême et du Conseil national électoral, et sur l'ordre des scrutins.", "Talks cover renewing the Supreme Court and the National Electoral Council, and the order of the votes."), "hot": True},
        ],
        "next_src": [("Bloomberg, 2026", "https://www.bloomberg.com/"), ("MercoPress", "https://en.mercopress.com/")],
        "news": [
            {"d": ("5 décembre 2026", "5 December 2026"), "h": ("Grand rassemblement de l'opposition", "Major opposition rally"), "p": ("María Corina Machado réunit ses partisans à Caracas.", "María Corina Machado rallies her supporters in Caracas."), "hot": True},
            {"d": ("25 octobre 2026", "25 October 2026"), "h": ("Retour de María Corina Machado", "María Corina Machado returns"), "p": ("Elle revient au Venezuela après plus d'un an de clandestinité et d'exil.", "She returns to Venezuela after more than a year in hiding and exile.")},
            {"d": ("3 janvier 2026", "3 January 2026"), "h": ("Capture de Nicolás Maduro", "Nicolás Maduro captured"), "p": ("Des forces américaines l'enlèvent à Caracas ; il est inculpé à New York pour narcotrafic.", "US forces seize him in Caracas; he is indicted in New York on drug trafficking charges.")},
        ],
        "src": [("Al Jazeera", "https://www.aljazeera.com/where/venezuela/"), ("CBS News", "https://www.cbsnews.com/"), ("NPR", "https://www.npr.org/")],
    },
    "regime": {
        "intro": ("Le chavisme garde l'appareil d'État, sous forte pression américaine.", "Chavismo keeps the state apparatus, under heavy US pressure."),
        "cards": [
            {"k": ("La présidence", "The presidency"), "h": ("Intérim", "Interim"), "p": ("Delcy Rodríguez gouverne avec les cadres chavistes, dont son frère Jorge Rodríguez, président de l'Assemblée.", "Delcy Rodríguez governs with chavista officials, including her brother Jorge Rodríguez, speaker of the Assembly.")},
            {"k": ("Le Tribunal suprême", "The Supreme Court"), "h": ("Proche du pouvoir", "Close to the government"), "p": ("C'est lui qui a confié l'intérim à Delcy Rodríguez. Sa composition est au cœur des négociations.", "It handed the interim to Delcy Rodríguez. Its composition is at the heart of the talks.")},
            {"k": ("Le Conseil national électoral", "The National Electoral Council"), "h": ("Contesté", "Disputed"), "p": ("Il avait proclamé Maduro vainqueur en 2024 sans publier les résultats détaillés.", "It declared Maduro the winner in 2024 without publishing detailed results.")},
            {"k": ("L'armée", "The army"), "h": ("Arbitre", "Arbiter"), "p": ("Pilier du régime chaviste depuis Hugo Chávez.", "A pillar of the chavista regime since Hugo Chávez.")},
        ],
        "callout": ("En 2024, l'opposition avait publié les procès-verbaux montrant la victoire de son candidat Edmundo González ; le pouvoir n'a jamais présenté les siens.", "In 2024, the opposition published tally sheets showing its candidate Edmundo González had won; the government never produced its own."),
        "src": [("Carter Center, 2024", "https://www.cartercenter.org/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Présidente par intérim", "Acting President"), "name": "Delcy Rodríguez",
             "text": ("Vice-présidente de Maduro depuis 2018 et figure du chavisme.", "Maduro's vice-president since 2018 and a chavismo figure."),
             "facts": [(("En fonction depuis", "In office since"), ("5 janvier 2026", "5 January 2026"))]},
            {"role": ("Cheffe de l'opposition", "Opposition leader"), "name": "María Corina Machado",
             "text": ("Ingénieure et ancienne députée, empêchée de se présenter en 2024 ; prix Nobel de la paix 2025.", "An engineer and former deputy, barred from running in 2024; 2025 Nobel Peace laureate."),
             "facts": []},
        ],
        "table": {"h": ("Les derniers présidents", "Recent presidents"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Hugo Chávez", "1999 - 2013"], ["Nicolás Maduro", "2013 - 2026"], ["Delcy Rodríguez", ("depuis 2026 (intérim)", "since 2026 (acting)")]]},
        "src": [("CBS News", "https://www.cbsnews.com/")],
    },
    "parties": {
        "intro": ("Le chavisme face à une opposition unifiée derrière Machado.", "Chavismo against an opposition united behind Machado."),
        "list": [
            (("Parti socialiste unifié du Venezuela", "United Socialist Party of Venezuela"), "PSUV", ("Gauche chaviste, au pouvoir", "Chavista left, in power"), ("Fondé par Hugo Chávez en 2007.", "Founded by Hugo Chávez in 2007.")),
            (("Vente Venezuela", "Vente Venezuela"), "VV", ("Libéral, opposition", "Liberal, opposition"), ("Le parti de María Corina Machado.", "María Corina Machado's party.")),
            (("Plateforme unitaire démocratique", "Unitary Democratic Platform"), "PUD", ("Coalition d'opposition", "Opposition coalition"), ("Elle soutenait Edmundo González en 2024.", "It backed Edmundo González in 2024.")),
        ],
        "src": [("Al Jazeera", "https://www.aljazeera.com/where/venezuela/")],
    },
    "elections": {
        "intro": ("La dernière présidentielle, très contestée.", "The last, hotly disputed presidential election."),
        "list": [
            {"k": ("Présidentielle, 28 juillet 2024", "Presidential, 28 July 2024"), "h": ("Victoire revendiquée par les deux camps", "Both sides claim victory"),
             "p": ("Le CNE proclame Maduro vainqueur sans publier les détails ; les procès-verbaux de l'opposition donnent environ 67 % à Edmundo González. La plupart des pays occidentaux n'ont pas reconnu la réélection de Maduro.", "The CNE declares Maduro the winner without publishing details; the opposition's tally sheets give Edmundo González about 67%. Most Western countries did not recognise Maduro's re-election."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Venezuelan_presidential_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La date des élections", "The election date"), ("L'opposition réclame une présidentielle rapide ; le pouvoir veut d'abord des régionales.", "The opposition wants a quick presidential vote; the government wants regional elections first.")),
            (("Le rôle des États-Unis", "The US role"), ("Washington pèse sur la transition et sur le secteur pétrolier.", "Washington weighs on the transition and the oil sector.")),
            (("Les prisonniers politiques", "Political prisoners"), ("Libérations partielles, réclamées par l'opposition.", "Partial releases, demanded by the opposition.")),
            (("L'économie", "The economy"), ("Relance de la production pétrolière après des années d'effondrement.", "Reviving oil output after years of collapse.")),
            (("L'exil", "Emigration"), ("Près de 8 millions de Vénézuéliens ont quitté le pays.", "Almost 8 million Venezuelans have left the country.")),
        ],
        "src": [("HCR, Venezuela", "https://www.unhcr.org/emergencies/venezuela-situation")],
    },
    "history": [
        ("1811", ("Indépendance.", "Independence.")),
        ("1958", ("Retour de la démocratie.", "Return to democracy.")),
        ("1999", ("Hugo Chávez président ; nouvelle Constitution.", "Hugo Chávez president; new constitution.")),
        ("2013", ("Mort de Chávez ; Maduro lui succède.", "Chávez dies; Maduro succeeds him.")),
        ("2019", ("Juan Guaidó se proclame président par intérim.", "Juan Guaidó declares himself interim president.")),
        ("2024", ("Présidentielle contestée.", "Disputed presidential election.")),
        ("2026", ("Capture de Maduro ; intérim de Delcy Rodríguez.", "Maduro captured; Delcy Rodríguez acting president.")),
    ],
    "lexicon": [
        (("Chavisme", "Chavismo"), ("Courant politique issu d'Hugo Chávez.", "The political movement founded by Hugo Chávez.")),
        (("CNE", "CNE"), ("Conseil national électoral.", "National Electoral Council.")),
        (("TSJ", "TSJ"), ("Tribunal suprême de justice.", "Supreme Tribunal of Justice.")),
    ],
    "sources": [
        (("Al Jazeera, Venezuela", "Al Jazeera, Venezuela"), "https://www.aljazeera.com/where/venezuela/"),
        (("MercoPress", "MercoPress"), "https://en.mercopress.com/"),
        (("HCR, situation au Venezuela", "UNHCR, Venezuela situation"), "https://www.unhcr.org/emergencies/venezuela-situation"),
    ],
}
