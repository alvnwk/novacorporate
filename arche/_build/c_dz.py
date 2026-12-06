"""Archè · Algérie. Vérifié le 6 décembre 2026."""
from common import D6, ISSUES_I, SECTIONS

NAF = ("Afrique du Nord", "North Africa")

DZ = {
    "name": ("Algérie", "Algeria"),
    "date": D6,
    "region": NAF,
    "desc": ("La vie politique algérienne en clair : le président Abdelmadjid Tebboune, le Premier ministre, le Parlement, les législatives de juillet 2026, les partis et les grands enjeux. Archè, une création Nova Civic.",
             "Algerian politics explained: President Abdelmadjid Tebboune, the Prime Minister, Parliament, the July 2026 election, the parties and the big issues. Archè, a Nova Civic creation."),
    "flag": ["#006233", "#ffffff", "#d21034"],
    "lead": ("L'Algérie est une république à régime présidentiel fort : le président, élu pour cinq ans, nomme le Premier ministre et détermine la politique du pays. Abdelmadjid Tebboune est au pouvoir depuis décembre 2019 et a été réélu en 2024. Aux législatives du 2 juillet 2026, marquées par une participation de 21 %, le FLN est resté le premier parti de l'Assemblée populaire nationale.",
             "Algeria is a republic with a strong presidential system: the president, elected for five years, appoints the Prime Minister and sets the country's policy. Abdelmadjid Tebboune has been in power since December 2019 and was re-elected in 2024. In the parliamentary election of 2 July 2026, with turnout of 21%, the FLN remained the largest party in the People's National Assembly."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution révisée en 2020", "Constitution amended in 2020")),
        (("Président", "President"), ("Abdelmadjid Tebboune", "Abdelmadjid Tebboune"), ("Depuis le 19 décembre 2019, réélu en 2024", "Since 19 December 2019, re-elected in 2024")),
        (("Premier ministre", "Prime Minister"), ("Sifi Ghrieb", "Sifi Ghrieb"), ("Depuis septembre 2025", "Since September 2025")),
        (("Parlement", "Parliament"), ("Deux chambres", "Two chambers"), ("Assemblée populaire nationale (407) et Conseil de la nation", "People's National Assembly (407) and Council of the Nation")),
        (("Dernière élection", "Last election"), ("Législatives du 2 juillet 2026", "Parliamentary election, 2 July 2026"), ("Participation : 21 %", "Turnout: 21%")),
        (("Prochaine présidentielle", "Next presidential election"), ("2029", "2029"), ("Deux mandats au plus", "Two terms at most")),
        (("Capitale", "Capital"), ("Alger", "Algiers"), ("Plus grand pays d'Afrique par la superficie", "Africa's largest country by area")),
        (("Dans le monde", "In the world"), ("Membre de l'Union africaine et de la Ligue arabe", "Member of the African Union and the Arab League"), ("Grand exportateur de gaz", "A major gas exporter")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("Décembre 2026", "December 2026"), "h": ("Vote de la loi de finances 2027", "2027 finance bill"), "p": ("Le Parlement adopte chaque fin d'année le budget de l'État.", "Parliament passes the state budget at the end of each year.")},
            {"d": ("Septembre 2029", "September 2029"), "h": ("Élection présidentielle", "Presidential election"), "p": ("Abdelmadjid Tebboune, qui achèvera son second mandat, ne pourra pas se représenter.", "Abdelmadjid Tebboune, completing his second term, cannot run again."), "hot": True},
        ],
        "next_src": [("Wikipédia, politique de l'Algérie", "https://en.wikipedia.org/wiki/Politics_of_Algeria")],
        "news": [
            {"d": ("29 novembre 2026", "29 November 2026"), "h": ("Une journaliste poursuivie", "A journalist prosecuted"), "p": ("Le parquet requiert deux ans de prison contre la directrice du quotidien El Fadjr, Hadda Hazem, pour diffamation.", "Prosecutors seek two years in prison for the editor of the El Fadjr daily, Hadda Hazem, for defamation.")},
            {"d": ("25 octobre 2026", "25 October 2026"), "h": ("Déploiement militaire au Niger autorisé", "Military deployment to Niger authorised"), "p": ("Le Parlement approuve l'envoi de forces pour protéger les installations pétrolières de la Sonatrach.", "Parliament approves sending forces to protect Sonatrach's oil facilities.")},
            {"d": ("10 septembre 2026", "10 September 2026"), "h": ("Rupture avec les Émirats arabes unis", "Ties cut with the United Arab Emirates"), "p": ("Alger rompt ses relations diplomatiques, en invoquant des actes « hostiles ».", "Algiers severs diplomatic relations, citing \"hostile\" acts.")},
            {"d": ("11 juillet 2026", "11 July 2026"), "h": ("Réconciliation avec le Mali", "Reconciliation with Mali"), "p": ("Le Mali rétablit ses relations diplomatiques après un an de rupture.", "Mali restores diplomatic relations after a year-long rift.")},
            {"d": ("2 juillet 2026", "2 July 2026"), "h": ("Législatives : le FLN en tête", "Parliamentary election: FLN first"), "p": ("Le FLN obtient 91 sièges sur 407, devant le RND (74). La participation, de 21 %, est la plus faible jamais enregistrée.", "The FLN wins 91 of 407 seats, ahead of the RND (74). Turnout, at 21%, is the lowest on record."), "hot": True},
            {"d": ("13-14 avril 2026", "13-14 April 2026"), "h": ("Visite du pape Léon XIV", "Pope Leo XIV visits"), "p": ("Première visite d'un pape en Algérie.", "The first papal visit to Algeria.")},
        ],
        "src": [("Wikipédia, 2026 en Algérie", "https://en.wikipedia.org/wiki/2026_in_Algeria")],
    },
    "regime": {
        "intro": ("La Constitution de 2020 a gardé un exécutif dominé par le président, avec un Parlement à deux chambres.", "The 2020 constitution kept an executive dominated by the president, with a two-chamber parliament."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Élu pour cinq ans", "Elected for five years"), "p": ("Chef de l'État et des armées, il nomme le Premier ministre ; deux mandats au plus.", "Head of state and commander-in-chief, he appoints the Prime Minister; two terms at most.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Nommé par le président", "Appointed by the president"), "p": ("Il coordonne le gouvernement et applique le programme présidentiel.", "He coordinates the government and implements the president's programme.")},
            {"k": ("L'Assemblée populaire nationale", "The People's National Assembly"), "h": ("407 députés, 5 ans", "407 deputies, 5 years"), "p": ("Élue à la proportionnelle, elle vote les lois et le budget.", "Elected by proportional representation, it passes laws and the budget.")},
            {"k": ("Le Conseil de la nation", "The Council of the Nation"), "h": ("Chambre haute", "Upper house"), "p": ("Deux tiers de ses membres sont élus par les élus locaux, un tiers est nommé par le président.", "Two thirds of its members are elected by local councillors, one third appointed by the president.")},
        ],
        "callout": ("L'armée occupe une place centrale dans la vie politique depuis l'indépendance.", "The army has played a central role in politics since independence."),
        "src": [("Présidence de la République", "https://www.el-mouradia.dz/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 6 décembre 2026.", "The main offices on 6 December 2026."),
        "people": [
            {"role": ("Président de la République", "President of the Republic"), "name": "Abdelmadjid Tebboune", "photo": "Abdelmadjid Tebboune",
             "text": ("Ancien Premier ministre (2017), élu en 2019 après le mouvement de contestation du Hirak, réélu en septembre 2024.", "A former Prime Minister (2017), elected in 2019 after the Hirak protest movement, re-elected in September 2024."),
             "facts": [(("En fonction depuis", "In office since"), ("19 décembre 2019", "19 December 2019")), (("Né en", "Born"), ("1945", "1945"))]},
        ],
        "list_h": ("Le gouvernement", "The government"),
        "list_i": ("Quelques membres clés du gouvernement.", "Some key members of the government."),
        "list": [
            ("Abdelmadjid Tebboune", ("Président", "President"), "—"),
            ("Sifi Ghrieb", ("Premier ministre", "Prime Minister"), "—"),
            ("Ahmed Attaf", ("Affaires étrangères", "Foreign Affairs"), "—"),
        ],
        "table": {"h": ("Les derniers présidents", "Recent presidents"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Liamine Zéroual", "1994 - 1999"], ["Abdelaziz Bouteflika", "1999 - 2019"], ["Abdelkader Bensalah", ("2019 (intérim)", "2019 (interim)")], ["Abdelmadjid Tebboune", ("depuis 2019", "since 2019")]]},
        "src": [("Premier ministère", "https://www.premier-ministre.gov.dz/"), ("Wikipédia, 2026 en Algérie", "https://en.wikipedia.org/wiki/2026_in_Algeria")],
    },
    "parl": {
        "chambers": [
            {"name": ("Assemblée populaire nationale", "People's National Assembly"), "meta": ("Élue le 2 juillet 2026", "Elected on 2 July 2026"), "rows": 10, "maj": 204,
             "groups": [["FFS", ("Front des forces socialistes", "Socialist Forces Front"), 12, "#e53935"], ["Autres", ("Autres partis", "Other parties"), 42, "#7d8a99"], ["MSP", ("Mouvement de la société pour la paix", "Movement of Society for Peace"), 43, "#43a047"],
                        ["Bina", ("Mouvement El Bina", "National Construction Movement"), 40, "#26a69a"], ["FLN", ("Front de libération nationale", "National Liberation Front"), 91, "#c62828"], ["Ind", ("Indépendants", "Independents"), 33, "#d5d0c6"],
                        ["Mostakbal", ("Front El Moustakbal", "Future Front"), 56, "#1e88e5"], ["Voix", ("La Voix du peuple", "Voice of the People"), 16, "#8e24aa"], ["RND", ("Rassemblement national démocratique", "Democratic National Rally"), 74, "#1565c0"]],
             "note": ("Aucun parti n'a la majorité ; le FLN, le RND et d'autres formations soutiennent l'action du président. « Autres partis » réunit quinze petites formations.", "No party has a majority; the FLN, the RND and other parties support the president. \"Other parties\" covers fifteen small parties."),
             "src": [("Assemblée populaire nationale", "https://www.apn.dz/"), ("Wikipédia, législatives de 2026", "https://en.wikipedia.org/wiki/2026_Algerian_parliamentary_election")]},
        ],
    },
    "parties": {
        "intro": ("Le paysage partisan est dominé par les partis proches du pouvoir ; une partie de l'opposition a longtemps boycotté les scrutins.", "The party landscape is dominated by parties close to the government; part of the opposition long boycotted elections."),
        "list": [
            (("Front de libération nationale", "National Liberation Front"), "FLN", ("Nationaliste", "Nationalist"), ("Ancien parti unique, issu de la guerre d'indépendance.", "The former single party, born in the war of independence.")),
            (("Rassemblement national démocratique", "Democratic National Rally"), "RND", ("Centre droit", "Centre-right"), ("Fondé en 1997, proche du pouvoir.", "Founded in 1997, close to the government.")),
            (("Front El Moustakbal", "Future Front"), "Mostakbal", ("Centre", "Centre"), ("Fondé en 2012.", "Founded in 2012.")),
            (("Mouvement de la société pour la paix", "Movement of Society for Peace"), "MSP", ("Islamiste modéré", "Moderate Islamist"), ("Principal parti d'opposition islamiste.", "The main Islamist opposition party.")),
            (("Mouvement El Bina", "National Construction Movement"), "Bina", ("Islamiste modéré", "Moderate Islamist"), ("Issu d'une scission du MSP.", "A split from the MSP.")),
            (("Front des forces socialistes", "Socialist Forces Front"), "FFS", ("Gauche, ancré en Kabylie", "Left, rooted in Kabylie"), ("Plus ancien parti d'opposition, revenu au Parlement en 2026.", "The oldest opposition party, back in Parliament in 2026.")),
        ],
        "src": [("Wikipédia, législatives de 2026", "https://en.wikipedia.org/wiki/2026_Algerian_parliamentary_election")],
    },
    "elections": {
        "intro": ("Les deux derniers scrutins nationaux.", "The last two national elections."),
        "list": [
            {"k": ("Législatives, 2 juillet 2026", "Parliamentary election, 2 July 2026"), "h": ("Le FLN reste en tête", "The FLN stays first"),
             "p": ("Participation : 20,9 %. Résultats en voix :", "Turnout: 20.9%. Vote share:"),
             "bars": [("FLN", 17.57), ("RND", 15.31), (("Front El Moustakbal", "Future Front"), 12.50), ("MSP", 10.30), (("Mouvement El Bina", "National Construction Movement"), 8.98)],
             "aria": ("Résultats des législatives", "Parliamentary election results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2026_Algerian_parliamentary_election")]},
            {"k": ("Présidentielle, 7 septembre 2024", "Presidential election, 7 September 2024"), "h": ("Abdelmadjid Tebboune réélu", "Abdelmadjid Tebboune re-elected"),
             "p": ("Résultats officiels :", "Official results:"),
             "bars": [("Abdelmadjid Tebboune", 84.30), ("Abdelaali Hassani Cherif", 9.56), ("Youcef Aouchiche", 6.14)],
             "aria": ("Résultats de la présidentielle", "Presidential election results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Algerian_presidential_election")]},
        ],
        "systems": [
            {"k": ("Président", "President"), "h": ("Deux tours", "Two rounds"), "p": ("Majorité absolue au premier tour, sinon second tour.", "Absolute majority in the first round, otherwise a run-off.")},
            {"k": ("Assemblée", "Assembly"), "h": ("Proportionnelle", "Proportional representation"), "p": ("Listes ouvertes par wilaya (province), et sièges pour la diaspora.", "Open lists by wilaya (province), and seats for the diaspora.")},
            {"k": ("Qui vote", "Who votes"), "h": ("Dès 18 ans", "From 18"), "p": ("Environ 25 millions d'inscrits.", "About 25 million registered voters.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La participation", "Turnout"), ("Une abstention record, signe d'une défiance envers les institutions depuis le Hirak de 2019.", "Record abstention, a sign of distrust of institutions since the 2019 Hirak.")),
            (("L'économie", "The economy"), ("Forte dépendance au gaz et au pétrole, chômage des jeunes.", "Heavy dependence on gas and oil, youth unemployment.")),
            (("Les libertés", "Freedoms"), ("Poursuites contre des journalistes et des militants, dénoncées par des ONG.", "Prosecutions of journalists and activists, criticised by NGOs.")),
            (("Le Sahel", "The Sahel"), ("Instabilité aux frontières sud, relations tendues puis rétablies avec le Mali.", "Instability on the southern borders; relations with Mali strained, then restored.")),
            (("Le Sahara occidental", "Western Sahara"), ("Soutien au Front Polisario, source de tensions durables avec le Maroc.", "Support for the Polisario Front, a lasting source of tension with Morocco.")),
        ],
        "src": [("Wikipédia, 2026 en Algérie", "https://en.wikipedia.org/wiki/2026_in_Algeria")],
    },
    "history": [
        ("1830", ("Début de la colonisation française.", "French colonisation begins.")),
        ("1954", ("Début de la guerre d'indépendance.", "War of independence begins.")),
        ("1962", ("Indépendance, après les accords d'Évian.", "Independence, after the Évian Accords.")),
        ("1989", ("Fin du parti unique.", "End of single-party rule.")),
        ("1992", ("Arrêt du processus électoral, début de la « décennie noire ».", "Electoral process halted, start of the \"black decade\".")),
        ("1999", ("Élection d'Abdelaziz Bouteflika.", "Abdelaziz Bouteflika elected.")),
        ("2019", ("Le Hirak pousse Bouteflika à la démission ; Tebboune élu.", "The Hirak forces Bouteflika to resign; Tebboune elected.")),
    ],
    "lexicon": [
        (("Hirak", "Hirak"), ("Le mouvement de contestation populaire lancé en février 2019.", "The popular protest movement launched in February 2019.")),
        (("Wilaya", "Wilaya"), ("La province, échelon administratif et circonscription électorale.", "The province, an administrative unit and electoral constituency.")),
        (("APN", "APN"), ("L'Assemblée populaire nationale, la chambre basse.", "The People's National Assembly, the lower house.")),
    ],
    "sources": [
        (("Présidence de la République", "Office of the President"), "https://www.el-mouradia.dz/"),
        (("Assemblée populaire nationale", "People's National Assembly"), "https://www.apn.dz/"),
        (("Wikipédia : 2026 en Algérie", "Wikipedia: 2026 in Algeria"), "https://en.wikipedia.org/wiki/2026_in_Algeria"),
    ],
}
