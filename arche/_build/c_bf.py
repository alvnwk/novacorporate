"""Archè · Burkina Faso. Vérifié le 7 décembre 2026."""
from common import ISSUES_I, SECTIONS
SECS = [x for x in SECTIONS if x[0] != "parlement"]

D7 = ("7 décembre 2026", "7 December 2026")
WAF = ("Afrique de l'Ouest", "West Africa")

BF = {
    "name": ("Burkina Faso", "Burkina Faso"),
    "date": D7,
    "region": WAF,
    "desc": ("La vie politique burkinabè en clair : le régime militaire du capitaine Ibrahim Traoré depuis 2022, la « Charte de la Révolution », la dissolution des partis, l'Assemblée législative du peuple, la guerre contre les groupes jihadistes et l'Alliance des États du Sahel. Archè, une création Nova Civic.",
             "Burkina Faso's politics explained: Captain Ibrahim Traoré's military regime since 2022, the \"Charter of the Revolution\", the dissolution of parties, the People's Legislative Assembly, the war against jihadist groups and the Alliance of Sahel States. Archè, a Nova Civic creation."),
    "flag": ["#ef2b2d", "#fcd116", "#009e49"],
    "lead": ("Le Burkina Faso est dirigé par des militaires depuis 2022. Le capitaine Ibrahim Traoré a pris le pouvoir lors d'un second coup d'État en septembre de cette année-là. En 2026, son régime a dissous les partis politiques et adopté une « Charte de la Révolution » qui supprime le mot « transition » ; aucune élection n'est prévue. Le pays combat une insurrection jihadiste qui touche une grande partie du territoire et a quitté la CEDEAO avec le Mali et le Niger.",
             "Burkina Faso has been ruled by the military since 2022. Captain Ibrahim Traoré took power in a second coup in September of that year. In 2026, his regime dissolved political parties and adopted a \"Charter of the Revolution\" that drops the word \"transition\"; no election is planned. The country is fighting a jihadist insurgency that affects a large part of its territory, and it left ECOWAS together with Mali and Niger."),
    "facts": [
        (("Régime", "System"), ("Pouvoir militaire", "Military rule"), ("Depuis le coup d'État de janvier 2022", "Since the January 2022 coup")),
        (("Président du Faso", "President of Faso"), ("Capitaine Ibrahim Traoré", "Captain Ibrahim Traoré"), ("Au pouvoir depuis le 30 septembre 2022", "In power since 30 September 2022")),
        (("Premier ministre", "Prime Minister"), ("Rimtalba Jean Emmanuel Ouédraogo", "Rimtalba Jean Emmanuel Ouédraogo"), ("Depuis le 7 décembre 2024", "Since 7 December 2024")),
        (("Parlement", "Parliament"), ("Assemblée législative du peuple", "People's Legislative Assembly"), ("Membres désignés, non élus", "Appointed, not elected members")),
        (("Partis politiques", "Political parties"), ("Dissous", "Dissolved"), ("Depuis février 2026", "Since February 2026")),
        (("Élections", "Elections"), ("Aucune prévue", "None planned"), ("La dernière présidentielle date de 2020", "The last presidential election was in 2020")),
        (("Capitale", "Capital"), ("Ouagadougou", "Ouagadougou"), ("Environ 24 millions d'habitants dans le pays", "About 24 million people in the country")),
        (("Dans le monde", "In the world"), ("Alliance des États du Sahel", "Alliance of Sahel States"), ("Avec le Mali et le Niger ; hors de la CEDEAO depuis janvier 2025", "With Mali and Niger; out of ECOWAS since January 2025")),
    ],
    "sections": SECS,
    "agenda": {
        "next": [
            {"d": ("Non fixée", "Not set"), "h": ("Élections de fin de transition", "Elections to end the transition"), "p": ("La charte de 2026 rend le chef de l'État éligible aux futurs scrutins, sans en fixer la date. En avril 2026, il a appelé la population à « oublier la démocratie ».", "The 2026 charter makes the head of state eligible for future elections, without setting a date. In April 2026, he told the people to \"forget democracy\".")},
            {"d": ("2026 - 2030", "2026 - 2030"), "h": ("Plan RELANCE", "RELANCE plan"), "p": ("Nouveau référentiel national de développement adopté en janvier 2026.", "New national development framework adopted in January 2026.")},
        ],
        "next_src": [("Africa Radio, avril 2026", "https://www.africaradio.com/actualite-113857-burkina-faso-ibrahim-traore-assume-un-regime-sans-democratie-et-promet-de-poursuivre-la-lutte-contre-les-groupes-jihadistes"), ("Financial Afrik, janvier 2026", "https://www.financialafrik.com/2026/01/29/burkina-faso-dissolution-des-partis-politiques-et-adoption-du-plan-relance/")],
        "news": [
            {"d": ("Avril 2026", "April 2026"), "h": ("« Oubliez la démocratie »", "\"Forget democracy\""), "p": ("À la télévision nationale, le capitaine Traoré écarte toute élection à court terme et promet de poursuivre la lutte contre les groupes jihadistes.", "On national television, Captain Traoré rules out any election in the near term and vows to keep fighting jihadist groups."), "hot": True},
            {"d": ("27 mars 2026", "27 March 2026"), "h": ("Charte de la Révolution", "Charter of the Revolution"), "p": ("Adoptée à l'unanimité, elle remplace la charte de la transition : le « gouvernement de transition » devient le gouvernement et l'Assemblée législative de transition devient l'Assemblée législative du peuple.", "Adopted unanimously, it replaces the transition charter: the \"transition government\" becomes the government and the Transitional Legislative Assembly becomes the People's Legislative Assembly.")},
            {"d": ("9 février 2026", "9 February 2026"), "h": ("Dissolution des partis", "Parties dissolved"), "p": ("L'Assemblée approuve la loi qui abroge le cadre des partis politiques et le statut de chef de file de l'opposition ; les partis sont dissous par décret.", "The Assembly approves the law repealing the framework for political parties and the status of opposition leader; parties are dissolved by decree.")},
            {"d": ("12 janvier 2026", "12 January 2026"), "h": ("Remaniement", "Reshuffle"), "p": ("Le gouvernement passe de 24 à 22 ministères ; le général Célestin Simporé est nommé ministre d'État, ministre de la Guerre et de la Défense patriotique.", "The government goes from 24 to 22 ministries; General Célestin Simporé is appointed Minister of State for War and Patriotic Defence.")},
        ],
        "src": [("Africa Radio, avril 2026", "https://www.africaradio.com/actualite-113857-burkina-faso-ibrahim-traore-assume-un-regime-sans-democratie-et-promet-de-poursuivre-la-lutte-contre-les-groupes-jihadistes"), ("allAfrica, 30 mars 2026", "https://fr.allafrica.com/stories/202603300509.html"),
                ("allAfrica, 10 février 2026", "https://fr.allafrica.com/stories/202602100464.html"), ("allAfrica, 13 janvier 2026", "https://fr.allafrica.com/stories/202601130085.html")],
    },
    "regime": {
        "intro": ("La Constitution de 1991 reste en vigueur mais elle est encadrée par une charte adoptée par les militaires : la charte de la transition de 2022, prolongée de cinq ans en 2024, puis la Charte de la Révolution de 2026.", "The 1991 constitution remains in force but is overridden by a charter adopted by the military: the 2022 transition charter, extended by five years in 2024, then the 2026 Charter of the Revolution."),
        "cards": [
            {"k": ("Le président du Faso", "The President of Faso"), "h": ("Chef de l'État et des armées", "Head of state and armed forces"), "p": ("Il nomme le Premier ministre et concentre l'essentiel du pouvoir.", "He appoints the prime minister and holds most of the power.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Il dirige un gouvernement de 22 ministères.", "He leads a government of 22 ministries.")},
            {"k": ("L'Assemblée législative du peuple", "The People's Legislative Assembly"), "h": ("Environ 70 membres désignés", "About 70 appointed members"), "p": ("Désignés parmi les « forces vives », ils votent les lois proposées par le pouvoir.", "Chosen from among the \"living forces\" of the nation, they pass the laws put forward by the regime.")},
        ],
        "callout": ("Le pays a connu deux coups d'État en 2022 : en janvier, le lieutenant-colonel Paul-Henri Sandaogo Damiba renverse le président élu Roch Marc Christian Kaboré ; en septembre, le capitaine Traoré renverse Damiba.", "The country had two coups in 2022: in January, Lieutenant Colonel Paul-Henri Sandaogo Damiba overthrew elected President Roch Marc Christian Kaboré; in September, Captain Traoré overthrew Damiba."),
        "src": [("Burkina 24", "https://burkina24.com/?p=436328"), ("Présidence du Faso", "https://www.presidencedufaso.bf/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 7 décembre 2026.", "The main offices on 7 December 2026."),
        "people": [
            {"role": ("Président du Faso", "President of Faso"), "name": ("Capitaine Ibrahim Traoré", "Captain Ibrahim Traoré"),
             "text": ("Officier d'artillerie né en 1988, il a pris le pouvoir à 34 ans. Il se réclame de Thomas Sankara et a rompu avec la France au profit de la Russie.", "An artillery officer born in 1988, he took power at 34. He claims the legacy of Thomas Sankara and has broken with France in favour of Russia."),
             "facts": [(("En fonction depuis", "In office since"), ("30 septembre 2022", "30 September 2022"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Rimtalba Jean Emmanuel Ouédraogo",
             "text": ("Journaliste de formation, il était ministre de la Communication avant sa nomination.", "A journalist by training, he was communications minister before his appointment."),
             "facts": [(("En fonction depuis", "In office since"), ("7 décembre 2024", "7 December 2024"))]},
            {"role": ("Président de l'Assemblée", "Speaker of the Assembly"), "name": "Ousmane Bougouma",
             "text": ("Il préside l'assemblée désignée depuis la transition.", "He chairs the appointed assembly set up during the transition."),
             "facts": []},
        ],
        "table": {"h": ("Les derniers chefs de l'État", "Recent heads of state"), "head": [("Nom", "Name"), ("Période", "Period"), ("Accession", "How")],
                  "rows": [["Blaise Compaoré", "1987 - 2014", ("Coup d'État, chassé par la rue", "Coup, ousted by protests")], ["Roch Marc Christian Kaboré", "2015 - 2022", ("Élu, renversé", "Elected, overthrown")],
                           ["Paul-Henri Sandaogo Damiba", "2022", ("Coup d'État", "Coup")], ["Ibrahim Traoré", ("depuis 2022", "since 2022"), ("Coup d'État", "Coup")]]},
        "src": [("Primature du Burkina Faso", "https://primature.gov.bf/"), ("Wikipédia, Jean Emmanuel Ouédraogo", "https://en.wikipedia.org/wiki/Jean_Emmanuel_Ou%C3%A9draogo")],
    },
    "parties": {
        "intro": ("Les partis sont dissous depuis février 2026. Avant cette date, leurs activités étaient déjà suspendues depuis 2022.", "Parties have been dissolved since February 2026. Before that, their activities had been suspended since 2022."),
        "list": [
            (("Mouvement du peuple pour le progrès", "People's Movement for Progress"), "MPP", ("Dissous", "Dissolved"), ("Parti du président Kaboré, au pouvoir de 2015 à 2022.", "President Kaboré's party, in power from 2015 to 2022.")),
            (("Congrès pour la démocratie et le progrès", "Congress for Democracy and Progress"), "CDP", ("Dissous", "Dissolved"), ("Ancien parti de Blaise Compaoré, deuxième en 2020.", "Blaise Compaoré's former party, second in 2020.")),
            (("Union pour le progrès et le changement", "Union for Progress and Change"), "UPC", ("Dissous", "Dissolved"), ("Parti de Zéphirin Diabré, longtemps chef de file de l'opposition.", "Zéphirin Diabré's party, long the leader of the opposition.")),
        ],
        "src": [("Financial Afrik, janvier 2026", "https://www.financialafrik.com/2026/01/29/burkina-faso-dissolution-des-partis-politiques-et-adoption-du-plan-relance/")],
    },
    "elections": {
        "intro": ("La dernière élection présidentielle, avant les coups d'État.", "The last presidential election, before the coups."),
        "list": [
            {"k": ("Présidentielle, 22 novembre 2020", "Presidential, 22 November 2020"), "h": ("Roch Marc Christian Kaboré réélu au premier tour", "Roch Marc Christian Kaboré re-elected in the first round"),
             "p": ("L'insécurité avait empêché le vote dans une partie du pays.", "Insecurity had prevented voting in part of the country."),
             "bars": [("Roch Marc Christian Kaboré", 57.74), ("Eddie Komboïgo", 15.48), ("Zéphirin Diabré", 12.46)],
             "aria": ("Résultats de la présidentielle de 2020", "2020 presidential election results"),
             "src": [("Wikipédia", "https://fr.wikipedia.org/wiki/%C3%89lection_pr%C3%A9sidentielle_burkinab%C3%A8_de_2020")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'insurrection jihadiste", "The jihadist insurgency"), ("Des groupes liés à al-Qaïda et à l'État islamique contrôlent ou menacent une grande partie du territoire ; les attaques ont fait des milliers de morts.", "Groups linked to al-Qaeda and Islamic State control or threaten much of the territory; attacks have killed thousands.")),
            (("Les déplacés", "Displaced people"), ("Environ deux millions de personnes ont fui leur foyer.", "About two million people have fled their homes.")),
            (("Les libertés", "Civil liberties"), ("Journalistes et opposants enrôlés de force dans l'armée, médias étrangers suspendus, partis dissous.", "Journalists and critics forcibly conscripted into the army, foreign media suspended, parties dissolved.")),
            (("Les exactions", "Abuses"), ("Des ONG accusent l'armée et les Volontaires pour la défense de la patrie de massacres de civils.", "NGOs accuse the army and the Volunteers for the Defence of the Homeland of massacring civilians.")),
            (("Les alliances", "Alliances"), ("Rupture avec la France et la CEDEAO, rapprochement avec la Russie au sein de l'Alliance des États du Sahel.", "Break with France and ECOWAS, closer ties with Russia within the Alliance of Sahel States.")),
            (("Les mines d'or", "Gold mines"), ("Le régime nationalise une partie du secteur, première ressource d'exportation.", "The regime is nationalising part of the sector, the main export.")),
        ],
        "src": [("Africa Radio, avril 2026", "https://www.africaradio.com/actualite-113857-burkina-faso-ibrahim-traore-assume-un-regime-sans-democratie-et-promet-de-poursuivre-la-lutte-contre-les-groupes-jihadistes"), ("Human Rights Watch, Burkina Faso", "https://www.hrw.org/africa/burkina-faso")],
    },
    "history": [
        ("1960", ("Indépendance de la Haute-Volta, le 5 août.", "Upper Volta becomes independent, on 5 August.")),
        ("1983", ("Thomas Sankara au pouvoir ; le pays prend le nom de Burkina Faso en 1984.", "Thomas Sankara takes power; the country is renamed Burkina Faso in 1984.")),
        ("1987", ("Assassinat de Sankara ; Blaise Compaoré au pouvoir.", "Sankara assassinated; Blaise Compaoré takes power.")),
        ("2014", ("Soulèvement populaire, chute de Compaoré.", "Popular uprising, Compaoré falls.")),
        ("2015", ("Roch Marc Christian Kaboré élu ; premières attaques jihadistes.", "Roch Marc Christian Kaboré elected; first jihadist attacks.")),
        ("2022", ("Deux coups d'État, en janvier et en septembre.", "Two coups, in January and September.")),
        ("2024", ("Transition prolongée de cinq ans ; confédération de l'AES.", "Transition extended by five years; AES confederation.")),
        ("2026", ("Partis dissous, Charte de la Révolution.", "Parties dissolved, Charter of the Revolution.")),
    ],
    "lexicon": [
        (("Faso", "Faso"), ("« Patrie » ; Burkina Faso signifie « pays des hommes intègres ».", "\"Homeland\"; Burkina Faso means \"land of upright people\".")),
        (("AES", "AES"), ("Alliance des États du Sahel : Burkina Faso, Mali, Niger.", "Alliance of Sahel States: Burkina Faso, Mali, Niger.")),
        (("VDP", "VDP"), ("Volontaires pour la défense de la patrie, supplétifs civils de l'armée.", "Volunteers for the Defence of the Homeland, civilian auxiliaries of the army.")),
        (("ALP", "ALP"), ("Assemblée législative du peuple, ex-Assemblée législative de transition.", "People's Legislative Assembly, formerly the Transitional Legislative Assembly.")),
        (("JNIM", "JNIM"), ("Groupe de soutien à l'islam et aux musulmans, lié à al-Qaïda.", "Group for the Support of Islam and Muslims, linked to al-Qaeda.")),
    ],
    "sources": [
        (("Présidence du Faso", "Presidency of Faso"), "https://www.presidencedufaso.bf/"),
        (("Primature", "Prime Minister's office"), "https://primature.gov.bf/"),
        (("allAfrica, Burkina Faso", "allAfrica, Burkina Faso"), "https://fr.allafrica.com/burkinafaso/"),
    ],
}
