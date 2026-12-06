"""Archè · OMC / WTO. Vérifié le 6 décembre 2026."""
from common import D6, ISSUES_I
from c_un import ORG
from c_g7 import S

WTO = {
    "name": ("Organisation mondiale du commerce", "World Trade Organization"),
    "date": D6,
    "region": ORG,
    "own_titles": True,
    "desc": ("L'OMC en clair : 166 membres, des règles communes pour le commerce, le consensus, l'organe d'appel paralysé depuis 2019, Ngozi Okonjo-Iweala et la conférence de Yaoundé de 2026. Archè, une création Nova Civic.",
             "The WTO explained: 166 members, common rules for trade, consensus, the Appellate Body paralysed since 2019, Ngozi Okonjo-Iweala and the 2026 Yaoundé conference. Archè, a Nova Civic creation."),
    "flag": ["#004b87", "#7fb2d9", "#004b87"],
    "lead": ("L'arbitre du commerce mondial : ses membres s'engagent à ne pas discriminer leurs partenaires et à plafonner leurs droits de douane, et peuvent porter leurs litiges devant elle. Mais ses règles sont mises à rude épreuve par la guerre commerciale, et son tribunal d'appel ne fonctionne plus depuis 2019.",
             "The referee of world trade: its members commit not to discriminate between partners and to cap their tariffs, and can bring their disputes before it. But its rules are under heavy strain from the trade war, and its appeals court has not worked since 2019."),
    "facts": [
        (("Nature", "Nature"), ("Organisation internationale", "International organisation"), ("Hors du système de l'ONU", "Outside the UN system")),
        (("Membres", "Members"), ("166", "166"), ("Dont l'UE, Hong Kong, Macao et Taïwan", "Including the EU, Hong Kong, Macao and Taiwan")),
        (("Directrice générale", "Director-General"), ("Ngozi Okonjo-Iweala", "Ngozi Okonjo-Iweala"), ("Depuis le 1er mars 2021, second mandat jusqu'en 2029", "Since 1 March 2021, second term until 2029")),
        (("Décisions", "Decisions"), ("Par consensus", "By consensus"), ("Chaque membre peut bloquer", "Any member can block")),
        (("Dernière conférence ministérielle", "Latest Ministerial Conference"), ("Yaoundé, mars 2026", "Yaoundé, March 2026"), ("Sans déclaration finale", "With no final declaration")),
        (("Création", "Founded"), ("1er janvier 1995", "1 January 1995"), ("Succède au GATT de 1947", "Succeeds the 1947 GATT")),
        (("Siège", "Headquarters"), ("Genève", "Geneva"), ("Centre William Rappard", "Centre William Rappard")),
        (("Organe d'appel", "Appellate Body"), ("Paralysé", "Paralysed"), ("Depuis décembre 2019, faute de juges", "Since December 2019, for lack of judges")),
    ],
    "sections": S(None, ("Les accords", "The agreements"), ("Conférences et nominations", "Conferences and appointments")),
    "agenda": {
        "next": [
            {"d": ("2027", "2027"), "h": ("Négociations sur la réforme", "Reform negotiations"), "p": ("Cinq ambassadeurs pilotent depuis juin 2026 les discussions sur le consensus, le développement, les subventions et les nouveaux sujets.", "Since June 2026 five ambassadors have been steering talks on consensus, development, subsidies and new issues."), "hot": True},
            {"d": ("2028", "2028"), "h": ("15e conférence ministérielle", "15th Ministerial Conference"), "p": ("La conférence doit se réunir au moins tous les deux ans ; le lieu reste à fixer.", "The conference must meet at least every two years; the venue is still to be decided.")},
            {"d": ("31 août 2029", "31 August 2029"), "h": ("Fin du mandat de Ngozi Okonjo-Iweala", "End of Ngozi Okonjo-Iweala's term"), "p": ("Le directeur général est nommé pour quatre ans, renouvelable une fois.", "The Director-General is appointed for four years, renewable once.")},
        ],
        "next_src": [("Wikipédia, OMC", "https://en.wikipedia.org/wiki/World_Trade_Organization")],
        "news": [
            {"d": ("26 juin 2026", "26 June 2026"), "h": ("Feuille de route pour la réforme", "Reform roadmap"), "p": ("Le Conseil général adopte des lignes directrices et nomme cinq facilitateurs, de la Malaisie, du Japon, du Botswana, du Pérou et du Kazakhstan.", "The General Council adopts guidelines and appoints five facilitators, from Malaysia, Japan, Botswana, Peru and Kazakhstan.")},
            {"d": ("26-29 mars 2026", "26-29 March 2026"), "h": ("Conférence de Yaoundé", "Yaoundé conference"), "p": ("La 14e conférence ministérielle, au Cameroun, ne parvient pas à adopter de déclaration : trois décisions seulement sont renvoyées à Genève.", "The 14th Ministerial Conference, in Cameroon, fails to adopt a declaration: only three decisions are sent back to Geneva.")},
            {"d": ("Avril 2025", "April 2025"), "h": ("Droits de douane américains", "US tariffs"), "p": ("Les hausses de droits de douane décidées par Washington remettent en cause le principe de non-discrimination et poussent de nombreux pays à négocier des accords bilatéraux.", "Tariff increases decided by Washington challenge the non-discrimination principle and push many countries to negotiate bilateral deals.")},
        ],
        "src": [("Wikipédia, OMC", "https://en.wikipedia.org/wiki/World_Trade_Organization"), ("OMC", "https://www.wto.org/indexfr.htm")],
    },
    "regime": {
        "intro": ("Trois missions : négocier des règles, les surveiller et régler les différends entre membres.", "Three missions: negotiating rules, monitoring them and settling disputes between members."),
        "cards": [
            {"k": ("La conférence ministérielle", "The Ministerial Conference"), "h": ("L'autorité suprême", "The highest authority"), "p": ("Les ministres du Commerce des 166 membres, au moins tous les deux ans.", "Trade ministers of the 166 members, at least every two years.")},
            {"k": ("Le Conseil général", "The General Council"), "h": ("À Genève", "In Geneva"), "p": ("Les ambassadeurs, qui prennent les décisions entre deux conférences. Présidé en 2026 par la Néo-Zélandaise Clare Kelly.", "Ambassadors, who take decisions between conferences. Chaired in 2026 by New Zealand's Clare Kelly.")},
            {"k": ("Le règlement des différends", "Dispute settlement"), "h": ("Panels et appel", "Panels and appeals"), "p": ("Des panels d'experts tranchent les litiges ; l'appel est bloqué, alors une partie des membres a créé un mécanisme provisoire d'arbitrage.", "Expert panels rule on disputes; appeals are blocked, so some members set up an interim arbitration mechanism.")},
            {"k": ("La nation la plus favorisée", "Most-favoured nation"), "h": ("Le principe de base", "The basic principle"), "p": ("Un avantage accordé à un membre doit l'être à tous, sauf accords de libre-échange ou préférences pour les pays pauvres.", "An advantage granted to one member must go to all, except in free-trade agreements or preferences for poor countries.")},
            {"k": ("Le consensus", "Consensus"), "h": ("Un membre, un veto", "One member, one veto"), "p": ("C'est pour cela que les grandes négociations, comme le cycle de Doha lancé en 2001, n'aboutissent pas.", "That is why major negotiations, like the Doha Round launched in 2001, fail to conclude.")},
            {"k": ("Le secrétariat", "The Secretariat"), "h": ("Environ 630 personnes", "About 630 staff"), "p": ("Dirigé par la directrice générale, il n'a aucun pouvoir de décision propre.", "Led by the Director-General, it has no decision-making power of its own.")},
        ],
        "callout": ("Contrairement au FMI ou à la Banque mondiale, chaque membre de l'OMC a le même poids, du plus petit pays aux États-Unis.", "Unlike the IMF or the World Bank, every WTO member has the same weight, from the smallest country to the United States."),
        "src": [("OMC, qui nous sommes", "https://www.wto.org/french/thewto_f/thewto_f.htm"), ("Wikipédia, OMC", "https://en.wikipedia.org/wiki/World_Trade_Organization")],
    },
    "gov": {
        "intro": ("La direction de l'organisation au 6 décembre 2026.", "The organisation's leadership on 6 December 2026."),
        "people": [
            {"role": ("Directrice générale de l'OMC", "WTO Director-General"), "name": "Ngozi Okonjo-Iweala", "photo": "Ngozi Okonjo-Iweala",
             "text": ("Économiste nigériane et américaine, deux fois ministre des Finances du Nigeria et ancienne numéro deux de la Banque mondiale. Première femme et première Africaine à diriger l'OMC, reconduite sans concurrent en 2024.", "Nigerian-American economist, twice Nigeria's finance minister and former World Bank number two. The first woman and first African to lead the WTO, reappointed unopposed in 2024."),
             "facts": [(("En fonction depuis", "In office since"), ("1er mars 2021", "1 March 2021")), (("Fin du mandat", "Term ends"), ("31 août 2029", "31 August 2029"))]},
        ],
        "extra": [{"k": ("Présidente du Conseil général", "Chair of the General Council"), "name": "Clare Kelly", "p": ("Ambassadrice de Nouvelle-Zélande, elle préside l'organe de décision permanent en 2026.", "New Zealand's ambassador, she chairs the standing decision-making body in 2026."), "wide": True}],
        "src": [("OMC, directrice générale", "https://www.wto.org/french/thewto_f/dg_f/dg_f.htm"), ("Wikipédia, OMC", "https://en.wikipedia.org/wiki/World_Trade_Organization")],
    },
    "parties": {
        "intro": ("Les accords de l'OMC couvrent les marchandises, les services et la propriété intellectuelle.", "WTO agreements cover goods, services and intellectual property."),
        "list": [
            (("Accord général sur les tarifs douaniers et le commerce", "General Agreement on Tariffs and Trade"), "GATT", ("Marchandises", "Goods"), ("Le texte de 1947, intégré à l'OMC : plafonds de droits de douane et non-discrimination.", "The 1947 text, folded into the WTO: tariff ceilings and non-discrimination.")),
            (("Accord général sur le commerce des services", "General Agreement on Trade in Services"), ("AGCS", "GATS"), ("Services", "Services"), ("Banque, télécoms, transport : chaque membre choisit les secteurs qu'il ouvre.", "Banking, telecoms, transport: each member chooses which sectors to open.")),
            (("Propriété intellectuelle", "Intellectual property"), ("ADPIC", "TRIPS"), ("Brevets, marques", "Patents, trademarks"), ("Normes minimales de protection, au cœur des débats sur les vaccins pendant le Covid.", "Minimum protection standards, at the heart of the vaccine debate during Covid.")),
            (("Agriculture", "Agriculture"), "", ("Subventions", "Subsidies"), ("Un des sujets les plus bloqués entre pays riches et pays en développement.", "One of the most deadlocked issues between rich and developing countries.")),
            (("Subventions à la pêche", "Fisheries subsidies"), "", ("Adopté en 2022", "Adopted in 2022"), ("Premier accord multilatéral centré sur l'environnement, interdisant les aides à la pêche illégale.", "The first multilateral agreement focused on the environment, banning subsidies for illegal fishing.")),
        ],
        "src": [("OMC, les accords", "https://www.wto.org/french/docs_f/legal_f/legal_f.htm")],
    },
    "elections": {
        "intro": ("Le directeur général est choisi par consensus du Conseil général.", "The Director-General is chosen by consensus of the General Council."),
        "list": [
            {"k": ("Reconduction de Ngozi Okonjo-Iweala, novembre 2024", "Ngozi Okonjo-Iweala reappointed, November 2024"), "h": ("Avant le retour de Donald Trump", "Before Donald Trump's return"),
             "p": ("Seule candidate, elle a été reconduite par anticipation pour un second mandat qui a commencé le 1er septembre 2025. En 2020, la première administration Trump avait bloqué sa nomination pendant plusieurs mois.",
                   "The only candidate, she was reappointed early for a second term that began on 1 September 2025. In 2020, the first Trump administration had blocked her appointment for several months."),
             "src": [("Wikipédia, Ngozi Okonjo-Iweala", "https://en.wikipedia.org/wiki/Ngozi_Okonjo-Iweala")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La guerre commerciale", "The trade war"), ("Les droits de douane américains et les représailles s'écartent des engagements pris à l'OMC, sans que l'organisation puisse trancher en appel.", "US tariffs and retaliation stray from WTO commitments, while the organisation cannot rule on appeal.")),
            (("L'organe d'appel", "The Appellate Body"), ("Washington bloque depuis 2019 la nomination des juges, reprochant à l'organe d'outrepasser son mandat.", "Since 2019 Washington has blocked judges' appointments, accusing the body of overstepping its mandate.")),
            (("La Chine", "China"), ("Subventions publiques et statut de « pays en développement » : les pays occidentaux réclament de nouvelles règles.", "State subsidies and “developing country” status: Western countries want new rules.")),
            (("La réforme", "Reform"), ("Le consensus, qui protège les petits pays, empêche aussi presque toute avancée.", "Consensus, which protects small countries, also prevents almost any progress.")),
        ],
        "src": [("OMC", "https://www.wto.org/indexfr.htm"), ("Wikipédia, OMC", "https://en.wikipedia.org/wiki/World_Trade_Organization")],
    },
    "history": [
        ("1947", ("Signature du GATT par 23 pays.", "23 countries sign the GATT.")),
        ("1986", ("Lancement du cycle d'Uruguay, qui aboutit à la création de l'OMC.", "Launch of the Uruguay Round, which leads to the WTO.")),
        ("1995", ("Naissance de l'OMC à Genève.", "The WTO is born in Geneva.")),
        ("1999", ("Conférence de Seattle, marquée par de grandes manifestations altermondialistes.", "Seattle conference, marked by huge alter-globalisation protests.")),
        ("2001", ("Entrée de la Chine ; lancement du cycle de Doha.", "China joins; the Doha Round is launched.")),
        ("2012", ("Entrée de la Russie.", "Russia joins.")),
        ("2019", ("L'organe d'appel cesse de fonctionner.", "The Appellate Body stops working.")),
        ("2026", ("Conférence de Yaoundé, au Cameroun, sans déclaration finale.", "Yaoundé conference, in Cameroon, with no final declaration.")),
    ],
    "lexicon": [
        (("Nation la plus favorisée", "Most-favoured nation"), ("Obligation d'accorder à tous les membres le meilleur traitement accordé à l'un d'eux.", "The obligation to give all members the best treatment granted to any one of them.")),
        (("Droit de douane consolidé", "Bound tariff"), ("Plafond qu'un membre s'engage à ne pas dépasser.", "A ceiling a member commits not to exceed.")),
        (("Panel", "Panel"), ("Groupe de trois experts qui tranche un différend en première instance.", "A group of three experts that rules on a dispute at first instance.")),
        (("MPIA", "MPIA"), ("Arrangement provisoire d'appel créé en 2020 par l'UE et une partie des membres.", "Interim appeal arrangement created in 2020 by the EU and some members.")),
    ],
    "sources": [
        (("OMC, site officiel", "WTO, official site"), "https://www.wto.org/indexfr.htm"),
        (("Wikipédia : OMC", "Wikipedia: WTO"), "https://en.wikipedia.org/wiki/World_Trade_Organization"),
        (("Wikipédia : Ngozi Okonjo-Iweala", "Wikipedia: Ngozi Okonjo-Iweala"), "https://en.wikipedia.org/wiki/Ngozi_Okonjo-Iweala"),
    ],
}
