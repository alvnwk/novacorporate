"""Compare-table rows, batch 5 (6 December 2026)."""


def row(fr, en, regime, rsub, state, ssub, gov, gsub, coal, csub, lower, lsub, upper, usub, system, ysub, fall, fsub, last, tsub, nxt, nsub, stack):
    p = lambda a, b: (a, b)
    return {"name": (fr, en), "regime": [regime, rsub], "state": [state, ssub], "gov": [gov, gsub], "coalition": [coal, csub],
            "lower": [lower, lsub], "upper": [upper, usub], "system": [system, ysub], "fall": [fall, fsub], "last": [last, tsub], "next": [nxt, nsub], "stack": stack}


NONE = ("Aucune", "None")
UNI = ("Parlement monocaméral", "Unicameral parliament")
NC = ("Motion de défiance", "No-confidence motion")

PARL = ("République parlementaire", "Parliamentary republic")
PR = ("Proportionnelle", "Proportional representation")
MONO = ("Monarchie constitutionnelle", "Constitutional monarchy")

CMP5 = {
    "andorra": row("Andorre", "Andorra", ("Coprincipauté parlementaire", "Parliamentary co-principality"), ("Constitution de 1993", "1993 Constitution"),
                   ("Deux coprinces", "Two co-princes"), ("Président français et évêque d'Urgell", "French president and Bishop of Urgell"), ("Xavier Espot Zamora", "Xavier Espot Zamora"), ("Chef du gouvernement depuis 2019", "Head of government since 2019"),
                   ("DA, CC", "DA, CC"), ("17 sièges sur 28", "17 of 28 seats"), ("Conseil général, 28 sièges", "General Council, 28 seats"), ("Majorité : 15", "Majority: 15"),
                   NONE, UNI, ("Mixte", "Mixed"), ("Liste nationale et paroisses", "National list and parishes"), NC, ("Au Conseil général", "In the General Council"),
                   ("Législatives, 2 avril 2023", "Parliamentary, 2 April 2023"), ("DA-CC 32,7 %", "DA-CC 32.7%"), ("Législatives d'ici juin 2027", "Parliamentary by June 2027"), ("Communales en 2027", "Local in 2027"),
                   {"h": ("Conseil général", "General Council"), "items": [(("Majorité", "Majority"), 17, "#f39200"), (("Opposition", "Opposition"), 11, "#00a0b0")]}),
    "monaco": row("Monaco", "Monaco", MONO, ("Le prince garde l'exécutif", "The prince keeps executive power"),
                  ("Albert II", "Albert II"), ("Prince depuis 2005", "Prince since 2005"), ("Christophe Mirmand", "Christophe Mirmand"), ("Ministre d'État depuis 2025", "Minister of State since 2025"),
                  ("Nommé par le prince", "Appointed by the prince"), ("Pas responsable devant le Conseil national", "Not answerable to the National Council"), ("Conseil national, 24 sièges", "National Council, 24 seats"), ("Majorité : 13", "Majority: 13"),
                  NONE, UNI, ("Mixte", "Mixed"), ("16 sièges majoritaires, 8 à la proportionnelle", "16 majority seats, 8 proportional"), (("Impossible", "Not possible")), ("Le gouvernement répond au prince", "The government answers to the prince"),
                  ("Nationales, 5 février 2023", "National, 5 February 2023"), ("UNM 89,6 %", "UNM 89.6%"), ("Nationales en février 2028", "National in February 2028"), ("Communales en 2027", "Local in 2027"),
                  {"h": ("Conseil national", "National Council"), "items": [("UNM", 24, "#c8102e")]}),
    "san-marino": row("Saint-Marin", "San Marino", PARL, ("Statuts de 1600", "1600 Statutes"),
                      ("Deux capitaines-régents", "Two Captains Regent"), ("Changent tous les six mois", "Change every six months"), ("Congrès d'État", "Congress of State"), ("Pas de Premier ministre", "No prime minister"),
                      ("PDCS, Libera-PS, PSD, AR", "PDCS, Libera-PS, PSD, AR"), ("44 sièges sur 60", "44 of 60 seats"), ("Grand Conseil général, 60 sièges", "Great and General Council, 60 seats"), ("Majorité : 31", "Majority: 31"),
                      NONE, UNI, PR, ("Prime majoritaire", "Majority bonus"), NC, ("Au Grand Conseil", "In the Council"),
                      ("Générales, 9 juin 2024", "General, 9 June 2024"), ("PDCS 34,1 %", "PDCS 34.1%"), ("Régence le 1er avril 2027", "Regency on 1 April 2027"), ("Générales d'ici 2029", "General by 2029"),
                      {"h": ("Grand Conseil général", "Great and General Council"), "items": [(("Coalition", "Coalition"), 44, "#5eb6e4"), (("Opposition", "Opposition"), 16, "#1f3d7a")]}),
    "liechtenstein": row("Liechtenstein", "Liechtenstein", MONO, ("Prince aux pouvoirs étendus", "Prince with broad powers"),
                         ("Hans-Adam II", "Hans-Adam II"), ("Régence d'Alois depuis 2004", "Alois regent since 2004"), ("Brigitte Haas", "Brigitte Haas"), ("Première ministre depuis 2025", "Prime Minister since 2025"),
                         ("VU, FBP", "VU, FBP"), ("17 sièges sur 25", "17 of 25 seats"), ("Landtag, 25 sièges", "Landtag, 25 seats"), ("Majorité : 13", "Majority: 13"),
                         NONE, UNI, PR, ("Seuil de 8 %", "8% threshold"), (("Prince ou Landtag", "Prince or Landtag")), ("Le prince peut renvoyer le gouvernement", "The prince can dismiss the government"),
                         ("Législatives, 9 février 2025", "General, 9 February 2025"), ("VU 38,3 %", "VU 38.3%"), ("Législatives en février 2029", "General in February 2029"), ("Votations fréquentes", "Frequent referendums"),
                         {"h": ("Landtag", "Landtag"), "items": [(("Coalition", "Coalition"), 17, "#e30613"), (("Opposition", "Opposition"), 8, "#f39200")]}),
    "vatican": row("Vatican", "Vatican City", ("Monarchie absolue élective", "Elective absolute monarchy"), ("Loi fondamentale de 2023", "2023 Fundamental Law"),
                   ("Léon XIV", "Leo XIV"), ("Pape depuis mai 2025", "Pope since May 2025"), ("Raffaella Petrini", "Raffaella Petrini"), ("Présidente du Gouvernorat depuis 2025", "President of the Governorate since 2025"),
                   ("Aucun parti", "No parties"), ("Le pape détient tous les pouvoirs", "The pope holds all powers"), ("Commission pontificale", "Pontifical Commission"), ("Une présidente et six cardinaux", "A president and six cardinals"),
                   NONE, UNI, ("Conclave", "Conclave"), ("Deux tiers des cardinaux de moins de 80 ans", "Two thirds of cardinals under 80"), (("Impossible", "Not possible")), ("Monarchie absolue", "Absolute monarchy"),
                   ("Conclave, 8 mai 2025", "Conclave, 8 May 2025"), ("Élection de Léon XIV", "Leo XIV elected"), ("Conclave à la fin du pontificat", "Conclave at the end of the pontificate"), ("Pas d'élection prévue", "No election scheduled"),
                   {"h": ("Cardinaux électeurs", "Cardinal electors"), "items": [(("Créés par François", "Created by Francis"), 97, "#d4a017"), (("Par Benoît XVI", "By Benedict XVI"), 17, "#8e7cc3"), (("Par Jean-Paul II", "By John Paul II"), 4, "#c9b37e")]}),
    "turkey": row("Turquie", "Türkiye", ("République présidentielle", "Presidential republic"), ("Depuis la réforme de 2017", "Since the 2017 reform"),
                  ("Recep Tayyip Erdoğan", "Recep Tayyip Erdoğan"), ("Président depuis 2014", "President since 2014"), ("Recep Tayyip Erdoğan", "Recep Tayyip Erdoğan"), ("Chef de l'exécutif", "Head of the executive"),
                  ("Alliance populaire (AKP, MHP)", "People's Alliance (AKP, MHP)"), ("332 sièges sur 600", "332 of 600 seats"), ("Grande Assemblée nationale, 600 sièges", "Grand National Assembly, 600 seats"), ("Majorité : 301", "Majority: 301"),
                  NONE, UNI, PR, ("Seuil de 7 %", "7% threshold"), (("Destitution", "Impeachment")), ("Pas de motion de défiance", "No confidence vote"),
                  ("Générales, mai 2023", "General, May 2023"), ("Erdoğan 52,2 % au second tour", "Erdoğan 52.2% in the run-off"), ("Générales d'ici mai 2028", "General by May 2028"), ("Municipales en 2029", "Local in 2029"),
                  {"h": ("Grande Assemblée nationale", "Grand National Assembly"), "items": [(("Majorité", "Majority"), 332, "#f39c12"), (("Nouveau Parti", "New Party"), 90, "#c0392b"), (("Autres oppositions", "Other opposition"), 157, "#7a8a99"), (("Indépendants et vacants", "Independents and vacant"), 21, "#e2ddd2")]}),
    "georgia": row("Géorgie", "Georgia", PARL, ("Constitution de 1995", "1995 Constitution"),
                   ("Mikheïl Kavelachvili", "Mikheil Kavelashvili"), ("Président depuis 2024, contesté", "President since 2024, disputed"), ("Irakli Kobakhidze", "Irakli Kobakhidze"), ("Premier ministre depuis 2024", "Prime Minister since 2024"),
                   ("Rêve géorgien seul", "Georgian Dream alone"), ("78 sièges sur 150", "78 of 150 seats"), ("Parlement, 150 sièges", "Parliament, 150 seats"), ("Dont 49 vacants", "Including 49 vacant"),
                   NONE, UNI, PR, ("Seuil de 5 %", "5% threshold"), NC, ("Au Parlement", "In parliament"),
                   ("Législatives, 26 octobre 2024", "Parliamentary, 26 October 2024"), ("Rêve géorgien 53,9 %", "Georgian Dream 53.9%"), ("Législatives en 2028", "Parliamentary in 2028"), ("Présidentielle en 2029", "Presidential in 2029"),
                   {"h": ("Parlement", "Parliament"), "items": [(("Rêve géorgien", "Georgian Dream"), 78, "#1d4f91"), (("Autres", "Others"), 23, "#7a8a99"), (("Vacants", "Vacant"), 49, "#e2ddd2")]}),
    "armenia": row("Arménie", "Armenia", PARL, ("Constitution de 1995, révisée en 2015", "1995 Constitution, revised 2015"),
                   ("Vahagn Khatchatourian", "Vahagn Khachaturyan"), ("Président depuis 2022", "President since 2022"), ("Nikol Pachinian", "Nikol Pashinyan"), ("Premier ministre depuis 2018", "Prime Minister since 2018"),
                   ("Contrat civil seul", "Civil Contract alone"), ("64 sièges sur 105", "64 of 105 seats"), ("Assemblée nationale, 105 sièges", "National Assembly, 105 seats"), ("Majorité : 53", "Majority: 53"),
                   NONE, UNI, PR, ("Prime de majorité stable", "Stable-majority bonus"), NC, ("À l'Assemblée", "In the Assembly"),
                   ("Législatives, 7 juin 2026", "Parliamentary, 7 June 2026"), ("Contrat civil 49,9 %", "Civil Contract 49.9%"), ("Présidentielle par le Parlement, 2029", "Presidential by parliament, 2029"), ("Législatives en 2031", "Parliamentary in 2031"),
                   {"h": ("Assemblée nationale", "National Assembly"), "items": [(("Majorité", "Majority"), 64, "#f39c12"), (("Opposition", "Opposition"), 41, "#1f4e9c")]}),
    "azerbaijan": row("Azerbaïdjan", "Azerbaijan", ("Régime présidentiel autoritaire", "Authoritarian presidential regime"), ("Élections non libres selon l'OSCE", "Elections not free according to the OSCE"),
                      ("Ilham Aliyev", "Ilham Aliyev"), ("Président depuis 2003", "President since 2003"), ("Ali Asadov", "Ali Asadov"), ("Premier ministre depuis 2019", "Prime Minister since 2019"),
                      ("Nouvel Azerbaïdjan", "New Azerbaijan"), ("68 sièges sur 125", "68 of 125 seats"), ("Milli Majlis, 125 sièges", "Milli Majlis, 125 seats"), ("Majorité : 63", "Majority: 63"),
                      NONE, UNI, ("Scrutin uninominal", "Single-member seats"), ("Un tour", "One round"), (("Théorique", "Theoretical")), ("Jamais utilisée", "Never used"),
                      ("Présidentielle, 7 février 2024", "Presidential, 7 February 2024"), ("Aliyev 92,1 % (officiel)", "Aliyev 92.1% (official)"), ("Législatives en 2029", "Parliamentary in 2029"), ("Présidentielle en 2031", "Presidential in 2031"),
                      {"h": ("Milli Majlis", "Milli Majlis"), "items": [(("Nouvel Azerbaïdjan", "New Azerbaijan"), 68, "#1f4e9c"), (("Indépendants", "Independents"), 44, "#a7adb8"), (("Petits partis", "Small parties"), 13, "#7a8a99")]}),
}
