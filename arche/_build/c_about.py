"""Archè · pages « about » : la naissance, le rôle réel et l'histoire d'une institution.
Adresse : /arche/fr/<fiche>/about/ et /arche/<fiche>/about/. Vérifié le 6 décembre 2026.

Chaque page : lead, chiffres clés, puis des sections (texte suivi, frise, cartes, encadré),
des idées reçues et les sources. Tous les textes sont en (français, anglais).
"""
from common import D6

TREATIES = ("Traités de l'UE (EUR-Lex)", "https://eur-lex.europa.eu/collection/eu-law/treaties/treaties-force.html")
CVCE = ("CVCE.eu, Université du Luxembourg", "https://www.cvce.eu/")

T_BIRTH = ("Sa naissance", "How it was born")
T_TREATY = ("Ce que disent les textes aujourd'hui", "What the texts say today")
T_REAL = ("Son rôle réel", "Its real role")
T_MOMENTS = ("Les moments qui l'ont façonné", "The moments that shaped it")
T_DEBATE = ("Critiques et débats", "Criticism and debate")

ABOUT = {}

# ------------------------------------------------------------------------------------------------
ABOUT["euco"] = {
    "date": D6,
    "lead": ("Né d'une simple habitude de se réunir, le Conseil européen est devenu le lieu où se tranchent les crises de l'Union. Comment des sommets informels se sont imposés au sommet de l'Europe.",
             "Born from a simple habit of meeting, the European Council has become the place where the Union's crises are settled. How informal summits rose to the top of Europe."),
    "facts": [
        (("Premier sommet régulier", "First regular summit"), ("Dublin, mars 1975", "Dublin, March 1975"), ("Décidé à Paris en décembre 1974", "Decided in Paris in December 1974")),
        (("Institution officielle", "Formal institution"), ("1er décembre 2009", "1 December 2009"), ("Avec le traité de Lisbonne", "With the Treaty of Lisbon")),
        (("Présidents permanents", "Permanent Presidents"), ("Quatre", "Four"), ("Van Rompuy, Tusk, Michel, Costa", "Van Rompuy, Tusk, Michel, Costa")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("Les traités fondateurs des années 1950 ne prévoient aucune réunion des chefs d'État ou de gouvernement. Les Communautés sont conçues autour d'une Haute Autorité, puis d'une Commission, et d'un Conseil de ministres. Mais dès les années 1960, les dirigeants se retrouvent lors de « sommets » ponctuels, comme celui de La Haye en 1969, qui relance l'élargissement et l'union économique.",
              "The founding treaties of the 1950s provide for no meetings of heads of state or government. The Communities are built around a High Authority, then a Commission, and a Council of ministers. But from the 1960s, leaders meet at occasional “summits”, such as The Hague in 1969, which relaunches enlargement and economic union."),
             ("En décembre 1974, au sommet de Paris, le président français Valéry Giscard d'Estaing obtient que ces rencontres deviennent régulières. La même réunion décide aussi d'élire le Parlement européen au suffrage direct : un équilibre entre l'Europe des États et l'Europe des citoyens. La première réunion du nouveau « Conseil européen » se tient à Dublin en mars 1975.",
              "In December 1974, at the Paris summit, French President Valéry Giscard d'Estaing secures regular meetings. The same summit also decides to elect the European Parliament by direct vote: a balance between a Europe of states and a Europe of citizens. The first meeting of the new “European Council” takes place in Dublin in March 1975."),
             ("Pendant trente-cinq ans, il fonctionne sans être une institution. L'Acte unique de 1986 le mentionne, le traité de Maastricht de 1992 lui confie l'impulsion de l'Union, et il est présidé à tour de rôle par le dirigeant du pays qui assure la présidence du Conseil. Le traité de Lisbonne, en 2009, en fait enfin une institution, avec un président élu pour deux ans et demi.",
              "For thirty-five years it operates without being an institution. The 1986 Single European Act mentions it, the 1992 Maastricht Treaty gives it the task of providing the Union's impetus, and it is chaired in turn by the leader of the country holding the Council presidency. The Treaty of Lisbon, in 2009, finally makes it an institution, with a President elected for two and a half years."),
         ],
         "tl": [("1961", ("Premiers sommets des Six, autour du plan Fouchet.", "First summits of the Six, around the Fouchet plan.")),
                ("1969", ("Sommet de La Haye : « achèvement, approfondissement, élargissement ».", "The Hague summit: “completion, deepening, enlargement”.")),
                ("1974", ("Sommet de Paris : les dirigeants se réuniront désormais régulièrement.", "Paris summit: leaders will now meet regularly.")),
                ("1975", ("Première réunion à Dublin.", "First meeting in Dublin.")),
                ("1986", ("Première mention dans un traité, l'Acte unique.", "First mention in a treaty, the Single Act.")),
                ("2009", ("Institution de l'Union, avec un président permanent.", "EU institution, with a permanent President."))],
         "src": [CVCE, ("Conseil européen, histoire", "https://www.consilium.europa.eu/fr/history/")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("L'article 15 du traité sur l'Union européenne et les articles 235 et 236 du traité sur le fonctionnement fixent son rôle.", "Article 15 of the Treaty on European Union and Articles 235 and 236 of the Functioning Treaty set its role."),
         "cards": [
             {"k": ("Article 15 TUE", "Article 15 TEU"), "h": ("Donner les impulsions", "Providing impetus"), "p": ("Il définit les orientations et les priorités politiques générales de l'Union.", "It defines the Union's general political directions and priorities.")},
             {"k": ("Article 15 TUE", "Article 15 TEU"), "h": ("Pas de lois", "No laws"), "p": ("Il « n'exerce pas de fonction législative » : ce rôle appartient au Parlement et au Conseil.", "It “shall not exercise legislative functions”: that role belongs to Parliament and the Council.")},
             {"k": ("Article 17 TUE", "Article 17 TEU"), "h": ("Proposer la présidence de la Commission", "Proposing the Commission President"), "p": ("À la majorité qualifiée, « en tenant compte des élections au Parlement européen ».", "By qualified majority, “taking into account the elections to the European Parliament”.")},
             {"k": ("Article 7 TUE", "Article 7 TEU"), "h": ("Constater une violation grave des valeurs", "Finding a serious breach of values"), "p": ("À l'unanimité, sans l'État concerné ; une étape vers la suspension de ses droits de vote.", "Unanimously, without the state concerned; a step towards suspending its voting rights.")},
             {"k": ("Article 48 TUE", "Article 48 TEU"), "h": ("Réviser les traités", "Revising the treaties"), "p": ("Il décide de convoquer une convention ou une conférence pour modifier les traités.", "It decides to convene a convention or conference to amend the treaties.")},
             {"k": ("Article 50 TUE", "Article 50 TEU"), "h": ("Encadrer une sortie", "Overseeing a withdrawal"), "p": ("Il fixe les orientations de la négociation avec un État qui quitte l'Union, comme le Royaume-Uni.", "It sets the guidelines for negotiating with a state leaving the Union, like the United Kingdom.")},
         ],
         "src": [TREATIES]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("Sur le papier, il ne fait que donner des orientations. Dans les faits, c'est lui qui débloque ce que les ministres n'arrivent pas à trancher. Quand un dossier est trop politique, trop coûteux ou trop sensible pour un conseil des ministres, il « monte » au niveau des dirigeants. Les budgets pluriannuels, les plans de sauvetage de l'euro, le plan de relance de 2020 ou les sanctions contre la Russie se sont tous joués lors de sommets.",
              "On paper, it only gives directions. In practice, it unblocks what ministers cannot settle. When a file is too political, too costly or too sensitive for a ministers' meeting, it “goes up” to the leaders. Multiannual budgets, the euro rescue plans, the 2020 recovery plan and sanctions on Russia were all decided at summits."),
             ("Ses conclusions ne sont pas des lois, mais elles pèsent lourd : quand les 27 dirigeants « invitent la Commission » à présenter un texte, celle-ci s'exécute presque toujours. Les spécialistes parlent d'un « nouvel intergouvernementalisme » : une Union qui avance davantage par accord entre gouvernements que par délégation de pouvoirs à la Commission.",
              "Its conclusions are not laws, but they carry great weight: when the 27 leaders “invite the Commission” to present a proposal, it almost always does so. Scholars speak of a “new intergovernmentalism”: a Union that moves forward more through agreements between governments than through delegating power to the Commission."),
             ("La règle du consensus a un prix. Elle donne à chaque dirigeant un droit de blocage, utilisé pour obtenir des concessions. Pour contourner un veto, les dirigeants ont parfois agi entre eux, hors du cadre de l'Union, ou réservé une mesure aux États volontaires, comme le prêt de 90 milliards d'euros à l'Ukraine en décembre 2025.",
              "The consensus rule has a price. It gives each leader a power of veto, used to win concessions. To work around a veto, leaders have sometimes acted among themselves, outside the EU framework, or limited a measure to willing states, as with the €90 billion loan to Ukraine in December 2025."),
         ],
         "cards": [
             {"k": ("Ce qu'il pèse", "What it weighs"), "h": ("Le cap et les arbitrages", "Direction and trade-offs"), "p": ("Budget, élargissement, crises, nominations : les grandes décisions se négocient ici.", "Budget, enlargement, crises, appointments: the big decisions are negotiated here.")},
             {"k": ("Ce qu'il ne fait pas", "What it does not do"), "h": ("Écrire et voter les lois", "Drafting and passing laws"), "p": ("Le détail des textes reste l'affaire de la Commission, du Parlement et du Conseil.", "The detail of laws stays with the Commission, Parliament and the Council.")},
             {"k": ("Son point faible", "Its weak point"), "h": ("L'unanimité", "Unanimity"), "p": ("Un seul État peut retarder une décision pendant des mois.", "A single state can delay a decision for months.")},
         ],
         "src": [("Conseil européen, conclusions", "https://www.consilium.europa.eu/fr/european-council/conclusions/")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("1979-1984", "1979-1984"), "h": ("« I want my money back »", "“I want my money back”"), "p": ("Margaret Thatcher bloque les sommets pendant cinq ans jusqu'au « rabais » britannique obtenu à Fontainebleau en 1984.", "Margaret Thatcher stalls summits for five years until the British rebate secured at Fontainebleau in 1984.")},
             {"k": ("2010-2012", "2010-2012"), "h": ("La crise de l'euro", "The euro crisis"), "p": ("Des dizaines de sommets décident les plans d'aide à la Grèce, à l'Irlande et au Portugal, et un traité budgétaire signé en 2012.", "Dozens of summits decide rescue packages for Greece, Ireland and Portugal, and a fiscal treaty signed in 2012.")},
             {"k": ("2014", "2014"), "h": ("Un vote, pour la première fois", "A vote, for the first time"), "p": ("David Cameron et Viktor Orbán votent contre la candidature de Jean-Claude Juncker à la Commission : le consensus n'est plus la règle pour les nominations.", "David Cameron and Viktor Orbán vote against Jean-Claude Juncker for the Commission: consensus is no longer the rule for appointments.")},
             {"k": ("2016-2020", "2016-2020"), "h": ("Le Brexit", "Brexit"), "p": ("Les 27 dirigeants, sans le Royaume-Uni, fixent la ligne de la négociation et restent unis jusqu'à l'accord.", "The 27 leaders, without the United Kingdom, set the negotiating line and stay united until the deal.")},
             {"k": ("Juillet 2020", "July 2020"), "h": ("Le plan de relance", "The recovery plan"), "p": ("Après cinq jours et quatre nuits, les dirigeants acceptent pour la première fois un grand emprunt commun pour financer la sortie de la crise du Covid.", "After five days and four nights, leaders agree for the first time to large-scale joint borrowing to fund the recovery from Covid.")},
             {"k": ("2022-2025", "2022-2025"), "h": ("L'Ukraine", "Ukraine"), "p": ("Statut de candidat en 2022, ouverture des négociations en 2023 pendant que Viktor Orbán quitte la salle, aide de 50 milliards en 2024, prêt de 90 milliards en 2025.", "Candidate status in 2022, opening of talks in 2023 while Viktor Orbán leaves the room, €50 billion in aid in 2024, a €90 billion loan in 2025.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Trop de pouvoir pour les États ?", "Too much power for the states?"), ("Pour les uns, les sommets ont pris l'ascendant sur la Commission et marginalisé le Parlement. Pour les autres, ils sont légitimes : les dirigeants sont élus, et ils répondent de leurs choix devant leurs parlements nationaux.", "For some, summits have overshadowed the Commission and sidelined Parliament. For others, they are legitimate: leaders are elected and answer to their national parliaments.")),
             (("Des décisions prises la nuit", "Decisions made at night"), ("Les sommets se terminent souvent à l'aube, sur des compromis complexes. Les critiques dénoncent l'opacité ; les défenseurs y voient la seule façon d'accorder 27 pays.", "Summits often end at dawn, on complex compromises. Critics denounce the opacity; supporters see it as the only way to bring 27 countries together.")),
             (("Le président, utile ?", "Is the President useful?"), ("Les présidents permanents ont apporté de la continuité, mais leurs rivalités avec la présidence de la Commission, visibles sous Charles Michel, posent la question de « qui parle pour l'Europe ».", "Permanent Presidents have brought continuity, but rivalries with the Commission President, visible under Charles Michel, raise the question of “who speaks for Europe”.")),
             (("Des actes hors du droit de l'Union", "Acts outside EU law"), ("En 2017, le Tribunal de l'UE a jugé que la déclaration UE-Turquie sur les migrants de 2016 n'était pas un acte de l'Union mais des États : elle échappait donc à son contrôle.", "In 2017, the EU General Court ruled that the 2016 EU-Turkey statement on migrants was not an EU act but one of the states, and so outside its review.")),
         ]},
    ],
    "myths": [
        (("Le président du Conseil européen est le président de l'Europe.", "The European Council President is the President of Europe."), ("Il prépare et anime les sommets. Il ne gouverne pas, ne vote pas et ne peut rien décider seul.", "He prepares and runs summits. He does not govern, does not vote and cannot decide anything alone.")),
        (("Le Conseil européen fait les lois.", "The European Council makes laws."), ("Les traités le lui interdisent. Il demande des lois ; le Parlement et le Conseil de l'UE les adoptent.", "The treaties forbid it. It asks for laws; Parliament and the Council of the EU adopt them.")),
        (("C'est la même chose que le Conseil de l'Europe.", "It is the same as the Council of Europe."), ("Non : le Conseil de l'Europe est une organisation de 46 États, à Strasbourg, consacrée aux droits de l'homme.", "No: the Council of Europe is a 46-state organisation in Strasbourg devoted to human rights.")),
    ],
    "sources": [
        (("Traité sur l'Union européenne, article 15", "Treaty on European Union, Article 15"), "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:12016M015"),
        (("Conseil européen, histoire", "European Council, history"), "https://www.consilium.europa.eu/fr/history/"),
        (("CVCE.eu, le Conseil européen", "CVCE.eu, the European Council"), "https://www.cvce.eu/"),
        (("Tribunal de l'UE, ordonnances NF, NG et NM c. Conseil européen (2017)", "EU General Court, orders NF, NG and NM v European Council (2017)"), "https://curia.europa.eu/"),
        (("Wikipédia : Conseil européen", "Wikipedia: European Council"), "https://en.wikipedia.org/wiki/European_Council"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT["council"] = {
    "date": D6,
    "lead": ("Créé pour que les États gardent la main face à une autorité européenne indépendante, le Conseil est l'endroit où les gouvernements négocient chaque loi de l'Union. Son histoire est celle d'un long passage de l'unanimité au vote à la majorité.",
             "Created so that states would keep control over an independent European authority, the Council is where governments negotiate every EU law. Its history is a long shift from unanimity to majority voting."),
    "facts": [
        (("Créé en", "Created in"), ("1952", "1952"), ("Le Conseil spécial de ministres de la CECA", "The ECSC Special Council of Ministers")),
        (("Formations", "Configurations"), ("10", "10"), ("Mais une seule institution", "But a single institution")),
        (("Groupes de travail", "Working parties"), ("Environ 150", "About 150"), ("Où se négocie l'essentiel", "Where most of the bargaining happens")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("En 1950, la déclaration Schuman propose de confier le charbon et l'acier à une « Haute Autorité » indépendante des gouvernements. Les pays du Benelux, inquiets d'être dominés par les grands, obtiennent un contrepoids : un Conseil spécial de ministres, où chaque État est représenté. Il voit le jour en 1952 avec la Communauté européenne du charbon et de l'acier.",
              "In 1950, the Schuman Declaration proposes handing coal and steel to a “High Authority” independent of governments. The Benelux countries, worried about being dominated by the large states, secure a counterweight: a Special Council of Ministers, where every state is represented. It is set up in 1952 with the European Coal and Steel Community."),
             ("Les traités de Rome de 1957 inversent l'équilibre : dans la Communauté économique européenne, c'est le Conseil qui décide, sur proposition de la Commission. Le traité prévoit de passer progressivement au vote à la majorité qualifiée. En 1965, la France refuse ce passage et pratique la « chaise vide » pendant six mois. Le compromis de Luxembourg de janvier 1966 permet à un État d'invoquer des « intérêts très importants » pour exiger l'unanimité : un veto de fait pendant vingt ans.",
              "The 1957 Treaties of Rome reverse the balance: in the European Economic Community, the Council decides, on a Commission proposal. The treaty foresees a gradual move to qualified majority voting. In 1965, France refuses that move and leaves its chair empty for six months. The January 1966 Luxembourg compromise lets a state invoke “very important interests” to demand unanimity: a de facto veto for twenty years."),
             ("L'Acte unique européen de 1986 change la donne : pour construire le marché unique, la majorité qualifiée devient la règle dans de nombreux domaines. Les traités suivants l'étendent encore, tout en donnant au Parlement européen un pouvoir égal sur les lois. Depuis 1993, l'institution s'appelle Conseil de l'Union européenne.",
              "The 1986 Single European Act changes the game: to build the single market, qualified majority becomes the rule in many areas. Later treaties extend it further, while giving the European Parliament equal power over laws. Since 1993, the institution has been called the Council of the European Union."),
         ],
         "tl": [("1952", ("Conseil spécial de ministres de la CECA.", "ECSC Special Council of Ministers.")),
                ("1958", ("Conseil de la CEE et d'Euratom.", "Council of the EEC and Euratom.")),
                ("1965", ("La « chaise vide ».", "The “empty chair”.")),
                ("1967", ("Un Conseil unique pour les trois Communautés.", "A single Council for the three Communities.")),
                ("1986", ("La majorité qualifiée pour le marché unique.", "Qualified majority for the single market.")),
                ("2001", ("Traité de Nice : nouvelle pondération des voix, très disputée.", "Treaty of Nice: a new, hotly disputed weighting of votes.")),
                ("2014", ("La double majorité de Lisbonne s'applique.", "Lisbon's double majority applies."))],
         "src": [CVCE, ("Conseil de l'UE, histoire", "https://www.consilium.europa.eu/fr/history/")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("L'article 16 du traité sur l'UE et les articles 237 à 243 du traité sur le fonctionnement fixent son rôle et ses règles de vote.", "Article 16 of the Treaty on EU and Articles 237 to 243 of the Functioning Treaty set its role and voting rules."),
         "cards": [
             {"k": ("Article 16 TUE", "Article 16 TEU"), "h": ("Législateur et budget", "Legislator and budget"), "p": ("Avec le Parlement, il adopte les lois et le budget. Il coordonne les politiques et définit, avec le Conseil européen, la politique étrangère.", "With Parliament, it adopts laws and the budget. It coordinates policies and shapes foreign policy with the European Council.")},
             {"k": ("Article 16 TUE", "Article 16 TEU"), "h": ("Un ministre par État", "One minister per state"), "p": ("Chaque ministre engage son gouvernement et exerce son droit de vote.", "Each minister commits their government and casts its vote.")},
             {"k": ("Article 238 TFUE", "Article 238 TFEU"), "h": ("La double majorité", "The double majority"), "p": ("55 % des États représentant 65 % de la population ; 72 % des États lorsque le texte ne vient pas de la Commission.", "55% of states representing 65% of the population; 72% of states when the text does not come from the Commission.")},
             {"k": ("Article 16 TUE", "Article 16 TEU"), "h": ("Des débats publics", "Public debate"), "p": ("Quand il délibère sur un projet de loi, la séance est publique.", "When it deliberates on a draft law, the session is public.")},
         ],
         "src": [TREATIES]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("Les ministres ne négocient pas tout eux-mêmes. Un texte passe d'abord par l'un des quelque 150 groupes de travail, où des diplomates et des experts nationaux l'examinent ligne à ligne, puis par le Coreper, le comité des ambassadeurs des 27. Quand un accord est trouvé à ce niveau, les ministres l'adoptent sans débat, en « point A ». Seules les questions les plus politiques remontent réellement à leur table.",
              "Ministers do not negotiate everything themselves. A text first goes through one of some 150 working parties, where diplomats and national experts examine it line by line, then through Coreper, the committee of the 27 ambassadors. When agreement is reached there, ministers adopt it without debate, as an “A item”. Only the most political questions really reach their table."),
             ("Même quand la majorité qualifiée suffit, le Conseil cherche presque toujours le consensus. La grande majorité des lois est adoptée sans aucun vote contre : un pays isolé préfère obtenir des concessions plutôt que d'être mis en minorité. Les votes à la majorité sur des sujets sensibles restent rares et marquants, comme la relocalisation des demandeurs d'asile en 2015 ou le pacte sur la migration en 2024.",
              "Even when a qualified majority is enough, the Council almost always seeks consensus. The vast majority of laws are adopted with no vote against: an isolated country prefers to win concessions rather than be outvoted. Majority votes on sensitive subjects remain rare and striking, such as the relocation of asylum seekers in 2015 or the migration pact in 2024."),
             ("Face au Parlement, le Conseil est un négociateur redoutable : il arrive aux trilogues avec un mandat des 27 gouvernements, porté par la présidence tournante. C'est là, dans des réunions à huis clos, que se conclut l'essentiel des lois européennes.",
              "Facing Parliament, the Council is a formidable negotiator: it comes to trilogues with a mandate from 27 governments, carried by the rotating presidency. It is there, in closed-door meetings, that most EU laws are sealed."),
         ],
         "cards": [
             {"k": ("Ce qu'il pèse", "What it weighs"), "h": ("Un colégislateur incontournable", "An essential co-legislator"), "p": ("Aucune loi européenne n'est adoptée sans l'accord des gouvernements.", "No EU law is adopted without governments' agreement.")},
             {"k": ("Où tout se joue", "Where it happens"), "h": ("Coreper et groupes de travail", "Coreper and working parties"), "p": ("La plupart des compromis sont trouvés par les diplomates, avant les ministres.", "Most compromises are found by diplomats, before ministers.")},
             {"k": ("La culture maison", "House culture"), "h": ("Le consensus", "Consensus"), "p": ("Voter contre un partenaire reste une exception, même quand c'est possible.", "Outvoting a partner remains the exception, even when possible.")},
         ],
         "src": [("Conseil de l'UE, résultats des votes", "https://www.consilium.europa.eu/fr/general-secretariat/corporate-policies/transparency/open-data/voting-results/")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("1965-1966", "1965-1966"), "h": ("La chaise vide", "The empty chair"), "p": ("Le général de Gaulle refuse le vote à la majorité et le renforcement de la Commission : la crise se termine par le compromis de Luxembourg.", "General de Gaulle rejects majority voting and a stronger Commission: the crisis ends with the Luxembourg compromise.")},
             {"k": ("1986", "1986"), "h": ("Le marché unique", "The single market"), "p": ("La majorité qualifiée permet d'adopter en quelques années près de 300 textes pour supprimer les frontières intérieures.", "Qualified majority allows nearly 300 laws to be adopted in a few years to remove internal borders.")},
             {"k": ("2003", "2003"), "h": ("« Nice ou la mort »", "“Nice or death”"), "p": ("La Pologne et l'Espagne défendent les voix généreuses obtenues à Nice ; le débat retarde la Constitution européenne, puis le traité de Lisbonne.", "Poland and Spain defend the generous votes they won at Nice; the row delays the European Constitution, then the Lisbon Treaty.")},
             {"k": ("2015", "2015"), "h": ("Mis en minorité", "Outvoted"), "p": ("La relocalisation de 120 000 demandeurs d'asile est adoptée malgré l'opposition de la Hongrie, de la Roumanie, de la Slovaquie et de la Tchéquie.", "The relocation of 120,000 asylum seekers is adopted despite opposition from Hungary, Romania, Slovakia and Czechia.")},
             {"k": ("2018", "2018"), "h": ("Le droit de savoir", "The right to know"), "p": ("La Médiatrice européenne juge le processus législatif du Conseil insuffisamment transparent ; le Tribunal de l'UE ouvre l'accès aux documents de trilogue.", "The European Ombudsman finds the Council's legislative process insufficiently transparent; the EU General Court opens access to trilogue documents.")},
             {"k": ("2022", "2022"), "h": ("Les fonds de la Hongrie gelés", "Hungary's funds frozen"), "p": ("Pour la première fois, le Conseil applique le mécanisme de conditionnalité liée à l'État de droit.", "For the first time, the Council applies the rule-of-law conditionality mechanism.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Une « boîte noire » ?", "A “black box”?"), ("Les votes finaux sont publiés, mais les positions de chaque pays pendant la négociation le sont rarement. Les gouvernements défendent un espace de négociation confidentiel ; la Médiatrice et des ONG réclament plus d'ouverture.", "Final votes are published, but each country's positions during negotiation rarely are. Governments defend a confidential space to negotiate; the Ombudsman and NGOs demand more openness.")),
             (("Unanimité ou efficacité", "Unanimity or efficiency"), ("Sur les sanctions ou la fiscalité, un seul État peut bloquer. Plusieurs pays proposent d'étendre la majorité qualifiée ; d'autres, souvent plus petits, y voient leur meilleure protection.", "On sanctions or taxation, a single state can block. Several countries propose extending qualified majority voting; others, often smaller ones, see unanimity as their best protection.")),
             (("Qui contrôle les ministres ?", "Who holds ministers to account?"), ("Le Conseil n'est responsable devant aucun parlement européen : chaque ministre rend des comptes à son parlement national, avec une vigilance très variable selon les pays.", "The Council answers to no European parliament: each minister reports to their national parliament, with very uneven scrutiny across countries.")),
             (("Le blâme de Bruxelles", "Blaming Brussels"), ("Des gouvernements votent des textes à Bruxelles puis les présentent chez eux comme imposés. La publication des votes vise à limiter ce double discours.", "Governments vote for texts in Brussels, then present them at home as imposed. Publishing votes aims to limit this double talk.")),
         ]},
    ],
    "myths": [
        (("« Bruxelles » impose ses lois aux États.", "“Brussels” imposes its laws on the states."), ("Les gouvernements des États votent eux-mêmes chaque loi au Conseil, avec les députés européens.", "Member state governments themselves vote on every law in the Council, together with MEPs.")),
        (("Les petits pays ne pèsent rien.", "Small countries count for nothing."), ("La règle des 55 % des États et la culture du consensus leur donnent un poids supérieur à leur population.", "The 55%-of-states rule and the consensus culture give them more weight than their population.")),
        (("Les votes au Conseil sont secrets.", "Council votes are secret."), ("Pour les lois, les débats sont publics et le vote de chaque pays est publié en ligne.", "For laws, debates are public and each country's vote is published online.")),
    ],
    "sources": [
        (("Traité sur l'Union européenne, article 16", "Treaty on European Union, Article 16"), "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:12016M016"),
        (("Conseil de l'UE, histoire", "Council of the EU, history"), "https://www.consilium.europa.eu/fr/history/"),
        (("CVCE.eu, la crise de la chaise vide", "CVCE.eu, the empty chair crisis"), "https://www.cvce.eu/"),
        (("Médiatrice européenne, enquête OI/2/2017", "European Ombudsman, inquiry OI/2/2017"), "https://www.ombudsman.europa.eu/"),
        (("Tribunal de l'UE, De Capitani c. Parlement (T-540/15)", "EU General Court, De Capitani v Parliament (T-540/15)"), "https://curia.europa.eu/"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT["commission"] = {
    "date": D6,
    "lead": ("Héritière de la Haute Autorité imaginée par Jean Monnet, la Commission est le moteur de l'intégration européenne : elle propose, exécute et contrôle. Son poids réel a varié selon les présidents et les crises.",
             "Heir to the High Authority imagined by Jean Monnet, the Commission is the engine of European integration: it proposes, implements and polices. Its real weight has varied with presidents and crises."),
    "facts": [
        (("Ancêtre", "Ancestor"), ("La Haute Autorité", "The High Authority"), ("Créée en 1952, présidée par Jean Monnet", "Created in 1952, chaired by Jean Monnet")),
        (("Présidents depuis 1958", "Presidents since 1958"), ("13", "13"), ("De Walter Hallstein à Ursula von der Leyen", "From Walter Hallstein to Ursula von der Leyen")),
        (("Démission collective", "Collective resignation"), ("Une seule, en 1999", "Only one, in 1999"), ("La Commission Santer", "The Santer Commission")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("Le 9 mai 1950, Robert Schuman propose de placer la production franco-allemande de charbon et d'acier sous une « Haute Autorité commune ». L'idée vient de Jean Monnet : confier un secteur clé à une institution indépendante des gouvernements, pour rendre la guerre « matériellement impossible ». La Haute Autorité s'installe à Luxembourg en 1952, avec Monnet pour président.",
              "On 9 May 1950, Robert Schuman proposes placing Franco-German coal and steel production under a “common High Authority”. The idea comes from Jean Monnet: to entrust a key sector to an institution independent of governments, making war “materially impossible”. The High Authority settles in Luxembourg in 1952, with Monnet as President."),
             ("Les traités de Rome de 1957 créent une Commission pour la Communauté économique européenne. Moins puissante que la Haute Autorité, elle reçoit un atout décisif : le monopole de la proposition des lois. Son premier président, l'Allemand Walter Hallstein, la conçoit comme le futur gouvernement de l'Europe ; ses ambitions provoquent en 1965 la crise de la « chaise vide » avec la France du général de Gaulle.",
              "The 1957 Treaties of Rome create a Commission for the European Economic Community. Less powerful than the High Authority, it receives a decisive asset: the monopoly on proposing laws. Its first President, Germany's Walter Hallstein, sees it as Europe's future government; his ambitions trigger the 1965 “empty chair” crisis with General de Gaulle's France."),
             ("En 1967, les exécutifs des trois Communautés fusionnent en une seule Commission, installée à Bruxelles. Elle connaît son âge d'or sous Jacques Delors, de 1985 à 1995 : marché unique, préparation de l'euro, politique régionale. Le prestige s'effondre en 1999, quand la Commission Santer démissionne après un rapport sur la fraude, la mauvaise gestion et le favoritisme.",
              "In 1967, the executives of the three Communities merge into a single Commission based in Brussels. Its golden age comes under Jacques Delors, from 1985 to 1995: the single market, preparing the euro, regional policy. Its prestige collapses in 1999, when the Santer Commission resigns after a report on fraud, mismanagement and favouritism."),
         ],
         "tl": [("1950", ("Déclaration Schuman.", "Schuman Declaration.")),
                ("1952", ("Haute Autorité de la CECA, à Luxembourg.", "ECSC High Authority, in Luxembourg.")),
                ("1958", ("Commission de la CEE, présidée par Walter Hallstein.", "EEC Commission, chaired by Walter Hallstein.")),
                ("1967", ("Une Commission unique.", "A single Commission.")),
                ("1985", ("Jacques Delors et le Livre blanc sur le marché unique.", "Jacques Delors and the White Paper on the single market.")),
                ("1999", ("Démission de la Commission Santer.", "The Santer Commission resigns.")),
                ("2014", ("Jean-Claude Juncker et la « Commission politique ».", "Jean-Claude Juncker and the “political Commission”."))],
         "src": [CVCE, ("Commission européenne, histoire", "https://commission.europa.eu/about/history_fr")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("L'article 17 du traité sur l'UE et les articles 244 à 250 du traité sur le fonctionnement fixent son rôle.", "Article 17 of the Treaty on EU and Articles 244 to 250 of the Functioning Treaty set its role."),
         "cards": [
             {"k": ("Article 17 TUE", "Article 17 TEU"), "h": ("L'intérêt général", "The general interest"), "p": ("Elle promeut l'intérêt général de l'Union et prend les initiatives appropriées.", "It promotes the Union's general interest and takes appropriate initiatives.")},
             {"k": ("Article 17 TUE", "Article 17 TEU"), "h": ("Le monopole d'initiative", "The monopoly of initiative"), "p": ("Un acte législatif ne peut être adopté que sur sa proposition, sauf exceptions prévues par les traités.", "A legislative act can only be adopted on its proposal, except where the treaties provide otherwise.")},
             {"k": ("Article 258 TFUE", "Article 258 TFEU"), "h": ("Gardienne des traités", "Guardian of the treaties"), "p": ("Elle peut poursuivre un État devant la Cour de justice pour manquement au droit de l'Union.", "It can take a state to the Court of Justice for failing to comply with EU law.")},
             {"k": ("Article 17 TUE", "Article 17 TEU"), "h": ("L'indépendance", "Independence"), "p": ("Les commissaires « ne sollicitent ni n'acceptent d'instructions d'aucun gouvernement ».", "Commissioners “shall neither seek nor take instructions from any government”.")},
             {"k": ("Article 234 TFUE", "Article 234 TFEU"), "h": ("La censure", "Censure"), "p": ("Le Parlement peut la renverser à la majorité des deux tiers des suffrages exprimés, représentant la majorité de ses membres.", "Parliament can dismiss it by a two-thirds majority of votes cast, representing a majority of its members.")},
         ],
         "src": [TREATIES]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("Le monopole d'initiative est moins absolu qu'il n'y paraît. Une grande partie des propositions répond à une demande : conclusions du Conseil européen, demandes du Parlement ou du Conseil, engagements internationaux. Mais c'est la Commission qui choisit la rédaction, le moment, et qui peut retirer un texte : un pouvoir d'agenda considérable.",
              "The monopoly of initiative is less absolute than it looks. Many proposals answer a request: European Council conclusions, requests from Parliament or the Council, international commitments. But the Commission chooses the wording and timing, and can withdraw a text: a considerable agenda-setting power."),
             ("Son pouvoir le plus direct s'exerce sur les entreprises et les États. En matière de concurrence, elle peut interdire une fusion ou infliger des amendes de plusieurs milliards d'euros : Google en a reçu plusieurs, dont 2,95 milliards en septembre 2025. Elle contrôle les aides publiques des États et ouvre chaque année des centaines de procédures d'infraction. Elle négocie seule les accords commerciaux de l'Union.",
              "Its most direct power is over companies and states. On competition, it can block a merger or impose multi-billion-euro fines: Google has received several, including €2.95 billion in September 2025. It controls state aid and opens hundreds of infringement procedures each year. It alone negotiates the Union's trade agreements."),
             ("Les crises récentes l'ont renforcée. Pendant le Covid, elle a négocié l'achat des vaccins pour les 27 et emprunté sur les marchés pour financer le plan de relance. Sous Ursula von der Leyen, le pouvoir s'est concentré autour de la présidente : des commissaires et des observateurs parlent d'une Commission « présidentialisée ». Elle reste pourtant dépendante des États, qui la financent, nomment ses membres et votent ses propositions.",
              "Recent crises have strengthened it. During Covid, it negotiated vaccine purchases for the 27 and borrowed on the markets to fund the recovery plan. Under Ursula von der Leyen, power has concentrated around the President: commissioners and observers speak of a “presidentialised” Commission. Yet it remains dependent on the states, which fund it, appoint its members and vote on its proposals."),
         ],
         "cards": [
             {"k": ("Ce qu'elle pèse", "What it weighs"), "h": ("L'agenda et l'application", "The agenda and enforcement"), "p": ("Elle décide quand et comment proposer, puis veille à l'application du droit.", "It decides when and how to propose, then makes sure the law is applied.")},
             {"k": ("Son arme la plus crainte", "Its most feared weapon"), "h": ("La concurrence", "Competition"), "p": ("Amendes, interdictions de fusions, remboursement d'aides d'État illégales.", "Fines, blocked mergers, recovery of illegal state aid.")},
             {"k": ("Ses limites", "Its limits"), "h": ("Les États et le Parlement", "The states and Parliament"), "p": ("Ses propositions peuvent être profondément réécrites, ou bloquées pendant des années.", "Its proposals can be heavily rewritten, or blocked for years.")},
         ],
         "src": [("Commission européenne, concurrence", "https://competition-policy.ec.europa.eu/")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("1985-1995", "1985-1995"), "h": ("L'ère Delors", "The Delors era"), "p": ("Le Livre blanc de 1985 programme le marché unique pour 1992 ; le rapport Delors de 1989 trace la voie de l'euro.", "The 1985 White Paper schedules the single market for 1992; the 1989 Delors report charts the path to the euro.")},
             {"k": ("1999", "1999"), "h": ("La chute de Santer", "Santer's fall"), "p": ("Un comité d'experts indépendants met en cause la gestion de la Commission ; elle démissionne collectivement avant une censure probable.", "A committee of independent experts criticises the Commission's management; it resigns collectively before a likely censure.")},
             {"k": ("2004", "2004"), "h": ("Le désaveu Buttiglione", "The Buttiglione rebuff"), "p": ("Le Parlement oblige José Manuel Barroso à remanier son équipe avant de l'approuver.", "Parliament forces José Manuel Barroso to reshuffle his team before approving it.")},
             {"k": ("2014", "2014"), "h": ("La « Commission politique »", "The “political Commission”"), "p": ("Jean-Claude Juncker, tête de liste du PPE, devient président : le lien entre élections et Commission se renforce.", "Jean-Claude Juncker, the EPP's lead candidate, becomes President: the link between elections and the Commission grows.")},
             {"k": ("2020", "2020"), "h": ("Emprunter pour les 27", "Borrowing for the 27"), "p": ("Pour la première fois à cette échelle, la Commission emprunte sur les marchés pour financer le plan de relance.", "For the first time on this scale, the Commission borrows on the markets to fund the recovery plan.")},
             {"k": ("2024", "2024"), "h": ("La démission de Thierry Breton", "Thierry Breton resigns"), "p": ("Le commissaire français quitte son poste en accusant la présidente d'avoir demandé à Paris de le remplacer.", "The French commissioner quits, accusing the President of asking Paris to replace him.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Technocratie ou démocratie ?", "Technocracy or democracy?"), ("Ses critiques dénoncent un exécutif non élu qui propose les lois. Ses défenseurs rappellent qu'elle est investie et contrôlée par le Parlement, et que les lois sont votées par des élus et des gouvernements.", "Critics denounce an unelected executive proposing laws. Defenders point out that it is confirmed and overseen by Parliament, and that laws are passed by elected members and governments.")),
             (("Politique ou arbitre ?", "Political player or referee?"), ("Une Commission « politique » porte un programme ; mais elle doit aussi appliquer le droit de façon impartiale, y compris à l'égard des grands États.", "A “political” Commission pursues a programme; but it must also apply the law impartially, including towards large states.")),
             (("L'influence des lobbies", "Lobbying influence"), ("Des milliers d'organisations sont inscrites au registre de transparence. Les ONG demandent des règles plus strictes ; la Commission met en avant la consultation publique de chaque texte.", "Thousands of organisations are listed in the transparency register. NGOs call for stricter rules; the Commission highlights public consultation on each text.")),
             (("Trop de règles ?", "Too many rules?"), ("Le rapport Draghi de 2024 a relancé le débat sur la charge réglementaire. Les textes « omnibus » de 2025 allègent certaines règles, au risque, selon leurs critiques, d'affaiblir les protections.", "The 2024 Draghi report revived the debate on regulatory burden. The 2025 “omnibus” bills ease some rules, at the risk, critics say, of weakening protections.")),
         ]},
    ],
    "myths": [
        (("Des fonctionnaires non élus font les lois européennes.", "Unelected officials make EU laws."), ("La Commission propose ; ce sont les députés européens élus et les ministres des gouvernements qui amendent et adoptent.", "The Commission proposes; elected MEPs and government ministers amend and adopt.")),
        (("Bruxelles est une gigantesque bureaucratie.", "Brussels is a gigantic bureaucracy."), ("La Commission compte environ 32 000 agents pour 450 millions d'habitants, moins que bien des grandes administrations nationales ou municipales.", "The Commission has about 32,000 staff for 450 million people, fewer than many large national or city administrations.")),
        (("Chaque commissaire défend son pays.", "Each commissioner defends their country."), ("Ils prêtent serment d'indépendance. Dans les faits, leur parcours national compte, mais ils ne reçoivent pas d'instructions.", "They swear an oath of independence. In practice their national background matters, but they take no instructions.")),
    ],
    "sources": [
        (("Traité sur l'Union européenne, article 17", "Treaty on European Union, Article 17"), "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:12016M017"),
        (("Commission européenne, histoire", "European Commission, history"), "https://commission.europa.eu/about/history_fr"),
        (("Déclaration Schuman, 9 mai 1950", "Schuman Declaration, 9 May 1950"), "https://european-union.europa.eu/principles-countries-history/history-eu/1945-59/schuman-declaration-may-1950_fr"),
        (("CVCE.eu, la Haute Autorité et la Commission", "CVCE.eu, the High Authority and the Commission"), "https://www.cvce.eu/"),
        (("Commission européenne, décisions de concurrence", "European Commission, competition decisions"), "https://competition-policy.ec.europa.eu/"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT["ep"] = {
    "date": D6,
    "lead": ("D'une assemblée consultative de délégués nationaux à un colégislateur élu par 360 millions d'électeurs : l'histoire du Parlement européen est celle d'une conquête de pouvoirs, traité après traité.",
             "From a consultative assembly of national delegates to a co-legislator elected by 360 million voters: the European Parliament's history is one of winning powers, treaty after treaty."),
    "facts": [
        (("Première séance", "First sitting"), ("10 septembre 1952", "10 September 1952"), ("78 membres, à Strasbourg", "78 members, in Strasbourg")),
        (("Première élection directe", "First direct election"), ("Juin 1979", "June 1979"), ("410 députés élus dans 9 pays", "410 members elected in 9 countries")),
        (("Aujourd'hui", "Today"), ("720 députés", "720 members"), ("Élus dans 27 pays", "Elected in 27 countries")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("En 1952, la Communauté européenne du charbon et de l'acier se dote d'une Assemblée commune de 78 membres, désignés par les parlements nationaux. Elle n'a qu'un pouvoir réel : renverser la Haute Autorité, ce qu'elle ne fera jamais. Sa première séance se tient à Strasbourg, dans les locaux du Conseil de l'Europe, sous la présidence du Belge Paul-Henri Spaak.",
              "In 1952, the European Coal and Steel Community gets a Common Assembly of 78 members, appointed by national parliaments. It has only one real power: dismissing the High Authority, which it never does. Its first sitting is held in Strasbourg, in the Council of Europe's premises, chaired by Belgium's Paul-Henri Spaak."),
             ("Avec les traités de Rome, elle devient en 1958 l'Assemblée parlementaire européenne, commune aux trois Communautés, présidée par Robert Schuman. En 1962, elle se donne d'elle-même le nom de Parlement européen, qui ne sera reconnu par les traités qu'en 1986. Les traités budgétaires de 1970 et 1975 lui donnent ses premiers vrais pouvoirs : sur une partie du budget, et le droit de le rejeter en bloc, qu'il exerce dès décembre 1979.",
              "With the Treaties of Rome, it becomes in 1958 the European Parliamentary Assembly, shared by the three Communities and chaired by Robert Schuman. In 1962, it calls itself the European Parliament, a name the treaties only recognise in 1986. The 1970 and 1975 budget treaties give it its first real powers: over part of the budget, and the right to reject it outright, which it uses as early as December 1979."),
             ("Le tournant est l'élection au suffrage direct, décidée en 1974 et organisée en juin 1979 dans les neuf pays membres. La Française Simone Veil, rescapée d'Auschwitz, devient la première présidente du Parlement élu. Dès lors, chaque traité lui donne davantage de pouvoirs : coopération en 1986, codécision en 1993, généralisée par le traité de Lisbonne en 2009.",
              "The turning point is direct election, decided in 1974 and held in June 1979 in the nine member countries. France's Simone Veil, an Auschwitz survivor, becomes the first President of the elected Parliament. From then on, each treaty gives it more power: cooperation in 1986, co-decision in 1993, made the general rule by the Treaty of Lisbon in 2009."),
         ],
         "tl": [("1952", ("Assemblée commune de la CECA.", "ECSC Common Assembly.")),
                ("1958", ("Assemblée parlementaire européenne.", "European Parliamentary Assembly.")),
                ("1962", ("Elle prend le nom de Parlement européen.", "It takes the name European Parliament.")),
                ("1975", ("Pouvoir de rejeter le budget.", "Power to reject the budget.")),
                ("1979", ("Première élection directe.", "First direct election.")),
                ("1993", ("La codécision avec le Conseil.", "Co-decision with the Council.")),
                ("2009", ("Colégislateur dans la plupart des domaines.", "Co-legislator in most areas."))],
         "src": [("Parlement européen, histoire", "https://www.europarl.europa.eu/about-parliament/fr/in-the-past"), CVCE]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("L'article 14 du traité sur l'UE et les articles 223 à 234 du traité sur le fonctionnement fixent sa composition et ses pouvoirs.", "Article 14 of the Treaty on EU and Articles 223 to 234 of the Functioning Treaty set its composition and powers."),
         "cards": [
             {"k": ("Article 14 TUE", "Article 14 TEU"), "h": ("Législateur et budget", "Legislator and budget"), "p": ("Il exerce, avec le Conseil, les fonctions législative et budgétaire, et contrôle la Commission.", "With the Council, it exercises legislative and budgetary functions, and oversees the Commission.")},
             {"k": ("Article 14 TUE", "Article 14 TEU"), "h": ("750 + 1", "750 + 1"), "p": ("Au plus 750 députés plus le président, entre 6 et 96 par pays, répartis de façon « dégressivement proportionnelle ».", "At most 750 members plus the President, between 6 and 96 per country, allocated in a “degressively proportional” way.")},
             {"k": ("Article 225 TFUE", "Article 225 TFEU"), "h": ("Demander une loi", "Requesting a law"), "p": ("À la majorité de ses membres, il peut demander à la Commission de proposer un texte.", "By a majority of its members, it can ask the Commission to propose a text.")},
             {"k": ("Article 226 TFUE", "Article 226 TFEU"), "h": ("Enquêter", "Investigating"), "p": ("Il peut créer des commissions d'enquête, comme sur les logiciels espions Pegasus en 2022.", "It can set up committees of inquiry, as on Pegasus spyware in 2022.")},
             {"k": ("Protocole n° 6", "Protocol No 6"), "h": ("Strasbourg", "Strasbourg"), "p": ("Son siège est fixé à Strasbourg par les traités, avec douze sessions plénières par an.", "The treaties fix its seat in Strasbourg, with twelve plenary sessions a year.")},
         ],
         "src": [TREATIES]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("Le Parlement européen n'est ni une simple chambre consultative ni un parlement national. Il ne peut pas proposer de loi, et il n'y a pas de « majorité gouvernementale » fixe : aucun gouvernement européen n'en dépend au quotidien. Mais sur la plupart des textes, il a le même poids que les 27 gouvernements réunis, et il les amende souvent en profondeur.",
              "The European Parliament is neither a mere advisory chamber nor a national parliament. It cannot propose laws, and there is no fixed “governing majority”: no European government depends on it day to day. But on most texts, it carries the same weight as the 27 governments combined, and it often amends them deeply."),
             ("Le pouvoir se concentre dans les commissions parlementaires et chez les rapporteurs, qui négocient les compromis en trilogue avec le Conseil et la Commission. La plupart des lois sont désormais conclues dès la première lecture, après ces négociations à huis clos. Les majorités se font texte par texte : le PPE, pivot de l'hémicycle, peut s'allier vers sa gauche ou vers sa droite.",
              "Power is concentrated in parliamentary committees and in rapporteurs, who negotiate compromises in trilogues with the Council and the Commission. Most laws are now agreed at first reading, after these closed-door talks. Majorities are built text by text: the EPP, the chamber's pivot, can ally to its left or its right."),
             ("Son arme la plus visible reste le refus. Il a rejeté des accords internationaux (SWIFT en 2010, ACTA en 2012), obtenu le retrait de candidats commissaires et poussé une Commission à la démission. Sur la fiscalité, la politique étrangère ou la défense, il n'est en revanche que consulté.",
              "Its most visible weapon remains saying no. It has rejected international agreements (SWIFT in 2010, ACTA in 2012), forced the withdrawal of candidate commissioners and pushed a Commission to resign. On taxation, foreign policy or defence, however, it is only consulted."),
         ],
         "cards": [
             {"k": ("Ce qu'il pèse", "What it weighs"), "h": ("Un colégislateur à part entière", "A full co-legislator"), "p": ("Dans la procédure ordinaire, aucun texte ne passe sans lui.", "Under the ordinary procedure, no text passes without it.")},
             {"k": ("Où tout se joue", "Where it happens"), "h": ("Commissions et trilogues", "Committees and trilogues"), "p": ("Les rapporteurs et les présidents de groupe concentrent l'influence.", "Rapporteurs and group leaders hold most of the influence.")},
             {"k": ("Ses limites", "Its limits"), "h": ("Pas d'initiative, pas de fiscalité", "No initiative, no taxation"), "p": ("Il dépend de la Commission pour proposer, et des États pour les domaines sensibles.", "It depends on the Commission to propose, and on states for sensitive areas.")},
         ],
         "src": [("Parlement européen, pouvoirs législatifs", "https://www.europarl.europa.eu/about-parliament/fr/powers-and-procedures/legislative-powers")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("1979", "1979"), "h": ("Le budget rejeté", "The budget rejected"), "p": ("Quelques mois après sa première élection, le Parlement rejette le budget de 1980 et montre qu'il compte.", "A few months after its first election, Parliament rejects the 1980 budget and shows that it matters.")},
             {"k": ("1980", "1980"), "h": ("L'arrêt Isoglucose", "The Isoglucose ruling"), "p": ("La Cour de justice annule un texte adopté par le Conseil sans attendre l'avis du Parlement.", "The Court of Justice annuls a text adopted by the Council without waiting for Parliament's opinion.")},
             {"k": ("1984", "1984"), "h": ("Le projet Spinelli", "The Spinelli draft"), "p": ("Le Parlement adopte un projet de traité d'Union européenne qui inspire l'Acte unique puis Maastricht.", "Parliament adopts a draft Treaty on European Union that inspires the Single Act, then Maastricht.")},
             {"k": ("2012", "2012"), "h": ("Non à ACTA", "No to ACTA"), "p": ("Après des manifestations dans toute l'Europe, 478 députés rejettent l'accord international contre la contrefaçon.", "After protests across Europe, 478 MEPs reject the international anti-counterfeiting agreement.")},
             {"k": ("2014", "2014"), "h": ("Les têtes de liste", "Lead candidates"), "p": ("Le Parlement impose le principe du Spitzenkandidat : Jean-Claude Juncker devient président de la Commission.", "Parliament imposes the Spitzenkandidat principle: Jean-Claude Juncker becomes Commission President.")},
             {"k": ("2022", "2022"), "h": ("Le « Qatargate »", "“Qatargate”"), "p": ("Une vice-présidente et d'autres personnes sont arrêtées dans une enquête belge pour corruption, qui ébranle l'institution.", "A Vice-President and others are arrested in a Belgian corruption investigation that shakes the institution.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Un vrai parlement ?", "A real parliament?"), ("Sans droit d'initiative ni gouvernement à soutenir, il reste à part. Les uns veulent lui donner l'initiative législative ; d'autres jugent que les parlements nationaux doivent rester la source principale de légitimité.", "Without a right of initiative or a government to support, it remains unique. Some want to give it legislative initiative; others think national parliaments should remain the main source of legitimacy.")),
             (("Strasbourg ou Bruxelles", "Strasbourg or Brussels"), ("Le déménagement mensuel coûte cher et pèse sur l'environnement. La France défend Strasbourg comme symbole de la réconciliation franco-allemande ; les traités ne peuvent changer qu'à l'unanimité.", "The monthly move is costly and has an environmental footprint. France defends Strasbourg as a symbol of Franco-German reconciliation; the treaties can only change by unanimity.")),
             (("Des élections nationales déguisées ?", "National elections in disguise?"), ("Les campagnes portent souvent sur la politique intérieure de chaque pays. Les listes transnationales et les têtes de liste visent à européaniser le scrutin.", "Campaigns often focus on each country's domestic politics. Transnational lists and lead candidates aim to make the vote more European.")),
             (("Le cordon sanitaire", "The cordon sanitaire"), ("Depuis 2024, des majorités incluant la droite radicale ont permis d'adopter des textes. Pour les uns, c'est le reflet des urnes ; pour les autres, une rupture avec la tradition des majorités centrales.", "Since 2024, majorities including the radical right have passed texts. For some, that reflects the ballot box; for others, a break with the tradition of centrist majorities.")),
         ]},
    ],
    "myths": [
        (("Le Parlement européen ne sert à rien.", "The European Parliament is useless."), ("Il amende la plupart des lois, vote le budget, approuve les accords et a déjà fait tomber une Commission.", "It amends most laws, votes on the budget, approves agreements and has already brought down a Commission.")),
        (("Les eurodéputés votent selon leur nationalité.", "MEPs vote by nationality."), ("Ils siègent et votent surtout par groupe politique ; les délégations nationales comptent, mais la cohésion des groupes est forte.", "They sit and vote mostly by political group; national delegations matter, but group cohesion is strong.")),
        (("C'est le Parlement qui a choisi Strasbourg.", "Parliament chose Strasbourg."), ("Ce sont les États, dans les traités. Le Parlement a plusieurs fois demandé un siège unique.", "The states did, in the treaties. Parliament has repeatedly called for a single seat.")),
    ],
    "sources": [
        (("Traité sur l'Union européenne, article 14", "Treaty on European Union, Article 14"), "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:12016M014"),
        (("Parlement européen, son histoire", "European Parliament, its history"), "https://www.europarl.europa.eu/about-parliament/fr/in-the-past"),
        (("Parlement européen, participation depuis 1979", "European Parliament, turnout since 1979"), "https://results.elections.europa.eu/fr/turnout/"),
        (("CVCE.eu, l'Assemblée commune", "CVCE.eu, the Common Assembly"), "https://www.cvce.eu/"),
        (("Cour des comptes européenne, coût des sièges (2014)", "European Court of Auditors, cost of the seats (2014)"), "https://www.eca.europa.eu/"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT["un"] = {
    "date": D6,
    "lead": ("Née des ruines de la Seconde Guerre mondiale pour « préserver les générations futures du fléau de la guerre », l'ONU n'est pas un gouvernement mondial. Son pouvoir dépend de ses membres, et d'abord des cinq puissances qui disposent du veto.",
             "Born from the ruins of the Second World War to “save succeeding generations from the scourge of war”, the UN is not a world government. Its power depends on its members, above all the five powers that hold a veto."),
    "facts": [
        (("Charte signée", "Charter signed"), ("26 juin 1945", "26 June 1945"), ("Par 50 pays à San Francisco, puis la Pologne", "By 50 countries in San Francisco, then Poland")),
        (("Organes principaux", "Principal organs"), ("Six", "Six"), ("Dont le Conseil de tutelle, en sommeil depuis 1994", "Including the Trusteeship Council, dormant since 1994")),
        (("Missions de paix depuis 1948", "Peace operations since 1948"), ("Plus de 70", "More than 70"), ("12 en cours en 2026", "12 under way in 2026")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("La Société des Nations, créée en 1919, n'a pas empêché la Seconde Guerre mondiale : les États-Unis n'en faisaient pas partie, et elle ne pouvait pas contraindre un agresseur. Dès 1941, Franklin Roosevelt et Winston Churchill esquissent dans la Charte de l'Atlantique un nouvel ordre fondé sur la sécurité collective. Le 1er janvier 1942, 26 pays en guerre contre l'Axe signent la « Déclaration des Nations unies » : le nom est né.",
              "The League of Nations, created in 1919, did not prevent the Second World War: the United States was not a member, and it could not coerce an aggressor. In 1941, Franklin Roosevelt and Winston Churchill sketch in the Atlantic Charter a new order based on collective security. On 1 January 1942, 26 countries at war with the Axis sign the “Declaration by United Nations”: the name is born."),
             ("Les grandes puissances dessinent l'organisation à Dumbarton Oaks, près de Washington, en 1944, puis à Yalta en février 1945, où elles s'accordent sur le droit de veto. La conférence de San Francisco réunit 50 pays d'avril à juin 1945 ; la Charte est signée le 26 juin et entre en vigueur le 24 octobre 1945, aujourd'hui Journée des Nations unies. La Pologne, absente, signe ensuite : l'ONU compte 51 membres fondateurs.",
              "The great powers design the organisation at Dumbarton Oaks, near Washington, in 1944, then at Yalta in February 1945, where they agree on the veto. The San Francisco conference brings together 50 countries from April to June 1945; the Charter is signed on 26 June and enters into force on 24 October 1945, now United Nations Day. Poland, absent, signs later: the UN has 51 founding members."),
             ("Le compromis fondateur est clair : l'égalité de tous les États à l'Assemblée générale, mais un Conseil de sécurité où les vainqueurs de 1945, les États-Unis, l'URSS, le Royaume-Uni, la France et la Chine, disposent d'un siège permanent et d'un veto. Sans ce privilège, ni Washington ni Moscou n'auraient adhéré. La décolonisation fait ensuite passer l'organisation de 51 à 193 membres.",
              "The founding compromise is clear: equality of all states in the General Assembly, but a Security Council where the victors of 1945, the United States, the USSR, the United Kingdom, France and China, hold a permanent seat and a veto. Without that privilege, neither Washington nor Moscow would have joined. Decolonisation then takes the organisation from 51 to 193 members."),
         ],
         "tl": [("1919", ("Création de la Société des Nations.", "The League of Nations is created.")),
                ("1941", ("Charte de l'Atlantique.", "Atlantic Charter.")),
                ("1942", ("Déclaration des Nations unies, signée par 26 pays.", "Declaration by United Nations, signed by 26 countries.")),
                ("1944", ("Conférence de Dumbarton Oaks.", "Dumbarton Oaks conference.")),
                ("1945", ("Yalta, puis San Francisco : la Charte est signée le 26 juin.", "Yalta, then San Francisco: the Charter is signed on 26 June.")),
                ("1946", ("Première Assemblée générale, à Londres ; la Société des Nations est dissoute.", "First General Assembly, in London; the League of Nations is dissolved."))],
         "src": [("Nations unies, histoire de la Charte", "https://www.un.org/fr/about-us/history-of-the-un")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("La Charte des Nations unies, signée en 1945, fixe les buts et les organes de l'organisation. Elle n'a été modifiée que trois fois, la dernière en 1973.", "The UN Charter, signed in 1945, sets the organisation's purposes and organs. It has been amended only three times, most recently in 1973."),
         "cards": [
             {"k": ("Article 2", "Article 2"), "h": ("L'interdiction de la force", "Banning the use of force"), "p": ("Les États s'abstiennent de la menace ou de l'emploi de la force contre l'intégrité territoriale d'un autre État.", "States refrain from the threat or use of force against another state's territorial integrity.")},
             {"k": ("Article 24", "Article 24"), "h": ("La paix confiée au Conseil", "Peace entrusted to the Council"), "p": ("Les membres confèrent au Conseil de sécurité la responsabilité principale du maintien de la paix.", "Members confer on the Security Council primary responsibility for maintaining peace.")},
             {"k": ("Article 25", "Article 25"), "h": ("Des décisions obligatoires", "Binding decisions"), "p": ("Les membres s'engagent à appliquer les décisions du Conseil de sécurité.", "Members agree to carry out the Security Council's decisions.")},
             {"k": ("Article 27", "Article 27"), "h": ("Le veto", "The veto"), "p": ("Sur les questions de fond, une décision exige neuf voix et aucun vote contre d'un membre permanent.", "On substantive matters, a decision needs nine votes and no negative vote from a permanent member.")},
             {"k": ("Chapitre VII", "Chapter VII"), "h": ("Sanctions et force", "Sanctions and force"), "p": ("Face à une menace contre la paix, le Conseil peut imposer des sanctions, puis autoriser l'emploi de la force.", "Facing a threat to peace, the Council can impose sanctions, then authorise the use of force.")},
             {"k": ("Article 51", "Article 51"), "h": ("La légitime défense", "Self-defence"), "p": ("Un État attaqué peut se défendre, seul ou avec ses alliés, jusqu'à ce que le Conseil agisse.", "An attacked state may defend itself, alone or with allies, until the Council acts.")},
         ],
         "src": [("Charte des Nations unies", "https://www.un.org/fr/about-us/un-charter/full-text")]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("L'ONU n'a ni armée ni impôts. Les Casques bleus sont des soldats prêtés par les États, et son budget dépend des contributions de ses membres, à commencer par les États-Unis et la Chine. Quand un grand contributeur paie en retard ou réduit sa part, comme Washington en 2025, l'organisation doit couper dans ses effectifs : c'est l'objet du plan de réforme « UN80 » lancé en 2025.",
              "The UN has no army and no taxes. Blue Helmets are soldiers lent by states, and its budget depends on members' contributions, starting with the United States and China. When a major contributor pays late or cuts its share, as Washington did in 2025, the organisation must cut staff: that is the purpose of the “UN80” reform plan launched in 2025."),
             ("Sur la guerre et la paix, tout dépend du Conseil de sécurité, donc de l'accord des cinq membres permanents. Pendant la guerre froide, le veto l'a souvent paralysé. Depuis, il a autorisé des opérations majeures, comme la libération du Koweït en 1991, mais il reste bloqué dès qu'un membre permanent est partie au conflit : en Syrie, en Ukraine ou au Proche-Orient. L'Assemblée générale peut alors voter des résolutions, comme celle de mars 2022 contre l'invasion de l'Ukraine, mais elles ne sont pas obligatoires.",
              "On war and peace, everything depends on the Security Council, and so on the five permanent members agreeing. During the Cold War, the veto often paralysed it. Since then, it has authorised major operations, such as the liberation of Kuwait in 1991, but it remains blocked whenever a permanent member is a party to the conflict: in Syria, Ukraine or the Middle East. The General Assembly can then pass resolutions, like the one of March 2022 against the invasion of Ukraine, but they are not binding."),
             ("Son rôle le plus concret est souvent ailleurs : nourrir, soigner, protéger et compter. Le Programme alimentaire mondial, le HCR pour les réfugiés, l'UNICEF ou l'OMS agissent dans des dizaines de crises. L'ONU fixe aussi des normes communes, des droits de l'homme au climat, et sert de lieu où tous les pays, même ennemis, continuent de se parler.",
              "Its most concrete role is often elsewhere: feeding, healing, protecting and counting. The World Food Programme, UNHCR for refugees, UNICEF and the WHO operate in dozens of crises. The UN also sets common standards, from human rights to climate, and is a place where all countries, even enemies, keep talking."),
         ],
         "cards": [
             {"k": ("Ce qu'elle pèse", "What it weighs"), "h": ("Légitimité et normes", "Legitimacy and norms"), "p": ("Une résolution du Conseil donne une base juridique à une sanction ou à une intervention.", "A Council resolution gives a legal basis to sanctions or an intervention.")},
             {"k": ("Ce qu'elle ne peut pas", "What it cannot do"), "h": ("Contraindre une grande puissance", "Coerce a great power"), "p": ("Le veto protège les membres permanents et leurs alliés.", "The veto shields the permanent members and their allies.")},
             {"k": ("Son action la plus visible", "Its most visible action"), "h": ("L'humanitaire", "Humanitarian aid"), "p": ("Ses agences et programmes viennent en aide à des dizaines de millions de personnes.", "Its agencies and programmes help tens of millions of people.")},
         ],
         "src": [("Nations unies, UN80", "https://www.un.org/un80-initiative/fr"), ("Assemblée générale, résolution ES-11/1", "https://digitallibrary.un.org/")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("1950", "1950"), "h": ("La guerre de Corée", "The Korean War"), "p": ("L'URSS boycotte le Conseil ; il autorise une force sous commandement américain. L'Assemblée adopte la résolution « Union pour le maintien de la paix ».", "The USSR boycotts the Council, which authorises a US-led force. The Assembly adopts the “Uniting for Peace” resolution.")},
             {"k": ("1956", "1956"), "h": ("Les premiers Casques bleus", "The first Blue Helmets"), "p": ("Pendant la crise de Suez, l'ONU déploie sa première force armée de maintien de la paix.", "During the Suez crisis, the UN deploys its first armed peacekeeping force.")},
             {"k": ("1960", "1960"), "h": ("L'année de l'Afrique", "The Year of Africa"), "p": ("Dix-sept nouveaux États africains entrent à l'ONU : l'Assemblée générale change de visage.", "Seventeen new African states join the UN: the General Assembly changes face.")},
             {"k": ("1994-1995", "1994-1995"), "h": ("Rwanda et Srebrenica", "Rwanda and Srebrenica"), "p": ("Les Casques bleus, trop peu nombreux et sans mandat adapté, n'empêchent pas le génocide des Tutsi ni le massacre de Srebrenica.", "Blue Helmets, too few and without a suitable mandate, fail to prevent the genocide of the Tutsi or the Srebrenica massacre.")},
             {"k": ("2003", "2003"), "h": ("L'Irak", "Iraq"), "p": ("Les États-Unis et le Royaume-Uni interviennent sans autorisation explicite du Conseil, après l'opposition de la France, de la Russie et de la Chine.", "The United States and the United Kingdom intervene without explicit Council authorisation, after opposition from France, Russia and China.")},
             {"k": ("2022", "2022"), "h": ("L'Ukraine", "Ukraine"), "p": ("La Russie oppose son veto ; 141 États condamnent l'invasion à l'Assemblée générale, qui décide de débattre désormais de chaque veto.", "Russia casts its veto; 141 states condemn the invasion in the General Assembly, which decides to debate every veto from then on.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Réformer le Conseil de sécurité", "Reforming the Security Council"), ("Sa composition reflète le monde de 1945. L'Allemagne, le Brésil, l'Inde et le Japon demandent un siège permanent, l'Afrique deux ; d'autres pays préfèrent plus de membres élus. Toute réforme exige l'accord des cinq membres permanents.", "Its make-up reflects the world of 1945. Germany, Brazil, India and Japan seek permanent seats, Africa two; other countries prefer more elected members. Any reform needs the five permanent members' agreement.")),
             (("Le veto", "The veto"), ("Pour ses défenseurs, il évite que l'ONU agisse contre une grande puissance et se brise. Pour ses critiques, il garantit l'impunité de ses détenteurs. La France propose de le suspendre volontairement en cas d'atrocités de masse.", "For supporters, it prevents the UN from acting against a great power and breaking apart. For critics, it guarantees impunity for its holders. France proposes suspending it voluntarily in cases of mass atrocities.")),
             (("Une organisation trop lourde ?", "Too unwieldy?"), ("Doublons entre agences, coûts, lenteur : la réforme UN80 propose des fusions et des réductions d'effectifs. Ses critiques craignent un affaiblissement de l'aide aux plus vulnérables.", "Duplication between agencies, costs, slowness: the UN80 reform proposes mergers and staff cuts. Critics fear weaker help for the most vulnerable.")),
             (("Le choix du Secrétaire général", "Choosing the Secretary-General"), ("Aucune femme n'a occupé le poste depuis 1945. La sélection de 2026, avec des auditions publiques des candidats, a relancé ce débat.", "No woman has held the post since 1945. The 2026 selection, with public hearings of candidates, revived the debate.")),
         ]},
    ],
    "myths": [
        (("L'ONU est un gouvernement mondial.", "The UN is a world government."), ("Elle n'a que les pouvoirs que lui donnent ses États membres, et pas d'armée propre.", "It has only the powers its member states give it, and no army of its own.")),
        (("L'Assemblée générale vote des lois obligatoires.", "The General Assembly passes binding laws."), ("Ses résolutions sont des recommandations ; seules les décisions du Conseil de sécurité s'imposent aux États.", "Its resolutions are recommendations; only Security Council decisions bind states.")),
        (("Les Casques bleus sont l'armée de l'ONU.", "Blue Helmets are the UN's army."), ("Ce sont des militaires et policiers prêtés par les pays membres, pour une mission décidée par le Conseil.", "They are soldiers and police lent by member countries for a mission decided by the Council.")),
    ],
    "sources": [
        (("Charte des Nations unies", "Charter of the United Nations"), "https://www.un.org/fr/about-us/un-charter/full-text"),
        (("Nations unies, histoire", "United Nations, history"), "https://www.un.org/fr/about-us/history-of-the-un"),
        (("Maintien de la paix des Nations unies", "United Nations Peacekeeping"), "https://peacekeeping.un.org/fr"),
        (("Nations unies, initiative UN80", "United Nations, UN80 initiative"), "https://www.un.org/un80-initiative/fr"),
        (("Bibliothèque numérique de l'ONU, résolutions", "UN Digital Library, resolutions"), "https://digitallibrary.un.org/"),
    ],
}


# ------------------------------------------------------------------------------------------------
# Les traités fondateurs : pour chaque institution, ce que chaque traité a changé pour elle.
# (année, (nom FR, nom EN), (ce qu'il change FR, EN))
# ------------------------------------------------------------------------------------------------
P51 = ("Traité de Paris (CECA)", "Treaty of Paris (ECSC)")
R57 = ("Traités de Rome (CEE, Euratom)", "Treaties of Rome (EEC, Euratom)")
F65 = ("Traité de fusion des exécutifs", "Merger Treaty")
AU86 = ("Acte unique européen", "Single European Act")
M92 = ("Traité de Maastricht", "Maastricht Treaty")
A97 = ("Traité d'Amsterdam", "Treaty of Amsterdam")
N01 = ("Traité de Nice", "Treaty of Nice")
L07 = ("Traité de Lisbonne", "Treaty of Lisbon")
FOUND = {
    "euco": [
        ("1951", P51, ("Aucune réunion des dirigeants n'est prévue : la Communauté repose sur la Haute Autorité et un Conseil de ministres.", "No leaders' meetings are planned: the Community rests on the High Authority and a Council of ministers.")),
        ("1957", R57, ("Toujours rien : les premiers sommets des années 1960 et le Conseil européen de 1974 naissent hors des traités.", "Still nothing: the first summits of the 1960s and the 1974 European Council arise outside the treaties.")),
        ("1986", AU86, ("Première mention : les chefs d'État ou de gouvernement et le président de la Commission se réunissent au moins deux fois par an.", "First mention: heads of state or government and the Commission President meet at least twice a year.")),
        ("1992", M92, ("Il « donne à l'Union les impulsions nécessaires » et définit les orientations de la nouvelle politique étrangère commune.", "It “provides the Union with the necessary impetus” and sets the direction of the new common foreign policy.")),
        ("2001", N01, ("La proposition du président de la Commission se fait à la majorité qualifiée ; les sommets se tiendront à Bruxelles.", "The Commission President is nominated by qualified majority; summits are to be held in Brussels.")),
        ("2007", L07, ("En vigueur en 2009 : il devient une institution de l'Union, avec un président élu pour deux ans et demi (article 15).", "In force in 2009: it becomes an EU institution, with a President elected for two and a half years (Article 15).")),
    ],
    "council": [
        ("1951", P51, ("Création du Conseil spécial de ministres, qui doit donner son accord à certaines décisions de la Haute Autorité.", "Creation of the Special Council of Ministers, whose assent is needed for some High Authority decisions.")),
        ("1957", R57, ("Le Conseil devient le principal décideur, sur proposition de la Commission ; la majorité qualifiée, avec des voix pondérées, est prévue par étapes.", "The Council becomes the main decision-maker, on Commission proposals; qualified majority with weighted votes is phased in.")),
        ("1965", F65, ("En vigueur en 1967 : un seul Conseil pour les trois Communautés, et la création du Coreper dans les traités.", "In force in 1967: a single Council for the three Communities, and Coreper written into the treaties.")),
        ("1986", AU86, ("La majorité qualifiée s'étend au marché intérieur ; le Conseil doit tenir compte du Parlement (procédure de coopération).", "Qualified majority extends to the internal market; the Council must take account of Parliament (cooperation procedure).")),
        ("1992", M92, ("Codécision avec le Parlement ; politique étrangère et justice restent intergouvernementales, à l'unanimité.", "Co-decision with Parliament; foreign policy and justice stay intergovernmental, by unanimity.")),
        ("2001", N01, ("Nouvelle pondération des voix et « triple majorité », en vue de l'élargissement de 2004.", "New vote weighting and a “triple majority”, ahead of the 2004 enlargement.")),
        ("2007", L07, ("Double majorité (55 % des États, 65 % de la population) à partir de 2014, délibérations législatives publiques, Conseil Affaires étrangères présidé par le haut représentant.", "Double majority (55% of states, 65% of the population) from 2014, public legislative deliberations, Foreign Affairs Council chaired by the High Representative.")),
    ],
    "commission": [
        ("1951", P51, ("La Haute Autorité, neuf membres indépendants, prend des décisions obligatoires et dispose de ses propres ressources.", "The High Authority, nine independent members, takes binding decisions and has its own resources.")),
        ("1957", R57, ("Deux Commissions, pour la CEE et Euratom : moins de pouvoir de décision, mais l'initiative des lois et la garde des traités.", "Two Commissions, for the EEC and Euratom: less decision-making power, but the initiative for laws and guardianship of the treaties.")),
        ("1965", F65, ("En vigueur en 1967 : une Commission unique remplace la Haute Autorité et les deux Commissions.", "In force in 1967: a single Commission replaces the High Authority and the two Commissions.")),
        ("1986", AU86, ("Le Conseil lui confie en principe l'exécution des lois, encadrée par des comités d'experts nationaux.", "The Council in principle entrusts it with implementing laws, overseen by committees of national experts.")),
        ("1992", M92, ("Mandat porté à cinq ans, aligné sur le Parlement, qui doit approuver le collège.", "Term extended to five years, in step with Parliament, which must approve the College.")),
        ("1997", A97, ("Le Parlement approuve le choix du président, dont l'autorité sur les commissaires est renforcée.", "Parliament approves the choice of President, whose authority over commissioners is strengthened.")),
        ("2001", N01, ("Un seul commissaire par pays à partir de 2005 ; le président peut demander la démission d'un commissaire.", "One commissioner per country from 2005; the President can ask a commissioner to resign.")),
        ("2007", L07, ("Le président est élu par le Parlement ; le haut représentant devient vice-président. La réduction prévue du collège est abandonnée en 2009 et 2013.", "The President is elected by Parliament; the High Representative becomes Vice-President. The planned smaller College is dropped in 2009 and 2013.")),
    ],
    "ep": [
        ("1951", P51, ("Une Assemblée commune de délégués nationaux, qui peut renverser la Haute Autorité par une motion de censure.", "A Common Assembly of national delegates, which can dismiss the High Authority by a censure motion.")),
        ("1957", R57, ("Une Assemblée consultative pour les trois Communautés ; l'élection au suffrage direct est prévue mais pas encore organisée.", "A consultative Assembly for the three Communities; direct election is foreseen but not yet organised.")),
        ("1970", ("Traités budgétaires de 1970 et 1975", "Budget treaties of 1970 and 1975"), ("Un pouvoir sur une partie du budget, puis le droit de le rejeter ; création de la Cour des comptes.", "Power over part of the budget, then the right to reject it; creation of the Court of Auditors.")),
        ("1976", ("Acte portant élection au suffrage direct", "Act on direct elections"), ("Les députés seront élus par les citoyens : premier scrutin en juin 1979.", "Members will be elected by citizens: first vote in June 1979.")),
        ("1986", AU86, ("Procédure de coopération et avis conforme pour les adhésions et les accords d'association.", "Cooperation procedure and assent for accessions and association agreements.")),
        ("1992", M92, ("Codécision avec le Conseil, approbation de la Commission, médiateur européen et commissions d'enquête.", "Co-decision with the Council, approval of the Commission, the European Ombudsman and committees of inquiry.")),
        ("1997", A97, ("La codécision est simplifiée et étendue ; le Parlement approuve le choix du président de la Commission.", "Co-decision is simplified and extended; Parliament approves the choice of Commission President.")),
        ("2007", L07, ("La codécision devient la « procédure législative ordinaire » ; il élit le président de la Commission et vote tout le budget.", "Co-decision becomes the “ordinary legislative procedure”; it elects the Commission President and votes on the whole budget.")),
    ],
    "un": [
        ("1919", ("Pacte de la Société des Nations", "Covenant of the League of Nations"), ("Le prédécesseur : une assemblée et un conseil, mais des décisions à l'unanimité et aucun moyen de contrainte.", "The predecessor: an assembly and a council, but unanimous decisions and no means of enforcement.")),
        ("1945", ("Charte des Nations unies", "Charter of the United Nations"), ("Le traité fondateur : buts, principes, six organes principaux, interdiction du recours à la force et droit de veto.", "The founding treaty: purposes, principles, six principal organs, the ban on the use of force and the veto.")),
        ("1945", ("Statut de la Cour internationale de justice", "Statute of the International Court of Justice"), ("Annexé à la Charte : la Cour de La Haye règle les différends entre États qui acceptent sa compétence.", "Annexed to the Charter: the Hague Court settles disputes between states that accept its jurisdiction.")),
        ("1948", ("Déclaration universelle des droits de l'homme", "Universal Declaration of Human Rights"), ("Pas un traité mais une résolution de l'Assemblée générale, devenue la référence des droits de l'homme.", "Not a treaty but a General Assembly resolution, which became the benchmark for human rights.")),
        ("1963", ("Amendements à la Charte", "Charter amendments"), ("En vigueur en 1965 : le Conseil de sécurité passe de 11 à 15 membres, et une décision exige 9 voix au lieu de 7.", "In force in 1965: the Security Council grows from 11 to 15 members, and a decision needs 9 votes instead of 7.")),
        ("1971", ("Dernier amendement de la Charte", "Latest Charter amendment"), ("En vigueur en 1973 : le Conseil économique et social passe à 54 membres. La Charte n'a plus été modifiée depuis.", "In force in 1973: the Economic and Social Council grows to 54 members. The Charter has not been amended since.")),
    ],
}
FOUND_I = {
    "un": ("Les textes sur lesquels repose l'ONU, et ce qui a changé depuis 1945.", "The texts the UN rests on, and what has changed since 1945."),
}
for _k, _lst in FOUND.items():
    _src = [("Charte des Nations unies", "https://www.un.org/fr/about-us/un-charter/full-text")] if _k == "un" else [("EUR-Lex, les traités", "https://eur-lex.europa.eu/collection/eu-law/treaties/treaties-founding.html"), CVCE]
    ABOUT[_k]["sections"].insert(1, {"id": "traites", "t": ("Les traités fondateurs", "The founding treaties"),
                                     "intro": FOUND_I.get(_k, ("Ce que chaque traité européen a changé pour cette institution, de 1951 à aujourd'hui.", "What each European treaty changed for this institution, from 1951 to today.")),
                                     "treaties": _lst, "src": _src})
