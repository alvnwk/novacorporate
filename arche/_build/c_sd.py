"""Archè · Soudan. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_dz import NAF

D8 = ("8 décembre 2026", "8 December 2026")

SD = {
    "name": ("Soudan", "Sudan"),
    "date": D8,
    "region": NAF,
    "desc": ("La vie politique soudanaise en clair : la guerre entre l'armée du général al-Burhan et les Forces de soutien rapide, le gouvernement de Kamil Idris, la crise humanitaire, le Darfour et les enjeux. Archè, une création Nova Civic.",
             "Sudanese politics explained: the war between General al-Burhan's army and the Rapid Support Forces, Kamil Idris's government, the humanitarian crisis, Darfur and the issues. Archè, a Nova Civic creation."),
    "flag": ["#d21034", "#ffffff", "#000000"],
    "lead": ("Depuis avril 2023, le Soudan est déchiré par une guerre entre l'armée régulière, dirigée par le général Abdel Fattah al-Burhan, et les Forces de soutien rapide (FSR) du général Mohamed Hamdan Daglo, dit « Hemetti ». Ce conflit a provoqué l'une des pires crises humanitaires du monde. L'armée contrôle Khartoum et l'est du pays ; les FSR dominent le Darfour depuis la prise d'El Fasher en octobre 2025. Le 7 décembre 2026, al-Burhan a de nouveau exclu toute réconciliation.",
             "Since April 2023, Sudan has been torn apart by a war between the regular army, led by General Abdel Fattah al-Burhan, and the Rapid Support Forces (RSF) of General Mohamed Hamdan Dagalo, known as \"Hemedti\". The conflict has caused one of the world's worst humanitarian crises. The army controls Khartoum and the east; the RSF dominate Darfur since taking El Fasher in October 2025. On 7 December 2026, al-Burhan again ruled out any reconciliation."),
    "facts": [
        (("Régime", "System"), ("Pouvoir militaire en guerre", "Military rule at war"), ("Pas de Constitution permanente", "No permanent constitution")),
        (("Chef de l'État", "Head of state"), ("Abdel Fattah al-Burhan", "Abdel Fattah al-Burhan"), ("Président du Conseil de souveraineté", "Chair of the Sovereignty Council")),
        (("Premier ministre", "Prime Minister"), ("Kamil Idris", "Kamil Idris"), ("Depuis mai 2025", "Since May 2025")),
        (("Adversaire", "Opponent"), ("Forces de soutien rapide (FSR)", "Rapid Support Forces (RSF)"), ("Dirigées par Hemetti", "Led by Hemedti")),
        (("Guerre", "War"), ("Depuis le 15 avril 2023", "Since 15 April 2023"), ("Des dizaines de milliers de morts au moins", "At least tens of thousands killed")),
        (("Déplacés", "Displaced"), ("Plus de 10 millions", "Over 10 million"), ("Selon l'ONU", "According to the UN")),
        (("Capitale", "Capital"), ("Khartoum", "Khartoum"), ("Environ 50 millions d'habitants", "About 50 million people")),
        (("Parlement", "Parliament"), ("Aucun", "None"), ("Pas d'élection depuis 2015", "No election since 2015")),
    ],
    "sections": secs("parlement", "partis"),
    "agenda": {
        "next": [
            {"d": ("Non fixée", "Not set"), "h": ("Négociations de paix", "Peace talks"), "p": ("Les médiations internationales, dont celle du « Quad » (États-Unis, Arabie saoudite, Égypte, Émirats), n'ont pas abouti à un cessez-le-feu durable.", "International mediation, including by the \"Quad\" (United States, Saudi Arabia, Egypt, UAE), has not produced a lasting ceasefire."), "hot": True},
        ],
        "next_src": [("Al Jazeera, Soudan", "https://www.aljazeera.com/where/sudan/")],
        "news": [
            {"d": ("7 décembre 2026", "7 December 2026"), "h": ("Al-Burhan exclut la réconciliation", "Al-Burhan rules out reconciliation"), "p": ("Il exige la reddition des FSR et la fin du soutien qu'il attribue aux Émirats arabes unis, qui le nient.", "He demands the RSF's surrender and an end to the support he attributes to the United Arab Emirates, which deny it."), "hot": True},
            {"d": ("Janvier 2026", "January 2026"), "h": ("Le gouvernement revient à Khartoum", "The government returns to Khartoum"), "p": ("Après avoir siégé à Port-Soudan pendant la guerre.", "After sitting in Port Sudan during the war.")},
            {"d": ("Octobre 2025", "October 2025"), "h": ("Chute d'El Fasher", "Fall of El Fasher"), "p": ("Les FSR prennent la dernière grande ville du Darfour tenue par l'armée ; plus de 2 000 civils auraient été tués.", "The RSF take the last major Darfur city held by the army; more than 2,000 civilians were reportedly killed.")},
        ],
        "src": [("Sudan Tribune, décembre 2026", "https://sudantribune.com/"), ("The National", "https://www.thenationalnews.com/")],
    },
    "regime": {
        "intro": ("Un pays coupé en deux.", "A country split in two."),
        "cards": [
            {"k": ("Le Conseil de souveraineté", "The Sovereignty Council"), "h": ("Direction collégiale", "Collective leadership"), "p": ("Créé en 2019 pour la transition, il est dominé par l'armée et présidé par al-Burhan.", "Created in 2019 for the transition, it is dominated by the army and chaired by al-Burhan.")},
            {"k": ("Le gouvernement", "The government"), "h": ("Civil, nommé par l'armée", "Civilian, appointed by the army"), "p": ("Le Premier ministre Kamil Idris, ancien diplomate de l'ONU.", "Prime Minister Kamil Idris, a former UN diplomat.")},
            {"k": ("Les FSR", "The RSF"), "h": ("Pouvoir rival", "Rival power"), "p": ("Elles ont annoncé leur propre gouvernement dans les zones qu'elles contrôlent, non reconnu internationalement.", "They have announced their own government in areas they control, not recognised internationally.")},
        ],
        "callout": ("L'ONU décrit la situation au Soudan comme la plus grande crise de déplacement du monde ; la famine a été déclarée dans plusieurs régions.", "The UN describes Sudan as the world's largest displacement crisis; famine has been declared in several areas."),
        "src": [("OCHA, Soudan", "https://www.unocha.org/sudan")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président du Conseil de souveraineté, chef de l'armée", "Chair of the Sovereignty Council, army chief"), "name": "Abdel Fattah al-Burhan",
             "text": ("Il a renversé avec Hemetti le gouvernement civil en 2021, avant que les deux hommes ne s'affrontent en 2023.", "He and Hemedti overthrew the civilian government in 2021, before the two men turned on each other in 2023."),
             "facts": [(("Au pouvoir depuis", "In power since"), ("Avril 2019", "April 2019"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Kamil Idris",
             "text": ("Ancien directeur général de l'Organisation mondiale de la propriété intellectuelle.", "Former director general of the World Intellectual Property Organization."),
             "facts": [(("En fonction depuis", "In office since"), ("Mai 2025", "May 2025"))]},
            {"role": ("Chef des Forces de soutien rapide", "Rapid Support Forces leader"), "name": "Mohamed Hamdan Daglo (Hemetti)",
             "text": ("Ancien chef de milice au Darfour. Les États-Unis ont qualifié de génocide les violences des FSR contre des communautés du Darfour.", "A former militia leader in Darfur. The United States has described RSF violence against Darfur communities as genocide."),
             "facts": []},
        ],
        "table": {"h": ("Les derniers dirigeants", "Recent leaders"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Omar el-Béchir", "1989 - 2019"], ["Abdel Fattah al-Burhan", ("depuis 2019", "since 2019")]]},
        "src": [("Wikipédia, guerre civile soudanaise", "https://en.wikipedia.org/wiki/Sudanese_civil_war_(2023%E2%80%93present)")],
    },
    "elections": {
        "intro": ("Aucune élection depuis la chute d'Omar el-Béchir.", "No election since Omar al-Bashir's fall."),
        "list": [
            {"k": ("Avril 2015", "April 2015"), "h": ("Dernière élection générale", "Last general election"),
             "p": ("Omar el-Béchir réélu avec plus de 94 %, lors d'un scrutin boycotté par l'opposition.", "Omar al-Bashir re-elected with over 94% in a vote boycotted by the opposition."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2015_Sudanese_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La guerre", "The war"), ("Combats au Kordofan et au Darfour ; aucune issue militaire en vue.", "Fighting in Kordofan and Darfur; no military solution in sight.")),
            (("La famine", "Famine"), ("Des millions de personnes en insécurité alimentaire grave.", "Millions of people facing severe food insecurity.")),
            (("Les crimes de masse", "Mass atrocities"), ("Enquêtes de la Cour pénale internationale au Darfour.", "International Criminal Court investigations in Darfur.")),
            (("Les ingérences étrangères", "Foreign interference"), ("Émirats, Égypte, Turquie, Russie et Iran sont accusés de soutenir l'un ou l'autre camp.", "The UAE, Egypt, Turkey, Russia and Iran are accused of backing one side or the other.")),
            (("La partition", "Partition"), ("Le risque d'une division durable du pays.", "The risk of a lasting division of the country.")),
        ],
        "src": [("ICG, Soudan", "https://www.crisisgroup.org/africa/horn-africa/sudan")],
    },
    "history": [
        ("1956", ("Indépendance.", "Independence.")),
        ("1989", ("Coup d'État d'Omar el-Béchir.", "Omar al-Bashir's coup.")),
        ("2003", ("Guerre du Darfour.", "Darfur war.")),
        ("2011", ("Indépendance du Soudan du Sud.", "South Sudan becomes independent.")),
        ("2019", ("Révolution et chute d'el-Béchir.", "Revolution and al-Bashir's fall.")),
        ("2021", ("Coup d'État militaire.", "Military coup.")),
        ("2023", ("Début de la guerre entre l'armée et les FSR.", "War between the army and RSF begins.")),
        ("2025", ("L'armée reprend Khartoum ; les FSR prennent El Fasher.", "Army retakes Khartoum; RSF take El Fasher.")),
    ],
    "lexicon": [
        (("FSR", "RSF"), ("Forces de soutien rapide, issues des milices janjawids.", "Rapid Support Forces, born of the Janjaweed militias.")),
        (("SAF", "SAF"), ("Forces armées soudanaises, l'armée régulière.", "Sudanese Armed Forces, the regular army.")),
        (("Janjawids", "Janjaweed"), ("Milices responsables des massacres au Darfour dans les années 2000.", "Militias responsible for massacres in Darfur in the 2000s.")),
    ],
    "sources": [
        (("OCHA, Soudan", "OCHA, Sudan"), "https://www.unocha.org/sudan"),
        (("Sudan Tribune", "Sudan Tribune"), "https://sudantribune.com/"),
        (("International Crisis Group", "International Crisis Group"), "https://www.crisisgroup.org/africa/horn-africa/sudan"),
    ],
}
