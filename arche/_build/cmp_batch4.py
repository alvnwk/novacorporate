"""Compare-table rows, batch 4 (6 December 2026)."""


def row(fr, en, regime, rsub, state, ssub, gov, gsub, coal, csub, lower, lsub, upper, usub, system, ysub, fall, fsub, last, tsub, nxt, nsub, stack):
    p = lambda a, b: (a, b)
    return {"name": (fr, en), "regime": [regime, rsub], "state": [state, ssub], "gov": [gov, gsub], "coalition": [coal, csub],
            "lower": [lower, lsub], "upper": [upper, usub], "system": [system, ysub], "fall": [fall, fsub], "last": [last, tsub], "next": [nxt, nsub], "stack": stack}


NONE = ("Aucune", "None")
UNI = ("Parlement monocaméral", "Unicameral parliament")
NC = ("Motion de défiance", "No-confidence motion")

SEMI = ("République semi-présidentielle", "Semi-presidential republic")
PARL = ("République parlementaire", "Parliamentary republic")
PR = ("Proportionnelle", "Proportional representation")

CMP4 = {
    "iceland": row("Islande", "Iceland", PARL, ("Constitution de 1944", "1944 Constitution"),
                   ("Halla Tómasdóttir", "Halla Tómasdóttir"), ("Présidente depuis 2024", "President since 2024"), ("Kristrún Frostadóttir", "Kristrún Frostadóttir"), ("Première ministre depuis 2024", "Prime Minister since 2024"),
                   ("Sociaux-démocrates, Viðreisn, Parti du peuple", "Social Democrats, Viðreisn, People's Party"), ("34 sièges sur 63", "34 of 63 seats"), ("Althing, 63 sièges", "Althing, 63 seats"), ("Majorité : 32", "Majority: 32"),
                   NONE, UNI, PR, ("Seuil de 5 %", "5% threshold"), NC, ("À l'Althing", "In the Althing"),
                   ("Législatives, 30 novembre 2024", "General, 30 November 2024"), ("Sociaux-démocrates 20,8 %", "Social Democrats 20.8%"), ("Présidentielle, juin 2028", "Presidential, June 2028"), ("Législatives d'ici novembre 2028", "General by November 2028"),
                   {"h": ("Althing", "Althing"), "items": [(("Coalition", "Coalition"), 34, "#e4002b"), (("Soutiens", "Supporters"), 2, "#a7adb8"), (("Opposition", "Opposition"), 27, "#00adef")]}),
    "ukraine": row("Ukraine", "Ukraine", SEMI, ("Sous loi martiale depuis 2022", "Under martial law since 2022"),
                   ("Volodymyr Zelensky", "Volodymyr Zelenskyy"), ("Président depuis 2019", "President since 2019"), ("Serhiy Koretsky", "Serhii Koretskyi"), ("Premier ministre depuis juillet 2026", "Prime Minister since July 2026"),
                   ("Serviteur du peuple et groupes alliés", "Servant of the People and allied groups"), ("Serviteur du peuple : 229 sièges", "Servant of the People: 229 seats"), ("Verkhovna Rada, 450 sièges", "Verkhovna Rada, 450 seats"), ("Majorité : 226", "Majority: 226"),
                   NONE, UNI, PR, ("Seuil de 5 %", "5% threshold"), NC, ("À la Rada", "In the Rada"),
                   ("Législatives, 21 juillet 2019", "Parliamentary, 21 July 2019"), ("Serviteur du peuple 43,2 %", "Servant of the People 43.2%"), ("Après la loi martiale", "After martial law"), ("Pas de date fixée", "No date set"),
                   {"h": ("Verkhovna Rada", "Verkhovna Rada"), "items": [(("Serviteur du peuple", "Servant of the People"), 229, "#2e7d32"), (("Autres groupes", "Other groups"), 164, "#7a8a99"), (("Vacants", "Vacant"), 57, "#e2ddd2")]}),
    "moldova": row("Moldavie", "Moldova", PARL, ("Constitution de 1994", "1994 Constitution"),
                   ("Maia Sandu", "Maia Sandu"), ("Présidente depuis 2020", "President since 2020"), ("Vasile Tofan", "Vasile Tofan"), ("Premier ministre depuis juillet 2026", "Prime Minister since July 2026"),
                   ("PAS seul", "PAS alone"), ("55 sièges sur 101", "55 of 101 seats"), ("Parlement, 101 sièges", "Parliament, 101 seats"), ("Majorité : 51", "Majority: 51"),
                   NONE, UNI, PR, ("Seuil de 5 %", "5% threshold"), NC, ("Au Parlement", "In parliament"),
                   ("Législatives, 28 septembre 2025", "Parliamentary, 28 September 2025"), ("PAS 50,2 %", "PAS 50.2%"), ("Présidentielle en 2028", "Presidential in 2028"), ("Législatives d'ici 2029", "Parliamentary by 2029"),
                   {"h": ("Parlement", "Parliament"), "items": [("PAS", 55, "#ffd200"), (("Opposition", "Opposition"), 46, "#c8102e")]}),
    "belarus": row("Biélorussie", "Belarus", ("Régime présidentiel autoritaire", "Authoritarian presidential regime"), ("Élections non reconnues", "Elections not recognised"),
                   ("Alexandre Loukachenko", "Alexander Lukashenko"), ("Au pouvoir depuis 1994", "In power since 1994"), ("Alexandre Tourtchine", "Alexander Turchin"), ("Premier ministre depuis 2025", "Prime Minister since 2025"),
                   ("Pas d'opposition au Parlement", "No opposition in parliament"), ("Tous les élus soutiennent le président", "All members back the president"), ("Chambre des représentants, 110 sièges", "House of Representatives, 110 seats"), ("Majorité : 56", "Majority: 56"),
                   ("Conseil de la République", "Council of the Republic"), ("64 membres", "64 members"), ("Scrutin uninominal", "Single-member seats"), ("Un tour", "One round"), (("Théorique", "Theoretical")), ("Jamais utilisée", "Never used"),
                   ("Présidentielle, 26 janvier 2025", "Presidential, 26 January 2025"), ("Loukachenko 86,8 % (officiel)", "Lukashenko 86.8% (official)"), ("Législatives en 2029", "Parliamentary in 2029"), ("Présidentielle en 2030", "Presidential in 2030"),
                   {"h": ("Chambre des représentants", "House of Representatives"), "items": [(("Belaïa Rous", "Belaya Rus"), 51, "#c8313e"), (("Autres partis loyalistes", "Other loyalist parties"), 19, "#e67e22"), (("Sans étiquette", "Independents"), 40, "#a7adb8")]}),
    "serbia": row("Serbie", "Serbia", PARL, ("Constitution de 2006", "2006 Constitution"),
                  ("Aleksandar Čupić (intérim)", "Aleksandar Čupić (acting)"), ("Depuis novembre 2026", "Since November 2026"), ("Đuro Macut (affaires courantes)", "Đuro Macut (caretaker)"), ("Gouvernement en formation", "Government being formed"),
                  ("Liste étudiante (en formation)", "Student List (being formed)"), ("140 sièges sur 250", "140 of 250 seats"), ("Assemblée nationale, 250 sièges", "National Assembly, 250 seats"), ("Majorité : 126", "Majority: 126"),
                  NONE, UNI, PR, ("Seuil de 3 %", "3% threshold"), NC, ("À l'Assemblée", "In the Assembly"),
                  ("Législatives, 25 octobre 2026", "Parliamentary, 25 October 2026"), ("Liste étudiante 53,7 %", "Student List 53.7%"), ("Présidentielle, 27 décembre 2026", "Presidential, 27 December 2026"), ("Second tour en janvier si besoin", "Run-off in January if needed"),
                  {"h": ("Assemblée nationale", "National Assembly"), "items": [(("Liste étudiante", "Student List"), 140, "#d35400"), (("Bloc SNS", "SNS bloc"), 102, "#1f4e9c"), (("Minorités et autres", "Minorities and others"), 8, "#7a8a99")]}),
    "bosnia": row("Bosnie-Herzégovine", "Bosnia and Herzegovina", ("République fédérale", "Federal republic"), ("Accords de Dayton, 1995", "Dayton Agreement, 1995"),
                  ("Présidence à trois membres", "Three-member presidency"), ("Bećirović, Cvijanović, Filipović", "Bećirović, Cvijanović, Filipović"), ("Borjana Krišto", "Borjana Krišto"), ("En fonction jusqu'au nouveau gouvernement", "In office until a new government"),
                  ("En négociation", "Under negotiation"), ("Après les élections d'octobre 2026", "After the October 2026 election"), ("Chambre des représentants, 42 sièges", "House of Representatives, 42 seats"), ("Majorité : 22", "Majority: 22"),
                  ("Chambre des peuples", "House of Peoples"), ("15 membres, 5 par peuple", "15 members, 5 per people"), PR, ("Par entité, seuil de 3 %", "By entity, 3% threshold"), NC, ("À l'Assemblée parlementaire", "In the Parliamentary Assembly"),
                  ("Générales, 4 octobre 2026", "General, 4 October 2026"), ("SDA 19,7 %", "SDA 19.7%"), ("Municipales en 2028", "Municipal in 2028"), ("Générales en 2030", "General in 2030"),
                  {"h": ("Chambre des représentants", "House of Representatives"), "items": [(("Partis bosniaques et civiques", "Bosniak and civic parties"), 21, "#2e8b57"), (("Partis serbes", "Serb parties"), 10, "#1a5276"), (("Partis croates", "Croat parties"), 4, "#1f3d7a"), (("Autres", "Others"), 7, "#a7adb8")]}),
    "montenegro": row("Monténégro", "Montenegro", PARL, ("Constitution de 2007", "2007 Constitution"),
                      ("Jakov Milatović", "Jakov Milatović"), ("Président depuis 2023", "President since 2023"), ("Milojko Spajić", "Milojko Spajić"), ("Premier ministre depuis 2023", "Prime Minister since 2023"),
                      ("PES, ZBCG, Démocrates, Parti bosniaque", "PES, ZBCG, Democrats, Bosniak Party"), ("46 sièges sur 81", "46 of 81 seats"), ("Parlement, 81 sièges", "Parliament, 81 seats"), ("Majorité : 41", "Majority: 41"),
                      NONE, UNI, PR, ("Seuil de 3 %", "3% threshold"), NC, ("Au Parlement", "In parliament"),
                      ("Législatives, 11 juin 2023", "Parliamentary, 11 June 2023"), ("Europe maintenant ! 25,5 %", "Europe Now! 25.5%"), ("Législatives d'ici juin 2027", "Parliamentary by June 2027"), ("Présidentielle en 2028", "Presidential in 2028"),
                      {"h": ("Parlement", "Parliament"), "items": [(("Coalition", "Coalition"), 46, "#f4a300"), (("Soutiens", "Supporters"), 5, "#a7adb8"), (("Opposition", "Opposition"), 30, "#e74c3c")]}),
    "north-macedonia": row("Macédoine du Nord", "North Macedonia", PARL, ("Constitution de 1991", "1991 Constitution"),
                           ("Gordana Siljanovska-Davkova", "Gordana Siljanovska-Davkova"), ("Présidente depuis 2024", "President since 2024"), ("Hristijan Mickoski", "Hristijan Mickoski"), ("Premier ministre depuis 2024", "Prime Minister since 2024"),
                           ("VMRO-DPMNE, VLEN, ZNAM", "VMRO-DPMNE, VLEN, ZNAM"), ("74 sièges sur 120", "74 of 120 seats"), ("Assemblée, 120 sièges", "Assembly, 120 seats"), ("Majorité : 61", "Majority: 61"),
                           NONE, UNI, PR, ("Six circonscriptions", "Six constituencies"), NC, ("À l'Assemblée", "In the Assembly"),
                           ("Législatives, 8 mai 2024", "Parliamentary, 8 May 2024"), ("Ta Macédoine 44,6 %", "Your Macedonia 44.6%"), ("Législatives en 2028", "Parliamentary in 2028"), ("Présidentielle en 2029", "Presidential in 2029"),
                           {"h": ("Assemblée", "Assembly"), "items": [(("Coalition", "Coalition"), 74, "#c8102e"), (("Opposition", "Opposition"), 45, "#1a5276"), (("Vacant", "Vacant"), 1, "#e2ddd2")]}),
    "albania": row("Albanie", "Albania", PARL, ("Constitution de 1998", "1998 Constitution"),
                   ("Bajram Begaj", "Bajram Begaj"), ("Président depuis 2022", "President since 2022"), ("Edi Rama", "Edi Rama"), ("Premier ministre depuis 2013", "Prime Minister since 2013"),
                   ("Parti socialiste seul", "Socialist Party alone"), ("81 sièges sur 140", "81 of 140 seats"), ("Kuvendi, 140 sièges", "Kuvendi, 140 seats"), ("Majorité : 71", "Majority: 71"),
                   NONE, UNI, PR, ("12 circonscriptions", "12 constituencies"), NC, ("Au Kuvendi", "In the Kuvendi"),
                   ("Législatives, 11 mai 2025", "Parliamentary, 11 May 2025"), ("Parti socialiste 53,3 %", "Socialist Party 53.3%"), ("Présidentielle par le Parlement, 2027", "Presidential by parliament, 2027"), ("Législatives d'ici 2029", "Parliamentary by 2029"),
                   {"h": ("Kuvendi", "Kuvendi"), "items": [("PS", 81, "#e3001b"), (("Soutiens", "Supporters"), 3, "#f08080"), (("Opposition", "Opposition"), 56, "#1f4e9c")]}),
    "kosovo": row("Kosovo", "Kosovo", PARL, ("Constitution de 2008", "2008 Constitution"),
                  ("Justina Shiroka Pula", "Justina Shiroka Pula"), ("Présidente depuis octobre 2026", "President since October 2026"), ("Albin Kurti", "Albin Kurti"), ("Premier ministre depuis 2021", "Prime Minister since 2021"),
                  ("Vetëvendosje et minorités", "Vetëvendosje and minorities"), ("62 sièges sur 120", "62 of 120 seats"), ("Assemblée, 120 sièges", "Assembly, 120 seats"), ("Majorité : 61", "Majority: 61"),
                  NONE, UNI, PR, ("20 sièges réservés aux minorités", "20 seats reserved for minorities"), NC, ("À l'Assemblée", "In the Assembly"),
                  ("Législatives, 7 juin 2026", "Parliamentary, 7 June 2026"), ("Vetëvendosje 47,1 %", "Vetëvendosje 47.1%"), ("Municipales en 2029", "Municipal in 2029"), ("Législatives d'ici 2030", "Parliamentary by 2030"),
                  {"h": ("Assemblée", "Assembly"), "items": [(("Gouvernement", "Government"), 62, "#d7262b"), (("Opposition", "Opposition"), 58, "#1f3d7a")]}),
}
