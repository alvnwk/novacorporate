"""Archè · Brunei. Vérifié le 7 décembre 2026."""
from common import ISSUES_I, SECTIONS

D7 = ("7 décembre 2026", "7 December 2026")
SEA = ("Asie du Sud-Est", "Southeast Asia")

BN = {
    "name": ("Brunei", "Brunei"),
    "date": D7,
    "region": SEA,
    "desc": ("La vie politique du Brunei en clair : le sultan Hassanal Bolkiah, monarque absolu depuis 1967, le remaniement de juin 2026, le Conseil législatif nommé, l'idéologie de la « monarchie islamique malaise », la succession et les enjeux. Archè, une création Nova Civic.",
             "Brunei's politics explained: Sultan Hassanal Bolkiah, absolute monarch since 1967, the June 2026 reshuffle, the appointed Legislative Council, the ideology of \"Malay Islamic Monarchy\", the succession and the issues. Archè, a Nova Civic creation."),
    "flag": ["#f7e017", "#ffffff", "#000000", "#f7e017"],
    "lead": ("Le Brunei, petit État pétrolier du nord de Bornéo, est l'une des dernières monarchies absolues du monde. Le sultan Hassanal Bolkiah règne depuis 1967 et cumule les fonctions de Premier ministre, de ministre de la Défense et de ministre des Finances. Il n'y a ni partis au pouvoir ni élections nationales : le Conseil législatif est nommé. En juin 2026, à 79 ans, le sultan a fait entrer deux de ses fils au gouvernement, un signe lu comme une préparation de sa succession.",
             "Brunei, a small oil state in northern Borneo, is one of the world's last absolute monarchies. Sultan Hassanal Bolkiah has reigned since 1967 and is also Prime Minister, Defence Minister and Finance Minister. There are no ruling parties and no national elections: the Legislative Council is appointed. In June 2026, at 79, the sultan brought two of his sons into the government, a move seen as preparing his succession."),
    "facts": [
        (("Régime", "System"), ("Monarchie absolue", "Absolute monarchy"), ("Sultanat ; constitution de 1959", "Sultanate; 1959 constitution")),
        (("Sultan", "Sultan"), ("Hassanal Bolkiah", "Hassanal Bolkiah"), ("Sur le trône depuis le 5 octobre 1967", "On the throne since 5 October 1967")),
        (("Premier ministre", "Prime Minister"), ("Le sultan lui-même", "The sultan himself"), ("Également ministre de la Défense et des Finances", "Also Defence and Finance Minister")),
        (("Héritier", "Heir"), ("Prince héritier Al-Muhtadee Billah", "Crown Prince Al-Muhtadee Billah"), ("Fils aîné du sultan", "The sultan's eldest son")),
        (("Parlement", "Parliament"), ("Conseil législatif, membres nommés", "Legislative Council, appointed members"), ("Rôle consultatif", "Advisory role")),
        (("Élections", "Elections"), ("Aucune au niveau national", "None at national level"), ("Les seules ont eu lieu en 1962", "The only ones were held in 1962")),
        (("Capitale", "Capital"), ("Bandar Seri Begawan", "Bandar Seri Begawan"), ("Environ 460 000 habitants dans le pays", "About 460,000 people in the country")),
        (("Dans le monde", "In the world"), ("Membre de l'ASEAN", "Member of ASEAN"), ("Et du Commonwealth", "And of the Commonwealth")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("Mars 2027", "March 2027"), "h": ("Session annuelle du Conseil législatif", "Annual Legislative Council session"), "p": ("Habituellement ouverte en mars par le sultan, elle examine le budget de l'année suivante.", "Usually opened in March by the sultan, it reviews the next year's budget.")},
            {"d": ("Juin 2030", "June 2030"), "h": ("Fin des nominations ministérielles", "End of ministerial appointments"), "p": ("Les ministres nommés en juin 2026 le sont pour quatre ans.", "The ministers appointed in June 2026 serve four-year terms.")},
        ],
        "next_src": [("The Star, mars 2026", "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/03/12/brunei-sultan-calls-for-strategic-action-stronger-resilience-at-legislative-council-opening"), ("The Scoop, juin 2026", "https://thescoop.co/2026/06/04/sultan-announces-new-cabinet-full-list-of-appointees/")],
        "news": [
            {"d": ("Août 2026", "August 2026"), "h": ("Seconde réunion du Conseil législatif", "Second Legislative Council sitting"), "p": ("Le président du Conseil, Abdul Rahman Taib, souligne l'importance de la concertation (musyawarah) dans la prise de décision.", "Council Speaker Abdul Rahman Taib stresses the importance of consultation (musyawarah) in decision-making.")},
            {"d": ("4 juin 2026", "4 June 2026"), "h": ("Grand remaniement", "Major reshuffle"), "p": ("Le sultan nomme le prince Abdul Mateen aux Affaires étrangères et le prince Abdul Malik ministre au cabinet du Premier ministre. Trois postes de ministres coordinateurs sont créés et trois femmes deviennent vice-ministres.", "The sultan appoints Prince Abdul Mateen as foreign minister and Prince Abdul Malik as minister at the Prime Minister's Office. Three coordinating minister posts are created and three women become deputy ministers."), "hot": True},
            {"d": ("12 mars 2026", "12 March 2026"), "h": ("Ouverture de la 22e session du Conseil législatif", "22nd Legislative Council session opens"), "p": ("Le sultan appelle à une action stratégique et à une plus grande résilience de l'économie.", "The sultan calls for strategic action and a more resilient economy.")},
            {"d": ("Janvier 2026", "January 2026"), "h": ("Opération du sultan", "The sultan's surgery"), "p": ("Le sultan subit une prothèse du genou ; ses apparitions publiques se raréfient.", "The sultan undergoes knee replacement surgery; his public appearances become rarer.")},
        ],
        "src": [("Rappler, juin 2026", "https://www.rappler.com/world/asia-pacific/brunei-sultan-announces-cabinet-shake-up-appoints-sons-ministers/"), ("The Scoop, juin 2026", "https://thescoop.co/2026/06/04/sultan-announces-new-cabinet-full-list-of-appointees/"),
                ("The Star, août 2026", "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/08/12/brunei-legislative-council-speaker-highlights-importance-of-musyawarah-in-decision-making"),
                ("The Star, mars 2026", "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/03/12/brunei-sultan-calls-for-strategic-action-stronger-resilience-at-legislative-council-opening")],
    },
    "regime": {
        "intro": ("La Constitution de 1959 donne l'autorité exécutive suprême au sultan. L'état d'urgence proclamé en 1962 lui permet de gouverner par décret.", "The 1959 constitution gives supreme executive authority to the sultan. The state of emergency declared in 1962 allows him to rule by decree."),
        "cards": [
            {"k": ("Le sultan", "The Sultan"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Il est aussi chef de la religion musulmane dans le pays et commandant des forces armées.", "He is also head of the Islamic faith in the country and commander of the armed forces.")},
            {"k": ("Le Conseil des ministres", "The Council of Cabinet Ministers"), "h": ("Nommé par le sultan", "Appointed by the sultan"), "p": ("Ses membres sont nommés pour quatre ans ; plusieurs membres de la famille royale y siègent.", "Its members are appointed for four years; several members of the royal family sit in it.")},
            {"k": ("Le Conseil législatif", "The Legislative Council"), "h": ("Membres nommés", "Appointed members"), "p": ("Il débat du budget et des lois, sans pouvoir s'opposer au sultan.", "It debates the budget and laws, but cannot overrule the sultan.")},
            {"k": ("Les conseils religieux et de succession", "The religious and succession councils"), "h": ("Consultatifs", "Advisory"), "p": ("Ils conseillent le sultan sur l'islam et sur l'ordre de succession au trône.", "They advise the sultan on Islam and on the order of succession to the throne.")},
        ],
        "callout": ("Le Conseil législatif avait été suspendu de 1984 à 2004.", "The Legislative Council was suspended from 1984 to 2004."),
        "src": [("Wikipédia, Conseil législatif", "https://en.wikipedia.org/wiki/Legislative_Council_of_Brunei"), ("Wikipédia, Conseil des ministres", "https://en.wikipedia.org/wiki/Council_of_Cabinet_Ministers")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 7 décembre 2026.", "The main offices on 7 December 2026."),
        "people": [
            {"role": ("Sultan et Premier ministre", "Sultan and Prime Minister"), "name": "Hassanal Bolkiah",
             "text": ("29e sultan, né en 1946. Il a conduit le pays à l'indépendance en 1984 et règne depuis près de soixante ans.", "The 29th sultan, born in 1946. He led the country to independence in 1984 and has reigned for almost sixty years."),
             "facts": [(("Sur le trône depuis", "On the throne since"), ("5 octobre 1967", "5 October 1967"))]},
            {"role": ("Prince héritier", "Crown Prince"), "name": "Al-Muhtadee Billah",
             "text": ("Fils aîné du sultan, désigné héritier en 1998.", "The sultan's eldest son, named heir in 1998."),
             "facts": []},
            {"role": ("Ministre des Affaires étrangères", "Foreign Minister"), "name": ("Prince Abdul Mateen", "Prince Abdul Mateen"),
             "text": ("Fils du sultan, nommé lors du remaniement de juin 2026.", "A son of the sultan, appointed in the June 2026 reshuffle."),
             "facts": [(("En fonction depuis", "In office since"), ("4 juin 2026", "4 June 2026"))]},
            {"role": ("Président du Conseil législatif", "Speaker of the Legislative Council"), "name": "Abdul Rahman Taib",
             "text": ("Nommé par le sultan.", "Appointed by the sultan."),
             "facts": [(("En fonction depuis", "In office since"), ("2015", "2015"))]},
        ],
        "table": {"h": ("Les derniers sultans", "Recent sultans"), "head": [("Nom", "Name"), ("Règne", "Reign"), ("Fin", "End")],
                  "rows": [["Omar Ali Saifuddien III", "1950 - 1967", ("Abdication en faveur de son fils", "Abdicated in favour of his son")], ["Hassanal Bolkiah", ("depuis 1967", "since 1967"), "—"]]},
        "src": [("Rappler, juin 2026", "https://www.rappler.com/world/asia-pacific/brunei-sultan-announces-cabinet-shake-up-appoints-sons-ministers/"), ("Wikipédia, président du Conseil législatif", "https://en.wikipedia.org/wiki/Speaker_of_the_Legislative_Council_of_Brunei")],
    },
    "parl": {
        "intro": ("Une assemblée nommée, sans élus ni groupes politiques.", "An appointed assembly, with no elected members and no political groups."),
        "chambers": [],
        "cards": [
            {"k": ("Conseil législatif", "Legislative Council"), "h": ("Une trentaine de membres", "About thirty members"), "p": ("Ministres membres de droit et personnalités nommées par le sultan, dont des représentants des districts.", "Ministers sitting by right and figures appointed by the sultan, including district representatives.")},
            {"k": ("Session", "Session"), "h": ("Une par an", "One a year"), "p": ("Ouverte en mars, elle est consacrée surtout au budget.", "Opened in March, it is mainly devoted to the budget.")},
        ],
    },
    "parties": {
        "intro": ("Quelques partis sont autorisés, mais aucun ne participe au pouvoir et aucune élection ne permet de les départager.", "A few parties are allowed, but none takes part in power and no election puts them to the test."),
        "list": [
            (("Parti du développement national", "National Development Party"), "NDP", ("Loyaliste", "Loyalist"), ("Seul parti encore enregistré, il soutient la monarchie.", "The only party still registered; it supports the monarchy.")),
            (("Parti Rakyat Brunei", "Brunei People's Party"), "PRB", ("Interdit", "Banned"), ("Vainqueur des élections de 1962, interdit après la révolte de décembre 1962.", "Winner of the 1962 elections, banned after the December 1962 revolt.")),
        ],
        "src": [("Wikipédia, Brunei", "https://en.wikipedia.org/wiki/Politics_of_Brunei")],
    },
    "elections": {
        "intro": ("Le pays n'a connu qu'une élection, il y a plus de soixante ans.", "The country has held only one election, more than sixty years ago."),
        "list": [
            {"k": ("Élections au Conseil législatif, 1962", "Legislative Council election, 1962"), "h": ("Victoire du Parti Rakyat Brunei", "Brunei People's Party wins"),
             "p": ("Le parti remporte les sièges élus, mais la révolte qu'il lance en décembre 1962 contre l'entrée dans la Malaisie est écrasée avec l'aide britannique ; l'état d'urgence est proclamé.", "The party wins the elected seats, but the revolt it launches in December 1962 against joining Malaysia is crushed with British help; a state of emergency is declared."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/1962_Bruneian_legislative_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La succession", "The succession"), ("Le sultan a 80 ans ; l'entrée de ses fils au gouvernement prépare la relève.", "The sultan is 80; his sons' entry into government prepares the handover.")),
            (("La diversification économique", "Economic diversification"), ("Le pétrole et le gaz fournissent l'essentiel des exportations ; le plan « Wawasan Brunei 2035 » veut réduire cette dépendance.", "Oil and gas provide most exports; the \"Wawasan Brunei 2035\" plan aims to reduce this dependence.")),
            (("Le code pénal islamique", "The Islamic penal code"), ("Entré pleinement en vigueur en 2019, il prévoit des peines sévères ; le sultan a étendu le moratoire sur la peine de mort.", "Fully in force since 2019, it provides harsh penalties; the sultan extended the moratorium on the death penalty.")),
            (("L'emploi des jeunes", "Youth jobs"), ("Le secteur public reste le principal employeur.", "The public sector remains the main employer.")),
            (("La mer de Chine méridionale", "The South China Sea"), ("Le Brunei y revendique une zone maritime qui chevauche celle de la Chine.", "Brunei claims a maritime zone there that overlaps with China's.")),
        ],
        "src": [("Rappler, juin 2026", "https://www.rappler.com/world/asia-pacific/brunei-sultan-announces-cabinet-shake-up-appoints-sons-ministers/"), ("Wikipédia, Brunei en 2026", "https://en.wikipedia.org/wiki/2026_in_Brunei")],
    },
    "history": [
        ("XVe siècle", ("Âge d'or du sultanat, qui domine Bornéo.", "Golden age of the sultanate, which dominates Borneo.")),
        ("1888", ("Protectorat britannique.", "British protectorate.")),
        ("1929", ("Découverte du pétrole à Seria.", "Oil discovered at Seria.")),
        ("1959", ("Première Constitution.", "First constitution.")),
        ("1962", ("Élections, révolte et état d'urgence.", "Elections, revolt and state of emergency.")),
        ("1963", ("Le Brunei refuse d'entrer dans la Malaisie.", "Brunei declines to join Malaysia.")),
        ("1967", ("Hassanal Bolkiah devient sultan.", "Hassanal Bolkiah becomes sultan.")),
        ("1984", ("Indépendance le 1er janvier ; adhésion à l'ASEAN.", "Independence on 1 January; joins ASEAN.")),
        ("2019", ("Code pénal islamique pleinement en vigueur.", "Islamic penal code fully in force.")),
    ],
    "lexicon": [
        (("MIB", "MIB"), ("Melayu Islam Beraja, « monarchie islamique malaise », idéologie officielle de l'État.", "Melayu Islam Beraja, \"Malay Islamic Monarchy\", the state's official ideology.")),
        (("Majlis Mesyuarat Negara", "Majlis Mesyuarat Negara"), ("Nom malais du Conseil législatif.", "Malay name of the Legislative Council.")),
        (("Istana Nurul Iman", "Istana Nurul Iman"), ("Palais du sultan, siège du gouvernement.", "The sultan's palace, seat of government.")),
        (("Musyawarah", "Musyawarah"), ("Concertation, principe de décision mis en avant par le pouvoir.", "Consultation, a decision-making principle stressed by the authorities.")),
    ],
    "sources": [
        (("Cabinet du Premier ministre", "Prime Minister's Office"), "https://www.pmo.gov.bn/"),
        (("Borneo Bulletin", "Borneo Bulletin"), "https://borneobulletin.com.bn/"),
        (("Wikipédia : politique du Brunei", "Wikipedia: politics of Brunei"), "https://en.wikipedia.org/wiki/Politics_of_Brunei"),
    ],
}
