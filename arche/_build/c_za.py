"""Archè · Afrique du Sud. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, SECTIONS
from c_mg import OI

D8 = ("8 décembre 2026", "8 December 2026")

ZA = {
    "name": ("Afrique du Sud", "South Africa"),
    "date": D8,
    "region": OI,
    "desc": ("La vie politique sud-africaine en clair : Cyril Ramaphosa et le gouvernement d'union nationale, le déclin de l'ANC, l'Assemblée nationale, les municipales de novembre 2026, les partis et les enjeux. Archè, une création Nova Civic.",
             "South African politics explained: Cyril Ramaphosa and the Government of National Unity, the ANC's decline, the National Assembly, the November 2026 local elections, the parties and the issues. Archè, a Nova Civic creation."),
    "flag": ["#e03c31", "#ffffff", "#007749", "#ffb612", "#001489"],
    "lead": ("L'Afrique du Sud est une république parlementaire où le président est élu par l'Assemblée. Depuis 2024, l'ANC, au pouvoir depuis la fin de l'apartheid, n'a plus la majorité et gouverne avec l'Alliance démocratique (DA) et d'autres partis dans un « gouvernement d'union nationale ». Aux municipales du 4 novembre 2026, l'ANC est tombé à environ 31 %, son plus bas historique, ce qui relance les appels au départ du président Cyril Ramaphosa.",
             "South Africa is a parliamentary republic whose president is elected by the Assembly. Since 2024 the ANC, in power since the end of apartheid, has lost its majority and governs with the Democratic Alliance (DA) and other parties in a \"Government of National Unity\". In the 4 November 2026 local elections, the ANC fell to about 31%, its lowest ever, reviving calls for President Cyril Ramaphosa to step down."),
    "facts": [
        (("Régime", "System"), ("République parlementaire", "Parliamentary republic"), ("Constitution de 1996", "1996 constitution")),
        (("Président", "President"), ("Cyril Ramaphosa (ANC)", "Cyril Ramaphosa (ANC)"), ("Depuis février 2018", "Since February 2018")),
        (("Gouvernement", "Government"), ("Gouvernement d'union nationale", "Government of National Unity"), ("Coalition de dix partis, dont l'ANC et la DA", "A ten-party coalition, including the ANC and DA")),
        (("Parlement", "Parliament"), ("Assemblée nationale (400) et Conseil national des provinces (90)", "National Assembly (400) and National Council of Provinces (90)"), ("L'ANC détient 159 sièges", "The ANC holds 159 seats")),
        (("Prochaines générales", "Next general election"), ("2029", "2029"), ("Mandat de cinq ans", "Five-year term")),
        (("Provinces", "Provinces"), ("9", "9"), ("Chacune avec son parlement", "Each with its own legislature")),
        (("Capitales", "Capitals"), ("Pretoria, Le Cap, Bloemfontein", "Pretoria, Cape Town, Bloemfontein"), ("Environ 63 millions d'habitants", "About 63 million people")),
        (("Dans le monde", "In the world"), ("Membre du G20 et des BRICS", "Member of the G20 and BRICS"), ("A présidé le G20 en 2025", "Chaired the G20 in 2025")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("Décembre 2027", "December 2027"), "h": ("Conférence nationale de l'ANC", "ANC national conference"), "p": ("Élection du successeur de Cyril Ramaphosa à la tête du parti, à qui il ne peut se représenter.", "Election of Cyril Ramaphosa's successor as party leader, as he cannot stand again.")},
            {"d": ("2029", "2029"), "h": ("Élections générales", "General election"), "p": ("Renouvellement de l'Assemblée nationale et des parlements provinciaux.", "Renewal of the National Assembly and provincial legislatures."), "hot": True},
        ],
        "next_src": [("SWP, 2026", "https://www.swp-berlin.org/en/")],
        "news": [
            {"d": ("8 novembre 2026", "8 November 2026"), "h": ("Revers historique de l'ANC aux municipales", "Historic setback for the ANC in local elections"), "p": ("Selon les résultats du 4 novembre, l'ANC obtient environ 30,8 %, la DA 24,5 % et le MK de Jacob Zuma 9,7 %. Plusieurs figures, dont l'ancien président Thabo Mbeki, appellent Cyril Ramaphosa à partir.", "According to the 4 November results, the ANC gets about 30.8%, the DA 24.5% and Jacob Zuma's MK 9.7%. Several figures, including former president Thabo Mbeki, call on Cyril Ramaphosa to step down."), "hot": True},
            {"d": ("Juin 2024", "June 2024"), "h": ("Gouvernement d'union nationale", "Government of National Unity"), "p": ("L'ANC perd la majorité absolue pour la première fois et s'allie à la DA.", "The ANC loses its outright majority for the first time and allies with the DA.")},
        ],
        "src": [("The Citizen, novembre 2026", "https://www.citizen.co.za/"), ("Sunday Independent, novembre 2026", "https://iol.co.za/sundayindependent/")],
    },
    "regime": {
        "intro": ("Une démocratie née en 1994, avec une Constitution parmi les plus protectrices du monde.", "A democracy born in 1994, with one of the world's most protective constitutions."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Élu par l'Assemblée", "Elected by the Assembly"), "p": ("Chef de l'État et du gouvernement, limité à deux mandats de cinq ans.", "Head of state and government, limited to two five-year terms.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("400 députés", "400 members"), "p": ("Élus à la proportionnelle intégrale.", "Elected by full proportional representation.")},
            {"k": ("Le Conseil national des provinces", "The National Council of Provinces"), "h": ("90 délégués", "90 delegates"), "p": ("Dix par province.", "Ten per province.")},
            {"k": ("La Cour constitutionnelle", "The Constitutional Court"), "h": ("11 juges", "11 judges"), "p": ("Gardienne des droits fondamentaux.", "Guardian of fundamental rights.")},
        ],
        "callout": ("Aucun seuil électoral : un parti peut entrer à l'Assemblée avec environ 0,25 % des voix.", "No electoral threshold: a party can enter the Assembly with about 0.25% of the vote."),
        "src": [("Parlement sud-africain", "https://www.parliament.gov.za/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Cyril Ramaphosa",
             "text": ("Ancien syndicaliste et négociateur de la fin de l'apartheid, devenu homme d'affaires.", "A former union leader and negotiator at the end of apartheid, later a businessman."),
             "facts": [(("En fonction depuis", "In office since"), ("15 février 2018", "15 February 2018"))]},
            {"role": ("Vice-président", "Deputy President"), "name": "Paul Mashatile",
             "text": ("Vice-président de l'ANC, candidat potentiel à la succession.", "ANC deputy president, a potential successor."),
             "facts": [(("En fonction depuis", "In office since"), ("Mars 2023", "March 2023"))]},
        ],
        "table": {"h": ("Les présidents depuis 1994", "Presidents since 1994"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Nelson Mandela", "1994 - 1999"], ["Thabo Mbeki", "1999 - 2008"], ["Kgalema Motlanthe", "2008 - 2009"], ["Jacob Zuma", "2009 - 2018"], ["Cyril Ramaphosa", ("depuis 2018", "since 2018")]]},
        "src": [("Présidence sud-africaine", "https://www.thepresidency.gov.za/")],
    },
    "parl": {
        "chambers": [
            {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 29 mai 2024", "Elected on 29 May 2024"), "rows": 8, "maj": 201,
             "groups": [["EFF", ("Combattants pour la liberté économique", "Economic Freedom Fighters"), 39, "#c8102e"],
                        ["MK", ("uMkhonto weSizwe (Zuma)", "uMkhonto weSizwe (Zuma)"), 58, "#2e7d32"],
                        ["ANC", ("Congrès national africain", "African National Congress"), 159, "#f7c600"],
                        ["Autres", ("Autres partis", "Other parties"), 40, "#a7adb8"],
                        ["IFP", ("Parti Inkatha de la liberté", "Inkatha Freedom Party"), 17, "#e87722"],
                        ["DA", ("Alliance démocratique", "Democratic Alliance"), 87, "#005ba6"]],
             "note": ("Résultats de 2024. Le gouvernement d'union nationale réunit l'ANC, la DA, l'IFP et sept autres partis, soit environ 287 sièges.", "2024 results. The Government of National Unity brings together the ANC, DA, IFP and seven other parties, about 287 seats."),
             "src": [("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_South_African_general_election")]},
        ],
    },
    "parties": {
        "intro": ("La fin de l'hégémonie de l'ANC.", "The end of ANC dominance."),
        "list": [
            (("Congrès national africain", "African National Congress"), "ANC", ("Centre gauche, au pouvoir", "Centre-left, in power"), ("Le parti de Nelson Mandela, au pouvoir depuis 1994.", "Nelson Mandela's party, in power since 1994.")),
            (("Alliance démocratique", "Democratic Alliance"), "DA", ("Libéral, au gouvernement", "Liberal, in government"), ("Dirige la ville du Cap et la province du Cap-Occidental.", "Runs Cape Town and the Western Cape.")),
            (("uMkhonto weSizwe", "uMkhonto weSizwe"), "MK", ("Populiste, opposition", "Populist, opposition"), ("Fondé par Jacob Zuma en 2023, fort au KwaZulu-Natal.", "Founded by Jacob Zuma in 2023, strong in KwaZulu-Natal.")),
            (("Combattants pour la liberté économique", "Economic Freedom Fighters"), "EFF", ("Gauche radicale, opposition", "Radical left, opposition"), ("Le parti de Julius Malema.", "Julius Malema's party.")),
            (("Parti Inkatha de la liberté", "Inkatha Freedom Party"), "IFP", ("Conservateur zoulou, au gouvernement", "Zulu conservative, in government"), ("Partenaire de la coalition.", "A coalition partner.")),
        ],
        "src": [("Commission électorale", "https://www.elections.org.za/")],
    },
    "elections": {
        "intro": ("Les dernières élections générales.", "The latest general election."),
        "list": [
            {"k": ("Générales, 29 mai 2024", "General, 29 May 2024"), "h": ("L'ANC perd sa majorité", "The ANC loses its majority"),
             "p": ("Premier scrutin depuis 1994 sans majorité absolue pour l'ANC.", "The first vote since 1994 without an outright ANC majority."),
             "bars": [("ANC", 40.18), ("DA", 21.81), ("MK", 14.58), ("EFF", 9.52), ("IFP", 3.85)],
             "aria": ("Résultats des élections de 2024", "2024 election results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_South_African_general_election")]},
        ],
        "systems": [
            {"k": ("Assemblée", "Assembly"), "h": ("Proportionnelle", "Proportional"), "p": ("Listes nationales et régionales.", "National and regional lists.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'avenir de Ramaphosa", "Ramaphosa's future"), ("Après le revers municipal, l'ANC débat de sa succession.", "After the local election setback, the ANC is debating his succession.")),
            (("Le chômage", "Unemployment"), ("Plus de 30 %, l'un des plus élevés du monde.", "Over 30%, one of the highest in the world.")),
            (("L'électricité", "Electricity"), ("Les coupures de courant d'Eskom ont pesé sur l'économie.", "Eskom's power cuts have weighed on the economy.")),
            (("La criminalité et la corruption", "Crime and corruption"), ("Des préoccupations majeures des électeurs.", "Major concerns for voters.")),
            (("Les relations avec les États-Unis", "Relations with the United States"), ("Tensions avec l'administration Trump.", "Tensions with the Trump administration.")),
        ],
        "src": [("SWP", "https://www.swp-berlin.org/en/")],
    },
    "history": [
        ("1910", ("Union sud-africaine.", "Union of South Africa.")),
        ("1948", ("Début de l'apartheid.", "Apartheid begins.")),
        ("1990", ("Libération de Nelson Mandela.", "Nelson Mandela released.")),
        ("1994", ("Premières élections libres ; Mandela président.", "First free elections; Mandela president.")),
        ("1996", ("Nouvelle Constitution.", "New constitution.")),
        ("2018", ("Démission de Jacob Zuma.", "Jacob Zuma resigns.")),
        ("2024", ("L'ANC perd sa majorité ; union nationale.", "The ANC loses its majority; national unity government.")),
    ],
    "lexicon": [
        (("GNU", "GNU"), ("Government of National Unity, la coalition au pouvoir.", "Government of National Unity, the ruling coalition.")),
        (("Nation arc-en-ciel", "Rainbow nation"), ("Image de la diversité sud-africaine.", "An image of South African diversity.")),
        (("Capture de l'État", "State capture"), ("Corruption d'institutions sous Jacob Zuma.", "Corruption of institutions under Jacob Zuma.")),
    ],
    "sources": [
        (("Commission électorale", "Electoral Commission"), "https://www.elections.org.za/"),
        (("Parlement sud-africain", "Parliament of South Africa"), "https://www.parliament.gov.za/"),
        (("Présidence", "The Presidency"), "https://www.thepresidency.gov.za/"),
    ],
}
