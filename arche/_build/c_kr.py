"""Archè · Corée du Sud. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, SECTIONS
from c_cn import ASIA

D8 = ("8 décembre 2026", "8 December 2026")

KR = {
    "name": ("Corée du Sud", "South Korea"),
    "date": D8,
    "region": ASIA,
    "desc": ("La vie politique sud-coréenne en clair : le président Lee Jae-myung, élu en 2025 après la destitution de Yoon Suk-yeol, l'Assemblée nationale, les élections locales de 2026, les partis et les enjeux. Archè, une création Nova Civic.",
             "South Korean politics explained: President Lee Jae-myung, elected in 2025 after Yoon Suk-yeol's removal, the National Assembly, the 2026 local elections, the parties and the issues. Archè, a Nova Civic creation."),
    "flag": ["#ffffff", "#cd2e3a", "#0047a0", "#000000"],
    "lead": ("La Corée du Sud est une république présidentielle. Après la loi martiale décrétée par Yoon Suk-yeol en décembre 2024 et sa destitution, le démocrate Lee Jae-myung a été élu président en juin 2025. Son parti, majoritaire à l'Assemblée, a largement remporté les élections locales de juin 2026, en perdant toutefois Séoul. Aucun scrutin national n'est prévu avant 2028.",
             "South Korea is a presidential republic. After Yoon Suk-yeol declared martial law in December 2024 and was removed from office, Democrat Lee Jae-myung was elected president in June 2025. His party, which holds a majority in the Assembly, won the June 2026 local elections by a wide margin, though it lost Seoul. No national vote is due before 2028."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1987", "1987 constitution")),
        (("Président", "President"), ("Lee Jae-myung (Parti démocrate)", "Lee Jae-myung (Democratic Party)"), ("Élu le 3 juin 2025", "Elected on 3 June 2025")),
        (("Premier ministre", "Prime Minister"), ("Kim Min-seok", "Kim Min-seok"), ("Depuis juillet 2025", "Since July 2025")),
        (("Parlement", "Parliament"), ("Assemblée nationale, 300 députés", "National Assembly, 300 members"), ("Majorité du Parti démocrate", "Democratic Party majority")),
        (("Prochaines législatives", "Next parliamentary election"), ("Avril 2028", "April 2028"), ("Mandat de quatre ans", "Four-year term")),
        (("Mandat présidentiel", "Presidential term"), ("Cinq ans, non renouvelable", "Five years, single term"), ("Jusqu'en 2030", "Until 2030")),
        (("Capitale", "Capital"), ("Séoul", "Seoul"), ("Environ 51 millions d'habitants", "About 51 million people")),
        (("Dans le monde", "In the world"), ("Membre du G20 et de l'OCDE", "Member of the G20 and OECD"), ("Alliée des États-Unis", "A US ally")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("Avril 2028", "April 2028"), "h": ("Élections législatives", "Parliamentary election"), "p": ("Premier grand scrutin national après deux ans sans élection.", "The first major national vote after two years without an election.")},
            {"d": ("2030", "2030"), "h": ("Élection présidentielle", "Presidential election"), "p": ("Fin du mandat unique de cinq ans de Lee Jae-myung.", "End of Lee Jae-myung's single five-year term.")},
        ],
        "next_src": [("Wikipédia, élections partielles de 2026", "https://en.wikipedia.org/wiki/2026_South_Korean_by-elections")],
        "news": [
            {"d": ("3 juin 2026", "3 June 2026"), "h": ("Victoire démocrate aux élections locales", "Democratic win in local elections"), "p": ("Le Parti démocrate remporte 12 des 16 grandes mairies et provinces, mais le conservateur Oh Se-hoon est réélu maire de Séoul. Aux législatives partielles, les démocrates gagnent 9 sièges sur 14.", "The Democratic Party wins 12 of the 16 major mayoral and provincial races, but conservative Oh Se-hoon is re-elected mayor of Seoul. In parliamentary by-elections, the Democrats win 9 of 14 seats."), "hot": True},
            {"d": ("3 juin 2025", "3 June 2025"), "h": ("Lee Jae-myung élu président", "Lee Jae-myung elected president"), "p": ("Élection anticipée après la destitution de Yoon Suk-yeol, confirmée par la Cour constitutionnelle le 4 avril 2025.", "An early election after Yoon Suk-yeol's removal, upheld by the Constitutional Court on 4 April 2025.")},
            {"d": ("3 décembre 2024", "3 December 2024"), "h": ("Loi martiale", "Martial law"), "p": ("Le président Yoon décrète la loi martiale ; l'Assemblée la fait lever en quelques heures, puis le destitue.", "President Yoon declares martial law; the Assembly forces it to be lifted within hours, then impeaches him.")},
        ],
        "src": [("US News / Reuters, juin 2026", "https://www.usnews.com/news/world/articles/2026-06-04/south-korea-lees-ruling-party-sweeps-local-elections-but-loses-seoul-mayor-race"), ("Wikipédia, présidentielle de 2025", "https://en.wikipedia.org/wiki/2025_South_Korean_presidential_election")],
    },
    "regime": {
        "intro": ("Une démocratie depuis 1987, avec un président fort et une Assemblée qui peut le destituer.", "A democracy since 1987, with a strong president and an Assembly that can remove him."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Un mandat de 5 ans", "One five-year term"), "p": ("Chef de l'État et de l'exécutif ; il nomme le Premier ministre avec l'accord de l'Assemblée.", "Head of state and of the executive; he appoints the prime minister with the Assembly's consent.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("300 députés, 4 ans", "300 members, 4 years"), "p": ("Elle vote les lois et peut destituer le président à la majorité des deux tiers.", "It passes laws and can impeach the president by a two-thirds majority.")},
            {"k": ("La Cour constitutionnelle", "The Constitutional Court"), "h": ("9 juges", "9 justices"), "p": ("Elle confirme ou rejette les destitutions ; elle a démis deux présidents, en 2017 et 2025.", "It upholds or rejects impeachments; it has removed two presidents, in 2017 and 2025.")},
        ],
        "callout": ("Plusieurs anciens présidents ont été condamnés après leur mandat ; Yoon Suk-yeol est poursuivi pour insurrection.", "Several former presidents have been convicted after leaving office; Yoon Suk-yeol is being prosecuted for insurrection."),
        "src": [("Assemblée nationale", "https://korea.assembly.go.kr/"), ("Wikipédia, Lee Jae-myung", "https://en.wikipedia.org/wiki/Lee_Jae_Myung")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Lee Jae-myung",
             "text": ("Avocat, ancien maire de Seongnam et gouverneur du Gyeonggi ; battu de peu en 2022, élu en 2025.", "A lawyer, former mayor of Seongnam and governor of Gyeonggi; narrowly defeated in 2022, elected in 2025."),
             "facts": [(("En fonction depuis", "In office since"), ("4 juin 2025", "4 June 2025"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Kim Min-seok",
             "text": ("Député démocrate, proche du président.", "A Democratic MP close to the president."),
             "facts": [(("En fonction depuis", "In office since"), ("Juillet 2025", "July 2025"))]},
        ],
        "table": {"h": ("Les derniers présidents", "Recent presidents"), "head": [("Nom", "Name"), ("Période", "Period"), ("Fin", "End")],
                  "rows": [["Park Geun-hye", "2013 - 2017", ("Destituée", "Removed")], ["Moon Jae-in", "2017 - 2022", ("Fin de mandat", "End of term")],
                           ["Yoon Suk-yeol", "2022 - 2025", ("Destitué", "Removed")], ["Lee Jae-myung", ("depuis 2025", "since 2025"), "—"]]},
        "src": [("Wikipédia, Lee Jae-myung", "https://en.wikipedia.org/wiki/Lee_Jae_Myung")],
    },
    "parl": {
        "chambers": [
            {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 10 avril 2024", "Elected on 10 April 2024"), "rows": 8, "maj": 151,
             "groups": [["PPP", ("Parti du pouvoir au peuple (conservateur)", "People Power Party (conservative)"), 108, "#e61e2b"],
                        ["Autres", ("Autres partis", "Other parties"), 5, "#a7adb8"],
                        ["RKP", ("Parti de la reconstruction de la Corée", "Rebuilding Korea Party"), 12, "#0073cf"],
                        ["DP", ("Parti démocrate et alliés", "Democratic Party and allies"), 175, "#152484"]],
             "note": ("Résultats de 2024, listes satellites incluses. Les partielles de juin 2026 ont légèrement modifié la répartition.", "2024 results, satellite lists included. The June 2026 by-elections slightly changed the balance."),
             "src": [("Wikipédia, législatives de 2024", "https://en.wikipedia.org/wiki/2024_South_Korean_legislative_election")]},
        ],
    },
    "parties": {
        "intro": ("Deux grands partis dominent la vie politique.", "Two big parties dominate political life."),
        "list": [
            (("Parti démocrate", "Democratic Party"), "DP", ("Centre gauche, au pouvoir", "Centre-left, in power"), ("Le parti du président Lee.", "President Lee's party.")),
            (("Parti du pouvoir au peuple", "People Power Party"), "PPP", ("Conservateur, opposition", "Conservative, opposition"), ("Le parti de Yoon Suk-yeol, affaibli par la loi martiale.", "Yoon Suk-yeol's party, weakened by the martial law episode.")),
            (("Parti de la reconstruction de la Corée", "Rebuilding Korea Party"), "RKP", ("Gauche", "Left"), ("Fondé en 2024 par l'ancien ministre de la Justice Cho Kuk.", "Founded in 2024 by former justice minister Cho Kuk.")),
            (("Parti de la réforme", "Reform Party"), "—", ("Droite réformatrice", "Reformist right"), ("Parti de Lee Jun-seok, troisième à la présidentielle de 2025.", "Lee Jun-seok's party, third in the 2025 presidential election.")),
        ],
        "src": [("Wikipédia, présidentielle de 2025", "https://en.wikipedia.org/wiki/2025_South_Korean_presidential_election")],
    },
    "elections": {
        "intro": ("La dernière élection présidentielle.", "The latest presidential election."),
        "list": [
            {"k": ("Présidentielle anticipée, 3 juin 2025", "Early presidential, 3 June 2025"), "h": ("Lee Jae-myung élu", "Lee Jae-myung elected"),
             "p": ("Scrutin à un tour ; participation : 79,4 %.", "Single-round vote; turnout: 79.4%."),
             "bars": [("Lee Jae-myung", 49.42), ("Kim Moon-soo", 41.15), ("Lee Jun-seok", 8.34)],
             "aria": ("Résultats de la présidentielle de 2025", "2025 presidential election results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_South_Korean_presidential_election")]},
        ],
        "systems": [
            {"k": ("Président", "President"), "h": ("Un tour", "Single round"), "p": ("Le candidat arrivé en tête est élu.", "The leading candidate wins.")},
            {"k": ("Assemblée", "Assembly"), "h": ("Scrutin mixte", "Mixed system"), "p": ("254 sièges au scrutin majoritaire, 46 à la proportionnelle.", "254 seats by majority vote, 46 by proportional representation.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les suites de la loi martiale", "The aftermath of martial law"), ("Procès de Yoon Suk-yeol et réformes pour encadrer les pouvoirs d'exception.", "Yoon Suk-yeol's trial and reforms to limit emergency powers.")),
            (("La Corée du Nord", "North Korea"), ("Le président prône la reprise du dialogue avec Pyongyang.", "The president favours resuming dialogue with Pyongyang.")),
            (("La démographie", "Demographics"), ("Le taux de fécondité le plus bas du monde.", "The world's lowest fertility rate.")),
            (("Le commerce avec les États-Unis", "Trade with the United States"), ("Négociations sur les droits de douane et les investissements.", "Negotiations on tariffs and investment.")),
            (("Le logement", "Housing"), ("Prix élevés à Séoul.", "High prices in Seoul.")),
        ],
        "src": [("US News / Reuters, juin 2026", "https://www.usnews.com/news/world/articles/2026-06-04/south-korea-lees-ruling-party-sweeps-local-elections-but-loses-seoul-mayor-race")],
    },
    "history": [
        ("1948", ("Création de la République de Corée au sud.", "Republic of Korea founded in the south.")),
        ("1950", ("Guerre de Corée, armistice en 1953.", "Korean War, armistice in 1953.")),
        ("1961", ("Coup d'État de Park Chung-hee.", "Park Chung-hee's coup.")),
        ("1987", ("Démocratisation et nouvelle Constitution.", "Democratisation and new constitution.")),
        ("2017", ("Destitution de Park Geun-hye.", "Park Geun-hye removed from office.")),
        ("2024", ("Loi martiale de Yoon Suk-yeol.", "Yoon Suk-yeol's martial law.")),
        ("2025", ("Destitution de Yoon, élection de Lee Jae-myung.", "Yoon removed, Lee Jae-myung elected.")),
    ],
    "lexicon": [
        (("Destitution (탄핵)", "Impeachment"), ("Procédure votée par l'Assemblée et confirmée par la Cour constitutionnelle.", "A procedure voted by the Assembly and upheld by the Constitutional Court.")),
        (("Listes satellites", "Satellite lists"), ("Listes créées par les grands partis pour capter des sièges à la proportionnelle.", "Lists set up by the big parties to capture proportional seats.")),
        (("Yongsan", "Yongsan"), ("Quartier de Séoul où siégeait la présidence de Yoon.", "The Seoul district where Yoon's presidential office sat.")),
    ],
    "sources": [
        (("Assemblée nationale", "National Assembly"), "https://korea.assembly.go.kr/"),
        (("Commission électorale nationale", "National Election Commission"), "https://www.nec.go.kr/"),
        (("Yonhap", "Yonhap"), "https://en.yna.co.kr/"),
    ],
}
