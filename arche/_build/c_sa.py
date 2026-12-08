"""Archè · Arabie saoudite. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_ir import ME

D8 = ("8 décembre 2026", "8 December 2026")

SA = {
    "name": ("Arabie saoudite", "Saudi Arabia"),
    "date": D8,
    "region": ME,
    "desc": ("La vie politique saoudienne en clair : la monarchie absolue, le roi Salmane et le prince héritier Mohammed ben Salmane, le Conseil consultatif, la Vision 2030 et les enjeux. Archè, une création Nova Civic.",
             "Saudi politics explained: the absolute monarchy, King Salman and Crown Prince Mohammed bin Salman, the Consultative Council, Vision 2030 and the issues. Archè, a Nova Civic creation."),
    "flag": ["#006c35", "#006c35", "#006c35"],
    "lead": ("L'Arabie saoudite est une monarchie absolue, sans parlement élu ni partis politiques. Le roi Salmane, âgé de 90 ans, règne depuis 2015, mais le pouvoir est exercé au quotidien par son fils, le prince héritier et Premier ministre Mohammed ben Salmane, dit « MBS ». Il mène une vaste transformation économique et sociale, la Vision 2030, tout en réprimant toute contestation.",
             "Saudi Arabia is an absolute monarchy, with no elected parliament and no political parties. King Salman, aged 90, has reigned since 2015, but day-to-day power is exercised by his son, Crown Prince and Prime Minister Mohammed bin Salman, known as \"MBS\". He is driving a sweeping economic and social transformation, Vision 2030, while repressing all dissent."),
    "facts": [
        (("Régime", "System"), ("Monarchie absolue", "Absolute monarchy"), ("Loi fondamentale de 1992", "1992 Basic Law")),
        (("Roi", "King"), ("Salmane ben Abdelaziz Al Saoud", "Salman bin Abdulaziz Al Saud"), ("Depuis janvier 2015", "Since January 2015")),
        (("Prince héritier", "Crown Prince"), ("Mohammed ben Salmane", "Mohammed bin Salman"), ("Prince héritier depuis 2017, Premier ministre depuis 2022", "Crown prince since 2017, prime minister since 2022")),
        (("Conseil consultatif", "Consultative Council"), ("Majlis al-Choura, 150 membres", "Majlis al-Shura, 150 members"), ("Tous nommés par le roi", "All appointed by the king")),
        (("Partis", "Parties"), ("Interdits", "Banned"), ("Aucune élection nationale", "No national elections")),
        (("Religion d'État", "State religion"), ("Islam", "Islam"), ("Le roi est « gardien des deux saintes mosquées »", "The king is \"custodian of the two holy mosques\"")),
        (("Capitale", "Capital"), ("Riyad", "Riyadh"), ("Environ 35 millions d'habitants", "About 35 million people")),
        (("Dans le monde", "In the world"), ("Membre du G20 et de l'OPEP", "Member of the G20 and OPEC"), ("Parmi les premiers exportateurs de pétrole", "One of the largest oil exporters")),
    ],
    "sections": secs("partis"),
    "agenda": {
        "next": [
            {"d": ("2030", "2030"), "h": ("Exposition universelle de Riyad", "Riyadh World Expo"), "p": ("Vitrine de la Vision 2030.", "A showcase for Vision 2030.")},
            {"d": ("2034", "2034"), "h": ("Coupe du monde de football", "Football World Cup"), "p": ("Attribuée au royaume en 2024.", "Awarded to the kingdom in 2024.")},
        ],
        "next_src": [("FIFA", "https://www.fifa.com/")],
        "news": [
            {"d": ("17 novembre 2026", "17 November 2026"), "h": ("Le prince héritier préside le Conseil des ministres", "The crown prince chairs the cabinet"), "p": ("Comme habituellement, c'est Mohammed ben Salmane qui dirige les réunions du gouvernement.", "As usual, Mohammed bin Salman leads government meetings.")},
            {"d": ("Janvier 2026", "January 2026"), "h": ("Examens médicaux du roi", "The king's medical tests"), "p": ("Le roi Salmane, 90 ans, a passé des examens à l'hôpital, selon la cour royale. Sa santé fait l'objet d'une attention constante.", "King Salman, 90, underwent hospital tests, according to the royal court. His health is closely watched.")},
        ],
        "src": [("Al-Monitor, janvier 2026", "https://www.al-monitor.com/"), ("Agence de presse saoudienne", "https://www.spa.gov.sa/")],
    },
    "regime": {
        "intro": ("Le roi concentre tous les pouvoirs ; la succession est réglée au sein de la famille Al Saoud.", "The king holds all powers; succession is settled within the Al Saud family."),
        "cards": [
            {"k": ("Le roi", "The King"), "h": ("Chef de l'État", "Head of state"), "p": ("Il détient les pouvoirs exécutif, législatif et judiciaire, dans le cadre de la loi islamique.", "He holds executive, legislative and judicial powers, within the framework of Islamic law.")},
            {"k": ("Le prince héritier", "The Crown Prince"), "h": ("Premier ministre", "Prime minister"), "p": ("Mohammed ben Salmane dirige le gouvernement et les grandes politiques du pays.", "Mohammed bin Salman runs the government and the country's main policies.")},
            {"k": ("Le Conseil consultatif", "The Consultative Council"), "h": ("150 membres nommés", "150 appointed members"), "p": ("Il examine les projets de loi et donne des avis, sans pouvoir de décision.", "It reviews bills and gives opinions, without decision-making power.")},
            {"k": ("Le Conseil d'allégeance", "The Allegiance Council"), "h": ("Succession", "Succession"), "p": ("Des princes de la famille royale qui valident le choix du prince héritier.", "Princes of the royal family who confirm the choice of crown prince.")},
        ],
        "callout": ("Les seules élections sont municipales : les femmes ont pu y voter et s'y présenter pour la première fois en 2015.", "The only elections are municipal: women were able to vote and stand for the first time in 2015."),
        "src": [("Wikipédia, politique de l'Arabie saoudite", "https://en.wikipedia.org/wiki/Politics_of_Saudi_Arabia")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Roi", "King"), "name": "Salmane ben Abdelaziz",
             "text": ("Fils du fondateur du royaume, ancien gouverneur de Riyad pendant près de cinquante ans.", "A son of the kingdom's founder, governor of Riyadh for almost fifty years."),
             "facts": [(("Sur le trône depuis", "On the throne since"), ("23 janvier 2015", "23 January 2015"))]},
            {"role": ("Prince héritier et Premier ministre", "Crown Prince and Prime Minister"), "name": "Mohammed ben Salmane",
             "text": ("Né en 1985, il a ouvert le pays au divertissement et au tourisme, autorisé les femmes à conduire, et concentré le pouvoir. Les services américains l'ont jugé responsable de l'assassinat du journaliste Jamal Khashoggi en 2018, ce qu'il nie.", "Born in 1985, he opened the country to entertainment and tourism, allowed women to drive and concentrated power. US intelligence found him responsible for the 2018 murder of journalist Jamal Khashoggi, which he denies."),
             "facts": [(("Prince héritier depuis", "Crown prince since"), ("21 juin 2017", "21 June 2017"))]},
        ],
        "table": {"h": ("Les derniers rois", "Recent kings"), "head": [("Nom", "Name"), ("Règne", "Reign")],
                  "rows": [["Fahd", "1982 - 2005"], ["Abdallah", "2005 - 2015"], ["Salmane", ("depuis 2015", "since 2015")]]},
        "src": [("Wikipédia, Mohammed ben Salmane", "https://en.wikipedia.org/wiki/Mohammed_bin_Salman")],
    },
    "parl": {
        "intro": ("Il n'y a pas de parlement élu.", "There is no elected parliament."),
        "chambers": [],
        "cards": [
            {"k": ("Majlis al-Choura", "Majlis al-Shura"), "h": ("150 membres nommés pour 4 ans", "150 members appointed for 4 years"), "p": ("Au moins 20 % de femmes depuis 2013. Il propose et commente les lois, mais le roi décide.", "At least 20% women since 2013. It proposes and comments on laws, but the king decides.")},
        ],
    },
    "elections": {
        "intro": ("Pas d'élection nationale : seuls les conseils municipaux sont en partie élus.", "No national elections: only municipal councils are partly elected."),
        "list": [
            {"k": ("Municipales, décembre 2015", "Municipal, December 2015"), "h": ("Premier vote des femmes", "Women vote for the first time"),
             "p": ("Une vingtaine de femmes sont élues conseillères municipales.", "About twenty women are elected to municipal councils."),
             "src": [("BBC", "https://www.bbc.com/news/world-middle-east-35075702")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La succession", "Succession"), ("Le passage du trône du roi Salmane à son fils est attendu ; il consacrerait une nouvelle génération.", "The throne is expected to pass from King Salman to his son, marking a new generation.")),
            (("La Vision 2030", "Vision 2030"), ("Diversifier l'économie hors du pétrole ; certains mégaprojets comme Neom ont été revus à la baisse.", "Diversifying the economy away from oil; some megaprojects such as Neom have been scaled back.")),
            (("Les droits humains", "Human rights"), ("Répression des opposants, peine de mort très utilisée.", "Repression of critics, heavy use of the death penalty.")),
            (("Les relations avec Israël", "Relations with Israel"), ("Une normalisation reste conditionnée à une perspective d'État palestinien.", "Normalisation remains conditional on a path to a Palestinian state.")),
            (("Le prix du pétrole", "Oil prices"), ("Il détermine le budget de l'État.", "It determines the state budget.")),
        ],
        "src": [("Human Rights Watch", "https://www.hrw.org/middle-east/n-africa/saudi-arabia")],
    },
    "history": [
        ("1932", ("Fondation du royaume par Abdelaziz Ibn Saoud.", "Kingdom founded by Abdulaziz Ibn Saud.")),
        ("1938", ("Découverte du pétrole.", "Oil discovered.")),
        ("1979", ("Prise de la Grande Mosquée de La Mecque.", "Seizure of the Grand Mosque in Mecca.")),
        ("1992", ("Loi fondamentale.", "Basic Law.")),
        ("2015", ("Avènement du roi Salmane ; guerre au Yémen.", "King Salman accedes; war in Yemen.")),
        ("2017", ("MBS prince héritier.", "MBS becomes crown prince.")),
        ("2018", ("Les femmes peuvent conduire ; assassinat de Khashoggi.", "Women allowed to drive; Khashoggi murdered.")),
        ("2023", ("Rétablissement des relations avec l'Iran.", "Relations with Iran restored.")),
    ],
    "lexicon": [
        (("MBS", "MBS"), ("Surnom de Mohammed ben Salmane.", "Nickname of Mohammed bin Salman.")),
        (("Choura", "Shura"), ("Consultation ; nom du conseil consultatif.", "Consultation; the name of the consultative council.")),
        (("Vision 2030", "Vision 2030"), ("Plan de transformation lancé en 2016.", "A transformation plan launched in 2016.")),
    ],
    "sources": [
        (("Agence de presse saoudienne", "Saudi Press Agency"), "https://www.spa.gov.sa/"),
        (("Conseil consultatif", "Shura Council"), "https://www.shura.gov.sa/"),
        (("Vision 2030", "Vision 2030"), "https://www.vision2030.gov.sa/"),
    ],
}
