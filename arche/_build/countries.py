"""Archè : contenu commun (pays publiés, comparaison, accueil). Vérifié le 5 décembre 2026."""
from c_de import DE
from c_uk import UK
from c_es import ES
from c_it import IT
from c_eu import EU
from c_fr import FRANCE_EN
from c_us import US
from c_il import IL
from c_ru import RU
from c_nl import NL
from c_be import BE
from c_pl import PL
from c_pt import PT
from c_se import SE
from c_at import AT
from c_gr import GR
from cmp_batch1 import CMP1
from c_dk import DK
from c_fi import FI
from c_ie import IE
from c_cz import CZ
from c_hu import HU
from c_ro import RO
from c_ch import CH
from c_no import NO
from cmp_batch2 import CMP2
from c_bg import BG
from c_hr import HR
from c_cy import CY
from c_ee import EE
from c_lv import LV
from c_lt import LT
from c_lu import LU
from c_mt import MT
from c_sk import SK
from c_si import SI
from cmp_batch3 import CMP3
from c_is import IS
from c_ua import UA
from c_md import MD
from c_by import BY
from c_rs import RS
from c_ba import BA
from c_me import ME
from c_mk import MK
from c_al import AL
from c_xk import XK
from cmp_batch4 import CMP4
from c_ad import AD
from c_mc import MC
from c_sm import SM
from c_li import LI
from c_va import VA
from c_tr import TR
from c_ge import GE
from c_am import AM
from c_az import AZ
from cmp_batch5 import CMP5
from c_un import UN
from c_nato import NATO
from c_coe import COE
from c_osce import OSCE
from c_icc import ICC
from c_g7 import G7
from c_g20 import G20
from c_imf import IMF
from c_wb import WB
from c_wto import WTO
from c_oecd import OECD
from c_cn import CN
from c_jp import JP
from c_ca import CA
from c_mx import MX
from c_dz import DZ
from c_ma import MA
from c_mg import MG
from c_ir import IR
from c_iq import IQ
from c_lb import LB
from c_sn import SN
from c_cg import CG
from c_cd import CD
from c_bf import BF
from c_au import AU
from c_bn import BN
from c_in import IN as C_IN
from c_br import BR as C_BR
from c_sa import SA as C_SA
from c_za import ZA as C_ZA
from c_kr import KR as C_KR
from c_ar import AR as C_AR
from c_id import ID as C_ID
from c_sy import SY as C_SY
from c_ps import PS as C_PS
from c_sd import SD as C_SD
from c_ve import VE as C_VE
from c_ml import ML as C_ML
from c_ne import NE as C_NE
from c_euinst import EUCO, CONSEIL, COMMISSION, PARLEMENT
from c_about import ABOUT

DATE = ("5 décembre 2026", "5 December 2026")

SLUGS = {
    "germany": ("allemagne", "germany"),
    "uk": ("royaume-uni", "united-kingdom"),
    "spain": ("espagne", "spain"),
    "italy": ("italie", "italy"),
    "eu": ("union-europeenne", "european-union"),
    "usa": ("etats-unis", "united-states"),
    "israel": ("israel", "israel"),
    "russia": ("russie", "russia"),
    "netherlands": ("pays-bas", "netherlands"),
    "belgium": ("belgique", "belgium"),
    "poland": ("pologne", "poland"),
    "portugal": ("portugal", "portugal"),
    "sweden": ("suede", "sweden"),
    "austria": ("autriche", "austria"),
    "greece": ("grece", "greece"),
    "denmark": ("danemark", "denmark"),
    "finland": ("finlande", "finland"),
    "ireland": ("irlande", "ireland"),
    "czechia": ("tchequie", "czechia"),
    "hungary": ("hongrie", "hungary"),
    "romania": ("roumanie", "romania"),
    "switzerland": ("suisse", "switzerland"),
    "norway": ("norvege", "norway"),
    "bulgaria": ("bulgarie", "bulgaria"),
    "croatia": ("croatie", "croatia"),
    "cyprus": ("chypre", "cyprus"),
    "estonia": ("estonie", "estonia"),
    "latvia": ("lettonie", "latvia"),
    "lithuania": ("lituanie", "lithuania"),
    "luxembourg": ("luxembourg", "luxembourg"),
    "malta": ("malte", "malta"),
    "slovakia": ("slovaquie", "slovakia"),
    "slovenia": ("slovenie", "slovenia"),
    "iceland": ("islande", "iceland"),
    "ukraine": ("ukraine", "ukraine"),
    "moldova": ("moldavie", "moldova"),
    "belarus": ("bielorussie", "belarus"),
    "serbia": ("serbie", "serbia"),
    "bosnia": ("bosnie-herzegovine", "bosnia"),
    "montenegro": ("montenegro", "montenegro"),
    "north-macedonia": ("macedoine-du-nord", "north-macedonia"),
    "albania": ("albanie", "albania"),
    "kosovo": ("kosovo", "kosovo"),
    "andorra": ("andorre", "andorra"),
    "monaco": ("monaco", "monaco"),
    "san-marino": ("saint-marin", "san-marino"),
    "liechtenstein": ("liechtenstein", "liechtenstein"),
    "vatican": ("vatican", "vatican"),
    "turkey": ("turquie", "turkey"),
    "georgia": ("georgie", "georgia"),
    "armenia": ("armenie", "armenia"),
    "azerbaijan": ("azerbaidjan", "azerbaijan"),
    "un": ("onu", "united-nations"),
    "euco": ("conseil-europeen", "european-council"),
    "council": ("conseil-de-l-ue", "council-of-the-eu"),
    "commission": ("commission-europeenne", "european-commission"),
    "ep": ("parlement-europeen", "european-parliament"),
    "nato": ("otan", "nato"),
    "coe": ("conseil-de-l-europe", "council-of-europe"),
    "osce": ("osce", "osce"),
    "icc": ("cour-penale-internationale", "international-criminal-court"),
    "g7": ("g7", "g7"),
    "g20": ("g20", "g20"),
    "imf": ("fmi", "imf"),
    "wb": ("banque-mondiale", "world-bank"),
    "wto": ("omc", "wto"),
    "oecd": ("ocde", "oecd"),
    "china": ("chine", "china"),
    "japan": ("japon", "japan"),
    "canada": ("canada", "canada"),
    "mexico": ("mexique", "mexico"),
    "algeria": ("algerie", "algeria"),
    "morocco": ("maroc", "morocco"),
    "madagascar": ("madagascar", "madagascar"),
    "iran": ("iran", "iran"),
    "iraq": ("irak", "iraq"),
    "lebanon": ("liban", "lebanon"),
    "senegal": ("senegal", "senegal"),
    "congo": ("congo", "congo"),
    "drc": ("rdc", "drc"),
    "burkina-faso": ("burkina-faso", "burkina-faso"),
    "australia": ("australie", "australia"),
    "brunei": ("brunei", "brunei"),
    "india": ("inde", "india"),
    "brazil": ("bresil", "brazil"),
    "saudi-arabia": ("arabie-saoudite", "saudi-arabia"),
    "south-africa": ("afrique-du-sud", "south-africa"),
    "south-korea": ("coree-du-sud", "south-korea"),
    "argentina": ("argentine", "argentina"),
    "indonesia": ("indonesie", "indonesia"),
    "syria": ("syrie", "syria"),
    "palestine": ("palestine", "palestine"),
    "sudan": ("soudan", "sudan"),
    "venezuela": ("venezuela", "venezuela"),
    "mali": ("mali", "mali"),
    "niger": ("niger", "niger"),
    "compare": ("comparer", "compare"),
    "calendar": ("calendrier", "calendar"),
}

COUNTRIES = {"germany": DE, "uk": UK, "spain": ES, "italy": IT, "eu": EU, "usa": US, "israel": IL, "russia": RU, "netherlands": NL, "belgium": BE, "poland": PL, "portugal": PT, "sweden": SE, "austria": AT, "greece": GR, "denmark": DK, "finland": FI, "ireland": IE, "czechia": CZ, "hungary": HU, "romania": RO, "switzerland": CH, "norway": NO, "bulgaria": BG, "croatia": HR, "cyprus": CY, "estonia": EE, "latvia": LV, "lithuania": LT, "luxembourg": LU, "malta": MT, "slovakia": SK, "slovenia": SI, "iceland": IS, "ukraine": UA, "moldova": MD, "belarus": BY, "serbia": RS, "bosnia": BA, "montenegro": ME, "north-macedonia": MK, "albania": AL, "kosovo": XK, "andorra": AD, "monaco": MC, "san-marino": SM, "liechtenstein": LI, "vatican": VA, "turkey": TR, "georgia": GE, "armenia": AM, "azerbaijan": AZ, "un": UN, "nato": NATO, "coe": COE, "osce": OSCE, "icc": ICC, "g7": G7, "g20": G20, "imf": IMF, "wb": WB, "wto": WTO, "oecd": OECD, "china": CN, "japan": JP, "canada": CA, "mexico": MX, "algeria": DZ, "morocco": MA, "madagascar": MG, "iran": IR, "iraq": IQ, "lebanon": LB, "senegal": SN, "congo": CG, "drc": CD, "burkina-faso": BF, "australia": AU, "brunei": BN, "india": C_IN, "brazil": C_BR, "saudi-arabia": C_SA, "south-africa": C_ZA, "south-korea": C_KR, "argentina": C_AR, "indonesia": C_ID, "syria": C_SY, "palestine": C_PS, "sudan": C_SD, "venezuela": C_VE, "mali": C_ML, "niger": C_NE, "euco": EUCO, "council": CONSEIL, "commission": COMMISSION, "ep": PARLEMENT}
ORDER = ["france", "germany", "uk", "spain", "italy", "usa", "israel", "russia", "netherlands", "belgium", "poland", "portugal", "sweden", "austria", "greece", "denmark", "finland", "ireland", "czechia", "hungary", "romania", "switzerland", "norway", "bulgaria", "croatia", "cyprus", "estonia", "latvia", "lithuania", "luxembourg", "malta", "slovakia", "slovenia", "iceland", "ukraine", "moldova", "belarus", "serbia", "bosnia", "montenegro", "north-macedonia", "albania", "kosovo", "andorra", "monaco", "san-marino", "liechtenstein", "vatican", "turkey", "georgia", "armenia", "azerbaijan", "canada", "mexico", "china", "japan", "algeria", "morocco", "madagascar", "burkina-faso", "congo", "senegal", "drc", "iran", "iraq", "lebanon", "australia", "brunei", "india", "brazil", "saudi-arabia", "south-africa", "south-korea", "argentina", "indonesia", "syria", "palestine", "sudan", "venezuela", "mali", "niger", "un", "eu", "nato", "coe", "osce", "icc", "g7", "g20", "imf", "wb", "wto", "oecd"]

GROUPS = [
    (("Europe", "Europe"), ["france", "germany", "uk", "spain", "italy", "russia", "netherlands", "belgium", "poland", "portugal", "sweden", "austria", "greece", "denmark", "finland", "ireland", "czechia", "hungary", "romania", "switzerland", "norway", "bulgaria", "croatia", "cyprus", "estonia", "latvia", "lithuania", "luxembourg", "malta", "slovakia", "slovenia", "iceland", "ukraine", "moldova", "belarus", "serbia", "bosnia", "montenegro", "north-macedonia", "albania", "kosovo", "andorra", "monaco", "san-marino", "liechtenstein", "vatican", "turkey", "georgia", "armenia", "azerbaijan"]),
    (("Amériques", "Americas"), ["usa", "argentina", "brazil", "canada", "mexico", "venezuela"]),
    (("Asie et Océanie", "Asia and Oceania"), ["australia", "brunei", "china", "south-korea", "india", "indonesia", "japan"]),
    (("Afrique", "Africa"), ["south-africa", "algeria", "burkina-faso", "congo", "madagascar", "mali", "morocco", "niger", "drc", "senegal", "sudan"]),
    (("Moyen-Orient", "Middle East"), ["saudi-arabia", "iran", "iraq", "israel", "lebanon", "palestine", "syria"]),
    (("Organisations internationales", "International organisations"), ["un", "eu", "nato", "coe", "osce", "icc", "g7", "g20", "imf", "wb", "wto", "oecd"]),
    (("Institutions de l'UE", "EU institutions"), ["euco", "council", "commission", "ep"]),
]
# Accueil : « Actualités récentes et à venir ». Chaque entrée renvoie à un fait déjà daté et sourcé
# dans une fiche (repéré par son titre anglais) : la date, le titre et le texte sont repris de la fiche.
HOME_NEWS = {
    "updated": ("7 décembre 2026", "7 December 2026"),
    "recent": [("sweden", "The second Kristersson government takes office"), ("osce", "Lugano Ministerial Council"),
               ("un", "Tenth straw poll: Rebeca Grynspan leads"), ("spain", "PP first, the right in the majority"),
               ("israel", "Gadi Eisenkot announces he has formed a government"), ("cyprus", "Northern Cyprus: supporters of reunification come first"), ("morocco", "First woman head of government"), ("usa", "Midterms: a Democratic wave")],
    "next": [("switzerland", "Federal Council election"), ("g20", "Miami summit"), ("serbia", "Presidential election"),
             ("un", "New Secretary-General and new Council members"), ("usa", "The 120th Congress is sworn in"),
             ("germany", "Federal presidential election"), ("estonia", "General election"), ("mexico", "Midterm elections")],
}
GROUP_LEAD = {"Europe": ["france", "germany", "uk", "italy"], "International organisations": ["un", "eu", "nato", "coe"], "EU institutions": ["euco", "council", "commission", "ep"]}
# Fiches à surveiller : bandeau rouge sous le bandeau de vérification (pays en guerre, en crise
# ou dont la situation peut changer très vite). « d » = date de vérification de l'avertissement.
# Retirer l'entrée quand la situation se stabilise.
AD7 = ("7 décembre 2026", "7 December 2026")
AD8 = ("8 décembre 2026", "8 December 2026")
ALERTS = {
    "iran": {"d": AD7, "t": ("<b>Pays en guerre.</b> Conflit avec les États-Unis et Israël depuis le 28 février 2026, détroit d'Ormuz fermé et blocus américain : la situation peut changer d'un jour à l'autre.",
             "<b>Country at war.</b> Conflict with the United States and Israel since 28 February 2026, the Strait of Hormuz closed and a US blockade: the situation can change from one day to the next.")},
    "israel": {"d": AD7, "t": ("<b>Situation en évolution rapide.</b> Gouvernement minoritaire en attente du vote de confiance de la Knesset, conflit régional avec l'Iran et front libanais.",
               "<b>Fast-moving situation.</b> A minority government awaiting the Knesset's confidence vote, a regional conflict with Iran and the Lebanese front.")},
    "lebanon": {"d": AD7, "t": ("<b>Situation fragile.</b> Trêve précaire avec Israël, troupes israéliennes au sud et fortes tensions autour du désarmement du Hezbollah.",
                "<b>Fragile situation.</b> A shaky truce with Israel, Israeli troops in the south and high tension over Hezbollah's disarmament.")},
    "iraq": {"d": AD7, "t": ("<b>Situation instable.</b> Le pays est exposé à la guerre entre les États-Unis et l'Iran, et le désarmement des factions armées reste incertain.",
             "<b>Unstable situation.</b> The country is exposed to the war between the United States and Iran, and the disarmament of armed factions remains uncertain.")},
    "ukraine": {"d": AD7, "t": ("<b>Pays en guerre.</b> Invasion russe à grande échelle depuis le 24 février 2022 et loi martiale : la situation peut changer rapidement.",
                "<b>Country at war.</b> Full-scale Russian invasion since 24 February 2022 and martial law: the situation can change quickly.")},
    "russia": {"d": AD7, "t": ("<b>Pays en guerre.</b> La Russie mène depuis février 2022 une guerre d'invasion en Ukraine ; les libertés politiques sont fortement restreintes.",
               "<b>Country at war.</b> Since February 2022 Russia has been waging a war of invasion in Ukraine; political freedoms are tightly restricted.")},
    "drc": {"d": AD7, "t": ("<b>Pays en guerre.</b> Combats dans l'est entre l'armée et le FRN (ex-AFC/M23), projet de référendum constitutionnel : la situation peut changer d'un jour à l'autre.",
            "<b>Country at war.</b> Fighting in the east between the army and the FRN (formerly AFC/M23), and a planned constitutional referendum: the situation can change from one day to the next.")},
    "burkina-faso": {"d": AD7, "t": ("<b>Régime militaire en conflit.</b> Pouvoir issu d'un coup d'État, partis dissous et insurrection jihadiste sur une grande partie du territoire.",
                     "<b>Military regime in conflict.</b> A government that came to power in a coup, parties dissolved and a jihadist insurgency across much of the country.")},
    "senegal": {"d": AD7, "t": ("<b>Crise institutionnelle.</b> Le président et l'Assemblée s'affrontent ; une dissolution et des législatives anticipées sont possibles à tout moment.",
                "<b>Institutional crisis.</b> The president and the Assembly are at odds; a dissolution and a snap election are possible at any time.")},
    "madagascar": {"d": AD7, "t": ("<b>Transition militaire.</b> Le pays est dirigé par un militaire depuis octobre 2025 et le calendrier électoral n'est pas fixé.",
                   "<b>Military transition.</b> The country has been led by an army officer since October 2025 and the election timetable has not been set.")},
    "syria": {"d": AD8, "t": ("<b>Transition fragile.</b> Pouvoir de transition issu de la chute d'Assad, violences communautaires et présence militaire israélienne dans le sud : la situation peut évoluer rapidement.",
              "<b>Fragile transition.</b> A transitional government born of Assad's fall, sectarian violence and an Israeli military presence in the south: the situation can change quickly.")},
    "palestine": {"d": AD8, "t": ("<b>Territoires en crise.</b> Cessez-le-feu fragile à Gaza, occupation et violences en Cisjordanie, transition internationale en cours : la situation peut changer d'un jour à l'autre.",
                  "<b>Territories in crisis.</b> A fragile ceasefire in Gaza, occupation and violence in the West Bank, an international transition under way: the situation can change from one day to the next.")},
    "sudan": {"d": AD8, "t": ("<b>Pays en guerre.</b> Guerre entre l'armée et les Forces de soutien rapide depuis 2023 et crise humanitaire majeure.",
              "<b>Country at war.</b> War between the army and the Rapid Support Forces since 2023, and a major humanitarian crisis.")},
    "venezuela": {"d": AD8, "t": ("<b>Transition incertaine.</b> Présidence par intérim depuis la capture de Nicolás Maduro par les États-Unis, élections sans date : la situation peut évoluer rapidement.",
                  "<b>Uncertain transition.</b> An interim presidency since the US capture of Nicolás Maduro and elections with no date: the situation can change quickly.")},
    "mali": {"d": AD8, "t": ("<b>Régime militaire en conflit.</b> Junte au pouvoir, partis dissous, blocus jihadiste de Bamako et attaques jusque dans la capitale.",
             "<b>Military regime in conflict.</b> A ruling junta, parties dissolved, a jihadist blockade of Bamako and attacks reaching the capital.")},
    "niger": {"d": AD8, "t": ("<b>Régime militaire en conflit.</b> Junte au pouvoir depuis 2023, partis dissous, mutinerie en 2026 et attaques jihadistes.",
              "<b>Military regime in conflict.</b> A junta in power since 2023, parties dissolved, a mutiny in 2026 and jihadist attacks.")},
    "indonesia": {"d": AD8, "t": ("<b>Situation politique tendue.</b> Vice-présidence vacante, élection de son titulaire par le MPR le 11 décembre 2026 et manifestations : la fiche peut vite évoluer.",
                  "<b>Tense political situation.</b> The vice presidency is vacant, the MPR elects a new holder on 11 December 2026, and protests continue: this profile may change quickly.")},
}

SEARCH_ALIASES = {"india": "Inde India New Delhi Modi BJP", "brazil": "Bresil Brazil Brasilia Lula Bolsonaro", "saudi-arabia": "Arabie Saudi Riyad Riyadh MBS Salmane Salman", "south-africa": "Afrique du Sud South Africa Pretoria Ramaphosa ANC", "south-korea": "Coree du Sud South Korea Seoul Lee Jae-myung", "argentina": "Argentine Argentina Buenos Aires Milei", "indonesia": "Indonesie Indonesia Jakarta Prabowo", "syria": "Syrie Syria Damas Damascus al-Sharaa Charaa", "palestine": "Palestine Gaza Cisjordanie West Bank Ramallah Abbas Hamas", "sudan": "Soudan Sudan Khartoum Burhan", "venezuela": "Venezuela Caracas Maduro Rodriguez Machado", "mali": "Mali Bamako Goita", "niger": "Niger Niamey Tiani", "iran": "Teheran Tehran Perse Persia Khamenei Pezeshkian", "iraq": "Iraq Irak Bagdad Baghdad Kurdistan", "lebanon": "Liban Lebanon Beyrouth Beirut Hezbollah Aoun Salam", "senegal": "Senegal Dakar Sonko Faye", "drc": "RDC DRC RD Congo DR Congo Congo-Kinshasa Kinshasa Zaire Tshisekedi", "congo": "Congo-Brazzaville Republique du Congo Republic of the Congo Brazzaville Sassou", "burkina-faso": "Burkina Ouagadougou Traore", "australia": "Australie Canberra Albanese", "brunei": "Brunei Darussalam Bandar Seri Begawan Bolkiah", "uk": "Grande-Bretagne Angleterre Britain England", "usa": "USA Amerique America", "eu": "UE EU Bruxelles Brussels", "czechia": "Republique tcheque Czech Republic",
                  "netherlands": "Hollande Holland", "north-macedonia": "Macedonia Macedoine", "bosnia": "Bosnie Bosnia", "belarus": "Bielorussie Belarus Bielorussia", "un": "ONU UN United Nations Nations unies Conseil de securite Security Council Guterres", "nato": "NATO OTAN Alliance atlantique North Atlantic Treaty Organization Rutte", "coe": "Conseil de l Europe Council of Europe Strasbourg CEDH ECHR Cour europeenne des droits de l homme", "osce": "OSCE OSZE Organisation pour la securite et la cooperation en Europe Organization for Security and Co-operation in Europe", "g7": "G7 G8 groupe des sept Group of Seven", "g20": "G20 groupe des vingt Group of Twenty", "imf": "FMI IMF Fonds monetaire international International Monetary Fund Georgieva", "wb": "Banque mondiale World Bank BIRD IBRD Banga", "wto": "OMC WTO Organisation mondiale du commerce World Trade Organization", "oecd": "OCDE OECD PISA Organisation de cooperation et de developpement economiques", "icc": "CPI ICC Cour penale internationale International Criminal Court La Haye Hague", "turkey": "Turkiye Turkey Turquie", "china": "Chine RPC PRC Pekin Beijing Xi Jinping", "japan": "Japon Nippon Tokyo Takaichi", "canada": "Ottawa Carney Quebec", "mexico": "Mexique Mexico Sheinbaum", "algeria": "Algerie Alger Algiers Tebboune", "morocco": "Maroc Rabat Maroc Mohammed VI", "vatican": "Saint-Siege Holy See Vatican City Cite du Vatican pape pope", "euco": "Conseil europeen European Council sommet summit Costa dirigeants leaders", "council": "Conseil de l UE Conseil des ministres Council of the EU Council of Ministers Coreper presidence tournante rotating presidency", "commission": "Commission europeenne European Commission von der Leyen commissaires commissioners Berlaymont", "ep": "Parlement europeen European Parliament PE EP eurodeputes MEP Metsola Strasbourg hemicycle"}
CMP_DEFAULT = ["france", "germany", "uk", "spain", "italy", "eu"]

CMP_ROWS = [
    ("regime", ("Régime", "System")),
    ("state", ("Chef de l'État", "Head of state")),
    ("gov", ("Chef du gouvernement", "Head of government")),
    ("coalition", ("Qui gouverne", "Governing parties")),
    ("lower", ("Chambre élue", "Elected chamber")),
    ("upper", ("Seconde chambre", "Second chamber")),
    ("system", ("Mode de scrutin", "Voting system")),
    ("fall", ("Renverser le gouvernement", "Toppling the government")),
    ("last", ("Dernière élection nationale", "Last national election")),
    ("next", ("Prochaine échéance nationale", "Next national milestone")),
]

CMP = {
    "france": {
        "name": ("France", "France"),
        "regime": [("République semi-présidentielle", "Semi-presidential republic"), ("Ve République, 1958", "Fifth Republic, 1958")],
        "state": [("Emmanuel Macron", "Emmanuel Macron"), ("Président élu au suffrage direct, jusqu'en mai 2027", "Directly elected president, until May 2027")],
        "gov": [("Sébastien Lecornu", "Sébastien Lecornu"), ("Premier ministre depuis septembre 2025", "Prime Minister since September 2025")],
        "coalition": [("Bloc central et LR, minoritaires", "Central bloc and LR, in minority"), ("Soutien texte par texte", "Support text by text")],
        "lower": [("Assemblée nationale, 577 sièges", "National Assembly, 577 seats"), ("Majorité : 289", "Majority: 289")],
        "upper": [("Sénat, 348 sièges", "Senate, 348 seats"), ("Élu au suffrage indirect", "Indirectly elected")],
        "system": [("Majoritaire à deux tours", "Two-round majority vote"), ("Une circonscription, un député", "One deputy per constituency")],
        "fall": [("Motion de censure", "Censure motion"), ("289 voix ; dernière réussie en 2024", "289 votes; last success in 2024")],
        "last": [("Législatives, juillet 2024", "Legislative, July 2024"), ("Sénatoriales en septembre 2026", "Senate elections in September 2026")],
        "next": [("Présidentielle, 18 avril et 2 mai 2027", "Presidential, 18 April and 2 May 2027"), ("", "")],
        "stack": {"h": ("Assemblée nationale", "National Assembly"), "items": [(("Gauche", "Left"), 193, "#d6453d"), ("LIOT", 24, "#c9a96e"), (("Bloc central", "Central bloc"), 162, "#f0b429"), (("Droite républicaine", "Republican Right"), 46, "#3d6db5"), (("RN et UDR", "RN and UDR"), 137, "#1c2a5a"), (("Non-inscrits et vacants", "Non-attached and vacant"), 15, "#a7adb8")]},
    },
    "germany": {
        "name": ("Allemagne", "Germany"),
        "regime": [("République fédérale parlementaire", "Federal parliamentary republic"), ("Loi fondamentale, 1949", "Basic Law, 1949")],
        "state": [("Frank-Walter Steinmeier", "Frank-Walter Steinmeier"), ("Président fédéral, jusqu'en mars 2027", "Federal President, until March 2027")],
        "gov": [("Friedrich Merz", "Friedrich Merz"), ("Chancelier depuis mai 2025", "Chancellor since May 2025")],
        "coalition": [("CDU/CSU et SPD", "CDU/CSU and SPD"), ("Majoritaire, 328 sièges sur 630", "Majority, 328 of 630 seats")],
        "lower": [("Bundestag, 630 sièges", "Bundestag, 630 seats"), ("Majorité : 316", "Majority: 316")],
        "upper": [("Bundesrat, 69 voix", "Bundesrat, 69 votes"), ("Gouvernements des Länder", "State governments")],
        "system": [("Proportionnelle personnalisée", "Mixed-member proportional"), ("Seuil de 5 %", "5% threshold")],
        "fall": [("Défiance constructive", "Constructive no-confidence"), ("Élire un successeur ; une seule fois, en 1982", "Elect a successor; once, in 1982")],
        "last": [("Fédérales, 23 février 2025", "Federal, 23 February 2025"), ("", "")],
        "next": [("Président fédéral, 30 janvier 2027", "Federal President, 30 January 2027"), ("Fédérales au plus tard en mars 2029", "Federal election by March 2029")],
        "stack": {"h": ("Bundestag", "Bundestag"), "items": [("Linke", 64, "#b5179e"), ("SPD", 120, "#e3000f"), (("Verts", "Greens"), 85, "#46962b"), ("CDU/CSU", 208, "#1d1d1b"), ("AfD", 150, "#0489db"), (("Non-inscrits", "Non-attached"), 3, "#a7adb8")]},
    },
    "uk": {
        "name": ("Royaume-Uni", "United Kingdom"),
        "regime": [("Monarchie parlementaire", "Parliamentary monarchy"), ("Constitution non codifiée", "Uncodified constitution")],
        "state": [("Charles III", "Charles III"), ("Roi depuis 2022", "King since 2022")],
        "gov": [("Andy Burnham", "Andy Burnham"), ("Premier ministre depuis juillet 2026", "Prime Minister since July 2026")],
        "coalition": [("Parti travailliste seul", "Labour alone"), ("Majoritaire, 404 sièges sur 650", "Majority, 404 of 650 seats")],
        "lower": [("Chambre des communes, 650 sièges", "House of Commons, 650 seats"), ("Majorité : 326", "Majority: 326")],
        "upper": [("Chambre des lords", "House of Lords"), ("Environ 800 membres nommés", "About 800 appointed members")],
        "system": [("Uninominal à un tour", "First past the post"), ("Une circonscription, un député", "One MP per constituency")],
        "fall": [("Vote de défiance aux Communes", "Commons no-confidence vote"), ("Ou changement de chef du parti majoritaire", "Or a change of majority party leader")],
        "last": [("Générales, 4 juillet 2024", "General, 4 July 2024"), ("Écosse et pays de Galles en mai 2026", "Scotland and Wales in May 2026")],
        "next": [("Générales au plus tard le 15 août 2029", "General election by 15 August 2029"), ("", "")],
        "stack": {"h": ("Chambre des communes", "House of Commons"), "items": [(("Gauche et nationalistes", "Left and nationalists"), 29, "#326760"), ("Labour", 404, "#e4003b"), (("Lib-dém.", "Lib Dems"), 71, "#faa61a"), (("Indép. et autres", "Independents and others"), 13, "#a7adb8"), (("Conservateurs", "Conservatives"), 118, "#0087dc"), (("Unionistes", "Unionists"), 6, "#d46a4c"), (("Reform UK et Restore Britain", "Reform UK and Restore Britain"), 9, "#12b6cf")]},
    },
    "spain": {
        "name": ("Espagne", "Spain"),
        "regime": [("Monarchie parlementaire", "Parliamentary monarchy"), ("Constitution de 1978", "1978 Constitution")],
        "state": [("Felipe VI", "Felipe VI"), ("Roi depuis 2014", "King since 2014")],
        "gov": [("Pedro Sánchez (en fonctions)", "Pedro Sánchez (caretaker)"), ("Investiture du successeur à venir", "Successor's investiture pending")],
        "coalition": [("Gouvernement en fonctions", "Caretaker government"), ("PSOE et Sumar jusqu'aux élections", "PSOE and Sumar until the election")],
        "lower": [("Congrès des députés, 350 sièges", "Congress of Deputies, 350 seats"), ("Majorité : 176", "Majority: 176")],
        "upper": [("Sénat, 267 sièges", "Senate, 267 seats"), ("Majorité absolue du PP", "PP absolute majority")],
        "system": [("Proportionnelle par province", "Proportional by province"), ("Méthode d'Hondt", "D'Hondt method")],
        "fall": [("Motion de censure constructive", "Constructive censure motion"), ("Réussie une fois, en 2018", "Succeeded once, in 2018")],
        "last": [("Générales, 29 novembre 2026", "General, 29 November 2026"), ("", "")],
        "next": [("Nouvelles Cortes le 23 décembre 2026", "New Cortes on 23 December 2026"), ("Puis vote d'investiture", "Then the investiture vote")],
        "stack": {"h": ("Congrès des députés", "Congress of Deputies"), "items": [(("Gauche alternative", "Alternative left"), 13, "#e51c55"), (("Régionalistes", "Regionalists"), 34, "#ffb232"), ("PSOE", 117, "#e30613"), ("PP", 132, "#1d84ce"), ("UPN", 2, "#2a52be"), ("Vox", 52, "#63be21")]},
    },
    "italy": {
        "name": ("Italie", "Italy"),
        "regime": [("République parlementaire", "Parliamentary republic"), ("Constitution de 1948", "1948 Constitution")],
        "state": [("Sergio Mattarella", "Sergio Mattarella"), ("Président élu par le Parlement, jusqu'en 2029", "Elected by Parliament, until 2029")],
        "gov": [("Giorgia Meloni", "Giorgia Meloni"), ("Présidente du Conseil depuis octobre 2022", "Prime Minister since October 2022")],
        "coalition": [("FdI, Lega, Forza Italia", "FdI, Lega, Forza Italia"), ("Majoritaire dans les deux chambres", "Majority in both chambers")],
        "lower": [("Chambre des députés, 400 sièges", "Chamber of Deputies, 400 seats"), ("Majorité : 201", "Majority: 201")],
        "upper": [("Sénat, 205 sièges", "Senate, 205 seats"), ("Mêmes pouvoirs que la Chambre", "Same powers as the Chamber")],
        "system": [("Proportionnelle avec prime", "PR with majority bonus"), ("Loi de 2026 : +105 sièges au-delà de 42 %", "2026 law: +105 seats above 42%")],
        "fall": [("Retrait de la confiance", "Withdrawal of confidence"), ("Dans l'une ou l'autre chambre", "In either chamber")],
        "last": [("Générales, 25 septembre 2022", "General, 25 September 2022"), ("Référendum en mars 2026", "Referendum in March 2026")],
        "next": [("Générales en 2027", "General election in 2027"), ("Au plus tard fin 2027", "By late 2027")],
        "stack": {"h": ("Chambre des députés", "Chamber of Deputies"), "items": [(("Gauche et M5S", "Left and M5S"), 125, "#e2001a"), (("Centre", "Centre"), 17, "#d6418c"), (("Mixte", "Mixed"), 28, "#a7adb8"), (("Centre droit", "Centre-right"), 229, "#03386a"), (("Vacant", "Vacant"), 1, "#e4e2dc")]},
    },
    "usa": {
        "name": ("États-Unis", "United States"),
        "regime": [("République fédérale présidentielle", "Federal presidential republic"), ("Constitution de 1787", "1787 Constitution")],
        "state": [("Donald Trump", "Donald Trump"), ("Président, chef de l'État et du gouvernement", "President, head of state and government")],
        "gov": [("Donald Trump", "Donald Trump"), ("Depuis janvier 2025, mandat jusqu'en 2029", "Since January 2025, term until 2029")],
        "coalition": [("Républicains à la Maison-Blanche", "Republicans in the White House"), ("Démocrates majoritaires au Congrès en 2027", "Democrats control Congress from 2027")],
        "lower": [("Chambre des représentants, 435 sièges", "House of Representatives, 435 seats"), ("Majorité : 218", "Majority: 218")],
        "upper": [("Sénat, 100 sièges", "Senate, 100 seats"), ("Deux sénateurs par État", "Two senators per state")],
        "system": [("Scrutin majoritaire à un tour", "First past the post"), ("Collège électoral pour la présidence", "Electoral College for the presidency")],
        "fall": [("Impossible, sauf destitution", "Not possible, except impeachment"), ("Deux tiers du Sénat requis", "Two thirds of the Senate required")],
        "last": [("Élections de mi-mandat, 3 novembre 2026", "Midterms, 3 November 2026"), ("Démocrates majoritaires dans les deux chambres", "Democrats win both chambers")],
        "next": [("Présidentielle, 7 novembre 2028", "Presidential, 7 November 2028"), ("Nouveau Congrès le 3 janvier 2027", "New Congress on 3 January 2027")],
        "stack": {"h": ("Chambre des représentants (2027)", "House of Representatives (2027)"), "items": [(("Démocrates", "Democrats"), 260, "#1a5fb4"), (("À pourvoir", "Pending"), 2, "#e4e2dc"), (("Républicains", "Republicans"), 173, "#c01c28")]},
    },
    "israel": {
        "name": ("Israël", "Israel"),
        "regime": [("République parlementaire", "Parliamentary republic"), ("Lois fondamentales, sans constitution écrite", "Basic Laws, no written constitution")],
        "state": [("Isaac Herzog", "Isaac Herzog"), ("Président élu par la Knesset, jusqu'en 2028", "Elected by the Knesset, until 2028")],
        "gov": [("Benjamin Netanyahu", "Benjamin Netanyahu"), ("Chargé des affaires courantes", "Caretaker")],
        "coalition": [("Gouvernement minoritaire annoncé", "Minority government announced"), ("Coalition de Gadi Eisenkot, 47 sièges, en attente du vote de confiance", "Gadi Eisenkot's coalition, 47 seats, awaiting the confidence vote")],
        "lower": [("Knesset, 120 sièges", "Knesset, 120 seats"), ("Majorité : 61", "Majority: 61")],
        "upper": [("Aucune", "None"), ("Parlement monocaméral", "Unicameral parliament")],
        "system": [("Proportionnelle intégrale", "Full proportional representation"), ("Circonscription nationale, seuil de 3,25 %", "Single national district, 3.25% threshold")],
        "fall": [("Défiance constructive", "Constructive no-confidence"), ("Avec un nouveau Premier ministre désigné", "With a new prime minister named")],
        "last": [("Législatives, 27 octobre 2026", "General, 27 October 2026"), ("Participation : 77,98 %", "Turnout: 77.98%")],
        "next": [("Formation du gouvernement", "Government formation"), ("Délai de 28 jours, prolongeable", "28-day deadline, extendable")],
        "stack": {"h": ("Knesset", "Knesset"), "items": [(("Partis arabes", "Arab parties"), 19, "#2e8b57"), (("Opposition à Netanyahou", "Netanyahu's opponents"), 48, "#1a5fb4"), (("Bloc de Netanyahou", "Netanyahu bloc"), 53, "#203a7a")]},
    },
    "russia": {
        "name": ("Russie", "Russia"),
        "regime": [("Fédération, présidence dominante", "Federation, dominant presidency"), ("Constitution de 1993, révisée en 2020", "1993 Constitution, amended 2020")],
        "state": [("Vladimir Putin", "Vladimir Putin"), ("Président depuis 2000, mandat jusqu'en 2030", "President since 2000, term until 2030")],
        "gov": [("Mikhaïl Michoustine", "Mikhail Mishustin"), ("Président du gouvernement depuis 2020", "Prime Minister since 2020")],
        "coalition": [("Russie unie", "United Russia"), ("Majorité constitutionnelle à la Douma", "Constitutional majority in the Duma")],
        "lower": [("Douma d'État, 450 sièges", "State Duma, 450 seats"), ("Majorité : 226", "Majority: 226")],
        "upper": [("Conseil de la Fédération", "Federation Council"), ("Deux membres par sujet fédéral", "Two members per federal subject")],
        "system": [("Mixte : moitié liste, moitié uninominal", "Mixed: half list, half single-member"), ("Seuil de 5 %", "5% threshold")],
        "fall": [("Défiance de la Douma", "Duma no-confidence"), ("Le président garde le dernier mot", "The president has the final say")],
        "last": [("Douma, 18-20 septembre 2026", "Duma, 18-20 September 2026"), ("Ni libres ni équitables selon les observateurs", "Neither free nor fair, per observers")],
        "next": [("Présidentielle, mars 2030", "Presidential, March 2030"), ("Régionales en septembre 2027", "Regional elections in September 2027")],
        "stack": {"h": ("Douma d'État", "State Duma"), "items": [(("Communistes", "Communists"), 37, "#cc1111"), (("Russie juste", "A Just Russia"), 17, "#ffc003"), (("Nouvelles personnes", "New People"), 19, "#00b2c8"), (("Russie unie", "United Russia"), 349, "#2e4ea4"), ("LDPR", 23, "#4488cc"), (("Autres", "Others"), 5, "#a7adb8")]},
    },
    "eu": {
        "name": ("Union européenne", "European Union"),
        "regime": [("Union de 27 États", "Union of 27 states"), ("Traité de Lisbonne, 2009", "Treaty of Lisbon, 2009")],
        "state": [("António Costa", "António Costa"), ("Président du Conseil européen", "President of the European Council")],
        "gov": [("Ursula von der Leyen", "Ursula von der Leyen"), ("Présidente de la Commission", "President of the Commission")],
        "coalition": [("PPE, S&D, Renew", "EPP, S&D, Renew"), ("Majorités variables au Parlement", "Shifting majorities in Parliament")],
        "lower": [("Parlement européen, 720 sièges", "European Parliament, 720 seats"), ("Majorité : 361", "Majority: 361")],
        "upper": [("Conseil de l'UE", "Council of the EU"), ("Les ministres des 27", "Ministers of the 27")],
        "system": [("Proportionnelle dans chaque pays", "PR in each country"), ("Élections tous les 5 ans", "Elections every 5 years")],
        "fall": [("Motion de censure contre la Commission", "Censure motion against the Commission"), ("Deux tiers des voix ; jamais adoptée", "Two thirds of votes; never passed")],
        "last": [("Européennes, juin 2024", "European, June 2024"), ("", "")],
        "next": [("Présidence du Parlement, janvier 2027", "Parliament presidency, January 2027"), ("Européennes en 2029", "European elections in 2029")],
        "stack": {"h": ("Parlement européen", "European Parliament"), "items": [(("Gauche", "Left"), 44, "#8b1a1a"), ("S&D", 135, "#e02020"), (("Verts", "Greens"), 53, "#3fa66b"), ("Renew", 78, "#f0b429"), (("PPE", "EPP"), 185, "#3d6db5"), ("ECR", 84, "#1e5fa8"), ("PfE", 87, "#2a2f6b"), ("ESN", 27, "#0b2a4a"), ("NI", 27, "#a7adb8")]},
    },
}

CMP.update(CMP1)
CMP.update(CMP2)
CMP.update(CMP3)
CMP.update(CMP4)
CMP.update(CMP5)

HOME = {
    "notice": ("<b>La vie politique change vite.</b> Chaque fiche indique la date de sa dernière vérification et ses sources. Un doute ? Vérifiez la source avant de vous y fier.",
               "<b>Politics moves fast.</b> Each profile states when it was last checked and its sources. In doubt? Check the source before relying on it."),
    "lead": ("Pour chaque pays : le régime en clair, les personnes au pouvoir, la composition du parlement, les partis, les élections et les enjeux du moment. Neutre, daté et sourcé.",
             "For each country: the system in plain words, the people in power, the make-up of parliament, the parties, elections and current issues. Neutral, dated and sourced."),
    "facts": [
        (("Le nom", "The name"), ("ἀρχή, arkhè", "ἀρχή, arkhè"), ("En grec : le commencement, et le pouvoir", "Greek for the beginning, and power")),
        (("Fiches disponibles", "Profiles available"), ("81 pays, 12 organisations internationales et 4 institutions de l'UE", "81 countries, 12 international organisations and 4 EU institutions"), ("Chaque fiche porte sa date de vérification", "Each profile shows when it was checked")),
        (("Principe", "Principle"), ("Aucune prise de position", "No side-taking"), ("Des faits, des dates et des sources", "Facts, dates and sources")),
    ],
    "countries_i": ("Toute l'Europe est en ligne, avec les États-Unis, le Canada, le Mexique, le Brésil, l'Argentine, le Venezuela, la Chine, le Japon, la Corée du Sud, l'Inde, l'Indonésie, l'Australie, le Brunei, Israël, la Palestine, l'Arabie saoudite, l'Iran, l'Irak, la Syrie, le Liban, l'Algérie, le Maroc, le Sénégal, le Mali, le Niger, le Burkina Faso, le Soudan, les deux Congo, l'Afrique du Sud et Madagascar, ainsi que douze grandes organisations internationales, de l'ONU à l'OCDE, et les quatre grandes institutions de l'Union européenne. Cherchez un pays par son nom, en français ou en anglais, ou ouvrez la liste complète. Chaque fiche est vérifiée avant d'être publiée.", "All of Europe is online, with the United States, Canada, Mexico, Brazil, Argentina, Venezuela, China, Japan, South Korea, India, Indonesia, Australia, Brunei, Israel, Palestine, Saudi Arabia, Iran, Iraq, Syria, Lebanon, Algeria, Morocco, Senegal, Mali, Niger, Burkina Faso, Sudan, both Congos, South Africa and Madagascar, along with twelve major international organisations, from the UN to the OECD, and the four main EU institutions. Search for a country by name, in English or French, or open the full list. Each profile is checked before publication."),
    "soon": [("Belgique", "Belgium"), ("Pays-Bas", "Netherlands"), ("Pologne", "Poland"), ("Portugal", "Portugal"), ("Suisse", "Switzerland"), ("Suède", "Sweden")],
    "features": [
        {"k": ("1", "1"), "h": ("Les prochaines dates", "Upcoming dates"), "p": ("Élections, votes décisifs et échéances, avec l'actualité des derniers mois.", "Elections, decisive votes and deadlines, with the news of recent months.")},
        {"k": ("2", "2"), "h": ("Le régime en clair", "The system, plainly"), "p": ("Qui fait quoi, comment naît une loi, comment on renverse un gouvernement.", "Who does what, how a law is made, how a government can fall.")},
        {"k": ("3", "3"), "h": ("Qui gouverne", "Who governs"), "p": ("Les plus hautes fonctions, avec photo, et la liste des ministres.", "The highest offices, with photos, and the list of ministers.")},
        {"k": ("4", "4"), "h": ("Le parlement, siège par siège", "Parliament, seat by seat"), "p": ("Un hémicycle interactif. En France : chaque élu, sa fiche officielle, ses votes et la recherche de vos élus.", "An interactive hemicycle. In France: every member, their official page, their votes and a search for your representatives.")},
        {"k": ("5", "5"), "h": ("Les partis et les élections", "Parties and elections"), "p": ("Les forces en présence et les derniers résultats, chiffres officiels à l'appui.", "The forces at play and the latest results, with official figures.")},
        {"k": ("6", "6"), "h": ("Les enjeux et l'histoire", "Issues and history"), "p": ("Ce qui fait débat aujourd'hui, et les dates qui l'expliquent.", "What is being debated today, and the dates that explain it.")},
    ],
    "method": [
        {"k": ("Neutralité", "Neutrality"), "h": ("Des faits, pas d'opinion", "Facts, not opinions"), "p": ("Archè ne soutient aucun parti et ne publie pas de sondages d'intentions de vote.", "Archè supports no party and publishes no voting-intention polls.")},
        {"k": ("Sources", "Sources"), "h": ("Officielles d'abord", "Official first"), "p": ("Parlements, gouvernements, résultats électoraux officiels, puis presse et encyclopédies, toujours citées.", "Parliaments, governments, official election results, then press and encyclopaedias, always cited.")},
        {"k": ("Fraîcheur", "Freshness"), "h": ("Daté et mis à jour", "Dated and updated"), "p": ("Chaque fiche porte sa date de vérification ; la liste des élus français se met à jour chaque semaine.", "Each profile carries its check date; the list of French members updates every week.")},
    ],
}
