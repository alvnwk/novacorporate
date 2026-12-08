"""Archè · Niger. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_bf import WAF

D8 = ("8 décembre 2026", "8 December 2026")

NE = {
    "name": ("Niger", "Niger"),
    "date": D8,
    "region": WAF,
    "desc": ("La vie politique nigérienne en clair : la junte du général Abdourahamane Tiani, la Charte de la refondation, la mutinerie d'août 2026, la détention de Mohamed Bazoum, l'Alliance des États du Sahel et les enjeux. Archè, une création Nova Civic.",
             "Nigerien politics explained: General Abdourahamane Tiani's junta, the Refoundation Charter, the August 2026 mutiny, Mohamed Bazoum's detention, the Alliance of Sahel States and the issues. Archè, a Nova Civic creation."),
    "flag": ["#e05206", "#ffffff", "#0db02b"],
    "lead": ("Le Niger est dirigé depuis le coup d'État de juillet 2023 par le général Abdourahamane Tiani, qui a renversé le président élu Mohamed Bazoum, toujours détenu. En mars 2025, Tiani a prêté serment pour une transition de cinq ans et les partis ont été dissous. En août 2026, une mutinerie à Niamey a été matée avec l'aide de la Russie, suivie d'un remaniement du commandement militaire. Le pays reste frappé par les attaques jihadistes.",
             "Niger has been ruled since the July 2023 coup by General Abdourahamane Tiani, who overthrew elected president Mohamed Bazoum, still in detention. In March 2025, Tiani was sworn in for a five-year transition and political parties were dissolved. In August 2026, a mutiny in Niamey was put down with Russian help, followed by a shake-up of the military command. The country is still hit by jihadist attacks."),
    "facts": [
        (("Régime", "System"), ("Junte militaire", "Military junta"), ("Charte de la refondation de mars 2025", "Refoundation Charter of March 2025")),
        (("Président", "President"), ("Général Abdourahamane Tiani", "General Abdourahamane Tiani"), ("Au pouvoir depuis juillet 2023", "In power since July 2023")),
        (("Transition", "Transition"), ("Cinq ans, renouvelable", "Five years, renewable"), ("À partir du 26 mars 2025", "From 26 March 2025")),
        (("Partis", "Parties"), ("Dissous en mars 2025", "Dissolved in March 2025"), ("Aucune élection prévue", "No election scheduled")),
        (("Président renversé", "Ousted president"), ("Mohamed Bazoum", "Mohamed Bazoum"), ("Détenu depuis juillet 2023", "Detained since July 2023")),
        (("Alliance", "Alliance"), ("Alliance des États du Sahel (AES)", "Alliance of Sahel States (AES)"), ("Avec le Mali et le Burkina Faso", "With Mali and Burkina Faso")),
        (("Capitale", "Capital"), ("Niamey", "Niamey"), ("Environ 27 millions d'habitants", "About 27 million people")),
        (("Ressources", "Resources"), ("Uranium, pétrole", "Uranium, oil"), ("Mine d'uranium d'Orano nationalisée", "Orano's uranium mine nationalised")),
    ],
    "sections": secs("parlement", "partis"),
    "agenda": {
        "next": [
            {"d": ("2030", "2030"), "h": ("Fin théorique de la transition", "Formal end of the transition"), "p": ("Le mandat de cinq ans peut être prolongé selon la situation sécuritaire.", "The five-year term can be extended depending on the security situation.")},
        ],
        "next_src": [("France 24", "https://www.france24.com/fr/tag/niger/")],
        "news": [
            {"d": ("11 septembre 2026", "11 September 2026"), "h": ("Remaniement du commandement militaire", "Military command reshuffled"), "p": ("Après la mutinerie, le général Tiani change plusieurs chefs de l'armée.", "After the mutiny, General Tiani replaces several army chiefs.")},
            {"d": ("Août 2026", "August 2026"), "h": ("Mutinerie à Niamey", "Mutiny in Niamey"), "p": ("Des soldats se soulèvent dans une base de la capitale ; elle est reprise avec l'appui de forces russes.", "Soldiers rise up at a base in the capital; it is retaken with the support of Russian forces."), "hot": True},
            {"d": ("26 mars 2025", "26 March 2025"), "h": ("Tiani investi pour cinq ans", "Tiani sworn in for five years"), "p": ("Promu général d'armée, il dissout les partis politiques.", "Promoted to army general, he dissolves political parties.")},
        ],
        "src": [("Agence Ecofin", "https://www.agenceecofin.com/"), ("Afriquinfos", "https://www.afriquinfos.com/")],
    },
    "regime": {
        "intro": ("Un pouvoir militaire concentré entre les mains du général Tiani.", "Military power concentrated in General Tiani's hands."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État et des armées", "Head of state and of the armed forces"), "p": ("Il gouverne par ordonnances ; il n'est pas élu.", "He governs by ordinance; he is not elected.")},
            {"k": ("Le CNSP", "The CNSP"), "h": ("Conseil de la junte", "The junta's council"), "p": ("Le Conseil national pour la sauvegarde de la patrie, créé lors du coup d'État.", "The National Council for the Safeguard of the Homeland, set up at the coup.")},
            {"k": ("L'AES", "The AES"), "h": ("Confédération", "Confederation"), "p": ("Le Niger a quitté la Cédéao en 2025 et rompu avec la France.", "Niger left ECOWAS in 2025 and broke with France.")},
        ],
        "callout": ("Les troupes françaises sont parties fin 2023 et les troupes américaines en 2024 ; la Russie est devenue le principal partenaire militaire.", "French troops left in late 2023 and US troops in 2024; Russia has become the main military partner."),
        "src": [("France 24", "https://www.france24.com/fr/tag/niger/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Abdourahamane Tiani",
             "text": ("Ancien chef de la garde présidentielle, il a renversé le président qu'il était chargé de protéger.", "Former head of the presidential guard, he overthrew the president he was meant to protect."),
             "facts": [(("Au pouvoir depuis", "In power since"), ("26 juillet 2023", "26 July 2023"))]},
            {"role": ("Président renversé", "Ousted president"), "name": "Mohamed Bazoum",
             "text": ("Élu en 2021, il est détenu avec son épouse à Niamey et refuse de démissionner.", "Elected in 2021, he is held with his wife in Niamey and refuses to resign."),
             "facts": []},
        ],
        "table": {"h": ("Les derniers dirigeants", "Recent leaders"), "head": [("Nom", "Name"), ("Période", "Period"), ("Fin", "End")],
                  "rows": [["Mamadou Tandja", "1999 - 2010", ("Coup d'État", "Coup")], ["Mahamadou Issoufou", "2011 - 2021", ("Fin de mandat", "End of term")],
                           ["Mohamed Bazoum", "2021 - 2023", ("Coup d'État", "Coup")], ["Abdourahamane Tiani", ("depuis 2023", "since 2023"), "—"]]},
        "src": [("Wikipédia, Abdourahamane Tiani", "https://en.wikipedia.org/wiki/Abdourahamane_Tchiani")],
    },
    "elections": {
        "intro": ("La dernière présidentielle.", "The last presidential election."),
        "list": [
            {"k": ("Présidentielle, 21 février 2021 (second tour)", "Presidential, 21 February 2021 (run-off)"), "h": ("Mohamed Bazoum élu", "Mohamed Bazoum elected"),
             "p": ("Première alternance démocratique de l'histoire du pays.", "The country's first democratic transfer of power."),
             "bars": [("Mohamed Bazoum", 55.66), ("Mahamane Ousmane", 44.34)],
             "aria": ("Résultats du second tour de 2021", "2021 run-off results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2020%E2%80%9321_Nigerien_presidential_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La sécurité", "Security"), ("Attaques de l'État islamique au Sahel et du JNIM dans l'ouest, de Boko Haram dans le sud-est.", "Attacks by Islamic State Sahel and JNIM in the west, Boko Haram in the south-east.")),
            (("La stabilité de l'armée", "Army stability"), ("La mutinerie d'août 2026 a montré des fractures internes.", "The August 2026 mutiny exposed internal rifts.")),
            (("Le sort de Bazoum", "Bazoum's fate"), ("Sa libération est réclamée par de nombreux pays et ONG.", "Many countries and NGOs demand his release.")),
            (("L'uranium et le pétrole", "Uranium and oil"), ("Le pouvoir veut mieux tirer profit de ses ressources.", "The government wants to profit more from its resources.")),
            (("La pauvreté", "Poverty"), ("Parmi les pays les plus pauvres du monde.", "Among the world's poorest countries.")),
        ],
        "src": [("ICG, Sahel", "https://www.crisisgroup.org/africa/sahel")],
    },
    "history": [
        ("1960", ("Indépendance.", "Independence.")),
        ("1974", ("Coup d'État de Seyni Kountché.", "Seyni Kountché's coup.")),
        ("1993", ("Première présidentielle pluraliste.", "First multiparty presidential election.")),
        ("2010", ("Coup d'État contre Mamadou Tandja.", "Coup against Mamadou Tandja.")),
        ("2021", ("Élection de Mohamed Bazoum.", "Mohamed Bazoum elected.")),
        ("2023", ("Coup d'État du général Tiani.", "General Tiani's coup.")),
        ("2025", ("Charte de la refondation ; sortie de la Cédéao.", "Refoundation Charter; exit from ECOWAS.")),
        ("2026", ("Mutinerie à Niamey.", "Mutiny in Niamey.")),
    ],
    "lexicon": [
        (("CNSP", "CNSP"), ("Conseil national pour la sauvegarde de la patrie, la junte.", "National Council for the Safeguard of the Homeland, the junta.")),
        (("Refondation", "Refoundation"), ("Nom donné par la junte à sa transition.", "The junta's name for its transition.")),
        (("AES", "AES"), ("Alliance des États du Sahel.", "Alliance of Sahel States.")),
    ],
    "sources": [
        (("France 24, Niger", "France 24, Niger"), "https://www.france24.com/fr/tag/niger/"),
        (("Agence Ecofin", "Agence Ecofin"), "https://www.agenceecofin.com/"),
        (("International Crisis Group, Sahel", "International Crisis Group, Sahel"), "https://www.crisisgroup.org/africa/sahel"),
    ],
}
