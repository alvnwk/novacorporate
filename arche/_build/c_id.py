"""Archè · Indonésie. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_bn import SEA

D8 = ("8 décembre 2026", "8 December 2026")

ID = {
    "name": ("Indonésie", "Indonesia"),
    "date": D8,
    "region": SEA,
    "desc": ("La vie politique indonésienne en clair : le président Prabowo Subianto, la démission du vice-président Gibran, l'élection de son successeur par le MPR le 11 décembre 2026, les partis, le Parlement et les enjeux. Archè, une création Nova Civic.",
             "Indonesian politics explained: President Prabowo Subianto, Vice-President Gibran's resignation, the MPR's election of his successor on 11 December 2026, the parties, parliament and the issues. Archè, a Nova Civic creation."),
    "flag": ["#ce1126", "#ffffff"],
    "lead": ("L'Indonésie, plus grand pays musulman du monde, est une république présidentielle. Prabowo Subianto, ancien général, est président depuis octobre 2024. Son vice-président Gibran Rakabuming Raka, fils de l'ancien président Joko Widodo, a démissionné en novembre 2026 après une décision de la Cour suprême sur ses diplômes. L'Assemblée consultative du peuple (MPR) doit élire son successeur le 11 décembre, dans un climat tendu après des mois de manifestations.",
             "Indonesia, the world's largest Muslim-majority country, is a presidential republic. Prabowo Subianto, a former general, has been president since October 2024. His vice-president Gibran Rakabuming Raka, son of former president Joko Widodo, resigned in November 2026 after a Supreme Court ruling on his academic credentials. The People's Consultative Assembly (MPR) is due to elect his successor on 11 December, in a tense climate after months of protests."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1945, révisée de 1999 à 2002", "1945 constitution, amended 1999 to 2002")),
        (("Président", "President"), ("Prabowo Subianto (Gerindra)", "Prabowo Subianto (Gerindra)"), ("Depuis le 20 octobre 2024", "Since 20 October 2024")),
        (("Vice-présidence", "Vice presidency"), ("Vacante", "Vacant"), ("Depuis la démission de Gibran, le 12 novembre 2026", "Since Gibran's resignation on 12 November 2026")),
        (("Parlement", "Parliament"), ("DPR (580) et DPD (152)", "DPR (580) and DPD (152)"), ("Ensemble, ils forment le MPR", "Together they form the MPR")),
        (("Prochaines élections", "Next elections"), ("2029", "2029"), ("Présidentielle et législatives le même jour", "Presidential and legislative on the same day")),
        (("Îles", "Islands"), ("Plus de 17 000", "Over 17,000"), ("38 provinces", "38 provinces")),
        (("Capitale", "Capital"), ("Jakarta (transfert vers Nusantara en cours)", "Jakarta (move to Nusantara under way)"), ("Environ 280 millions d'habitants", "About 280 million people")),
        (("Dans le monde", "In the world"), ("Membre du G20, de l'ASEAN et des BRICS", "Member of the G20, ASEAN and BRICS"), ("Quatrième pays le plus peuplé", "Fourth most populous country")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("11 décembre 2026", "11 December 2026"), "h": ("Élection du vice-président par le MPR", "MPR elects the vice-president"), "p": ("Le président a proposé deux noms : le ministre de l'Agriculture Andi Amran Sulaiman et le ministre des Affaires étrangères Sugiono.", "The president has put forward two names: agriculture minister Andi Amran Sulaiman and foreign minister Sugiono."), "hot": True},
            {"d": ("2029", "2029"), "h": ("Élections générales", "General election"), "p": ("Présidentielle et législatives.", "Presidential and legislative.")},
        ],
        "next_src": [("Jakarta Post, décembre 2026", "https://www.thejakartapost.com/"), ("Antara", "https://en.antaranews.com/")],
        "news": [
            {"d": ("30 novembre 2026", "30 November 2026"), "h": ("Accusations contre l'ancien chef de la police", "Accusations against the former police chief"), "p": ("Le président Prabowo accuse le général Listyo Sigit Prabowo d'avoir préparé une trahison liée aux manifestations. Ces accusations n'ont pas été prouvées devant un tribunal.", "President Prabowo accuses General Listyo Sigit Prabowo of plotting treason linked to the protests. These accusations have not been proven in court."), "hot": True},
            {"d": ("12 novembre 2026", "12 November 2026"), "h": ("Démission du vice-président Gibran", "Vice-President Gibran resigns"), "p": ("Elle fait suite à une décision de la Cour suprême sur la validité de ses diplômes.", "It follows a Supreme Court ruling on the validity of his academic credentials.")},
        ],
        "src": [("Tempo, novembre 2026", "https://en.tempo.co/"), ("Jakarta Post", "https://www.thejakartapost.com/")],
    },
    "regime": {
        "intro": ("Une démocratie depuis la chute de Suharto en 1998, avec un président élu au suffrage direct.", "A democracy since Suharto's fall in 1998, with a directly elected president."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Élu pour 5 ans", "Elected for 5 years"), "p": ("Chef de l'État et du gouvernement, deux mandats au plus.", "Head of state and government, at most two terms.")},
            {"k": ("Le vice-président", "The Vice-President"), "h": ("Élu en ticket", "Elected on a ticket"), "p": ("En cas de vacance, le MPR choisit entre deux candidats proposés par le président.", "If vacant, the MPR chooses between two candidates put forward by the president.")},
            {"k": ("Le DPR", "The DPR"), "h": ("580 députés", "580 members"), "p": ("La chambre qui vote les lois et le budget.", "The house that passes laws and the budget.")},
            {"k": ("Le MPR", "The MPR"), "h": ("Assemblée consultative", "Consultative Assembly"), "p": ("Réunion du DPR et du DPD ; il peut réviser la Constitution.", "The DPR and DPD combined; it can amend the constitution.")},
        ],
        "callout": ("La quasi-totalité des partis représentés au DPR soutient le gouvernement de Prabowo, ce qui laisse très peu d'opposition parlementaire.", "Almost all parties in the DPR back Prabowo's government, leaving very little parliamentary opposition."),
        "src": [("Wikipédia, politique de l'Indonésie", "https://en.wikipedia.org/wiki/Politics_of_Indonesia")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Prabowo Subianto",
             "text": ("Ancien général des forces spéciales sous Suharto, battu en 2014 et 2019, puis ministre de la Défense de Joko Widodo.", "A former special forces general under Suharto, defeated in 2014 and 2019, then Joko Widodo's defence minister."),
             "facts": [(("En fonction depuis", "In office since"), ("20 octobre 2024", "20 October 2024"))]},
            {"role": ("Ancien vice-président", "Former Vice-President"), "name": "Gibran Rakabuming Raka",
             "text": ("Fils de Joko Widodo ; sa candidature en 2024 avait été rendue possible par une décision contestée de la Cour constitutionnelle.", "Son of Joko Widodo; his 2024 candidacy was made possible by a disputed Constitutional Court ruling."),
             "facts": [(("Démission", "Resigned"), ("12 novembre 2026", "12 November 2026"))]},
        ],
        "table": {"h": ("Les présidents depuis 1998", "Presidents since 1998"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["B. J. Habibie", "1998 - 1999"], ["Abdurrahman Wahid", "1999 - 2001"], ["Megawati Sukarnoputri", "2001 - 2004"], ["Susilo Bambang Yudhoyono", "2004 - 2014"], ["Joko Widodo", "2014 - 2024"], ["Prabowo Subianto", ("depuis 2024", "since 2024")]]},
        "src": [("Wikipédia, Prabowo Subianto", "https://en.wikipedia.org/wiki/Prabowo_Subianto")],
    },
    "parties": {
        "intro": ("Une large coalition présidentielle.", "A broad presidential coalition."),
        "list": [
            (("Gerindra", "Gerindra"), "Gerindra", ("Nationaliste, au pouvoir", "Nationalist, in power"), ("Le parti fondé par Prabowo Subianto.", "The party founded by Prabowo Subianto.")),
            (("PDI-P", "PDI-P"), "PDI-P", ("Nationaliste de centre gauche", "Centre-left nationalist"), ("Le parti de Megawati Sukarnoputri, premier au DPR, resté hors du gouvernement.", "Megawati Sukarnoputri's party, the largest in the DPR, which stayed out of government.")),
            (("Golkar", "Golkar"), "Golkar", ("Centre droit, au gouvernement", "Centre-right, in government"), ("L'ancien parti de Suharto.", "Suharto's former party.")),
            (("PKB, NasDem, PKS, PAN, Démocrates", "PKB, NasDem, PKS, PAN, Democrats"), "—", ("Partis islamiques et nationalistes", "Islamic and nationalist parties"), ("La plupart soutiennent le président.", "Most back the president.")),
        ],
        "src": [("Wikipédia, législatives de 2024", "https://en.wikipedia.org/wiki/2024_Indonesian_legislative_election")],
    },
    "elections": {
        "intro": ("La dernière présidentielle.", "The latest presidential election."),
        "list": [
            {"k": ("Présidentielle, 14 février 2024", "Presidential, 14 February 2024"), "h": ("Prabowo élu au premier tour", "Prabowo elected in the first round"),
             "p": ("Le ticket Prabowo-Gibran l'emporte largement.", "The Prabowo-Gibran ticket wins comfortably."),
             "bars": [("Prabowo Subianto", 58.59), ("Anies Baswedan", 24.95), ("Ganjar Pranowo", 16.47)],
             "aria": ("Résultats de la présidentielle de 2024", "2024 presidential election results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Indonesian_presidential_election")]},
        ],
        "systems": [
            {"k": ("Président", "President"), "h": ("Deux tours", "Two rounds"), "p": ("Plus de 50 % des voix et au moins 20 % dans la moitié des provinces.", "More than 50% of the vote and at least 20% in half the provinces.")},
            {"k": ("DPR", "DPR"), "h": ("Proportionnelle", "Proportional"), "p": ("Seuil national de 4 %.", "A 4% national threshold.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La vice-présidence", "The vice presidency"), ("Le choix du MPR dira qui pourrait succéder un jour à Prabowo.", "The MPR's choice will show who could one day succeed Prabowo.")),
            (("Les manifestations", "Protests"), ("Contestation sociale et répression ; la place de l'armée et de la police fait débat.", "Social protest and repression; the role of the army and police is debated.")),
            (("Le recul démocratique", "Democratic backsliding"), ("Les critiques dénoncent une opposition affaiblie et le retour de militaires à des postes civils.", "Critics point to a weakened opposition and soldiers returning to civilian posts.")),
            (("Le programme de repas gratuits", "Free meals programme"), ("Mesure phare du président, coûteuse pour le budget.", "The president's flagship measure, costly for the budget.")),
            (("La nouvelle capitale", "The new capital"), ("Le transfert vers Nusantara, à Bornéo, avance lentement.", "The move to Nusantara, on Borneo, is progressing slowly.")),
        ],
        "src": [("Tempo", "https://en.tempo.co/")],
    },
    "history": [
        ("1945", ("Proclamation de l'indépendance par Sukarno.", "Independence proclaimed by Sukarno.")),
        ("1965", ("Massacres anticommunistes ; Suharto prend le pouvoir.", "Anti-communist massacres; Suharto takes power.")),
        ("1998", ("Chute de Suharto, début de la Reformasi.", "Suharto falls; Reformasi begins.")),
        ("2004", ("Première présidentielle au suffrage direct.", "First direct presidential election.")),
        ("2014", ("Joko Widodo président.", "Joko Widodo becomes president.")),
        ("2024", ("Prabowo Subianto élu.", "Prabowo Subianto elected.")),
        ("2026", ("Démission du vice-président Gibran.", "Vice-President Gibran resigns.")),
    ],
    "lexicon": [
        (("MPR", "MPR"), ("Assemblée consultative du peuple.", "People's Consultative Assembly.")),
        (("DPR", "DPR"), ("Conseil représentatif du peuple, la chambre basse.", "People's Representative Council, the lower house.")),
        (("Reformasi", "Reformasi"), ("La transition démocratique après 1998.", "The democratic transition after 1998.")),
        (("Pancasila", "Pancasila"), ("Les cinq principes, idéologie officielle de l'État.", "The five principles, the state's official ideology.")),
    ],
    "sources": [
        (("Jakarta Post", "Jakarta Post"), "https://www.thejakartapost.com/"),
        (("Tempo", "Tempo"), "https://en.tempo.co/"),
        (("Antara", "Antara"), "https://en.antaranews.com/"),
    ],
}
