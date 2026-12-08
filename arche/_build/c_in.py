"""Archè · Inde. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, SECTIONS

D8 = ("8 décembre 2026", "8 December 2026")
SAS = ("Asie du Sud", "South Asia")

IN = {
    "name": ("Inde", "India"),
    "date": D8,
    "region": SAS,
    "desc": ("La vie politique indienne en clair : le Premier ministre Narendra Modi et le BJP, la coalition NDA, le Parlement, les élections régionales de 2026, l'opposition du Congrès, le fédéralisme et les enjeux. Archè, une création Nova Civic.",
             "Indian politics explained: Prime Minister Narendra Modi and the BJP, the NDA coalition, parliament, the 2026 state elections, the Congress opposition, federalism and the issues. Archè, a Nova Civic creation."),
    "flag": ["#ff9933", "#ffffff", "#138808"],
    "lead": ("L'Inde, pays le plus peuplé du monde, est une république fédérale et parlementaire. Narendra Modi, du parti nationaliste hindou BJP, est Premier ministre depuis 2014. Aux élections de 2024, le BJP a perdu sa majorité absolue et gouverne avec ses alliés de la coalition NDA. En mai 2026, il a remporté pour la première fois le Bengale-Occidental, un succès qui conforte sa domination.",
             "India, the world's most populous country, is a federal parliamentary republic. Narendra Modi, of the Hindu nationalist BJP, has been prime minister since 2014. In the 2024 election the BJP lost its outright majority and governs with its allies in the NDA coalition. In May 2026 it won West Bengal for the first time, a success that strengthens its dominance."),
    "facts": [
        (("Régime", "System"), ("République fédérale parlementaire", "Federal parliamentary republic"), ("Constitution de 1950", "1950 constitution")),
        (("Premier ministre", "Prime Minister"), ("Narendra Modi (BJP)", "Narendra Modi (BJP)"), ("Depuis mai 2014, troisième mandat depuis juin 2024", "Since May 2014, third term since June 2024")),
        (("Présidente", "President"), ("Droupadi Murmu", "Droupadi Murmu"), ("Élue en 2022 par le collège électoral", "Elected in 2022 by the electoral college")),
        (("Parlement", "Parliament"), ("Lok Sabha (543) et Rajya Sabha", "Lok Sabha (543) and Rajya Sabha"), ("La NDA détient 293 sièges à la Lok Sabha", "The NDA holds 293 Lok Sabha seats")),
        (("Prochaines législatives", "Next general election"), ("2029", "2029"), ("Mandat de cinq ans", "Five-year term")),
        (("États", "States"), ("28 États et 8 territoires", "28 states and 8 union territories"), ("Chacun avec son gouvernement", "Each with its own government")),
        (("Capitale", "Capital"), ("New Delhi", "New Delhi"), ("Plus de 1,4 milliard d'habitants", "Over 1.4 billion people")),
        (("Dans le monde", "In the world"), ("Membre du G20 et des BRICS", "Member of the G20 and BRICS"), ("Puissance nucléaire", "Nuclear power")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("2027", "2027"), "h": ("Élections régionales", "State elections"), "p": ("Notamment en Uttar Pradesh, l'État le plus peuplé, et au Pendjab, attendues début 2027.", "Notably in Uttar Pradesh, the most populous state, and Punjab, expected in early 2027.")},
            {"d": ("2029", "2029"), "h": ("Élections générales", "General election"), "p": ("Renouvellement de la Lok Sabha ; le BJP veut augmenter le nombre de sièges, ce que l'opposition conteste.", "Renewal of the Lok Sabha; the BJP wants to increase the number of seats, which the opposition contests."), "hot": True},
        ],
        "next_src": [("East Asia Forum, septembre 2026", "https://eastasiaforum.org/2026/09/13/how-the-bjp-is-reorganising-indian-politics/")],
        "news": [
            {"d": ("4 mai 2026", "4 May 2026"), "h": ("Le BJP conquiert le Bengale-Occidental", "The BJP wins West Bengal"), "p": ("206 sièges sur 294 : une première dans cet État longtemps tenu par Mamata Banerjee, qui accuse la commission électorale de lui avoir « volé » plus de 100 sièges. Le BJP garde aussi l'Assam ; au Kerala, l'alliance menée par le Congrès bat les communistes.", "206 of 294 seats: a first in a state long held by Mamata Banerjee, who accuses the election commission of \"stealing\" more than 100 seats. The BJP also keeps Assam; in Kerala, the Congress-led alliance defeats the communists."), "hot": True},
            {"d": ("Juin 2024", "June 2024"), "h": ("Troisième mandat de Narendra Modi", "Narendra Modi's third term"), "p": ("Le BJP n'obtient que 240 sièges et dépend désormais de ses alliés, notamment le TDP et le JD(U).", "The BJP wins only 240 seats and now depends on its allies, notably the TDP and JD(U).")},
        ],
        "src": [("NPR, 4 mai 2026", "https://www.npr.org/2026/05/04/g-s1-120053/modis-party-takes-control-of-indias-west-bengal-in-key-state-election"), ("The Diplomat, mai 2026", "https://thediplomat.com/2026/05/indias-2026-state-polls-power-up-the-modi-juggernaut-reshape-the-opposition/"),
                ("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_Indian_general_election")],
    },
    "regime": {
        "intro": ("Un système inspiré du modèle britannique, dans un État fédéral où les régions ont des pouvoirs importants.", "A system inspired by the British model, in a federal state where the regions have significant powers."),
        "cards": [
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Il dirige le gouvernement, responsable devant la Lok Sabha.", "He leads the government, which answers to the Lok Sabha.")},
            {"k": ("Le président", "The President"), "h": ("Élu pour 5 ans", "Elected for 5 years"), "p": ("Élu par les parlementaires nationaux et régionaux ; rôle surtout protocolaire.", "Elected by national and state legislators; a mostly ceremonial role.")},
            {"k": ("La Lok Sabha", "The Lok Sabha"), "h": ("543 députés, 5 ans", "543 members, 5 years"), "p": ("La chambre basse, élue au scrutin majoritaire à un tour.", "The lower house, elected by first-past-the-post.")},
            {"k": ("La Rajya Sabha", "The Rajya Sabha"), "h": ("Chambre des États", "Council of States"), "p": ("Élue surtout par les assemblées des États, renouvelée par tiers tous les deux ans.", "Mostly elected by state assemblies, one third renewed every two years.")},
            {"k": ("La Cour suprême", "The Supreme Court"), "h": ("Gardienne de la Constitution", "Guardian of the constitution"), "p": ("Elle peut annuler les lois et les révisions contraires à la « structure de base » de la Constitution.", "It can strike down laws and amendments that breach the constitution's \"basic structure\".")},
        ],
        "callout": ("Les élections de 2024 ont mobilisé près de 970 millions d'électeurs inscrits, le plus grand scrutin du monde, organisé en sept phases sur six semaines.", "The 2024 election involved almost 970 million registered voters, the world's largest vote, held in seven phases over six weeks."),
        "src": [("Parlement de l'Inde", "https://sansad.in/"), ("Commission électorale", "https://www.eci.gov.in/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Narendra Modi",
             "text": ("Ancien chef du gouvernement du Gujarat, figure du nationalisme hindou ; il égale le record de longévité de Nehru avec trois mandats consécutifs.", "Former chief minister of Gujarat and a figure of Hindu nationalism; he matched Nehru's record with three consecutive terms."),
             "facts": [(("En fonction depuis", "In office since"), ("26 mai 2014", "26 May 2014"))]},
            {"role": ("Présidente de la République", "President"), "name": "Droupadi Murmu",
             "text": ("Première personne issue d'une communauté tribale à occuper la présidence.", "The first person from a tribal community to hold the presidency."),
             "facts": [(("En fonction depuis", "In office since"), ("25 juillet 2022", "25 July 2022"))]},
            {"role": ("Chef de l'opposition à la Lok Sabha", "Leader of the Opposition, Lok Sabha"), "name": "Rahul Gandhi",
             "text": ("Figure du Parti du Congrès, héritier de la famille Nehru-Gandhi.", "A leading figure of the Congress party, heir to the Nehru-Gandhi family."),
             "facts": [(("En fonction depuis", "In office since"), ("Juin 2024", "June 2024"))]},
        ],
        "table": {"h": ("Les derniers Premiers ministres", "Recent prime ministers"), "head": [("Nom", "Name"), ("Période", "Period"), ("Parti", "Party")],
                  "rows": [["Atal Bihari Vajpayee", "1998 - 2004", "BJP"], ["Manmohan Singh", "2004 - 2014", ("Congrès", "Congress")], ["Narendra Modi", ("depuis 2014", "since 2014"), "BJP"]]},
        "src": [("Gouvernement de l'Inde", "https://www.india.gov.in/"), ("Wikipédia, Narendra Modi", "https://en.wikipedia.org/wiki/Narendra_Modi")],
    },
    "parl": {
        "chambers": [
            {"name": ("Lok Sabha", "Lok Sabha"), "meta": ("Élue d'avril à juin 2024", "Elected April to June 2024"), "rows": 10, "maj": 272,
             "groups": [["INC", ("Congrès national indien", "Indian National Congress"), 99, "#19aaed"],
                        ["INDIA", ("Autres partis de l'alliance INDIA", "Other INDIA alliance parties"), 135, "#6fc3ef"],
                        ["Autres", ("Autres et indépendants", "Others and independents"), 16, "#a7adb8"],
                        ["NDA", ("Alliés du BJP dans la NDA", "BJP allies in the NDA"), 53, "#f6b26b"],
                        ["BJP", ("Bharatiya Janata Party", "Bharatiya Janata Party"), 240, "#ff7a00"]],
             "note": ("Résultats de 2024. La NDA, menée par le BJP, totalise 293 sièges ; l'alliance d'opposition INDIA, 234.", "2024 results. The BJP-led NDA totals 293 seats; the opposition INDIA alliance, 234."),
             "src": [("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_Indian_general_election")]},
        ],
    },
    "parties": {
        "intro": ("Deux grandes alliances nationales et de puissants partis régionaux.", "Two big national alliances and powerful regional parties."),
        "list": [
            (("Bharatiya Janata Party", "Bharatiya Janata Party"), "BJP", ("Nationaliste hindou, au pouvoir", "Hindu nationalist, in power"), ("Le parti de Narendra Modi, à la tête de la NDA.", "Narendra Modi's party, leading the NDA.")),
            (("Congrès national indien", "Indian National Congress"), "INC", ("Centre gauche, opposition", "Centre-left, opposition"), ("Parti de l'indépendance, au cœur de l'alliance INDIA.", "The party of independence, at the core of the INDIA alliance.")),
            (("Samajwadi Party", "Samajwadi Party"), "SP", ("Opposition", "Opposition"), ("Troisième parti à la Lok Sabha, fort en Uttar Pradesh.", "Third party in the Lok Sabha, strong in Uttar Pradesh.")),
            (("All India Trinamool Congress", "All India Trinamool Congress"), "AITC", ("Opposition", "Opposition"), ("Parti de Mamata Banerjee, battu au Bengale-Occidental en 2026.", "Mamata Banerjee's party, defeated in West Bengal in 2026.")),
            (("Telugu Desam Party", "Telugu Desam Party"), "TDP", ("Allié du BJP", "BJP ally"), ("Parti régional de l'Andhra Pradesh, pilier de la majorité.", "A regional party from Andhra Pradesh, a pillar of the majority.")),
        ],
        "src": [("The Diplomat, mai 2026", "https://thediplomat.com/2026/05/indias-2026-state-polls-power-up-the-modi-juggernaut-reshape-the-opposition/")],
    },
    "elections": {
        "intro": ("Les dernières élections générales.", "The latest general election."),
        "list": [
            {"k": ("Élections générales, avril à juin 2024", "General election, April to June 2024"), "h": ("Victoire de la NDA, sans majorité seule pour le BJP", "NDA victory, without a majority for the BJP alone"),
             "p": ("Le BJP passe de 303 à 240 sièges ; le Congrès remonte à 99. Participation : environ 66 %.", "The BJP falls from 303 to 240 seats; Congress rises to 99. Turnout: about 66%."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Indian_general_election")]},
        ],
        "systems": [
            {"k": ("Lok Sabha", "Lok Sabha"), "h": ("Majoritaire à un tour", "First-past-the-post"), "p": ("543 circonscriptions, certaines réservées aux castes et tribus répertoriées.", "543 constituencies, some reserved for scheduled castes and tribes.")},
            {"k": ("Vote électronique", "Electronic voting"), "h": ("Machines à voter", "Voting machines"), "p": ("Utilisées dans tout le pays depuis 2004.", "Used across the country since 2004.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les minorités religieuses", "Religious minorities"), ("Les critiques accusent le pouvoir de marginaliser les musulmans ; le gouvernement le conteste.", "Critics accuse the government of marginalising Muslims; the government disputes this.")),
            (("L'emploi", "Jobs"), ("Une croissance forte qui crée trop peu d'emplois pour une population jeune.", "Strong growth that creates too few jobs for a young population.")),
            (("Le redécoupage des sièges", "Redrawing the seats"), ("Augmenter le nombre de députés selon la population favoriserait le nord ; le sud s'y oppose.", "Increasing the number of MPs by population would favour the north; the south opposes it.")),
            (("Le Pakistan et la Chine", "Pakistan and China"), ("Tensions frontalières avec ses deux voisins nucléaires.", "Border tensions with its two nuclear neighbours.")),
            (("Les institutions", "Institutions"), ("L'opposition dénonce la pression sur les médias et l'indépendance de la commission électorale.", "The opposition denounces pressure on the media and questions the election commission's independence.")),
        ],
        "src": [("Al Jazeera, mai 2026", "https://www.aljazeera.com/news/2026/5/5/what-modis-big-win-in-indian-state-elections-could-mean-for-its-democracy")],
    },
    "history": [
        ("1947", ("Indépendance et partition avec le Pakistan.", "Independence and partition with Pakistan.")),
        ("1950", ("Entrée en vigueur de la Constitution.", "Constitution comes into force.")),
        ("1975", ("État d'urgence d'Indira Gandhi, jusqu'en 1977.", "Indira Gandhi's state of emergency, until 1977.")),
        ("1991", ("Libéralisation de l'économie.", "Economic liberalisation.")),
        ("1998", ("Essais nucléaires ; premier gouvernement durable du BJP.", "Nuclear tests; first lasting BJP government.")),
        ("2014", ("Victoire de Narendra Modi.", "Narendra Modi wins.")),
        ("2019", ("Fin de l'autonomie du Cachemire.", "Kashmir's autonomy ended.")),
        ("2024", ("Troisième mandat de Modi, avec ses alliés.", "Modi's third term, with his allies.")),
    ],
    "lexicon": [
        (("NDA", "NDA"), ("National Democratic Alliance, coalition menée par le BJP.", "National Democratic Alliance, the BJP-led coalition.")),
        (("INDIA", "INDIA"), ("Alliance de l'opposition, menée par le Congrès.", "The opposition alliance, led by Congress.")),
        (("Hindutva", "Hindutva"), ("Idéologie du nationalisme hindou.", "The ideology of Hindu nationalism.")),
        (("Chief Minister", "Chief Minister"), ("Chef du gouvernement d'un État.", "Head of a state government.")),
    ],
    "sources": [
        (("Parlement de l'Inde", "Parliament of India"), "https://sansad.in/"),
        (("Commission électorale de l'Inde", "Election Commission of India"), "https://www.eci.gov.in/"),
        (("The Diplomat, Inde", "The Diplomat, India"), "https://thediplomat.com/regions/south-asia/"),
    ],
}
