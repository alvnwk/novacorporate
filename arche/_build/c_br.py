"""Archè · Brésil. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs

D8 = ("8 décembre 2026", "8 December 2026")
LATAM = ("Amérique du Sud", "South America")

BR = {
    "name": ("Brésil", "Brazil"),
    "date": D8,
    "region": LATAM,
    "desc": ("La vie politique brésilienne en clair : la réélection de Lula en octobre 2026 face à Flávio Bolsonaro, le Congrès dominé par la droite, le fédéralisme, les partis et les enjeux. Archè, une création Nova Civic.",
             "Brazilian politics explained: Lula's re-election in October 2026 against Flávio Bolsonaro, a Congress dominated by the right, federalism, the parties and the issues. Archè, a Nova Civic creation."),
    "flag": ["#009c3b", "#ffdf00", "#002776"],
    "lead": ("Le Brésil est une république fédérale présidentielle. Le 25 octobre 2026, Luiz Inácio Lula da Silva a été réélu pour un quatrième mandat, non consécutif, avec 51,8 % des voix face à Flávio Bolsonaro, fils de l'ancien président. Arrivé second au premier tour, il est le premier candidat de l'histoire récente du pays à l'emporter malgré ce retard. Mais les élections du 4 octobre ont donné à la droite une large majorité au Congrès, qui siégera à partir de février 2027.",
             "Brazil is a federal presidential republic. On 25 October 2026, Luiz Inácio Lula da Silva was re-elected to a fourth, non-consecutive term with 51.8% of the vote against Flávio Bolsonaro, the former president's son. Second in the first round, he is the first candidate in the country's recent history to win after trailing. But the 4 October elections gave the right a large majority in Congress, which sits from February 2027."),
    "facts": [
        (("Régime", "System"), ("République fédérale présidentielle", "Federal presidential republic"), ("Constitution de 1988", "1988 constitution")),
        (("Président", "President"), ("Luiz Inácio Lula da Silva (PT)", "Luiz Inácio Lula da Silva (PT)"), ("Réélu le 25 octobre 2026", "Re-elected on 25 October 2026")),
        (("Prochaine investiture", "Next inauguration"), ("1er janvier 2027", "1 January 2027"), ("Pour un mandat de quatre ans", "For a four-year term")),
        (("Congrès", "Congress"), ("Chambre des députés (513) et Sénat (81)", "Chamber of Deputies (513) and Senate (81)"), ("Le PL de Bolsonaro, premier parti dans les deux chambres", "Bolsonaro's PL, the largest party in both houses")),
        (("Fédération", "Federation"), ("26 États et un district fédéral", "26 states and a federal district"), ("Gouverneurs élus en octobre 2026", "Governors elected in October 2026")),
        (("Vote", "Voting"), ("Obligatoire", "Compulsory"), ("De 18 à 70 ans", "From 18 to 70")),
        (("Capitale", "Capital"), ("Brasília", "Brasília"), ("Environ 213 millions d'habitants", "About 213 million people")),
        (("Dans le monde", "In the world"), ("Membre du G20, des BRICS et du Mercosur", "Member of the G20, BRICS and Mercosur"), ("Première économie d'Amérique latine", "Latin America's largest economy")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("1er janvier 2027", "1 January 2027"), "h": ("Investiture de Lula", "Lula's inauguration"), "p": ("Début de son quatrième mandat, jusqu'en 2030.", "Start of his fourth term, until 2030."), "hot": True},
            {"d": ("1er février 2027", "1 February 2027"), "h": ("Installation du nouveau Congrès", "New Congress sworn in"), "p": ("Les 513 députés élus le 4 octobre prennent leurs fonctions ; la droite y est majoritaire.", "The 513 deputies elected on 4 October take office; the right holds a majority.")},
        ],
        "next_src": [("Senado Notícias, octobre 2026", "https://www12.senado.leg.br/noticias/materias/2026/10/05/camara-pl-obtem-a-maior-bancada-federacao-pt-pcdob-pv-e-a-segunda-forca")],
        "news": [
            {"d": ("25 octobre 2026", "25 October 2026"), "h": ("Lula réélu", "Lula re-elected"), "p": ("51,8 % contre 48,2 % à Flávio Bolsonaro, soit environ 4,4 millions de voix d'écart.", "51.8% against 48.2% for Flávio Bolsonaro, a gap of about 4.4 million votes."), "hot": True},
            {"d": ("4 octobre 2026", "4 October 2026"), "h": ("Premier tour et élections au Congrès", "First round and congressional elections"), "p": ("Flávio Bolsonaro arrive en tête avec 47,03 % contre 45,16 % pour Lula. Le PL obtient 121 sièges de députés et 28 sénateurs ; la fédération menée par le PT, 88 députés.", "Flávio Bolsonaro comes first with 47.03% against 45.16% for Lula. The PL wins 121 deputy seats and 28 senators; the PT-led federation, 88 deputies.")},
        ],
        "src": [("Al Jazeera, 25 octobre 2026", "https://www.aljazeera.com/amp/news/liveblog/2026/10/25/brazil-election-results-2026-live-polls-close-in-lula-bolsonaro-face-off"), ("Senado Notícias", "https://www12.senado.leg.br/noticias/materias/2026/10/05/camara-pl-obtem-a-maior-bancada-federacao-pt-pcdob-pv-e-a-segunda-forca"),
                ("Rio Times, novembre 2026", "https://www.riotimesonline.com/brazil-election-congress-pl-largest-senate-bloc-right-2026/")],
    },
    "regime": {
        "intro": ("Un régime présidentiel où le président doit composer avec un Congrès très fragmenté et puissant.", "A presidential system in which the president must deal with a powerful and highly fragmented Congress."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Élu pour 4 ans", "Elected for 4 years"), "p": ("Chef de l'État et du gouvernement ; un seul mandat consécutif renouvelable.", "Head of state and government; may serve one consecutive re-election.")},
            {"k": ("La Chambre des députés", "The Chamber of Deputies"), "h": ("513 députés, 4 ans", "513 deputies, 4 years"), "p": ("Élus à la proportionnelle par État.", "Elected by proportional representation in each state.")},
            {"k": ("Le Sénat fédéral", "The Federal Senate"), "h": ("81 sénateurs, 8 ans", "81 senators, 8 years"), "p": ("Trois par État, renouvelés par tiers puis par deux tiers.", "Three per state, renewed alternately by one third and two thirds.")},
            {"k": ("Le Tribunal suprême fédéral", "The Supreme Federal Court"), "h": ("11 juges", "11 justices"), "p": ("Il a condamné Jair Bolsonaro en 2025 pour tentative de coup d'État.", "It convicted Jair Bolsonaro in 2025 of attempting a coup.")},
        ],
        "callout": ("Le « centrão », un ensemble de partis sans ligne idéologique forte, monnaie son soutien à tous les présidents.", "The \"centrão\", a group of parties with no strong ideological line, trades its support with every president."),
        "src": [("Sénat fédéral", "https://www12.senado.leg.br/"), ("Tribunal supérieur électoral", "https://www.tse.jus.br/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Luiz Inácio Lula da Silva",
             "text": ("Ancien ouvrier métallurgiste et syndicaliste, fondateur du Parti des travailleurs ; président de 2003 à 2010, puis depuis 2023.", "A former metalworker and union leader, founder of the Workers' Party; president from 2003 to 2010, and again since 2023."),
             "facts": [(("En fonction depuis", "In office since"), ("1er janvier 2023", "1 January 2023"))]},
            {"role": ("Vice-président", "Vice President"), "name": "Geraldo Alckmin",
             "text": ("Ancien gouverneur de São Paulo, issu du centre droit.", "A former governor of São Paulo from the centre-right."),
             "facts": [(("En fonction depuis", "In office since"), ("1er janvier 2023", "1 January 2023"))]},
            {"role": ("Principal adversaire", "Main opponent"), "name": "Flávio Bolsonaro",
             "text": ("Sénateur de Rio de Janeiro, candidat de la droite après l'inéligibilité et la condamnation de son père.", "Senator for Rio de Janeiro, the right's candidate after his father was barred and convicted."),
             "facts": []},
        ],
        "table": {"h": ("Les derniers présidents", "Recent presidents"), "head": [("Nom", "Name"), ("Période", "Period"), ("Parti", "Party")],
                  "rows": [["Lula", "2003 - 2010", "PT"], ["Dilma Rousseff", "2011 - 2016", ("PT, destituée", "PT, impeached")], ["Michel Temer", "2016 - 2018", "MDB"],
                           ["Jair Bolsonaro", "2019 - 2022", "PL"], ["Lula", ("depuis 2023", "since 2023"), "PT"]]},
        "src": [("Présidence de la République", "https://www.gov.br/planalto/"), ("Los Angeles Blade, octobre 2026", "https://www.losangelesblade.com/2026/10/25/lula-defeats-flavio-bolsonaro-in-second-round-of-brazilian-presidential-election/")],
    },
    "parties": {
        "intro": ("Une trentaine de partis représentés au Congrès.", "About thirty parties represented in Congress."),
        "list": [
            (("Parti des travailleurs", "Workers' Party"), "PT", ("Gauche, au pouvoir", "Left, in power"), ("Le parti de Lula.", "Lula's party.")),
            (("Parti libéral", "Liberal Party"), "PL", ("Droite, opposition", "Right, opposition"), ("Le parti des Bolsonaro, premier au Congrès en 2026.", "The Bolsonaros' party, the largest in Congress in 2026.")),
            (("União Brasil, PSD, MDB, Progressistas…", "União Brasil, PSD, MDB, Progressistas…"), "—", ("Centre et droite", "Centre and right"), ("Les partis du « centrão », dont le soutien fait les majorités.", "The \"centrão\" parties, whose support makes majorities.")),
        ],
        "src": [("Senado Notícias", "https://www12.senado.leg.br/noticias/materias/2026/10/05/camara-pl-obtem-a-maior-bancada-federacao-pt-pcdob-pv-e-a-segunda-forca")],
    },
    "elections": {
        "intro": ("Les élections générales de 2026.", "The 2026 general elections."),
        "list": [
            {"k": ("Présidentielle, 25 octobre 2026 (second tour)", "Presidential, 25 October 2026 (run-off)"), "h": ("Lula réélu", "Lula re-elected"),
             "p": ("Environ 64,3 millions de voix pour Lula, 59,8 millions pour Flávio Bolsonaro.", "About 64.3 million votes for Lula, 59.8 million for Flávio Bolsonaro."),
             "bars": [("Lula", 51.8), ("Flávio Bolsonaro", 48.2)],
             "aria": ("Résultats du second tour de 2026", "2026 run-off results"),
             "src": [("Al Jazeera", "https://www.aljazeera.com/amp/news/liveblog/2026/10/25/brazil-election-results-2026-live-polls-close-in-lula-bolsonaro-face-off")]},
        ],
        "systems": [
            {"k": ("Président", "President"), "h": ("Deux tours", "Two rounds"), "p": ("Majorité absolue des suffrages exprimés.", "Absolute majority of valid votes.")},
            {"k": ("Vote", "Voting"), "h": ("Électronique et obligatoire", "Electronic and compulsory"), "p": ("Urnes électroniques dans tout le pays depuis 2000.", "Electronic ballot boxes nationwide since 2000.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Gouverner sans majorité", "Governing without a majority"), ("La droite domine les deux chambres : Lula devra négocier chaque réforme.", "The right dominates both houses: Lula will have to negotiate every reform.")),
            (("La polarisation", "Polarisation"), ("Le pays reste coupé en deux entre la gauche et le bolsonarisme.", "The country remains split between the left and Bolsonarism.")),
            (("L'Amazonie", "The Amazon"), ("La lutte contre la déforestation est un enjeu majeur, intérieur et international.", "Fighting deforestation is a major domestic and international issue.")),
            (("La sécurité", "Security"), ("Les violences liées au crime organisé sont une préoccupation centrale des électeurs.", "Violence linked to organised crime is a central concern of voters.")),
            (("Les finances publiques", "Public finances"), ("Dette élevée et taux d'intérêt parmi les plus hauts du monde.", "High debt and some of the world's highest interest rates.")),
        ],
        "src": [("The Star, octobre 2026", "https://www.thestar.com.my/news/world/2026/10/05/right-wing-wave-in-brazil039s-congress-boosts-bolsonaro-camp-ahead-of-presidential-runoff")],
    },
    "history": [
        ("1822", ("Indépendance vis-à-vis du Portugal ; empire.", "Independence from Portugal; empire.")),
        ("1889", ("Proclamation de la République.", "The Republic is proclaimed.")),
        ("1964", ("Coup d'État militaire ; dictature jusqu'en 1985.", "Military coup; dictatorship until 1985.")),
        ("1988", ("Constitution démocratique.", "Democratic constitution.")),
        ("2003", ("Lula président.", "Lula becomes president.")),
        ("2016", ("Destitution de Dilma Rousseff.", "Dilma Rousseff impeached.")),
        ("2023", ("Retour de Lula ; émeutes bolsonaristes du 8 janvier à Brasília.", "Lula returns; Bolsonarist riots of 8 January in Brasília.")),
        ("2026", ("Quatrième victoire de Lula.", "Lula's fourth victory.")),
    ],
    "lexicon": [
        (("Centrão", "Centrão"), ("Partis du centre qui négocient leur soutien au gouvernement.", "Centre parties that trade their support for the government.")),
        (("Planalto", "Planalto"), ("Palais présidentiel ; désigne la présidence.", "The presidential palace; refers to the presidency.")),
        (("TSE", "TSE"), ("Tribunal supérieur électoral, qui organise les scrutins.", "Superior Electoral Court, which runs elections.")),
    ],
    "sources": [
        (("Tribunal supérieur électoral", "Superior Electoral Court"), "https://www.tse.jus.br/"),
        (("Chambre des députés", "Chamber of Deputies"), "https://www.camara.leg.br/"),
        (("Sénat fédéral", "Federal Senate"), "https://www12.senado.leg.br/"),
    ],
}
