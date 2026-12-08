"""Archè · Mali. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_bf import WAF

D8 = ("8 décembre 2026", "8 December 2026")

ML = {
    "name": ("Mali", "Mali"),
    "date": D8,
    "region": WAF,
    "desc": ("La vie politique malienne en clair : la junte du général Assimi Goïta, le blocus jihadiste de Bamako, l'offensive d'avril 2026, la dissolution des partis, l'Alliance des États du Sahel et les enjeux. Archè, une création Nova Civic.",
             "Malian politics explained: General Assimi Goïta's junta, the jihadist blockade of Bamako, the April 2026 offensive, the dissolution of parties, the Alliance of Sahel States and the issues. Archè, a Nova Civic creation."),
    "flag": ["#14b53a", "#fcd116", "#ce1126"],
    "lead": ("Le Mali est dirigé depuis 2021 par une junte militaire menée par le général Assimi Goïta. Les partis politiques ont été dissous en 2025 et les élections repoussées. Le pays fait face à une très forte pression jihadiste : le JNIM, lié à al-Qaïda, impose depuis septembre 2025 un blocus des carburants sur Bamako, et une offensive coordonnée avec des rebelles touareg a frappé la capitale et Kati en avril 2026, tuant le ministre de la Défense.",
             "Mali has been ruled since 2021 by a military junta led by General Assimi Goïta. Political parties were dissolved in 2025 and elections postponed. The country faces intense jihadist pressure: the al-Qaeda-linked JNIM has imposed a fuel blockade on Bamako since September 2025, and an offensive coordinated with Tuareg rebels struck the capital and Kati in April 2026, killing the defence minister."),
    "facts": [
        (("Régime", "System"), ("Junte militaire", "Military junta"), ("Constitution de 2023", "2023 constitution")),
        (("Président de la transition", "Transitional president"), ("Général Assimi Goïta", "General Assimi Goïta"), ("Au pouvoir depuis 2021", "In power since 2021")),
        (("Mandat", "Mandate"), ("Prolongé jusqu'en 2030", "Extended to 2030"), ("Renouvelable « jusqu'à la pacification »", "Renewable \"until pacification\"")),
        (("Partis", "Parties"), ("Dissous en mai 2025", "Dissolved in May 2025"), ("Aucune élection prévue", "No election scheduled")),
        (("Parlement", "Parliament"), ("Conseil national de transition", "National Transitional Council"), ("Membres nommés", "Appointed members")),
        (("Alliance", "Alliance"), ("Alliance des États du Sahel (AES)", "Alliance of Sahel States (AES)"), ("Avec le Burkina Faso et le Niger", "With Burkina Faso and Niger")),
        (("Capitale", "Capital"), ("Bamako", "Bamako"), ("Environ 24 millions d'habitants", "About 24 million people")),
        (("Partenaire militaire", "Military partner"), ("Russie (Africa Corps)", "Russia (Africa Corps)"), ("Après le départ des forces françaises et de l'ONU", "After French and UN forces left")),
    ],
    "sections": secs("parlement", "partis"),
    "agenda": {
        "next": [
            {"d": ("Non fixée", "Not set"), "h": ("Élections", "Elections"), "p": ("Aucune date ; le mandat de la transition court jusqu'en 2030.", "No date; the transition's mandate runs until 2030.")},
        ],
        "next_src": [("Jeune Afrique", "https://www.jeuneafrique.com/pays/mali/")],
        "news": [
            {"d": ("25 avril 2026", "25 April 2026"), "h": ("Offensive du JNIM et du FLA", "JNIM and FLA offensive"), "p": ("Attaques coordonnées contre Bamako, Kati et d'autres villes ; le ministre de la Défense Sadio Camara est tué. Assimi Goïta reprend lui-même le portefeuille.", "Coordinated attacks on Bamako, Kati and other towns; defence minister Sadio Camara is killed. Assimi Goïta takes over the portfolio himself."), "hot": True},
            {"d": ("Septembre 2025", "September 2025"), "h": ("Blocus des carburants", "Fuel blockade"), "p": ("Le JNIM attaque les convois de carburant vers Bamako ; rationnement et fermeture d'écoles.", "JNIM attacks fuel convoys heading to Bamako; rationing and school closures.")},
            {"d": ("Mai 2025", "May 2025"), "h": ("Dissolution des partis", "Parties dissolved"), "p": ("Tous les partis et associations politiques sont dissous par décret.", "All political parties and associations are dissolved by decree.")},
        ],
        "src": [("Wikipédia, 2026 au Mali", "https://en.wikipedia.org/wiki/2026_in_Mali"), ("Institut Montaigne", "https://www.institutmontaigne.org/")],
    },
    "regime": {
        "intro": ("Un pouvoir militaire sans contre-pouvoir élu.", "Military rule with no elected check."),
        "cards": [
            {"k": ("Le président de la transition", "The transitional president"), "h": ("Tous les pouvoirs", "All powers"), "p": ("Assimi Goïta a obtenu en 2025 un mandat de cinq ans renouvelable, sans élection.", "In 2025 Assimi Goïta obtained a renewable five-year term, without an election.")},
            {"k": ("Le Conseil national de transition", "The National Transitional Council"), "h": ("Organe législatif", "Legislative body"), "p": ("Ses membres sont désignés par la junte.", "Its members are appointed by the junta.")},
            {"k": ("L'AES", "The AES"), "h": ("Confédération", "Confederation"), "p": ("Le Mali a quitté la Cédéao en 2025 avec le Burkina Faso et le Niger.", "Mali left ECOWAS in 2025 with Burkina Faso and Niger.")},
        ],
        "callout": ("Les médias étrangers, dont RFI et France 24, sont suspendus ; plusieurs opposants et journalistes sont détenus.", "Foreign media, including RFI and France 24, are suspended; several critics and journalists are in detention."),
        "src": [("Amnesty International, Mali", "https://www.amnesty.org/en/location/africa/west-and-central-africa/mali/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la transition et ministre de la Défense", "Transitional President and Defence Minister"), "name": "Assimi Goïta",
             "text": ("Colonel des forces spéciales, auteur des coups d'État d'août 2020 et de mai 2021, élevé au grade de général d'armée.", "A special forces colonel who led the coups of August 2020 and May 2021, since promoted to army general."),
             "facts": [(("Au pouvoir depuis", "In power since"), ("Mai 2021", "May 2021"))]},
        ],
        "table": {"h": ("Les derniers dirigeants", "Recent leaders"), "head": [("Nom", "Name"), ("Période", "Period"), ("Fin", "End")],
                  "rows": [["Amadou Toumani Touré", "2002 - 2012", ("Coup d'État", "Coup")], ["Ibrahim Boubacar Keïta", "2013 - 2020", ("Coup d'État", "Coup")],
                           ["Bah N'Daw", "2020 - 2021", ("Coup d'État", "Coup")], ["Assimi Goïta", ("depuis 2021", "since 2021"), "—"]]},
        "src": [("Jeune Afrique", "https://www.jeuneafrique.com/pays/mali/")],
    },
    "elections": {
        "intro": ("Le dernier scrutin national est le référendum de 2023.", "The last national vote was the 2023 referendum."),
        "list": [
            {"k": ("Référendum constitutionnel, 18 juin 2023", "Constitutional referendum, 18 June 2023"), "h": ("Adopté", "Approved"),
             "p": ("Environ 97 % de « oui », participation d'environ 39 % selon les autorités.", "About 97% \"yes\", turnout about 39% according to the authorities."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2023_Malian_constitutional_referendum")]},
            {"k": ("Présidentielle, 2018", "Presidential, 2018"), "h": ("Dernière présidentielle", "Last presidential election"),
             "p": ("Ibrahim Boubacar Keïta réélu, avant d'être renversé en 2020.", "Ibrahim Boubacar Keïta re-elected, before being overthrown in 2020."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2018_Malian_presidential_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La sécurité", "Security"), ("Le JNIM et l'État islamique contrôlent ou menacent de larges zones.", "JNIM and Islamic State control or threaten large areas.")),
            (("Le blocus de Bamako", "The Bamako blockade"), ("Pénuries de carburant, d'électricité et hausse des prix.", "Shortages of fuel and electricity, and rising prices.")),
            (("Le nord", "The north"), ("Les rebelles touareg du FLA revendiquent l'Azawad.", "FLA Tuareg rebels claim Azawad.")),
            (("Les libertés", "Freedoms"), ("Pas de partis, médias muselés.", "No parties, muzzled media.")),
            (("Les exactions", "Abuses"), ("Des massacres de civils sont reprochés aux jihadistes, à l'armée et à ses partenaires russes.", "Massacres of civilians are attributed to jihadists, the army and its Russian partners.")),
        ],
        "src": [("Human Rights Watch, Mali", "https://www.hrw.org/africa/mali")],
    },
    "history": [
        ("1960", ("Indépendance.", "Independence.")),
        ("1968", ("Coup d'État de Moussa Traoré.", "Moussa Traoré's coup.")),
        ("1991", ("Démocratisation.", "Democratisation.")),
        ("2012", ("Rébellion au nord, jihadistes, coup d'État.", "Northern rebellion, jihadists, coup.")),
        ("2013", ("Intervention française Serval.", "French Operation Serval.")),
        ("2020", ("Coup d'État contre Keïta.", "Coup against Keïta.")),
        ("2021", ("Second coup ; Goïta président.", "Second coup; Goïta becomes president.")),
        ("2025", ("Dissolution des partis ; sortie de la Cédéao.", "Parties dissolved; exit from ECOWAS.")),
    ],
    "lexicon": [
        (("JNIM", "JNIM"), ("Groupe de soutien à l'islam et aux musulmans, affilié à al-Qaïda.", "Group for the Support of Islam and Muslims, an al-Qaeda affiliate.")),
        (("FLA", "FLA"), ("Front de libération de l'Azawad, rebelles touareg.", "Azawad Liberation Front, Tuareg rebels.")),
        (("AES", "AES"), ("Alliance des États du Sahel.", "Alliance of Sahel States.")),
    ],
    "sources": [
        (("Jeune Afrique, Mali", "Jeune Afrique, Mali"), "https://www.jeuneafrique.com/pays/mali/"),
        (("International Crisis Group, Sahel", "International Crisis Group, Sahel"), "https://www.crisisgroup.org/africa/sahel"),
        (("Human Rights Watch, Mali", "Human Rights Watch, Mali"), "https://www.hrw.org/africa/mali"),
    ],
}
