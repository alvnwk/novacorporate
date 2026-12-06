"""Archè · OCDE / OECD. Vérifié le 6 décembre 2026."""
from common import D6, ISSUES_I
from c_un import ORG
from c_g7 import S

OECD = {
    "name": ("OCDE", "OECD"),
    "date": D6,
    "region": ORG,
    "own_titles": True,
    "desc": ("L'OCDE en clair : 38 pays membres, Mathias Cormann, les études économiques, PISA, l'impôt minimum mondial et les huit pays candidats à l'adhésion. Archè, une création Nova Civic.",
             "The OECD explained: 38 member countries, Mathias Cormann, economic surveys, PISA, the global minimum tax and the eight countries seeking membership. Archè, a Nova Civic creation."),
    "flag": ["#0b3c7d", "#7ab800", "#0b3c7d"],
    "lead": ("Le laboratoire d'idées des pays riches : l'Organisation de coopération et de développement économiques compare les politiques publiques de ses 38 membres, publie des chiffres et des classements très suivis, comme PISA pour l'école, et négocie des normes communes, de la fiscalité à l'intelligence artificielle.",
             "The rich countries' think tank: the Organisation for Economic Co-operation and Development compares the public policies of its 38 members, publishes closely watched figures and rankings, such as PISA for schools, and negotiates common standards, from tax to artificial intelligence."),
    "facts": [
        (("Nature", "Nature"), ("Organisation internationale", "International organisation"), ("Observateur auprès des Nations unies", "UN observer")),
        (("Membres", "Members"), ("38 pays", "38 countries"), ("Huit candidats en cours d'adhésion", "Eight candidates in the accession process")),
        (("Secrétaire général", "Secretary-General"), ("Mathias Cormann", "Mathias Cormann"), ("Depuis le 1er juin 2021, second mandat depuis juin 2026", "Since 1 June 2021, second term since June 2026")),
        (("Décisions", "Decisions"), ("Par consensus", "By consensus"), ("Le Conseil réunit les 38 ambassadeurs", "The Council brings together the 38 ambassadors")),
        (("Poids", "Weight"), ("58 % du PIB mondial", "58% of world GDP"), ("Pour 1,4 milliard d'habitants", "For 1.4 billion people")),
        (("Création", "Founded"), ("1961", "1961"), ("Succède à l'OECE du plan Marshall, créée en 1948", "Succeeds the Marshall Plan's OEEC, founded in 1948")),
        (("Siège", "Headquarters"), ("Paris", "Paris"), ("Château de la Muette", "Château de la Muette")),
        (("Économiste en chef", "Chief Economist"), ("Stefano Scarpetta", "Stefano Scarpetta"), ("Nommé en 2026", "Appointed in 2026")),
    ],
    "sections": S(("Les membres", "The members"), ("Les travaux", "The work"), ("Adhésions et nominations", "Accessions and appointments")),
    "agenda": {
        "next": [
            {"d": ("Mars 2027", "March 2027"), "h": ("Perspectives économiques intermédiaires", "Interim Economic Outlook"), "p": ("L'OCDE publie ses prévisions complètes en juin et en décembre, et des mises à jour entre les deux.", "The OECD publishes full forecasts in June and December, with updates in between.")},
            {"d": ("Juin 2027", "June 2027"), "h": ("Réunion du Conseil au niveau des ministres", "Ministerial Council Meeting"), "p": ("Le rendez-vous annuel des ministres à Paris, présidé chaque année par un pays différent.", "The ministers' annual meeting in Paris, chaired by a different country each year."), "hot": True},
            {"d": ("2027", "2027"), "h": ("Suite des adhésions", "Accessions continue"), "p": ("Chaque candidat doit passer l'examen de plus de vingt comités avant que les 38 décident de l'inviter.", "Each candidate must pass reviews by more than twenty committees before the 38 decide to invite it.")},
        ],
        "next_src": [("OCDE", "https://www.oecd.org/fr/")],
        "news": [
            {"d": ("Juin 2026", "June 2026"), "h": ("Second mandat de Mathias Cormann", "Mathias Cormann's second term"), "p": ("L'ancien ministre australien des Finances entame un nouveau mandat de cinq ans à la tête de l'organisation.", "The former Australian finance minister begins a new five-year term at the head of the organisation.")},
            {"d": ("Février 2026", "February 2026"), "h": ("Nouvel économiste en chef", "New Chief Economist"), "p": ("L'Italien Stefano Scarpetta, jusque-là directeur de l'emploi, du travail et des affaires sociales, est désigné.", "Italy's Stefano Scarpetta, until then director for employment, labour and social affairs, is appointed.")},
            {"d": ("Juin 2025", "June 2025"), "h": ("Impôt minimum : une exception américaine", "Minimum tax: a US exception"), "p": ("Le G7 accepte que les groupes américains échappent à une partie de l'impôt minimum mondial de 15 %, négocié à l'OCDE.", "The G7 agrees that US groups will be spared part of the 15% global minimum tax negotiated at the OECD.")},
        ],
        "src": [("Wikipédia, OCDE", "https://en.wikipedia.org/wiki/OECD")],
    },
    "regime": {
        "intro": ("L'OCDE ne prête pas d'argent et ne fait pas de lois : elle produit des données, des analyses et des recommandations, et ses membres se surveillent mutuellement.", "The OECD neither lends money nor makes laws: it produces data, analysis and recommendations, and its members review each other."),
        "cards": [
            {"k": ("Le Conseil", "The Council"), "h": ("L'organe de décision", "The decision-making body"), "p": ("Les ambassadeurs des 38 membres, présidé par le secrétaire général, et une fois par an les ministres.", "The 38 members' ambassadors, chaired by the Secretary-General, and once a year the ministers.")},
            {"k": ("Les comités", "Committees"), "h": ("Plus de 300", "More than 300"), "p": ("Fonctionnaires nationaux et experts y comparent leurs politiques : fiscalité, éducation, santé, environnement…", "National officials and experts compare policies there: tax, education, health, environment…")},
            {"k": ("Le secrétariat", "The Secretariat"), "h": ("Environ 3 000 personnes", "About 3,000 staff"), "p": ("Économistes, juristes et statisticiens, installés à Paris.", "Economists, lawyers and statisticians, based in Paris.")},
            {"k": ("L'examen par les pairs", "Peer review"), "h": ("La méthode de l'OCDE", "The OECD method"), "p": ("Chaque pays voit ses politiques examinées par les autres, puis reçoit des recommandations publiques.", "Each country has its policies examined by the others, then receives public recommendations.")},
        ],
        "callout": ("À ne pas confondre avec l'OSCE, organisation de sécurité basée à Vienne.", "Not to be confused with the OSCE, a security organisation based in Vienna."),
        "src": [("OCDE, à propos", "https://www.oecd.org/fr/about/"), ("Wikipédia, OCDE", "https://en.wikipedia.org/wiki/OECD")],
    },
    "gov": {
        "intro": ("La direction de l'organisation au 6 décembre 2026.", "The organisation's leadership on 6 December 2026."),
        "people": [
            {"role": ("Secrétaire général de l'OCDE", "OECD Secretary-General"), "name": "Mathias Cormann", "photo": "Mathias Cormann",
             "text": ("Ancien ministre australien des Finances (2013-2020), né en Belgique. Premier Australien à diriger l'OCDE, élu en 2021 face à la Suédoise Cecilia Malmström.", "Former Australian finance minister (2013-2020), born in Belgium. The first Australian to lead the OECD, elected in 2021 against Sweden's Cecilia Malmström."),
             "facts": [(("En fonction depuis", "In office since"), ("1er juin 2021", "1 June 2021")), (("Mandat", "Term"), ("Cinq ans, renouvelable", "Five years, renewable"))]},
        ],
        "src": [("OCDE, secrétaire général", "https://www.oecd.org/fr/about/secretary-general/"), ("Wikipédia, Mathias Cormann", "https://en.wikipedia.org/wiki/Mathias_Cormann")],
    },
    "parl": {
        "intro": ("Chaque point est un pays membre. Survolez-le (ou touchez-le sur téléphone) pour voir sa région.", "Each dot is a member country. Hover over it (or tap it on a phone) to see its region."),
        "chambers": [{
            "name": ("Conseil de l'OCDE", "OECD Council"), "meta": ("38 membres par région", "38 members by region"), "rows": 3,
            "maj_t": ("Les décisions se prennent par consensus des 38.", "Decisions are taken by consensus of all 38."),
            "groups": [["AM", ("Amériques", "Americas"), 6, "#f2b705"], ["EU", ("Europe", "Europe"), 27, "#1971c2"], ["IL", ("Israël", "Israel"), 1, "#9c36b5"], ["AP", ("Asie-Pacifique", "Asia-Pacific"), 4, "#e8590c"]],
            "note": ("Dont 22 pays de l'Union européenne. Les derniers entrés sont la Colombie (2020) et le Costa Rica (2021).", "Including 22 EU countries. The latest to join were Colombia (2020) and Costa Rica (2021)."),
            "src": [("OCDE, membres", "https://www.oecd.org/fr/about/members-partners/")],
        }],
    },
    "parties": {
        "intro": ("Quelques travaux qui font référence dans le débat public.", "Some of the work that sets the reference in public debate."),
        "list": [
            (("Programme international pour le suivi des acquis des élèves", "Programme for International Student Assessment"), "PISA", ("École", "Schools"), ("Tous les trois ans environ, le niveau des jeunes de 15 ans en mathématiques, lecture et sciences, dans plus de 80 pays.", "Every three years or so, 15-year-olds' skills in maths, reading and science, in more than 80 countries.")),
            (("Impôt minimum mondial", "Global minimum tax"), ("Pilier 2", "Pillar Two"), ("Fiscalité", "Tax"), ("Accord de 2021 entre plus de 130 pays pour taxer les grandes multinationales à au moins 15 %.", "A 2021 agreement among more than 130 countries to tax large multinationals at 15% or more.")),
            (("Études économiques", "Economic Surveys"), "", ("Chaque pays", "Every country"), ("Un diagnostic de l'économie de chaque membre tous les deux ans environ, avec des recommandations.", "A diagnosis of each member's economy roughly every two years, with recommendations.")),
            (("Principes sur l'intelligence artificielle", "AI Principles"), "", ("Numérique", "Digital"), ("Adoptés en 2019, premiers principes intergouvernementaux sur l'IA, repris par le G20.", "Adopted in 2019, the first intergovernmental AI principles, taken up by the G20.")),
            (("Aide publique au développement", "Official development assistance"), ("CAD", "DAC"), ("Développement", "Development"), ("Le Comité d'aide au développement définit et mesure l'aide des pays donateurs.", "The Development Assistance Committee defines and measures donor countries' aid.")),
        ],
        "src": [("OCDE, thèmes", "https://www.oecd.org/fr/topics/")],
    },
    "elections": {
        "intro": ("Le secrétaire général est choisi par les membres, et l'entrée d'un pays exige l'unanimité.", "The Secretary-General is chosen by the members, and admitting a country requires unanimity."),
        "list": [
            {"k": ("Les candidats à l'adhésion", "Accession candidates"), "h": ("Huit pays", "Eight countries"),
             "p": ("Argentine, Brésil, Bulgarie, Croatie, Indonésie, Pérou, Roumanie et Thaïlande suivent une feuille de route d'adhésion adoptée entre 2022 et 2024.",
                   "Argentina, Brazil, Bulgaria, Croatia, Indonesia, Peru, Romania and Thailand are following accession roadmaps adopted between 2022 and 2024."),
             "src": [("Wikipédia, OCDE, adhésions", "https://en.wikipedia.org/wiki/OECD")]},
            {"k": ("Élection du secrétaire général, mars 2021", "Secretary-General election, March 2021"), "h": ("Mathias Cormann l'emporte", "Mathias Cormann wins"),
             "p": ("Il a obtenu le soutien d'une majorité des membres face à Cecilia Malmström, ancienne commissaire européenne au commerce, et succédé au Mexicain Ángel Gurría, resté quinze ans.",
                   "He won the support of a majority of members against Cecilia Malmström, a former EU trade commissioner, and succeeded Mexico's Ángel Gurría, who served fifteen years."),
             "src": [("Wikipédia, Mathias Cormann", "https://en.wikipedia.org/wiki/Mathias_Cormann")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'impôt minimum mondial", "The global minimum tax"), ("Le compromis de 2025 avec Washington fragilise l'accord, que certains pays appliquent déjà.", "The 2025 compromise with Washington weakens the deal, which some countries already apply.")),
            (("L'élargissement", "Enlargement"), ("Faire entrer de grands émergents comme le Brésil et l'Indonésie changerait la nature d'un club longtemps réservé aux pays riches.", "Admitting major emerging economies like Brazil and Indonesia would change the nature of a club long reserved for rich countries.")),
            (("L'intelligence artificielle", "Artificial intelligence"), ("L'OCDE suit les effets de l'IA sur l'emploi et coordonne des normes communes.", "The OECD tracks AI's effects on jobs and coordinates common standards.")),
            (("La croissance", "Growth"), ("Choc énergétique de 2026, droits de douane et dettes publiques élevées pèsent sur les perspectives des membres.", "The 2026 energy shock, tariffs and high public debt weigh on members' prospects.")),
        ],
        "src": [("OCDE", "https://www.oecd.org/fr/"), ("Wikipédia, OCDE", "https://en.wikipedia.org/wiki/OECD")],
    },
    "history": [
        ("1948", ("Création de l'OECE pour gérer l'aide américaine du plan Marshall.", "The OEEC is created to manage US Marshall Plan aid.")),
        ("1961", ("L'OECE devient l'OCDE, avec les États-Unis et le Canada.", "The OEEC becomes the OECD, with the United States and Canada.")),
        ("1964", ("Entrée du Japon, premier membre hors d'Europe et d'Amérique du Nord.", "Japan joins, the first member outside Europe and North America.")),
        ("1994", ("Entrée du Mexique, puis de pays d'Europe centrale à partir de 1995.", "Mexico joins, followed by Central European countries from 1995.")),
        ("2000", ("Première enquête PISA.", "First PISA survey.")),
        ("2021", ("Accord sur l'impôt minimum mondial ; Mathias Cormann secrétaire général.", "Global minimum tax agreement; Mathias Cormann becomes Secretary-General.")),
    ],
    "lexicon": [
        (("PISA", "PISA"), ("Enquête internationale sur les compétences des élèves de 15 ans.", "International survey of 15-year-old students' skills.")),
        (("Feuille de route d'adhésion", "Accession roadmap"), ("Liste des conditions qu'un pays candidat doit remplir.", "The list of conditions a candidate country must meet.")),
        (("Cadre inclusif", "Inclusive Framework"), ("Forum de plus de 140 pays qui négocie les règles fiscales internationales sous l'égide de l'OCDE.", "A forum of more than 140 countries negotiating international tax rules under the OECD.")),
    ],
    "sources": [
        (("OCDE, site officiel", "OECD, official site"), "https://www.oecd.org/fr/"),
        (("Wikipédia : OCDE", "Wikipedia: OECD"), "https://en.wikipedia.org/wiki/OECD"),
        (("Wikipédia : Mathias Cormann", "Wikipedia: Mathias Cormann"), "https://en.wikipedia.org/wiki/Mathias_Cormann"),
    ],
}
