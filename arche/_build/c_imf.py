"""Archè · FMI / IMF. Vérifié le 6 décembre 2026."""
from common import D6, ISSUES_I
from c_un import ORG
from c_g7 import S

IMF = {
    "name": ("Fonds monétaire international", "International Monetary Fund"),
    "date": D6,
    "region": ORG,
    "own_titles": True,
    "desc": ("Le FMI en clair : 191 pays membres, des voix proportionnelles aux quotes-parts, le droit de veto de fait des États-Unis, Kristalina Georgieva, les prêts et leurs conditions. Archè, une création Nova Civic.",
             "The IMF explained: 191 member countries, votes in proportion to quotas, the United States' de facto veto, Kristalina Georgieva, loans and their conditions. Archè, a Nova Civic creation."),
    "flag": ["#004c97", "#ffffff", "#004c97"],
    "lead": ("Le pompier de la finance mondiale : il surveille les économies, conseille les gouvernements et prête aux pays en crise de paiements, en échange de réformes. Au FMI, ce n'est pas un pays, une voix : le poids de chacun dépend de sa contribution, et les États-Unis peuvent bloquer seuls les grandes décisions.",
             "The firefighter of world finance: it monitors economies, advises governments and lends to countries in balance-of-payments crises, in exchange for reforms. At the IMF it is not one country, one vote: each member's weight depends on its contribution, and the United States can single-handedly block major decisions."),
    "facts": [
        (("Nature", "Nature"), ("Institution financière", "Financial institution"), ("Agence spécialisée des Nations unies", "Specialised agency of the United Nations")),
        (("Membres", "Members"), ("191 pays", "191 countries"), ("190 États de l'ONU et le Kosovo", "190 UN states and Kosovo")),
        (("Directrice générale", "Managing Director"), ("Kristalina Georgieva", "Kristalina Georgieva"), ("Depuis le 1er octobre 2019, second mandat depuis 2024", "Since 1 October 2019, second term since 2024")),
        (("Premier actionnaire", "Largest shareholder"), ("États-Unis", "United States"), ("16,5 % des voix, assez pour un veto", "16.5% of the votes, enough for a veto")),
        (("Majorité requise", "Required majority"), ("85 % des voix", "85% of votes"), ("Pour les décisions les plus importantes", "For the most important decisions")),
        (("Création", "Founded"), ("Bretton Woods, 1944", "Bretton Woods, 1944"), ("En même temps que la Banque mondiale", "At the same time as the World Bank")),
        (("Siège", "Headquarters"), ("Washington", "Washington"), ("En face de la Banque mondiale", "Across the street from the World Bank")),
        (("Prochaine échéance", "Next milestone"), ("Avril 2027", "April 2027"), ("Réunions de printemps à Washington", "Spring Meetings in Washington")),
    ],
    "sections": S(("Les voix", "Voting power"), ("Les outils", "The tools"), ("Nominations", "Appointments")),
    "agenda": {
        "next": [
            {"d": ("Janvier 2027", "January 2027"), "h": ("Mise à jour des perspectives mondiales", "World outlook update"), "p": ("Le FMI révise ses prévisions de croissance trois mois après ses Perspectives d'octobre.", "The IMF revises its growth forecasts three months after its October Outlook.")},
            {"d": ("Avril 2027", "April 2027"), "h": ("Réunions de printemps", "Spring Meetings"), "p": ("Avec la Banque mondiale, à Washington : ministres des Finances et banquiers centraux du monde entier.", "With the World Bank, in Washington: finance ministers and central bankers from around the world."), "hot": True},
            {"d": ("Octobre 2027", "October 2027"), "h": ("Assemblées annuelles", "Annual Meetings"), "p": ("Elles ont lieu deux années sur trois à Washington, la troisième dans un autre pays membre.", "They are held in Washington two years out of three, and in another member country the third.")},
        ],
        "next_src": [("FMI, calendrier", "https://www.imf.org/en/News/Seminars/Conferences"), ("Wikipédia, assemblées annuelles", "https://en.wikipedia.org/wiki/Annual_Meetings_of_the_International_Monetary_Fund_and_the_World_Bank_Group")],
        "news": [
            {"d": ("12-18 octobre 2026", "12-18 October 2026"), "h": ("Assemblées annuelles de Bangkok", "Bangkok Annual Meetings"), "p": ("Le FMI et la Banque mondiale se réunissent en Thaïlande, en pleine crise énergétique liée à la guerre au Moyen-Orient.", "The IMF and the World Bank meet in Thailand, amid the energy crisis caused by the war in the Middle East.")},
            {"d": ("Juillet 2026", "July 2026"), "h": ("Prévision de croissance mondiale à 3 %", "World growth forecast at 3%"), "p": ("Pour 2026, et 3,4 % pour 2027, malgré le choc pétrolier provoqué par la fermeture du détroit d'Ormuz.", "For 2026, and 3.4% for 2027, despite the oil shock caused by the closure of the Strait of Hormuz.")},
            {"d": ("Avril 2025", "April 2025"), "h": ("20 milliards de dollars pour l'Argentine", "$20 billion for Argentina"), "p": ("Nouveau programme pour le premier débiteur du Fonds, qui soutient les réformes de Javier Milei.", "A new programme for the Fund's largest debtor, backing Javier Milei's reforms.")},
        ],
        "src": [("Wikipédia, impact économique de la guerre de 2026", "https://en.wikipedia.org/wiki/Economic_impact_of_the_2026_Iran_war"), ("FMI", "https://www.imf.org/fr/")],
    },
    "regime": {
        "intro": ("Chaque pays verse une quote-part, qui fixe à la fois ce qu'il apporte, ce qu'il peut emprunter et son poids dans les votes.", "Each country pays a quota, which sets what it contributes, what it can borrow and its weight in votes."),
        "cards": [
            {"k": ("Le Conseil des gouverneurs", "The Board of Governors"), "h": ("Les ministres", "The ministers"), "p": ("Un gouverneur par pays, en général le ministre des Finances ou le gouverneur de la banque centrale. Il se réunit une fois par an.", "One governor per country, usually the finance minister or central bank governor. It meets once a year.")},
            {"k": ("Le Conseil d'administration", "The Executive Board"), "h": ("25 administrateurs", "25 Executive Directors"), "p": ("Il siège en permanence à Washington et approuve les prêts. Les grands pays ont leur propre siège, les autres se regroupent.", "It sits permanently in Washington and approves loans. Large countries have their own seat, the others group together.")},
            {"k": ("La directrice générale", "The Managing Director"), "h": ("Toujours un Européen", "Always a European"), "p": ("Par un accord tacite, l'Europe choisit la tête du FMI et les États-Unis celle de la Banque mondiale.", "By tacit agreement, Europe picks the head of the IMF and the United States the head of the World Bank.")},
            {"k": ("Les quotes-parts", "Quotas"), "h": ("Le poids de chacun", "Each country's weight"), "p": ("Revues tous les cinq ans environ ; les pays émergents réclament un poids correspondant à leur économie.", "Reviewed about every five years; emerging economies demand weight matching their economies.")},
        ],
        "callout": ("Le FMI n'aide pas au développement à long terme : c'est le rôle de la Banque mondiale. Lui intervient quand un pays ne peut plus payer ses importations ou sa dette extérieure.", "The IMF does not fund long-term development: that is the World Bank's job. It steps in when a country can no longer pay for its imports or foreign debt."),
        "src": [("FMI, gouvernance", "https://www.imf.org/fr/About/Factsheets/Sheets/2022/How-the-IMF-makes-decisions"), ("Wikipédia, FMI", "https://en.wikipedia.org/wiki/International_Monetary_Fund")],
    },
    "gov": {
        "intro": ("La direction du Fonds au 6 décembre 2026.", "The Fund's leadership on 6 December 2026."),
        "people": [
            {"role": ("Directrice générale du FMI", "IMF Managing Director"), "name": "Kristalina Georgieva", "photo": "Kristalina Georgieva",
             "text": ("Économiste bulgare, ancienne commissaire européenne et directrice générale de la Banque mondiale. Reconduite pour un second mandat de cinq ans en 2024.", "Bulgarian economist, former European Commissioner and World Bank CEO. Reappointed for a second five-year term in 2024."),
             "facts": [(("En fonction depuis", "In office since"), ("1er octobre 2019", "1 October 2019")), (("Fin du mandat", "Term ends"), ("2029", "2029"))]},
        ],
        "extra": [{"k": ("Premier directeur général adjoint", "First Deputy Managing Director"), "name": "Dan Katz", "p": ("Ancien chef de cabinet du secrétaire américain au Trésor. Par tradition, le numéro deux du FMI est américain.", "Former chief of staff to the US Treasury Secretary. By tradition, the IMF's number two is American."), "wide": True}],
        "src": [("FMI, direction", "https://www.imf.org/en/About/senior-officials"), ("Wikipédia, FMI", "https://en.wikipedia.org/wiki/International_Monetary_Fund")],
    },
    "parl": {
        "intro": ("Chaque point représente 1 % des voix au FMI. Survolez-le (ou touchez-le sur téléphone) pour voir le pays.", "Each dot stands for 1% of IMF votes. Hover over it (or tap it on a phone) to see the country."),
        "chambers": [{
            "name": ("Répartition des voix", "Voting shares"), "meta": ("arrondie au point près", "rounded to the nearest point"), "rows": 5,
            "maj_t": ("Les grandes décisions demandent 85 % des voix : avec 16,5 %, les États-Unis peuvent les bloquer seuls.", "Major decisions need 85% of votes: with 16.5%, the United States can block them alone."),
            "groups": [["US", ("États-Unis", "United States"), 16, "#3c3b6e"], ["JP", ("Japon", "Japan"), 6, "#bc002d"], ["CN", ("Chine", "China"), 6, "#de2910"],
                       ["DE", ("Allemagne", "Germany"), 5, "#444444"], ["FR", "France", 4, "#0055a4"], ["UK", ("Royaume-Uni", "United Kingdom"), 4, "#012169"], ["AUT", ("185 autres pays", "185 other countries"), 59, "#a7adb8"]],
            "note": ("Les pays de l'Union européenne détiennent ensemble environ un quart des voix.", "EU countries together hold about a quarter of the votes."),
            "src": [("Wikipédia, quotes-parts et voix", "https://en.wikipedia.org/wiki/International_Monetary_Fund")],
        }],
    },
    "parties": {
        "intro": ("Trois métiers : surveiller, prêter, conseiller.", "Three jobs: monitoring, lending, advising."),
        "list": [
            (("La surveillance", "Surveillance"), "Article IV", ("Chaque pays", "Every country"), ("Un examen annuel de l'économie de chaque membre, publié dans la plupart des cas.", "An annual review of each member's economy, published in most cases.")),
            (("Les Perspectives de l'économie mondiale", "World Economic Outlook"), "WEO", ("Deux fois par an", "Twice a year"), ("Les prévisions de croissance les plus suivies au monde.", "The world's most closely watched growth forecasts.")),
            (("Les prêts", "Lending"), ("Programmes", "Programmes"), ("Contre des réformes", "In exchange for reforms"), ("Le pays s'engage sur des objectifs de déficit, de dette ou de réformes, vérifiés à chaque versement.", "The country commits to deficit, debt or reform targets, checked at each disbursement.")),
            (("Les droits de tirage spéciaux", "Special Drawing Rights"), "DTS", ("Une monnaie de réserve", "A reserve asset"), ("En 2021, 650 milliards de dollars de DTS ont été distribués pour faire face au Covid.", "In 2021, $650 billion of SDRs were allocated to cope with Covid.")),
            (("L'assistance technique", "Technical assistance"), "", ("Fiscalité, banques centrales…", "Tax, central banks…"), ("Formation et conseils aux administrations, surtout dans les pays à faible revenu.", "Training and advice to administrations, especially in low-income countries.")),
        ],
        "src": [("FMI, ce que nous faisons", "https://www.imf.org/fr/About")],
    },
    "elections": {
        "intro": ("La directrice générale est choisie par le Conseil d'administration, en pratique par consensus.", "The Managing Director is chosen by the Executive Board, in practice by consensus."),
        "list": [
            {"k": ("Reconduction de Kristalina Georgieva, 2024", "Kristalina Georgieva reappointed, 2024"), "h": ("Seule candidate", "The only candidate"),
             "p": ("Soutenue par les Européens, elle a été reconduite sans concurrent pour un mandat commencé le 1er octobre 2024.",
                   "Backed by the Europeans, she was reappointed unopposed for a term that began on 1 October 2024."),
             "src": [("Wikipédia, Kristalina Georgieva", "https://en.wikipedia.org/wiki/Kristalina_Georgieva")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le choc pétrolier de 2026", "The 2026 oil shock"), ("Les pays importateurs d'énergie, notamment en Afrique et en Asie, voient leur facture et leur inflation s'envoler.", "Energy-importing countries, notably in Africa and Asia, face soaring bills and inflation.")),
            (("La dette", "Debt"), ("De nombreux pays à faible revenu consacrent plus à leur dette qu'à la santé ou à l'éducation.", "Many low-income countries spend more on debt than on health or education.")),
            (("La gouvernance", "Governance"), ("La Chine, l'Inde ou le Brésil restent sous-représentés par rapport à leur poids économique.", "China, India and Brazil remain under-represented compared with their economic weight.")),
            (("Les conditions des prêts", "Loan conditions"), ("Les critiques dénoncent l'austérité imposée ; le FMI met désormais en avant la protection des dépenses sociales.", "Critics denounce imposed austerity; the IMF now highlights protecting social spending.")),
        ],
        "src": [("FMI", "https://www.imf.org/fr/"), ("Wikipédia, FMI", "https://en.wikipedia.org/wiki/International_Monetary_Fund")],
    },
    "history": [
        ("1944", ("Conférence de Bretton Woods : création du FMI et de la Banque mondiale.", "Bretton Woods conference: the IMF and the World Bank are created.")),
        ("1971", ("Fin de la convertibilité du dollar en or.", "End of the dollar's convertibility into gold.")),
        ("1982", ("Crise de la dette en Amérique latine.", "Latin American debt crisis.")),
        ("1997", ("Crise financière asiatique : des programmes très contestés.", "Asian financial crisis: highly contested programmes.")),
        ("2010", ("Prêts à la Grèce avec l'UE et la BCE, au sein de la « troïka ».", "Loans to Greece with the EU and the ECB, as part of the “troika”.")),
        ("2021", ("Distribution record de droits de tirage spéciaux pendant le Covid.", "Record SDR allocation during Covid.")),
        ("2025", ("Programme de 20 milliards de dollars pour l'Argentine.", "$20 billion programme for Argentina.")),
    ],
    "lexicon": [
        (("Quote-part", "Quota"), ("Contribution d'un pays, qui détermine ses droits de vote et d'emprunt.", "A country's contribution, which determines its voting and borrowing rights.")),
        (("Conditionnalité", "Conditionality"), ("Les réformes exigées en échange d'un prêt.", "The reforms required in exchange for a loan.")),
        (("Balance des paiements", "Balance of payments"), ("Ensemble des échanges d'un pays avec le reste du monde.", "All of a country's transactions with the rest of the world.")),
        (("DTS", "SDR"), ("Droit de tirage spécial, actif de réserve créé par le FMI.", "Special Drawing Right, a reserve asset created by the IMF.")),
    ],
    "sources": [
        (("FMI, site officiel", "IMF, official site"), "https://www.imf.org/fr/"),
        (("Wikipédia : FMI", "Wikipedia: IMF"), "https://en.wikipedia.org/wiki/International_Monetary_Fund"),
        (("Wikipédia : assemblées annuelles", "Wikipedia: Annual Meetings"), "https://en.wikipedia.org/wiki/Annual_Meetings_of_the_International_Monetary_Fund_and_the_World_Bank_Group"),
    ],
}
