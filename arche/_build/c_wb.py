"""Archè · Banque mondiale / World Bank. Vérifié le 6 décembre 2026."""
from common import D6, ISSUES_I
from c_un import ORG
from c_g7 import S

WB = {
    "name": ("Banque mondiale", "World Bank"),
    "date": D6,
    "region": ORG,
    "own_titles": True,
    "desc": ("La Banque mondiale en clair : cinq institutions, 189 pays membres, Ajay Banga, les prêts aux pays en développement, l'Association internationale de développement et les débats sur le climat. Archè, une création Nova Civic.",
             "The World Bank explained: five institutions, 189 member countries, Ajay Banga, loans to developing countries, the International Development Association and the climate debate. Archè, a Nova Civic creation."),
    "flag": ["#002244", "#009fda", "#002244"],
    "lead": ("La grande banque publique du développement : elle prête et donne de l'argent aux pays en développement pour des routes, des écoles, des réseaux électriques ou des réformes. Comme au FMI, les pays votent selon leur capital, et les États-Unis, premier actionnaire, choisissent traditionnellement son président.",
             "The big public development bank: it lends and gives money to developing countries for roads, schools, power grids or reforms. As at the IMF, countries vote according to their capital, and the United States, its largest shareholder, traditionally picks its president."),
    "facts": [
        (("Nature", "Nature"), ("Groupe de cinq institutions", "Group of five institutions"), ("Agence spécialisée des Nations unies", "Specialised agency of the United Nations")),
        (("Membres", "Members"), ("189 pays", "189 countries"), ("Pour la Banque internationale pour la reconstruction et le développement", "For the International Bank for Reconstruction and Development")),
        (("Président", "President"), ("Ajay Banga", "Ajay Banga"), ("Depuis le 2 juin 2023, mandat de cinq ans", "Since 2 June 2023, five-year term")),
        (("Mission", "Mission"), ("Mettre fin à l'extrême pauvreté", "End extreme poverty"), ("« Sur une planète vivable », depuis 2023", "“On a livable planet”, since 2023")),
        (("Premier actionnaire", "Largest shareholder"), ("États-Unis", "United States"), ("Qui désignent le président par tradition", "Who pick the president by tradition")),
        (("Création", "Founded"), ("Bretton Woods, 1944", "Bretton Woods, 1944"), ("D'abord pour reconstruire l'Europe", "First to rebuild Europe")),
        (("Siège", "Headquarters"), ("Washington", "Washington"), ("Bureaux dans plus de 130 pays", "Offices in more than 130 countries")),
        (("Fin du mandat", "Term ends"), ("Juin 2028", "June 2028"), ("Le mandat est renouvelable", "The term is renewable")),
    ],
    "sections": S(None, ("Les institutions", "The institutions"), ("Nominations", "Appointments")),
    "agenda": {
        "next": [
            {"d": ("Avril 2027", "April 2027"), "h": ("Réunions de printemps", "Spring Meetings"), "p": ("Avec le FMI, à Washington. Le Comité du développement, qui réunit 25 ministres, y fixe les grandes orientations.", "With the IMF, in Washington. The Development Committee, bringing together 25 ministers, sets the broad direction there."), "hot": True},
            {"d": ("Octobre 2027", "October 2027"), "h": ("Assemblées annuelles", "Annual Meetings"), "p": ("Deux années sur trois à Washington, la troisième dans un pays membre.", "Two years out of three in Washington, the third in a member country.")},
            {"d": ("Juin 2028", "June 2028"), "h": ("Fin du mandat d'Ajay Banga", "End of Ajay Banga's term"), "p": ("Le conseil d'administration peut le reconduire ou choisir un successeur.", "The Board can reappoint him or choose a successor.")},
        ],
        "next_src": [("Banque mondiale, assemblées", "https://www.worldbank.org/en/meetings/splash"), ("Wikipédia, assemblées annuelles", "https://en.wikipedia.org/wiki/Annual_Meetings_of_the_International_Monetary_Fund_and_the_World_Bank_Group")],
        "news": [
            {"d": ("Octobre 2026", "October 2026"), "h": ("Jusqu'à 100 milliards de dollars face à la crise", "Up to $100 billion for the crisis"), "p": ("Ajay Banga annonce que la Banque pourrait mobiliser cette somme si les effets économiques de la guerre au Moyen-Orient s'aggravaient, en partie en réorientant des projets déjà approuvés.", "Ajay Banga says the Bank could mobilise that sum if the economic impact of the war in the Middle East worsened, partly by redirecting already-approved projects.")},
            {"d": ("12-18 octobre 2026", "12-18 October 2026"), "h": ("Assemblées annuelles de Bangkok", "Bangkok Annual Meetings"), "p": ("Première réunion en Thaïlande depuis 1991.", "The first meeting in Thailand since 1991.")},
            {"d": ("Décembre 2024", "December 2024"), "h": ("Record pour l'IDA", "A record for IDA"), "p": ("Les donateurs reconstituent le fonds pour les pays les plus pauvres : 100 milliards de dollars sur trois ans, en comptant les emprunts de marché.", "Donors replenish the fund for the poorest countries: $100 billion over three years, counting market borrowing.")},
        ],
        "src": [("Wikipédia, Groupe de la Banque mondiale", "https://en.wikipedia.org/wiki/World_Bank_Group"), ("Banque mondiale", "https://www.banquemondiale.org/fr/home")],
    },
    "regime": {
        "intro": ("La Banque emprunte sur les marchés à faible taux grâce à la garantie de ses actionnaires, et reprête aux pays qui n'ont pas accès à ces conditions.", "The Bank borrows on the markets at low rates thanks to its shareholders' backing, and lends on to countries that cannot get such terms."),
        "cards": [
            {"k": ("Le Conseil des gouverneurs", "The Board of Governors"), "h": ("Les ministres", "The ministers"), "p": ("Un gouverneur par pays membre, souvent le ministre des Finances ou du Développement.", "One governor per member country, often the finance or development minister.")},
            {"k": ("Le Conseil des administrateurs", "The Board of Executive Directors"), "h": ("25 administrateurs", "25 Executive Directors"), "p": ("Il approuve chaque prêt et chaque stratégie ; les petits pays sont regroupés en circonscriptions.", "Approves every loan and strategy; small countries are grouped into constituencies.")},
            {"k": ("Le président", "The President"), "h": ("Toujours un Américain", "Always an American"), "p": ("Pendant qu'un Européen dirige le FMI, selon une répartition tacite depuis 1944.", "While a European runs the IMF, under a tacit arrangement dating from 1944.")},
            {"k": ("Les prêts et les dons", "Loans and grants"), "h": ("Selon le revenu", "By income level"), "p": ("Prêts aux conditions de marché pour les pays intermédiaires, prêts à taux zéro et dons pour les plus pauvres.", "Market-based loans for middle-income countries, zero-interest loans and grants for the poorest.")},
        ],
        "callout": ("La Banque mondiale finance le développement sur le long terme, quand le FMI intervient pour stabiliser des économies en crise.", "The World Bank finances long-term development, while the IMF steps in to stabilise economies in crisis."),
        "src": [("Banque mondiale, organisation", "https://www.banquemondiale.org/fr/about/leadership"), ("Wikipédia, Banque mondiale", "https://en.wikipedia.org/wiki/World_Bank")],
    },
    "gov": {
        "intro": ("La direction du Groupe au 6 décembre 2026.", "The Group's leadership on 6 December 2026."),
        "people": [
            {"role": ("Président du Groupe de la Banque mondiale", "President of the World Bank Group"), "name": "Ajay Banga", "photo": "Ajay Banga",
             "text": ("Ancien patron de Mastercard, né en Inde et naturalisé américain. Proposé par Joe Biden, seul candidat, il a lancé une réforme pour prêter davantage et plus vite.", "Former Mastercard chief executive, born in India and a naturalised American. Nominated by Joe Biden as the only candidate, he launched a reform to lend more and faster."),
             "facts": [(("En fonction depuis", "In office since"), ("2 juin 2023", "2 June 2023")), (("Fin du mandat", "Term ends"), ("Juin 2028", "June 2028"))]},
        ],
        "callout": ("Le président dirige les cinq institutions du Groupe et préside leurs conseils d'administration.", "The President leads all five institutions of the Group and chairs their boards."),
        "src": [("Wikipédia, président du Groupe de la Banque mondiale", "https://en.wikipedia.org/wiki/President_of_the_World_Bank_Group")],
    },
    "parties": {
        "intro": ("Le « Groupe de la Banque mondiale » réunit cinq institutions ; on appelle « Banque mondiale » les deux premières.", "The “World Bank Group” has five institutions; the first two are what is called the “World Bank”."),
        "list": [
            (("Banque internationale pour la reconstruction et le développement", "International Bank for Reconstruction and Development"), ("BIRD", "IBRD"), ("Pays à revenu intermédiaire", "Middle-income countries"), ("Prêts à long terme aux États, de l'Inde au Brésil en passant par l'Ukraine.", "Long-term loans to governments, from India to Brazil and Ukraine.")),
            (("Association internationale de développement", "International Development Association"), ("IDA", "IDA"), ("Pays les plus pauvres", "Poorest countries"), ("Dons et prêts sans intérêt pour environ 75 pays, dont plus de la moitié en Afrique.", "Grants and interest-free loans for about 75 countries, more than half of them in Africa.")),
            (("Société financière internationale", "International Finance Corporation"), ("SFI", "IFC"), ("Secteur privé", "Private sector"), ("Investit dans des entreprises privées des pays en développement.", "Invests in private companies in developing countries.")),
            (("Agence multilatérale de garantie des investissements", "Multilateral Investment Guarantee Agency"), ("MIGA", "MIGA"), ("Garanties", "Guarantees"), ("Assure les investisseurs contre les risques politiques.", "Insures investors against political risk.")),
            (("Centre international pour le règlement des différends relatifs aux investissements", "International Centre for Settlement of Investment Disputes"), ("CIRDI", "ICSID"), ("Arbitrage", "Arbitration"), ("Tranche les litiges entre investisseurs étrangers et États.", "Settles disputes between foreign investors and states.")),
        ],
        "src": [("Banque mondiale, institutions du Groupe", "https://www.banquemondiale.org/fr/who-we-are")],
    },
    "elections": {
        "intro": ("Le président est choisi par le Conseil des administrateurs, sur proposition américaine en pratique.", "The President is chosen by the Board of Executive Directors, on a US nomination in practice."),
        "list": [
            {"k": ("Nomination d'Ajay Banga, mai 2023", "Ajay Banga's appointment, May 2023"), "h": ("Sans concurrent", "Unopposed"),
             "p": ("Après le départ anticipé de David Malpass, critiqué pour ses positions sur le climat, Ajay Banga a été le seul candidat présenté.",
                   "After the early departure of David Malpass, criticised for his stance on climate, Ajay Banga was the only candidate put forward."),
             "src": [("Wikipédia, Ajay Banga", "https://en.wikipedia.org/wiki/Ajay_Banga")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La crise énergétique", "The energy crisis"), ("Le choc pétrolier de 2026 menace les progrès contre la pauvreté dans les pays importateurs.", "The 2026 oil shock threatens progress against poverty in importing countries.")),
            (("Le climat", "Climate"), ("Combien prêter pour la transition énergétique, et faut-il encore financer le gaz ou le nucléaire ? Le débat oppose les actionnaires.", "How much to lend for the energy transition, and should gas or nuclear still be financed? Shareholders disagree.")),
            (("L'argent", "Money"), ("Les grands actionnaires hésitent à augmenter le capital et l'aide publique au développement recule dans plusieurs pays riches.", "Major shareholders hesitate to raise capital and official development aid is falling in several rich countries.")),
            (("La gouvernance", "Governance"), ("Les pays émergents demandent plus de voix et la fin du monopole américain sur la présidence.", "Emerging economies want more votes and an end to the US monopoly on the presidency.")),
        ],
        "src": [("Banque mondiale", "https://www.banquemondiale.org/fr/home"), ("Wikipédia, Banque mondiale", "https://en.wikipedia.org/wiki/World_Bank")],
    },
    "history": [
        ("1944", ("Conférence de Bretton Woods.", "Bretton Woods conference.")),
        ("1947", ("Premier prêt, à la France, pour sa reconstruction.", "First loan, to France, for reconstruction.")),
        ("1960", ("Création de l'Association internationale de développement pour les pays les plus pauvres.", "The International Development Association is created for the poorest countries.")),
        ("1980", ("Premiers prêts d'« ajustement structurel », très critiqués.", "First “structural adjustment” loans, heavily criticised.")),
        ("1996", ("Initiative d'allègement de la dette des pays pauvres très endettés.", "Debt relief initiative for heavily indebted poor countries.")),
        ("2023", ("Ajay Banga président ; nouvelle mission « sur une planète vivable ».", "Ajay Banga becomes President; new “livable planet” mission.")),
    ],
    "lexicon": [
        (("IDA", "IDA"), ("Le guichet de la Banque pour les pays les plus pauvres, financé par les dons des pays riches.", "The Bank's window for the poorest countries, funded by rich countries' contributions.")),
        (("Circonscription", "Constituency"), ("Groupe de pays qui partagent un siège au conseil d'administration.", "A group of countries sharing a seat on the Board.")),
        (("Banque multilatérale de développement", "Multilateral development bank"), ("Banque publique détenue par plusieurs États, comme la Banque africaine de développement.", "A public bank owned by several states, such as the African Development Bank.")),
    ],
    "sources": [
        (("Banque mondiale, site officiel", "World Bank, official site"), "https://www.banquemondiale.org/fr/home"),
        (("Wikipédia : Groupe de la Banque mondiale", "Wikipedia: World Bank Group"), "https://en.wikipedia.org/wiki/World_Bank_Group"),
        (("Wikipédia : Ajay Banga", "Wikipedia: Ajay Banga"), "https://en.wikipedia.org/wiki/Ajay_Banga"),
    ],
}
