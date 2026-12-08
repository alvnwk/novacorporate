"""Archè · Syrie. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_ir import ME

D8 = ("8 décembre 2026", "8 December 2026")

SY = {
    "name": ("Syrie", "Syria"),
    "date": D8,
    "region": ME,
    "desc": ("La vie politique syrienne en clair : la transition depuis la chute de Bachar al-Assad, le président Ahmed al-Charaa, la déclaration constitutionnelle, l'Assemblée du peuple, les Kurdes, Israël et les enjeux. Archè, une création Nova Civic.",
             "Syrian politics explained: the transition since Bashar al-Assad's fall, President Ahmed al-Sharaa, the constitutional declaration, the People's Assembly, the Kurds, Israel and the issues. Archè, a Nova Civic creation."),
    "flag": ["#007a3d", "#ffffff", "#000000"],
    "lead": ("Il y a deux ans, le 8 décembre 2024, une offensive rebelle menée par le groupe islamiste Hayat Tahrir al-Cham renversait Bachar al-Assad, après plus de 13 ans de guerre civile. Son chef, Ahmed al-Charaa, dirige depuis une transition prévue pour durer jusqu'en 2029. Une Assemblée du peuple, en partie nommée, siège depuis juillet 2026. L'intégration des forces kurdes, les violences communautaires et la présence militaire israélienne dans le sud restent des sujets brûlants.",
             "Two years ago, on 8 December 2024, a rebel offensive led by the Islamist group Hayat Tahrir al-Sham toppled Bashar al-Assad after more than 13 years of civil war. Its leader, Ahmed al-Sharaa, has since led a transition meant to last until 2029. A partly appointed People's Assembly has sat since July 2026. Integrating the Kurdish forces, sectarian violence and Israel's military presence in the south remain burning issues."),
    "facts": [
        (("Régime", "System"), ("Transition", "Transition"), ("Déclaration constitutionnelle de mars 2025", "Constitutional declaration of March 2025")),
        (("Président", "President"), ("Ahmed al-Charaa", "Ahmed al-Sharaa"), ("Président de transition depuis janvier 2025", "Transitional president since January 2025")),
        (("Parlement", "Parliament"), ("Assemblée du peuple", "People's Assembly"), ("Environ 210 sièges, un tiers nommé par le président", "About 210 seats, one third appointed by the president")),
        (("Fin de la transition", "End of transition"), ("2029", "2029"), ("Nouvelle Constitution et élections prévues", "New constitution and elections planned")),
        (("Partis", "Parties"), ("Pas de loi sur les partis", "No party law"), ("Le Baas a été dissous", "The Baath party was dissolved")),
        (("Guerre civile", "Civil war"), ("2011 - 2024", "2011 - 2024"), ("Des centaines de milliers de morts", "Hundreds of thousands killed")),
        (("Capitale", "Capital"), ("Damas", "Damascus"), ("Environ 24 millions d'habitants", "About 24 million people")),
        (("Réfugiés", "Refugees"), ("Plusieurs millions à l'étranger", "Several million abroad"), ("Les retours ont commencé", "Returns have begun")),
    ],
    "sections": secs("partis"),
    "agenda": {
        "next": [
            {"d": ("2029", "2029"), "h": ("Fin de la période de transition", "End of the transition period"), "p": ("Une nouvelle Constitution doit être adoptée et des élections organisées.", "A new constitution is to be adopted and elections held."), "hot": True},
        ],
        "next_src": [("House of Commons Library", "https://commonslibrary.parliament.uk/")],
        "news": [
            {"d": ("8 décembre 2026", "8 December 2026"), "h": ("Deux ans après la chute d'Assad", "Two years since Assad's fall"), "p": ("Anniversaire de la prise de Damas par les rebelles.", "Anniversary of the rebels taking Damascus.")},
            {"d": ("6 décembre 2026", "6 December 2026"), "h": ("Intégration des forces kurdes « avancée »", "Kurdish forces' integration \"advanced\""), "p": ("Au Forum de Doha, les autorités affirment que l'intégration des Forces démocratiques syriennes (FDS) dans l'État est à un stade avancé.", "At the Doha Forum, the authorities say the integration of the Syrian Democratic Forces (SDF) into the state is at an advanced stage.")},
            {"d": ("12 juillet 2026", "12 July 2026"), "h": ("Première séance de l'Assemblée du peuple", "People's Assembly first sits"), "p": ("Deux tiers des membres sont désignés par des collèges électoraux, un tiers par le président.", "Two thirds of the members are chosen by electoral colleges, one third by the president.")},
        ],
        "src": [("Arab News, décembre 2026", "https://www.arabnews.com/"), ("Enab Baladi", "https://english.enabbaladi.net/"), ("Al Jazeera", "https://www.aljazeera.com/where/syria/")],
    },
    "regime": {
        "intro": ("Un pouvoir de transition très centralisé.", "A highly centralised transitional authority."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Pouvoirs étendus", "Broad powers"), "p": ("Il nomme le gouvernement, un tiers de l'Assemblée et les juges de la Cour constitutionnelle. Il n'y a pas de Premier ministre.", "He appoints the government, a third of the Assembly and the constitutional court judges. There is no prime minister.")},
            {"k": ("L'Assemblée du peuple", "The People's Assembly"), "h": ("Législatif de transition", "Transitional legislature"), "p": ("Elle vote les lois ; ses membres ne sont pas élus au suffrage universel.", "It passes laws; its members are not elected by universal suffrage.")},
            {"k": ("La déclaration constitutionnelle", "The constitutional declaration"), "h": ("Mars 2025", "March 2025"), "p": ("Elle fixe une transition de cinq ans et fait de la jurisprudence islamique la principale source du droit.", "It sets a five-year transition and makes Islamic jurisprudence the main source of law.")},
        ],
        "callout": ("En mars 2025, des massacres visant la communauté alaouite sur la côte, puis en juillet des affrontements avec les druzes de Soueïda, ont fait de nombreuses victimes civiles.", "In March 2025, massacres targeting the Alawite community on the coast, then in July clashes with the Druze of Sweida, caused many civilian deaths."),
        "src": [("House of Commons Library", "https://commonslibrary.parliament.uk/"), ("Reuters", "https://www.reuters.com/world/middle-east/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de transition", "Transitional President"), "name": "Ahmed al-Charaa",
             "text": ("Ancien chef jihadiste connu sous le nom d'Abou Mohammed al-Joulani, il a rompu avec al-Qaïda et dirigé HTC à Idlib. Il a été reçu à la Maison-Blanche et les sanctions américaines ont été largement levées.", "A former jihadist leader known as Abu Mohammed al-Jolani, he broke with al-Qaeda and ran HTS in Idlib. He has been received at the White House and US sanctions have largely been lifted."),
             "facts": [(("En fonction depuis", "In office since"), ("29 janvier 2025", "29 January 2025"))]},
            {"role": ("Ministre des Affaires étrangères", "Foreign Minister"), "name": "Asaad al-Chaibani",
             "text": ("Proche du président, visage de la diplomatie syrienne.", "Close to the president, the face of Syrian diplomacy."),
             "facts": []},
        ],
        "table": {"h": ("Les dirigeants de la Syrie", "Syria's leaders"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Hafez al-Assad", "1971 - 2000"], ["Bachar al-Assad", "2000 - 2024"], ["Ahmed al-Charaa", ("depuis 2024", "since 2024")]]},
        "src": [("Wikipédia, Ahmed al-Charaa", "https://en.wikipedia.org/wiki/Ahmed_al-Sharaa")],
    },
    "parl": {
        "intro": ("La composition exacte varie selon les sources.", "The exact composition varies between sources."),
        "chambers": [],
        "cards": [
            {"k": ("Assemblée du peuple", "People's Assembly"), "h": ("Environ 210 membres", "About 210 members"), "p": ("Deux tiers désignés par des comités locaux, un tiers par le président. Certaines régions, dont le nord-est kurde et Soueïda, n'ont pas pu voter. Elle doit préparer la future Constitution.", "Two thirds chosen by local committees, one third by the president. Some regions, including the Kurdish north-east and Sweida, could not vote. It is to prepare the future constitution.")},
        ],
    },
    "elections": {
        "intro": ("Aucune élection au suffrage universel depuis la chute d'Assad.", "No election by universal suffrage since Assad's fall."),
        "list": [
            {"k": ("Octobre 2025", "October 2025"), "h": ("Désignation indirecte de l'Assemblée", "Indirect selection of the Assembly"),
             "p": ("Quelque 6 000 membres de collèges électoraux ont choisi les deux tiers des députés.", "Some 6,000 electoral college members chose two thirds of the members."),
             "src": [("Al Jazeera", "https://www.aljazeera.com/where/syria/")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les Kurdes", "The Kurds"), ("L'intégration des FDS dans l'armée et l'État, prévue par l'accord de mars 2025.", "Integrating the SDF into the army and state, as provided for by the March 2025 agreement.")),
            (("Israël", "Israel"), ("Israël occupe une zone tampon dans le sud ; les discussions de sécurité sont au point mort.", "Israel holds a buffer zone in the south; security talks are stalled.")),
            (("Les minorités", "Minorities"), ("Alaouites, druzes et chrétiens craignent pour leur sécurité.", "Alawites, Druze and Christians fear for their safety.")),
            (("La reconstruction", "Reconstruction"), ("Un pays dévasté ; la levée des sanctions ouvre la voie aux investissements.", "A devastated country; the lifting of sanctions opens the way to investment.")),
            (("La justice", "Justice"), ("Juger les crimes du régime Assad et ceux commis depuis.", "Judging the crimes of the Assad regime and those committed since.")),
        ],
        "src": [("Reuters", "https://www.reuters.com/world/middle-east/")],
    },
    "history": [
        ("1946", ("Indépendance vis-à-vis de la France.", "Independence from France.")),
        ("1963", ("Coup d'État du parti Baas.", "Baath party coup.")),
        ("1970", ("Hafez al-Assad prend le pouvoir.", "Hafez al-Assad takes power.")),
        ("2000", ("Bachar al-Assad lui succède.", "Bashar al-Assad succeeds him.")),
        ("2011", ("Soulèvement, puis guerre civile.", "Uprising, then civil war.")),
        ("2024", ("Chute du régime Assad le 8 décembre.", "Assad regime falls on 8 December.")),
        ("2025", ("Déclaration constitutionnelle.", "Constitutional declaration.")),
        ("2026", ("Première séance de l'Assemblée du peuple.", "People's Assembly first sits.")),
    ],
    "lexicon": [
        (("HTC", "HTS"), ("Hayat Tahrir al-Cham, le groupe d'Ahmed al-Charaa, dissous en 2025.", "Hayat Tahrir al-Sham, Ahmed al-Sharaa's group, dissolved in 2025.")),
        (("FDS", "SDF"), ("Forces démocratiques syriennes, à dominante kurde.", "Syrian Democratic Forces, Kurdish-led.")),
        (("Baas", "Baath"), ("Parti nationaliste arabe au pouvoir de 1963 à 2024.", "The Arab nationalist party in power from 1963 to 2024.")),
    ],
    "sources": [
        (("Al Jazeera, Syrie", "Al Jazeera, Syria"), "https://www.aljazeera.com/where/syria/"),
        (("Enab Baladi", "Enab Baladi"), "https://english.enabbaladi.net/"),
        (("House of Commons Library", "House of Commons Library"), "https://commonslibrary.parliament.uk/"),
    ],
}
