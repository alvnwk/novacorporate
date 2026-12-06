"""Archè · Vatican / Vatican City. Vérifié le 6 décembre 2026."""
from common import D6, SECTIONS, ISSUES_I

VA = {
    "name": ("Vatican", "Vatican City"),
    "date": D6,
    "desc": ("La vie politique du Vatican en clair : une monarchie absolue élective, le pape Léon XIV, le Saint-Siège, la Commission pontificale, le collège des cardinaux et le conclave. Archè, une création Nova Civic.",
             "Vatican politics explained: an elective absolute monarchy, Pope Leo XIV, the Holy See, the Pontifical Commission, the College of Cardinals and the conclave. Archè, a Nova Civic creation."),
    "flag": ["#ffe000", "#f3efe6", "#f3efe6"],
    "lead": ("Le plus petit État du monde est une monarchie absolue élective : le pape y détient tous les pouvoirs, législatif, exécutif et judiciaire. Il est élu à vie par les cardinaux de moins de 80 ans réunis en conclave. Le 8 mai 2025, l'Américain Robert Francis Prevost est devenu le pape Léon XIV, après la mort du pape François.",
             "The world's smallest state is an elective absolute monarchy: the pope holds all legislative, executive and judicial power. He is elected for life by the cardinals under 80 gathered in a conclave. On 8 May 2025, American Robert Francis Prevost became Pope Leo XIV, after the death of Pope Francis."),
    "facts": [
        (("Régime", "System"), ("Monarchie absolue élective", "Elective absolute monarchy"), ("Théocratie", "Theocracy")),
        (("Loi fondamentale", "Fundamental law"), ("13 mai 2023", "13 May 2023"), ("Promulguée par le pape François", "Promulgated by Pope Francis")),
        (("Chef de l'État", "Head of state"), ("Le pape Léon XIV", "Pope Leo XIV"), ("Élu le 8 mai 2025", "Elected on 8 May 2025")),
        (("Gouvernorat", "Governorate"), ("Sœur Raffaella Petrini", "Sister Raffaella Petrini"), ("Présidente depuis mars 2025", "President since March 2025")),
        (("Législatif", "Legislature"), ("Commission pontificale", "Pontifical Commission"), ("Une présidente et six cardinaux", "A president and six cardinals")),
        (("Électeurs du pape", "Papal electors"), ("118 cardinaux de moins de 80 ans", "118 cardinals under 80"), ("Sur 242 cardinaux", "Out of 242 cardinals")),
        (("Territoire", "Territory"), ("44 hectares", "44 hectares"), ("Enclavé dans Rome", "Enclosed within Rome")),
        (("Dans le monde", "In the world"), ("Observateur permanent à l'ONU", "Permanent observer at the UN"), ("Le Saint-Siège a des relations avec 184 États", "The Holy See has relations with 184 states")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("À venir", "To come"), "h": ("Premier consistoire de Léon XIV", "Leo XIV's first consistory"), "p": ("La création de nouveaux cardinaux modifiera le collège électoral.", "Creating new cardinals will change the electoral college.")},
            {"d": ("2027", "2027"), "h": ("Réforme de la Curie", "Curia reform"), "p": ("Application de la constitution Praedicate Evangelium de 2022.", "Implementation of the 2022 constitution Praedicate Evangelium.")},
            {"d": ("Non fixée", "Not set"), "h": ("Prochain conclave", "Next conclave"), "p": ("Il ne se réunit qu'à la mort ou à la renonciation du pape.", "It only meets on the death or resignation of the pope."), "hot": True},
        ],
        "next_src": [("Saint-Siège", "https://www.vatican.va/")],
        "news": [
            {"d": ("8 mai 2025", "8 May 2025"), "h": ("Élection de Léon XIV", "Leo XIV elected"), "p": ("Premier pape né aux États-Unis, élu au quatrième tour du conclave par 133 cardinaux électeurs.", "The first pope born in the United States, elected on the fourth ballot by 133 cardinal electors.")},
            {"d": ("21 avril 2025", "21 April 2025"), "h": ("Mort du pape François", "Death of Pope Francis"), "p": ("Il avait été élu en 2013.", "He had been elected in 2013.")},
            {"d": ("Mars 2025", "March 2025"), "h": ("Une femme à la tête du Gouvernorat", "A woman heads the Governorate"), "p": ("Sœur Raffaella Petrini devient présidente de la Commission pontificale.", "Sister Raffaella Petrini becomes president of the Pontifical Commission.")},
        ],
        "src": [("Wikipédia, conclave de 2025", "https://en.wikipedia.org/wiki/2025_papal_conclave")],
    },
    "regime": {
        "intro": ("Il faut distinguer l'État de la Cité du Vatican, créé en 1929, et le Saint-Siège, le gouvernement de l'Église catholique, qui mène la diplomatie.", "The State of Vatican City, created in 1929, must be distinguished from the Holy See, the government of the Catholic Church, which conducts diplomacy."),
        "cards": [
            {"k": ("Le pape", "The pope"), "h": ("Tous les pouvoirs", "All powers"), "p": ("Il peut déléguer, mais reste souverain absolu.", "He can delegate, but remains absolute sovereign.")},
            {"k": ("La Commission pontificale", "The Pontifical Commission"), "h": ("Le législatif", "The legislature"), "p": ("Une présidente et six cardinaux nommés pour cinq ans.", "A president and six cardinals appointed for five years.")},
            {"k": ("Le Gouvernorat", "The Governorate"), "h": ("L'administration", "The administration"), "p": ("Gère le territoire, les musées, la sécurité.", "Runs the territory, the museums and security.")},
            {"k": ("La Secrétairerie d'État", "The Secretariat of State"), "h": ("Diplomatie", "Diplomacy"), "p": ("Dirigée par le cardinal Pietro Parolin depuis 2013.", "Led by Cardinal Pietro Parolin since 2013.")},
            {"k": ("Le conclave", "The conclave"), "h": ("Élection du pape", "Electing the pope"), "p": ("Majorité des deux tiers des cardinaux électeurs.", "Two-thirds majority of cardinal electors.")},
            {"k": ("La Garde suisse", "The Swiss Guard"), "h": ("Depuis 1506", "Since 1506"), "p": ("Protège le pape.", "Protects the pope.")},
        ],
        "callout": ("Le Vatican n'a ni élections ni partis : le seul scrutin est le conclave, où votent les cardinaux de moins de 80 ans.", "The Vatican has neither elections nor parties: the only vote is the conclave, where cardinals under 80 vote."),
        "src": [("Saint-Siège", "https://www.vatican.va/"), ("État de la Cité du Vatican", "https://www.vaticanstate.va/")],
    },
    "gov": {
        "intro": ("Les plus hautes fonctions au 6 décembre 2026.", "The highest offices on 6 December 2026."),
        "people": [
            {"role": ("Pape, souverain de l'État", "Pope, sovereign of the State"), "name": ("Léon XIV", "Leo XIV"), "photo": "Pope Leo XIV",
             "text": ("Robert Francis Prevost, augustin né à Chicago, longtemps missionnaire au Pérou, puis préfet du dicastère pour les évêques.", "Robert Francis Prevost, an Augustinian born in Chicago, long a missionary in Peru, then prefect of the Dicastery for Bishops."),
             "facts": [(("Élu le", "Elected on"), ("8 mai 2025", "8 May 2025")), (("Né en", "Born"), ("1955", "1955"))]},
            {"role": ("Secrétaire d'État", "Secretary of State"), "name": "Pietro Parolin", "photo": "Pietro Parolin",
             "text": ("Diplomate, numéro deux du Saint-Siège depuis 2013.", "A diplomat, number two of the Holy See since 2013."),
             "facts": [(("En fonction depuis", "In office since"), ("2013", "2013")), (("Né en", "Born"), ("1955", "1955"))]},
            {"role": ("Présidente du Gouvernorat", "President of the Governorate"), "name": "Raffaella Petrini", "photo": "Raffaella Petrini",
             "text": ("Religieuse franciscaine, première femme à diriger l'administration de l'État.", "A Franciscan sister, the first woman to head the State's administration."),
             "facts": [(("En fonction depuis", "In office since"), ("Mars 2025", "March 2025")), (("Née en", "Born"), ("1969", "1969"))]},
        ],
        "list_h": ("Les institutions", "The institutions"),
        "list_i": ("Le Saint-Siège et l'État.", "The Holy See and the State."),
        "list": [
            (("Léon XIV", "Leo XIV"), ("Souverain pontife", "Supreme Pontiff"), ""),
            ("Pietro Parolin", ("Secrétaire d'État", "Secretary of State"), ""),
            ("Raffaella Petrini", ("Présidente de la Commission pontificale et du Gouvernorat", "President of the Pontifical Commission and the Governorate"), ""),
        ],
        "table": {"h": ("Les derniers papes", "Recent popes"), "head": [("Pape", "Pope"), ("Origine", "Origin"), ("Pontificat", "Pontificate")],
                  "rows": [["Jean-Paul II", ("Pologne", "Poland"), "1978 - 2005"], ["Benoît XVI", ("Allemagne", "Germany"), "2005 - 2013"], [("François", "Francis"), ("Argentine", "Argentina"), "2013 - 2025"], [("Léon XIV", "Leo XIV"), ("États-Unis et Pérou", "United States and Peru"), ("depuis 2025", "since 2025")]]},
        "src": [("Saint-Siège", "https://www.vatican.va/"), ("Wikipédia, Léon XIV", "https://en.wikipedia.org/wiki/Pope_Leo_XIV")],
    },
    "parl": {
        "chambers": [
            {"name": ("Cardinaux électeurs", "Cardinal electors"), "meta": ("Ceux qui éliraient le prochain pape, par pape qui les a créés", "Those who would elect the next pope, by the pope who created them"), "rows": 6, "maj": 79,
             "groups": [["JP2", ("Créés par Jean-Paul II", "Created by John Paul II"), 4, "#c9b37e"], ["B16", ("Créés par Benoît XVI", "Created by Benedict XVI"), 17, "#8e7cc3"], ["F", ("Créés par François", "Created by Francis"), 97, "#d4a017"]],
             "note": ("Il n'y a pas de parlement élu. Le seul vote est le conclave : il faut les deux tiers des voix, soit 79 sur 118. Les cardinaux perdent le droit de vote à 80 ans.", "There is no elected parliament. The only vote is the conclave: two thirds are needed, 79 of 118. Cardinals lose the right to vote at 80."),
             "src": [("Wikipédia, collège des cardinaux", "https://en.wikipedia.org/wiki/College_of_Cardinals")]},
        ],
    },
    "parties": {
        "intro": ("Il n'existe pas de partis au Vatican. On distingue parfois des sensibilités au sein de l'Église.", "There are no parties in the Vatican. Different currents within the Church are sometimes distinguished."),
        "list": [
            (("Sensibilité réformatrice", "Reform-minded current"), "", ("Dans la ligne de François", "In line with Francis"), ("Synodalité, accueil des migrants, écologie.", "Synodality, welcoming migrants, ecology.")),
            (("Sensibilité conservatrice", "Conservative current"), "", ("Tradition", "Tradition"), ("Attachée à la liturgie et à la doctrine classiques.", "Attached to classic liturgy and doctrine.")),
        ],
        "src": [("Saint-Siège", "https://www.vatican.va/")],
    },
    "elections": {
        "intro": ("Le conclave est la seule élection du Vatican.", "The conclave is the Vatican's only election."),
        "list": [
            {"k": ("Conclave, 7-8 mai 2025", "Conclave, 7-8 May 2025"), "h": ("Élection de Léon XIV", "Leo XIV elected"),
             "p": ("133 cardinaux électeurs, élection au quatrième tour. Les votes sont secrets ; seule la règle est connue :", "133 cardinal electors, elected on the fourth ballot. Votes are secret; only the rule is known:"),
             "bars": [(("Seuil requis (deux tiers)", "Required threshold (two thirds)"), 66.7)],
             "aria": ("Seuil du conclave", "Conclave threshold"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_papal_conclave")]},
        ],
        "systems": [
            {"k": ("Conclave", "Conclave"), "h": ("Chapelle Sixtine", "Sistine Chapel"), "p": ("Vote à huis clos, quatre tours par jour au plus.", "Closed-door voting, up to four ballots a day.")},
            {"k": ("Majorité", "Majority"), "h": ("Deux tiers", "Two thirds"), "p": ("Règle rétablie par Benoît XVI en 2007.", "Rule restored by Benedict XVI in 2007.")},
            {"k": ("Fumée", "Smoke"), "h": ("Noire ou blanche", "Black or white"), "p": ("La fumée blanche annonce l'élection.", "White smoke announces the election.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les finances", "Finances"), ("Déficit et réforme de la gestion financière.", "Deficit and reform of financial management.")),
            (("Les abus sexuels", "Sexual abuse"), ("La réponse de l'Église reste une question centrale.", "The Church's response remains a central issue.")),
            (("La place des femmes", "The role of women"), ("Plus de femmes à des postes de direction depuis 2020.", "More women in leadership posts since 2020.")),
            (("La diplomatie de paix", "Peace diplomacy"), ("Médiation proposée sur l'Ukraine et le Proche-Orient.", "Mediation offered on Ukraine and the Middle East.")),
        ],
        "src": [("Saint-Siège", "https://www.vatican.va/")],
    },
    "history": [
        ("756", ("Naissance des États pontificaux.", "Birth of the Papal States.")),
        ("1870", ("Prise de Rome ; le pape se dit prisonnier.", "Capture of Rome; the pope calls himself a prisoner.")),
        ("1929", ("Accords du Latran : création de l'État du Vatican.", "Lateran Treaty: Vatican City State created.")),
        ("1962", ("Concile Vatican II.", "Second Vatican Council.")),
        ("2013", ("Renonciation de Benoît XVI, élection de François.", "Benedict XVI resigns, Francis elected.")),
        ("2023", ("Nouvelle loi fondamentale.", "New fundamental law.")),
        ("2025", ("Élection de Léon XIV.", "Leo XIV elected.")),
    ],
    "lexicon": [
        (("Saint-Siège", "Holy See"), ("Le gouvernement de l'Église catholique.", "The government of the Catholic Church.")),
        (("Conclave", "Conclave"), ("Réunion des cardinaux pour élire le pape.", "Meeting of cardinals to elect the pope.")),
        (("Consistoire", "Consistory"), ("Cérémonie où le pape crée de nouveaux cardinaux.", "Ceremony in which the pope creates new cardinals.")),
    ],
    "sources": [
        (("Saint-Siège", "Holy See"), "https://www.vatican.va/"),
        (("État de la Cité du Vatican", "Vatican City State"), "https://www.vaticanstate.va/"),
        (("Wikipédia : conclave de 2025", "Wikipedia: 2025 papal conclave"), "https://en.wikipedia.org/wiki/2025_papal_conclave"),
    ],
}
