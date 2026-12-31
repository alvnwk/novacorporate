/* ==========================================================================
   Alvin Nowakowski (EI) — wording and prices of the quotes and contracts.
   These are the starting values: everything here can be changed from the
   workspace (Quotes → Settings) without touching this file.

   Text format:  "## Title"  ·  "- bullet"  ·  "[ ] tick box"  ·  "> form line"
                 "**bold**"  ·  {placeholder} replaced by the document's data.
   No private details here (this file is public): the address, the phone number
   and the mediator are typed in the workspace and stay in the database.
   ========================================================================== */
window.NovaAlvin = {
  biz: {
    address: '', phone: '', mediator: '',
    email: 'contact@anowakowski.eu',
    siret: '134 676 741 00017',
    vat: 'TVA non applicable, art. 293 B du CGI.',
  },
  terms: { validity: 30, delay: 7, deposit: 30, balance: 15 },
  /* Prices published on anowakowski.eu (Services → Tarifs), checked on 2026-12-29. */
  prices: { simple: 450, vitrine: 670, premium: 925, language: 125, page: 90, signature: 75, retouche: 60, online: 45, anim_s: 20, anim_m: 40, anim_l: 60 },
  /* Earlier starting values: settings saved with them follow the new ones. */
  previous: { prices: { retouche: 40 }, biz: { vat: 'TVA non applicable, article L. 233-3 du CIBS (ancien article 293 B du CGI).' } },

  /* Students and declared non-profit organisations, as announced on anowakowski.eu. */
  discount: { key: 'discount', rate: 20, excluded: ['simple'], name: 'Student or non-profit discount (−20%)', label: 'Réduction étudiants et associations (−20 %)', desc: 'Sur l’offre choisie, sur présentation d’une carte étudiante, ou pour une association à but non lucratif bien déclarée auprès du greffe.' },

  /* includes: options already part of the offer, so that they are never charged twice. */
  offers: [
    { key: 'simple', name: 'Simple site', note: '2 pages, 1 language, 1 round of changes', includes: [], project: 'Site simple', label: 'Site simple', desc: 'Deux pages maximum, hors mentions légales. Design épuré, adapté à l’image du client, lisible sur téléphone et sur ordinateur, lien de contact. Une langue et une série de retouches comprises.' },
    { key: 'vitrine', name: 'Showcase site', note: '4 pages, 2 languages, 2 rounds of changes', includes: ['online'], project: 'Site vitrine', label: 'Site vitrine classique', desc: 'Quatre pages maximum, hors mentions légales : accueil, présentation, services, contact. Design adapté à l’image du client, lisible sur téléphone et sur ordinateur, lien de contact. Deux langues et deux séries de retouches comprises. Mise en ligne comprise si le client souscrit à un hébergeur et y laisse l’accès au prestataire.' },
    { key: 'premium', name: 'Premium site', note: '6 pages, 2 languages, 3 rounds of changes', includes: ['signature', 'online', 'animations'], project: 'Site premium', label: 'Site premium', desc: 'Six pages maximum, hors mentions légales. Design adapté à l’image du client, lisible sur téléphone et sur ordinateur, lien de contact, animations, mode nuit et couleurs au choix. Retrait de la signature du prestataire compris. Deux langues et trois séries de retouches comprises. Mise en ligne comprise si le client souscrit à un hébergeur et y laisse l’accès au prestataire.' },
  ],
  options: [
    { key: 'language', name: 'Extra language', many: true, label: 'Langue supplémentaire', desc: 'Traduction comprise.' },
    { key: 'page', name: 'Extra page', many: true, label: 'Page supplémentaire', desc: '' },
    { key: 'signature', name: 'Signature removed', label: 'Retrait de la signature en bas du site', desc: '' },
    { key: 'retouche', name: 'Extra round of changes', many: true, label: 'Série de retouches supplémentaire', desc: '' },
    { key: 'online', name: 'Going online and hosting help', label: 'Mise en ligne et aide à l’hébergement', desc: 'Hors prix du nom de domaine et de l’hébergement, payés directement par le client.' },
  ],
  /* The animations of anowakowski.eu/services/animations. The price depends on the
     size and is an estimate: the exact amount is the one written on the quote. */
  animationsUrl: 'https://anowakowski.eu/services/animations/',
  sizes: [
    { key: 'anim_s', name: 'Simple animation' },
    { key: 'anim_m', name: 'Medium animation' },
    { key: 'anim_l', name: 'Elaborate animation' },
  ],
  animations: [
    { key: 'anim-confirmation', size: 'anim_s', name: 'Confirmation pulse', label: 'Animation : confirmation qui pulse', desc: 'Le bouton confirme que l’action a bien été prise en compte. Payée une seule fois.' },
    { key: 'anim-grow', size: 'anim_m', name: 'Grow in place', label: 'Animation : agrandissement', desc: 'L’élément s’ouvre au lieu d’être remplacé. Payée une seule fois.' },
    { key: 'anim-icon', size: 'anim_s', name: 'Morphing icon', label: 'Animation : icône qui se transforme', desc: 'Une icône devient une autre dans un léger flou. Payée une seule fois.' },
    { key: 'anim-listend', size: 'anim_s', name: 'Elastic list end', label: 'Animation : fin de liste élastique', desc: 'La liste dépasse un peu puis revient, comme sur un téléphone. Payée une seule fois.' },
    { key: 'anim-reveal', size: 'anim_s', name: 'Image reveal', label: 'Animation : image révélée', desc: 'La photo apparaît derrière un volet. Payée une seule fois.' },
    { key: 'anim-focus', size: 'anim_s', name: 'Single focal point', label: 'Animation : un seul point d’attention', desc: 'Le fond s’efface quand une fenêtre s’ouvre. Payée une seule fois.' },
    { key: 'anim-heart', size: 'anim_l', name: 'Liquid heart', label: 'Animation : cœur liquide', desc: 'Le cœur se remplit comme un verre. Payée une seule fois.' },
    { key: 'anim-magnet', size: 'anim_m', name: 'Magnetic button', label: 'Animation : bouton magnétique', desc: 'Le bouton suit légèrement la souris. Payée une seule fois.' },
    { key: 'anim-switch', size: 'anim_s', name: 'Elastic switch', label: 'Animation : interrupteur élastique', desc: 'Le bouton s’étire puis se cale. Payée une seule fois.' },
    { key: 'anim-menu', size: 'anim_m', name: 'Menu from its button', label: 'Animation : menu qui sort du bouton', desc: 'Le menu s’ouvre depuis l’endroit où l’on a cliqué. Payée une seule fois.' },
    { key: 'anim-search', size: 'anim_m', name: 'Expanding search', label: 'Animation : recherche qui se déplie', desc: 'La loupe se déroule en champ de recherche. Payée une seule fois.' },
    { key: 'anim-progress', size: 'anim_l', name: 'Button to progress bar', label: 'Animation : bouton devenu barre', desc: 'Le bouton se change en barre de chargement, puis revient. Payée une seule fois.' },
    { key: 'anim-skeleton', size: 'anim_m', name: 'Skeleton loading', label: 'Animation : chargement en squelette', desc: 'La forme de la page s’affiche avant son contenu. Payée une seule fois.' },
    { key: 'anim-selector', size: 'anim_m', name: 'Trailing selector', label: 'Animation : sélecteur à deux temps', desc: 'La pastille glisse, suivie de son ombre. Payée une seule fois.' },
    { key: 'anim-bubble', size: 'anim_l', name: 'Tilting bubble', label: 'Animation : bulle qui penche', desc: 'La valeur du curseur s’incline selon la vitesse. Payée une seule fois.' },
    { key: 'anim-bounce', size: 'anim_m', name: 'Elastic bounce', label: 'Animation : rebond élastique', desc: 'L’élément déplacé revient à sa place en rebondissant. Payée une seule fois.' },
  ],

  signature: {
    kept: 'Une signature discrète du prestataire figure en bas du site. Le client ne peut pas la retirer sans avoir choisi l’option de retrait ({prix_signature}).',
    removed: 'Le client a choisi l’option de retrait : aucune signature du prestataire ne figure en bas du site.',
    included: 'Le retrait de la signature est compris dans l’offre : aucune signature du prestataire ne figure en bas du site.',
  },

  texts: {
    quote: `## Conditions
Le délai court à compter de la réception {acompte_et}de tous les contenus (textes, photos, logo). Le devis est gratuit. Une série de retouches est la liste de toutes les modifications, envoyée en une fois ; un changement complet de design ou de contenu fait l’objet d’un nouveau devis.
Les factures sont générées par Indy. Paiement par virement. Entre professionnels, tout retard entraîne des pénalités égales à trois fois le taux d’intérêt légal et une indemnité forfaitaire de 40 € pour frais de recouvrement. Pas d’escompte en cas de paiement anticipé.
Un contrat signé par les deux parties complète ce devis avant le début du travail.`,

    contract: `## 1. Objet
Le client confie au prestataire la création d’un site internet, telle que décrite dans le devis n° {devis_numero} du {devis_date}, joint au contrat. En cas de contradiction entre les deux documents, le contrat l’emporte.

## 2. Ce que comprend la prestation
{prestations}
Toute demande supplémentaire fait l’objet d’un nouveau devis, accepté par écrit avant d’être réalisée.

## 3. Ce que fournit le client
Le client remet au prestataire une description détaillée de son projet, ses textes, ses photos et, si possible, son logo. Il garantit qu’il a le droit de les utiliser. Il désigne une personne chargée de répondre au prestataire et de valider le travail.

## 4. Délais
Le site est livré dans les {delai} suivant la réception {acompte_et}de tous les contenus. Si le client tarde à répondre ou à fournir un contenu, le délai est prolongé d’autant. Le prestataire prévient sans attendre le client de toute difficulté qui pourrait retarder la livraison.

## 5. Retouches
Une série de retouches est la liste de toutes les modifications souhaitées, envoyée en une fois par écrit. Une série supplémentaire est facturée {prix_retouche}. Un changement complet de design ou de contenu fait l’objet d’un nouveau devis.

## 6. Prix et paiement
Le prix total est de **{total}**. {tva}
{echeancier}
Les factures sont générées par Indy. Le paiement se fait par virement. Si le client est un professionnel, tout retard entraîne de plein droit des pénalités égales à trois fois le taux d’intérêt légal et une indemnité forfaitaire de 40 € pour frais de recouvrement.

## 7. Nom de domaine et hébergement
Le nom de domaine et l’hébergement sont souscrits au nom du client et payés par lui, y compris leur renouvellement. Le prestataire peut conseiller un hébergeur, mais ne répond pas des pannes, des tarifs ou des décisions de celui-ci.

## 8. Livraison et validation
Le site est livré lorsque le prestataire le met à la disposition du client, en ligne ou par remise des fichiers. Le client dispose de 7 jours pour signaler par écrit ce qui n’est pas conforme au devis ; le prestataire le corrige sans frais et sans que cela compte comme une série de retouches. Sans remarque dans ce délai, le site est considéré comme validé.

## 9. Problèmes après la livraison
Pendant un mois après la livraison, le prestataire corrige gratuitement tout problème qui n’est pas causé par le client ou par un tiers agissant à sa demande. Ensuite, les interventions sont proposées à 40 € de l’heure, sans engagement.

## 10. Propriété du site
Une fois la totalité du prix payée, le prestataire cède au client, à titre exclusif, ses droits d’auteur sur le site créé pour lui :
- le droit de le reproduire, sur tout support numérique, pour l’héberger, le sauvegarder et le mettre en ligne ;
- le droit de le représenter, c’est-à-dire de le montrer au public sur internet ;
- le droit de l’adapter, de le modifier, de le traduire et de le faire évoluer, par lui-même ou par un tiers.
Cette cession vaut pour l’activité et la communication du client, dans le monde entier et pour toute la durée légale de protection des droits d’auteur. Son prix est compris dans celui du contrat. Jusqu’au paiement complet, le prestataire conserve ses droits.
Le prestataire garde ses méthodes et ses éléments de code génériques, que le client peut utiliser librement au sein du site. Les polices, bibliothèques et images de tiers restent soumises à leurs propres licences. Le client reste propriétaire des contenus qu’il a fournis.

## 11. Signature et références
{signature} Le prestataire peut présenter le site dans son portfolio, sauf si le client s’y oppose par écrit.

## 12. Informations légales et données personnelles
Le client est l’éditeur du site. Il est responsable de ses contenus, de ses mentions légales et du respect des règles sur les données personnelles. Le prestataire garde confidentiels les accès et les informations qui lui sont confiés et ne les utilise que pour réaliser la prestation.

## 13. Responsabilité
Le prestataire s’engage à travailler avec soin. Il peut aider à faire connaître le site à Google, mais ne garantit ni une position dans les résultats, ni un nombre de visites, ni un chiffre d’affaires. Si le client est un professionnel, la responsabilité du prestataire est limitée au prix du contrat, sauf faute lourde ou intentionnelle et dommage corporel.

## 14. Fin anticipée du contrat
Si l’une des parties ne respecte pas une obligation importante et ne corrige pas la situation dans les 15 jours suivant une demande écrite, l’autre peut mettre fin au contrat. Si le client abandonne le projet, il paie le travail déjà réalisé, moins les sommes déjà versées. Si le prestataire y renonce, il rembourse les sommes reçues pour le travail non livré. Aucune partie n’est responsable d’un retard dû à un cas de force majeure.

## 15. Droit applicable et litiges
Le contrat est soumis au droit français. En cas de désaccord, les parties cherchent d’abord une solution amiable. À défaut, le litige est porté devant le tribunal compétent selon la loi.

Fait en deux exemplaires, un pour chaque partie. Le devis n° {devis_numero} est joint au contrat.`,

    annex: `# Annexe : informations du consommateur
Cette annexe s’applique au client consommateur, ou au petit professionnel qui bénéficie des mêmes règles (article L. 221-3 du code de la consommation).

## Droit de rétractation
Lorsque le contrat est conclu à distance ou hors établissement, le client peut changer d’avis sans donner de motif pendant 14 jours à compter de sa signature. Il lui suffit d’envoyer, avant la fin de ce délai, une déclaration claire ou le formulaire ci-dessous à {email} ou à l’adresse du prestataire. Il est remboursé au plus tard dans les 14 jours suivant sa demande, par le même moyen de paiement, sous réserve du travail déjà réalisé à sa demande.
Si le contrat est signé hors établissement, par exemple chez le client, aucun paiement n’est demandé avant 7 jours : l’acompte n’est dû qu’à la fin de ce délai.
[ ] Je demande que le travail commence avant la fin du délai de 14 jours. Si je me rétracte ensuite, je paierai la part du travail déjà réalisée. Je reconnais que je perdrai mon droit de rétractation une fois la prestation entièrement exécutée.
Date et signature du client :
{espace}

## Garantie légale de conformité
Le consommateur bénéficie, pendant deux ans à compter de la fourniture du site, de la garantie légale de conformité des contenus numériques (articles L. 224-25-12 et suivants du code de la consommation), ainsi que de la garantie des vices cachés (articles 1641 et suivants du code civil). Ces garanties s’appliquent en plus de celle de l’article 9.

## Médiation
Si une réclamation écrite n’aboutit pas, le consommateur peut saisir gratuitement le médiateur de la consommation : {mediateur}.

## Formulaire de rétractation
> À renvoyer uniquement pour se rétracter du contrat.
> À l’attention d’Alvin Nowakowski (EI), {adresse}, {email} :
> Je vous notifie par la présente ma rétractation du contrat portant sur la prestation de services suivante : création d’un site internet, contrat n° {contrat_numero}.
> Commandé le : ……………………
> Nom du client : ……………………………………………
> Adresse du client : ……………………………………………………………………
> Date et signature (en cas d’envoi sur papier) :`,
  },
};

/* Texts saved before the Indy mention follow the new ones, unless they were edited. */
window.NovaAlvin.INDY_LINE = 'Les factures sont générées par Indy. ';
