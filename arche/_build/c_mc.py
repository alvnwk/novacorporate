"""Archè · Monaco. Vérifié le 6 décembre 2026."""
from common import D6, SECTIONS, ISSUES_I

MC = {
    "name": ("Monaco", "Monaco"),
    "date": D6,
    "desc": ("La vie politique monégasque en clair : monarchie constitutionnelle, prince Albert II, ministre d'État Christophe Mirmand, Conseil national de 24 élus, élections de 2023 et 2028. Archè, une création Nova Civic.",
             "Monegasque politics explained: constitutional monarchy, Prince Albert II, Minister of State Christophe Mirmand, the 24-member National Council, the 2023 and 2028 elections. Archè, a Nova Civic creation."),
    "flag": ["#ce1126", "#ce1126", "#f3efe6"],
    "lead": ("Deuxième plus petit État du monde, Monaco est une monarchie où le prince détient l'essentiel du pouvoir exécutif. Le gouvernement est dirigé par un ministre d'État nommé par le prince, souvent un haut fonctionnaire français. Le Conseil national, élu par les seuls Monégasques, vote le budget et les lois ; depuis 2023, tous ses sièges sont occupés par une seule liste.",
             "The world's second-smallest state, Monaco is a monarchy where the prince holds most executive power. The government is led by a Minister of State appointed by the prince, often a senior French civil servant. The National Council, elected by Monegasque citizens only, votes on the budget and laws; since 2023 all its seats have been held by a single list."),
    "facts": [
        (("Régime", "System"), ("Monarchie constitutionnelle", "Constitutional monarchy"), ("Le prince garde l'exécutif", "The prince keeps executive power")),
        (("Constitution", "Constitution"), ("17 décembre 1962", "17 December 1962"), ("Révisée en 2002", "Revised in 2002")),
        (("Chef de l'État", "Head of state"), ("Le prince Albert II", "Prince Albert II"), ("Depuis le 6 avril 2005", "Since 6 April 2005")),
        (("Gouvernement", "Government"), ("Christophe Mirmand", "Christophe Mirmand"), ("Ministre d'État depuis le 21 juillet 2025", "Minister of State since 21 July 2025")),
        (("Parlement", "Parliament"), ("Conseil national, 24 élus", "National Council, 24 members"), ("Une seule chambre", "A single chamber")),
        (("Prochaines élections", "Next election"), ("Nationales en février 2028", "National in February 2028"), ("Communales en 2027", "Local in 2027")),
        (("Capitale", "Capital"), ("Monaco", "Monaco"), ("Une seule commune", "A single municipality")),
        (("Dans le monde", "In the world"), ("ONU depuis 1993", "UN since 1993"), ("Union douanière avec la France", "Customs union with France")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("Mars 2027", "March 2027"), "h": ("Élections communales", "Local elections"), "p": ("Élection du conseil communal et du maire.", "Election of the municipal council and the mayor.")},
            {"d": ("Février 2028", "February 2028"), "h": ("Élections nationales", "National elections"), "p": ("Les 24 sièges du Conseil national sont renouvelés.", "All 24 seats of the National Council are up for election."), "hot": True},
            {"d": ("Chaque année", "Every year"), "h": ("Vote du budget", "Budget vote"), "p": ("Moment clé du dialogue entre le Conseil national et le gouvernement.", "A key moment in dialogue between the National Council and the government.")},
        ],
        "next_src": [("Conseil national", "https://www.conseil-national.mc/")],
        "news": [
            {"d": ("21 juillet 2025", "21 July 2025"), "h": ("Nouveau ministre d'État", "New Minister of State"), "p": ("Christophe Mirmand succède à Didier Guillaume, mort en janvier 2025.", "Christophe Mirmand succeeds Didier Guillaume, who died in January 2025.")},
            {"d": ("3 avril 2024", "3 April 2024"), "h": ("Thomas Brezzo président du Conseil national", "Thomas Brezzo heads the National Council"), "p": ("Il remplace Brigitte Boccone-Pagès.", "He replaces Brigitte Boccone-Pagès.")},
            {"d": ("2024", "2024"), "h": ("Monaco sur la liste grise du GAFI", "Monaco on the FATF grey list"), "p": ("La principauté renforce sa lutte contre le blanchiment.", "The principality steps up its anti-money laundering efforts.")},
        ],
        "src": [("Wikipédia, Christophe Mirmand", "https://en.wikipedia.org/wiki/Christophe_Mirmand")],
    },
    "regime": {
        "intro": ("La Constitution de 1962 partage le pouvoir législatif entre le prince et le Conseil national, mais laisse l'exécutif au prince.", "The 1962 Constitution shares legislative power between the prince and the National Council, but leaves executive power with the prince."),
        "cards": [
            {"k": ("Le prince", "The prince"), "h": ("Souverain héréditaire", "Hereditary sovereign"), "p": ("Il nomme le gouvernement et propose les lois.", "Appoints the government and proposes laws.")},
            {"k": ("Le ministre d'État", "The Minister of State"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Responsable devant le prince, pas devant le Conseil national.", "Answerable to the prince, not to the National Council.")},
            {"k": ("Le Conseil national", "The National Council"), "h": ("24 élus", "24 members"), "p": ("Il vote les lois et le budget, élu pour 5 ans.", "Votes on laws and the budget, elected for 5 years.")},
            {"k": ("Le Conseil de la Couronne", "The Crown Council"), "h": ("Sept membres", "Seven members"), "p": ("Consulté par le prince sur les grandes décisions.", "Consulted by the prince on major decisions.")},
            {"k": ("La France", "France"), "h": ("Un lien étroit", "A close link"), "p": ("Traité de 2002 ; la France assure la défense.", "2002 treaty; France ensures defence.")},
            {"k": ("Les électeurs", "Voters"), "h": ("Les Monégasques seulement", "Monegasques only"), "p": ("Environ un habitant sur cinq.", "About one resident in five.")},
        ],
        "callout": ("Le Conseil national ne peut pas renverser le gouvernement : il peut seulement refuser le budget.", "The National Council cannot bring down the government: it can only reject the budget."),
        "src": [("Constitution de Monaco", "https://www.legimonaco.mc/"), ("Conseil national", "https://www.conseil-national.mc/")],
    },
    "gov": {
        "intro": ("Les plus hautes fonctions au 6 décembre 2026.", "The highest offices on 6 December 2026."),
        "people": [
            {"role": ("Prince souverain", "Sovereign Prince"), "name": "Albert II", "photo": "Albert II",
             "text": ("Fils de Rainier III et de Grace Kelly, il règne depuis 2005 et s'engage pour l'environnement et les océans.", "Son of Rainier III and Grace Kelly, he has reigned since 2005 and campaigns on the environment and the oceans."),
             "facts": [(("Règne depuis", "Reigning since"), ("6 avril 2005", "6 April 2005")), (("Né en", "Born"), ("1958", "1958"))]},
            {"role": ("Ministre d'État", "Minister of State"), "name": "Christophe Mirmand", "photo": "Christophe Mirmand",
             "text": ("Haut fonctionnaire français, ancien préfet de région.", "A senior French civil servant and former regional prefect."),
             "facts": [(("En fonction depuis", "In office since"), ("21 juillet 2025", "21 July 2025")), (("Né en", "Born"), ("1961", "1961"))]},
        ],
        "list_h": ("Autres figures", "Other key figures"),
        "list_i": ("Le Conseil national et la famille princière.", "The National Council and the princely family."),
        "list": [
            ("Thomas Brezzo", ("Président du Conseil national", "President of the National Council"), "Priorité Monaco"),
            ("Brigitte Boccone-Pagès", ("Présidente du groupe majoritaire", "Majority leader"), "UNM"),
            ("Prince Jacques", ("Prince héréditaire", "Hereditary Prince"), ""),
        ],
        "table": {"h": ("Les ministres d'État depuis 2016", "Ministers of State since 2016"), "head": [("Ministre d'État", "Minister of State"), ("Origine", "Background"), ("Période", "Period")],
                  "rows": [["Serge Telle", ("Diplomate français", "French diplomat"), "2016 - 2020"], ["Pierre Dartout", ("Préfet français", "French prefect"), "2020 - 2024"], ["Didier Guillaume", ("Ancien ministre français", "Former French minister"), "2024 - 2025"], ["Christophe Mirmand", ("Préfet français", "French prefect"), ("depuis 2025", "since 2025")]]},
        "src": [("Gouvernement princier", "https://www.gouv.mc/"), ("Wikipédia, ministre d'État de Monaco", "https://en.wikipedia.org/wiki/Minister_of_State_(Monaco)")],
    },
    "parl": {
        "chambers": [
            {"name": ("Conseil national", "National Council"), "meta": ("Élu le 5 février 2023", "Elected on 5 February 2023"), "rows": 3, "maj": 13,
             "groups": [["PM", ("Priorité Monaco", "Priorité Monaco"), 13, "#c8102e"], ["HM", ("Horizon Monaco", "Horizon Monaco"), 8, "#e57373"], ["UM", ("Union monégasque", "Union Monégasque"), 3, "#f4b6b6"]],
             "note": ("Les trois formations se sont présentées ensemble sous l'étiquette Union nationale monégasque (UNM), qui détient les 24 sièges.", "The three parties ran together as the Monegasque National Union (UNM), which holds all 24 seats."),
             "src": [("Conseil national", "https://www.conseil-national.mc/"), ("Wikipédia, Conseil national", "https://en.wikipedia.org/wiki/National_Council_(Monaco)")]},
        ],
    },
    "parties": {
        "intro": ("La vie politique se joue entre listes, sans clivage gauche-droite marqué.", "Politics plays out between lists, without a clear left-right divide."),
        "list": [
            (("Union nationale monégasque", "Monegasque National Union"), "UNM", ("Alliance", "Alliance"), ("Alliance de Priorité Monaco, Horizon Monaco et Union monégasque.", "Alliance of Priorité Monaco, Horizon Monaco and Union Monégasque.")),
            (("Priorité Monaco", "Priorité Monaco"), "Primo!", ("Centre droit", "Centre-right"), ("Première force du Conseil national.", "The largest force in the National Council.")),
            (("Horizon Monaco", "Horizon Monaco"), "HM", ("Centre droit", "Centre-right"), ("Fondé par Laurent Nouvion.", "Founded by Laurent Nouvion.")),
            (("Nouvelles idées pour Monaco", "New Ideas for Monaco"), "", ("Opposition", "Opposition"), ("Seule liste concurrente en 2023, sans siège.", "The only rival list in 2023, no seats.")),
        ],
        "src": [("Conseil national", "https://www.conseil-national.mc/")],
    },
    "elections": {
        "intro": ("Les dernières élections nationales.", "The latest national elections."),
        "list": [
            {"k": ("Élections nationales, 5 février 2023", "National elections, 5 February 2023"), "h": ("Grand chelem pour l'UNM", "Clean sweep for UNM"),
             "p": ("Participation : 57,3 %. Résultats :", "Turnout: 57.3%. Results:"),
             "bars": [(("Union nationale monégasque", "Monegasque National Union"), 89.63), (("Nouvelles idées pour Monaco", "New Ideas for Monaco"), 10.37)],
             "aria": ("Résultats des élections nationales", "National election results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2023_Monegasque_general_election")]},
        ],
        "systems": [
            {"k": ("Majoritaire", "Majority"), "h": ("16 sièges", "16 seats"), "p": ("Au scrutin plurinominal.", "By block vote.")},
            {"k": ("Proportionnelle", "Proportional"), "h": ("8 sièges", "8 seats"), "p": ("Seuil de 5 %.", "5% threshold.")},
            {"k": ("Qui vote", "Who votes"), "h": ("Les Monégasques", "Monegasques"), "p": ("Environ 7 000 électeurs.", "About 7,000 voters.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La lutte contre le blanchiment", "Anti-money laundering"), ("Sortir de la liste grise du GAFI.", "Getting off the FATF grey list.")),
            (("Le logement des Monégasques", "Housing for Monegasques"), ("Construction de logements domaniaux et extension en mer.", "State housing and land reclaimed from the sea.")),
            (("L'Europe", "Europe"), ("Les négociations d'association avec l'UE sont suspendues depuis 2023.", "Association talks with the EU have been on hold since 2023.")),
            (("La transparence", "Transparency"), ("Débats après des enquêtes de presse sur l'entourage princier.", "Debate after press investigations into the prince's circle.")),
        ],
        "src": [("Gouvernement princier", "https://www.gouv.mc/")],
    },
    "history": [
        ("1297", ("François Grimaldi s'empare du rocher.", "François Grimaldi seizes the Rock.")),
        ("1861", ("La France reconnaît l'indépendance de Monaco.", "France recognises Monaco's independence.")),
        ("1911", ("Première Constitution.", "First constitution.")),
        ("1962", ("Constitution actuelle.", "Current constitution.")),
        ("1993", ("Entrée à l'ONU.", "Joins the UN.")),
        ("2005", ("Avènement d'Albert II.", "Accession of Albert II.")),
        ("2023", ("L'UNM remporte tous les sièges.", "UNM wins every seat.")),
    ],
    "lexicon": [
        (("Ministre d'État", "Minister of State"), ("Le chef du gouvernement.", "The head of government.")),
        (("Conseil national", "National Council"), ("Le Parlement.", "The parliament.")),
        (("Domanial", "State-owned"), ("Logement appartenant à l'État, réservé aux Monégasques.", "State-owned housing reserved for Monegasques.")),
    ],
    "sources": [
        (("Conseil national", "National Council"), "https://www.conseil-national.mc/"),
        (("Gouvernement princier", "Prince's Government"), "https://www.gouv.mc/"),
        (("Wikipédia : élections nationales de 2023", "Wikipedia: 2023 general election"), "https://en.wikipedia.org/wiki/2023_Monegasque_general_election"),
    ],
}
