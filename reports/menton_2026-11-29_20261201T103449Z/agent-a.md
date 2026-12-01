# Analyse initiale — IA A

Fournisseur : openai · modèle : gpt-6.1-sol · statut : **ok**
Empreinte du mandat : a5d4b7aa13fc5b6f60752f1d938ba2b756a150d6e3b3f3dc72e1baf2622b4d12 · empreinte de l’entrée : 6ef68ca69b5cbdda2d63448d6f2e478ea3e57791df5a19f988df57305ba6b163
Coût : 0.1604 $ (30990 jetons lus, 9841 écrits)

> Texte produit par l’IA, publié sans aucune modification ni relecture de l’éditeur.

## Résumé

Le paquet annonce une reproduction conforme des 92 notes et de tous les rangs, mais ne permet pas de refaire indépendamment ces calculs ni de valider les données primaires. Les principales fragilités sont la place des avis de profil non précisé (75,5 % des avis comptés), deux barèmes lisibles pourtant classés « illisibles », et une mention TTC explicite non créditée chez Olmeta. L'ancienneté, le volume d'avis et la documentation numérique influencent sensiblement les résultats. Plusieurs contrôles sont favorables au classement, et aucune preuve suffisante de manipulation n'est fournie. L'éditeur demeure néanmoins un concurrent intéressé. Les vérifications des barèmes sont postérieures aux observations publiées : elles justifient des corrections ou investigations, mais ne prouvent pas seules une erreur historique.

## Constats

### A-1 · Le classement dépend fortement d'avis dont le profil transactionnel n'est pas précisé

Catégorie : donnees · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

La sélection des avis ne permet pas de confirmer que les résultats décrivent exclusivement l'expérience de vendeurs et d'acquéreurs. Le contrefactuel établit une forte dépendance à cette convention, sans démontrer que l'exclusion de ces avis serait une meilleure règle : elle pourrait aussi supprimer des expériences pertinentes.

Preuves : tests_biais.avis_non_precises : 3 390 avis non précisés, tous comptés, sur 4 493 avis comptés ; part fournie : 0,755. ; scenario_sans_non_precises : 85 rangs changés, déplacement médian de 8 places, maximum de 42 ; 8 membres du top 10 conservés.

Incertitude : Les textes et profils individuels ne sont pas fournis. Un profil non précisé n'est pas nécessairement un profil hors vente ou achat.

### A-2 · Deux barèmes pénalisés comme illisibles sont lisibles dans les pièces de contrôle

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Immotop : publication, TTC, payeur et couverture des grandes tranches sont confirmés par le texte actuel ; le vendeur est désigné, sauf stipulation contraire au mandat. Immobiltrend : publication et TTC confirmés ; absence de payeur vendeur/acquéreur confirmée dans l'extrait ; couverture des grandes tranches confirmée pour les prix entiers à partir de 1 €, avec réserve sur les bornes. Le forfait « illisible » est donc contredit par la lisibilité actuelle des deux pièces. Cela révèle un risque de noter la capacité de l'outil plutôt que la transparence de l'agence. L'effet exact sur les notes et rangs n'est pas fourni.

Preuves : baremes_relus.immotop : valeur publiée de 20/100 le 21/11 ; PDF extrait le 01/12 contenant les taux de 6 %, 5,5 % et 5,25 %, la mention TTC et le payeur. ; baremes_relus.immobiltrend-group-real-estate : valeur publiée de 20/100 le 21/11 ; PDF extrait le 01/12 contenant un forfait de 5 000 €, un taux de 6 % et « Ces prix s'entendent TVA comprise ».

Incertitude : Les pièces du 21/11 et l'état de l'outil à cette date ne sont pas fournis. Les difficultés historiques d'extraction restent possibles.

### A-3 · Olmeta : le zéro sur les montants TTC est contredit par une mention explicite

Catégorie : honoraires · nature : fait_verifie · gravité : majeur · concerne l’éditeur : non

Publication 67 : confirmée. TTC 0 : contredit par l'en-tête explicite. Payeur 0 : confirmé pour la vente ; les mentions bailleur et preneur concernent la location et ne répondent pas à ce critère. Complétude 34 : confirmée pour la couverture des grandes tranches, avec réserve littérale sur certaines bornes, notamment 20 000 € et 2 000 001 €. La correction TTC représenterait 30 unités de barème ; son incidence finale et son effet sur le rang nécessitent un recalcul individuel.

Preuves : points_publies : publication 67/67, TTC 0/30, payeur 0/48, complétude 34/34. ; texte_page : « Prix TTC au taux de TVA actuel de 20% ». ; texte_page : tranches de moins de 20 000 € à plus de 2 000 001 €.

Incertitude : Relecture du 01/12 contre observation du 21/11 ; aucune empreinte du document initial n'est fournie pour comparaison.

### A-4 · Un conflit d'intérêts structurel subsiste sans agence de l'éditeur classée à Menton

Catégorie : conflit_interets · nature : fait_verifie · gravité : majeur · concerne l’éditeur : oui

L'éditeur exploite des agences concurrentes sur la Côte d'Azur et choisit une méthode appliquée aux autres professionnels. L'absence de ses agences à Menton écarte un avantage de rang direct dans cette ville, mais pas l'intérêt concurrentiel. Les contrôles de reproduction et le tirage annoncé constituent des garanties partielles, pas une indépendance de gouvernance.

Preuves : classement.editeur : SARL GESTION CASSINI ; classement.agences_editeur : gestion-cassini et immovendu. ; agences_editeur : objet vide ; tests_biais.groups.editeur.n : 0 ; voisines_editeur.n : 0. ; echantillon.commitment : dépôt sous le compte thomasgestioncassini.

Incertitude : Aucun bénéfice commercial effectif, traitement préférentiel ou intention de manipulation n'est démontré.

### A-5 · La conformité arithmétique annoncée ne valide pas les classifications primaires

Catégorie : donnees · nature : non_verifiable · gravité : majeur · concerne l’éditeur : non

Les profils, problèmes signalés, doublons et réponses aux avis ne peuvent pas être contrôlés indépendamment. Les erreurs éventuelles toucheraient des critères fortement pondérés. Aucun taux d'erreur ni biais directionnel de l'IA ne peut être déduit du paquet ; une validation humaine contradictoire reste nécessaire.

Preuves : resultats_deterministes.statuts.donnees_primaires : non_verifiees. ; resultats_deterministes.statuts.dedoublonnage : non_verifie. ; I-9 : problèmes signalés calculés sur les avis uniques dont le texte a été lu par l'IA. ; I-14 : poids des problèmes signalés de 15,1 points dans la note ; qualité des avis de 30,1 points.

Incertitude : Absence de textes d'avis, d'étiquettes individuelles, de résultats de double lecture et de matrice d'erreurs.

### A-6 · Avantages observés des réseaux et des agences à grand volume, sans causalité démontrée

Catégorie : biais · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Les écarts calculés sont de 16,93 points entre réseaux et indépendantes et de 21,59 points entre grands et petits volumes. Le volume reçoit un avantage explicite dans la formule ; les infrastructures documentaires mutualisées peuvent également favoriser les réseaux. Il n'est toutefois pas établi que ces écarts soient injustifiés ni que le volume d'avis mesure la taille économique de l'agence.

Preuves : groups.reseau : 11 agences, note moyenne 79,87 ; independante : 81 agences, 62,94. ; groups.grand_volume_avis : 32 agences, note moyenne 74,36 ; petit_volume_avis : 30 agences, 52,77. ; Réseaux contre indépendantes : honoraires 90,9 contre 54,7 ; information 81,6 contre 54,2. ; I-14 : volume explicitement pondéré à 7,6 % de la note.

Incertitude : Groupes non appariés ; taille, ancienneté, qualité réelle et moyens numériques peuvent expliquer ensemble ces écarts. La détection des réseaux par motifs n'est pas vérifiée.

### A-7 · L'ancienneté favorise mécaniquement les sociétés anciennes et traite l'absence de date comme dix ans

Catégorie : anciennete · nature : calcul_reproduit · gravité : majeur · concerne l’éditeur : non

Le critère représente jusqu'à 3,8 points de note. La valeur manquante 50 équivaut à dix ans et apporte 1,9 point : elle peut avantager une société très récente ou désavantager une société ancienne. Les sociétés récentes restent néanmoins mieux notées en moyenne de 3,01 points, résultat qui contredit l'hypothèse d'une domination générale des anciennes sociétés dans le classement.

Preuves : Poids ancienneté : 3,8 % ; règle I-10 : progression proportionnelle jusqu'à vingt ans. ; V-10d : six dates manquantes, valeur 50. ; sans_anciennete : 78 rangs changés, déplacement maximal de 7, médian de 2 ; 9 membres du top 10 conservés. ; Sociétés de moins de dix ans : note moyenne 68,63 ; dix ans et plus : 65,62.

Incertitude : Les âges réels des six sociétés sans date et leurs notes individuelles sont absents. La suppression du critère est un scénario méthodologique, pas une correction certaine.

### A-8 · La référence niçoise utilisée à Menton n'est pas recalculable avec ce paquet

Catégorie : methode · nature : non_verifiable · gravité : mineur · concerne l’éditeur : oui

L'origine extérieure à Menton du lissage crée une dépendance à la composition et aux notes du référentiel niçois. La moyenne d'agences, non pondérée par le nombre d'avis, donne le même poids à chaque agence de référence. Il faut fournir les entrées niçoises contemporaines pour vérifier 4,47 et mesurer l'effet d'une référence locale. Aucun avantage spécifique à l'éditeur n'est quantifiable ici.

Preuves : resultats_deterministes.recalcul.m_ref : 4,47. ; I-2 : moyenne simple des notes moyennes de toutes les agences niçoises listées, classées ou non ; exemple de 4,453 au 15/11/2026. ; Absence des notes globales des agences de Nice dans le paquet Menton.

Incertitude : Les valeurs 4,453 et 4,47 portent potentiellement sur des relevés différents ; leur écart ne prouve pas une erreur.

### A-9 · Les arrondis affectent deux rangs, contrairement à la promesse de note exacte

Catégorie : calcul · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

L'effet publié est limité mais réel : il faut annoncer que le classement repose sur des notes arrondies et expliciter le dernier départage. Le scénario remplaçant le nombre total d'avis par les seuls avis vente/achat ne change aucun rang dans ce relevé, ce qui limite la portée pratique de cette seconde ambiguïté.

Preuves : I-7 : sous-critères et piliers arrondis au dixième, note finale au centième ; citation « rangées selon leur note exacte ». ; effet_des_regles_vs_texte_initial.I-7 : 67 notes et 2 rangs modifiés, déplacement maximal d'une place, top 10 inchangé. ; I-11 : dernier départage par ordre interne de la base ; l'auditeur utilise un identifiant stable.

Incertitude : Les deux agences concernées et les valeurs avant arrondi ne sont pas données.

### A-10 · La synthèse « aucune contradiction » masque des ambiguïtés internes du dossier méthodologique

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Les étiquettes automatiques ne suffisent ni à conclure à une documentation parfaite, ni à qualifier toutes les règles de cachées. Plusieurs champs documented_by apportent effectivement la précision annoncée manquante. I-4 nécessite de rendre l'exception de régularité parfaitement explicite ; I-6 distingue bien sous-critère et pilier et n'établit donc pas, à lui seul, une contradiction. L'effet cumulé fourni reste de deux rangs et d'une place au maximum.

Preuves : statuts.texte_documentation : complete ; texte_coherence : aucune_contradiction_repertoriee. ; I-4 : retrait général des doublons annoncé, mais tous les avis comptés pour la régularité ; documented_by mentionne explicitement cette exception. ; I-6 : redistribution d'un sous-critère, alors que la citation prohibitive porte sur un pilier. ; I-7 : coexistence de la mention d'arrondi et de « note exacte ». ; Scénarios I-4 et I-6 : aucune note ni aucun rang modifié.

Incertitude : Le texte public intégral et son historique ne sont pas joints ; plusieurs rubriques semblent conserver des formulations initiales malgré l'ajout de précisions.

### A-11 · Les données incomplètes peuvent modifier les poids effectifs des critères

Catégorie : methode · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Une note globale non contextualisée peut agréger des profils que le relevé individuel aurait filtrés. L'âge fixe de trois ans peut surpondérer des avis plus anciens ou sous-pondérer des avis plus récents. La redistribution modifie aussi le contenu mesuré selon la disponibilité des données. Pour Service, le critère problèmes peut porter tout le poids du pilier de 19,9 % au lieu de ses 15,1 % nominaux. Cela mérite une publication des statuts et poids effectifs par agence, sans assimiler automatiquement absence d'avis négatif et information manquante.

Preuves : I-1 : plateforme non relevée intégralement, note globale et poids fixe de 0,5 par avis, sans profil ni date. ; I-6 : régularité retirée en l'absence de relevé individuel, poids reporté sur qualité et volume. ; I-14 : Service calculé sur les seuls problèmes lorsque le critère réponse est retiré. ; I-8 : réponses évaluées sur les avis Google de vente/achat à trois étoiles ou moins dont le statut de réponse est relevé.

Incertitude : Nombre d'agences effectivement concernées et scores individuels absents ; le scénario alternatif I-6 est sans effet dans ce relevé.

### A-12 · Trois signalements de partage d'avis restent inexpliqués

Catégorie : donnees · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Ces signalements justifient un rapprochement des textes, fiches et diviseurs de partage. Ils ne prouvent pas trois erreurs de calcul : un export incomplet ou le périmètre de détection peut expliquer l'écart. Aucun effet chiffré sur les notes n'est disponible. Le zéro doublon déclaré n'établit pas l'absence réelle de doublons.

Preuves : V-7 : count 3, nombre déclaré d'agences partageant l'avis différent du nombre de fiches visibles dans l'export. ; I-13 : partage détecté par les 120 premiers caractères d'un texte d'au moins 60 caractères ; textes absents de l'export. ; V-6 : zéro doublon déclaré, dédoublonnage non vérifiable.

Incertitude : Les identifiants des avis, leurs textes et les coefficients exacts ne sont pas fournis.

### A-13 · Amarante : publication et tranches confirmées, attribution TTC à clarifier

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Publication 67 : confirmée. TTC 30 : impossible à juger définitivement ; l'attribution est contredite si tous les montants doivent être directement exprimés TTC, mais peut être admise si une TVA explicite et calculable suffit. La première tranche correspond à 4 590 € TTC. Payeur 0 : confirmé pour la vente, car une base net vendeur ne désigne pas le débiteur des honoraires. Complétude 34 : confirmée pour les tranches de vente de 0 à un prix sans plafond.

Preuves : Points publiés : publication 67, TTC 30, payeur 0, complétude 34. ; Texte : de 0 à 76 225 €, « 3.825 € + TVA 20 % » ; au-dessus, « 6% TTC ». ; Texte : « honoraires calculés sur la base du prix net vendeur ».

Incertitude : La définition opérationnelle de « Montants TTC » n'est pas fournie intégralement ; la première tranche permet le calcul du TTC mais ne l'affiche pas directement.

### A-14 · Azur Métropole, Azur Patrimoine et Biovès : distinguer TTC de location et TTC de vente

Catégorie : honoraires · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Azur Métropole : publication 67 confirmée ; TTC 0 et payeur 0 confirmés pour la vente, les mentions TTC et locataire relevant de la location ; complétude 0 confirmée par le plafond de l'habitation. Azur Patrimoine : publication 67, TTC 0 et payeur 0 confirmés ; complétude 34 impossible à confirmer au sens de tous les prix, car plusieurs tableaux sont plafonnés. Biovès : publication 67, TTC 0 et payeur 0 confirmés pour la vente ; complétude 34 confirmée pour la couverture des grandes tranches, avec réserve sur les signes perdus et le prix exact de 300 001 €. La répartition entre agences en inter-cabinet ne désigne pas le vendeur ou l'acquéreur comme payeur.

Preuves : Azur Métropole : points 67/0/0/0 ; tableau habitation plafonné à 2 000 000 €. ; Azur Patrimoine : points 67/0/0/34 ; habitation entre 1 000 € et 20 000 000 €, commercial plafonné à 2 000 000 €. ; Biovès : points 67/0/0/34 ; taux 6 %, 5 % et 4 %, dernière tranche « > 300 001 € ».

Incertitude : L'extraction peut perdre des signes de borne. Le périmètre de prix exigé pour la complétude n'est pas détaillé.

### A-15 · Plusieurs attributions élevées sont invérifiables faute de contenu de barème extrait

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Pour chacune de ces trois agences, publication, TTC, payeur et complétude sont impossibles à juger d'après le contenu tarifaire fourni. Chez Marchetti, un lien de téléchargement est attesté mais pas son contenu ; chez I.D.M, un fichier est accessible, sans texte exploitable. Chez Européenne, même le zéro payeur ne peut pas être confirmé par l'absence du barème dans l'extrait. Ces cas ne constituent pas des preuves de points indus.

Preuves : Agence Européenne : points 67/30/0/34 ; texte extrait limité à la navigation et aux coordonnées. ; Marchetti : points 67/30/48/34 ; texte contenant « Download fees », sans tarif extrait. ; I.D.M Properties : points 67/30/0/0 ; PDF HTTP 200, 1 311 610 octets, statut contenu_insuffisant.

Incertitude : Des PDF, images ou éléments intégrés peuvent contenir les informations absentes de l'extraction. Les observations datent du 21/11 et les relectures du 01/12.

### A-16 · Les statuts « illisibles » restants ne distinguent pas absence, échec technique et document non extrait

Catégorie : honoraires · nature : non_verifiable · gravité : mineur · concerne l’éditeur : non

Pour chacune, la justification exacte du forfait 20 est impossible à confirmer. Centrale, Cerutti et Nicevista sont compatibles avec une extraction n'ayant pas atteint le barème ; Hemma présente un échec d'accès, pas une preuve d'illisibilité ; Immocenter présente un fichier non exploité. Publication effective, TTC, payeur et complétude restent impossibles à juger séparément. Une règle uniforme est utile, mais devrait distinguer ces situations et prévoir une lecture manuelle de recours.

Preuves : Ces cinq agences reçoivent 20/100 pour « barème trouvé mais illisible par notre outil ». ; Centrale, Cerutti et Nicevista : pages extraites sans tarifs. ; Hemma : HTTPError. ; Immocenter : PDF HTTP 200 de 159 143 octets, contenu_insuffisant.

Incertitude : Absence des documents visuels, des liens incorporés et des traces d'extraction initiales.

### A-17 · Les dates du registre ne mesurent pas l'ancienneté de l'enseigne locale

Catégorie : anciennete · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

L'uniformité par SIREN est favorable à l'égalité d'application, mais une nouvelle enseigne exploitée par une société ancienne bénéficie de l'âge de cette société. Inversement, une activité historique reprise par une société récente peut perdre cette ancienneté. Aucun de ces cas n'est démontré ici. Il faut présenter le critère comme ancienneté juridique, et non comme preuve d'expérience de l'équipe ou d'implantation locale.

Preuves : V-10 : 10 groupes de même SIREN, couvrant 23 fiches, avec même ancienneté. ; V-10b : aucune date de lancement d'enseigne relevée sur 92 agences. ; V-10c, V-10e et V-10f : aucune saisie manuelle, exception ou divergence de date dans un même groupe. ; registre_entreprises.limite : date de création de la société, pas de l'enseigne.

Incertitude : Aucune date d'ouverture d'établissement, de reprise ou de lancement d'enseigne ne permet une comparaison alternative.

### A-18 · Les variantes de pondération montrent une stabilité du sommet supérieure à celle de l'ensemble

Catégorie : biais · nature : fait_verifie · gravité : mineur · concerne l’éditeur : non

Le top 10 est relativement robuste à ces perturbations, mais la position exacte de nombreuses agences dépend du choix des poids. Conserver les membres du top 10 ne signifie pas conserver leur ordre. Ces tests n'établissent ni optimalité des poids ni manipulation ; ils invitent à éviter une interprétation excessive des petits écarts de rang.

Preuves : Variantes plus ou moins 20 : entre 24 et 59 rangs modifiés selon le pilier et le sens. ; Déplacements maximaux : 7 places pour les honoraires, 6 pour les avis, 5 pour Service. ; Chaque variante de pondération conserve 9 ou 10 membres du top 10.

Incertitude : Les nouvelles pondérations détaillées, l'amplitude des écarts de notes et les agences déplacées ne sont pas jointes.

### A-19 · L'écart numérique observé ne prouve pas une notation cachée de l'estimation en ligne

Catégorie : biais · nature : calcul_reproduit · gravité : mineur · concerne l’éditeur : non

L'écart de note est de 14,73 points, mais il peut provenir des autres critères et ne démontre pas que l'estimation en ligne reste notée. La transparence documentaire peut indirectement favoriser les agences les mieux équipées. L'effet spécifique sur les agences sans site est non mesurable avec ce paquet et ne doit pas être déduit du groupe sans estimation.

Preuves : Version v6 : estimation en ligne non notée. ; Avec estimation : 63 agences, moyenne 69,61 ; sans estimation : 29 agences, 54,88. ; Honoraires moyens : 69,1 contre 37,3 ; conformité : 55,5 contre 34,7. ; Aucun groupe distinct d'agences sans site n'est fourni.

Incertitude : Les groupes reflètent des différences multiples de moyens et de documentation ; aucune expérience contrôlée n'isole l'effet d'un site ou d'un outil numérique.

### A-20 · Immobilia et Sunrise : plusieurs zéros sont justifiés par le texte fourni

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Immobilia : publication 67, TTC 30 et payeur 48 confirmés ; complétude 0 confirmée par l'intervalle non couvert entre les seuils indiqués, bornes comprises. Sunrise : publication 67 et payeur 48 confirmés ; TTC 0 confirmé par l'absence de qualification TTC des tarifs de vente dans le texte ; complétude 0 confirmée par les plafonds et lacunes des tableaux. La désignation d'un payeur selon mandat est acceptée de façon cohérente pour les deux agences.

Preuves : Immobilia : points 67/30/48/0 ; « à la charge du vendeur ou de l'acquéreur selon mandat » ; prix < 99 000 € et > 100 000 €. ; Sunrise : points 67/0/48/0 ; payeur vendeur, acquéreur ou partagé ; tableaux habitation plafonnés à 1 000 000 €.

Incertitude : Ces confirmations concernent les textes relus le 01/12, pas une preuve d'identité avec ceux du 21/11.

### A-21 · FCI, Limandat et Testa : les principales attributions sont étayées

Catégorie : honoraires · nature : fait_verifie · gravité : info · concerne l’éditeur : non

FCI : les quatre scores sont confirmés pour la vente ; la mention propriétaire concerne une prestation locative et ne contredit pas le zéro payeur en vente. Limandat : publication, TTC, payeur et complétude confirmés, le taux général ne nécessitant pas de tranches de prix. Testa : publication, TTC et payeur confirmés ; complétude confirmée sous la lecture usuelle de X comme absence de plafond. Ces pièces fournissent des éléments favorables à la qualité d'une partie de la notation.

Preuves : FCI : points 67/30/0/34 ; tranches de 0 à 45 000 €, puis 76 500 €, puis au-delà ; mentions TTC malgré caractères triplés. ; Limandat : points 67/30/48/34 ; tarif général de vente de 6 % TTC, vendeur ou acquéreur selon le mandat. ; Testa : points 67/30/48/34 ; tarifs TTC de 1 € jusqu'à la dernière tranche « de 1 000 000 € à X € ».

Incertitude : Le texte FCI exige une normalisation des caractères répétés ; chez Testa, X est interprété comme une borne supérieure ouverte. La version anglaise de Limandat précise que le français prévaut.

### A-22 · Les rapprochements de dates disponibles sont tous conformes, avec une couverture partielle

Catégorie : anciennete · nature : fait_verifie · gravité : info · concerne l’éditeur : non

Aucun écart de date n'est établi dans les comparaisons réussies. Une erreur HTTP ne constitue ni une date fausse ni une société introuvable. Le résultat favorable pour une autre agence du même SIREN peut corroborer la date juridique commune, sous réserve de la bonne attribution des identifiants. La couverture directe reste de 29 fiches sur 92, et ne valide pas toutes les dates.

Preuves : registre_entreprises.counts : 29 conformes, 14 registre_injoignable, soit 43 fiches contrôlées. ; Aucune ligne ne présente de différence entre date_publiee et date_registre lorsque la comparaison aboutit. ; SIREN 451025886, 435117460, 913510210 et 353944242 : au moins une réponse conforme dans le groupe malgré des échecs sur d'autres fiches.

Incertitude : Il s'agit de réponses et empreintes fournies, non de consultations indépendantes du registre. Les 43 fiches ne représentent pas 43 sociétés distinctes.

### A-23 · La cohérence numérique et plusieurs contrôles techniques sont favorables

Catégorie : calcul · nature : declaration_site · gravité : info · concerne l’éditeur : non

Le paquet apporte des résultats cohérents avec une mise en œuvre stable et traçable. Les poids publiés totalisent par ailleurs 100 % et les nombres de critères totalisent 19, ce qui est directement contrôlable. L'accord entre deux exports du site ne prouve toutefois pas leur accord avec les plateformes externes ; il ne résout pas les problèmes de classification.

Preuves : recalcul : 92 notes conformes sur 92 ; zéro divergence de rang et zéro frontière d'arrondi. ; V-12a et V-12 : aucun écart de comptage signalé pour les 91 plateformes relevées intégralement. ; V-15a à V-15e : aucune anomalie de traçabilité des lectures signalée. ; V-13a, V-13b, V-13d et V-13e : aucun ajout rétrodaté, retrait, changement ou sortie d'agence signalé.

Incertitude : Les notes individuelles, fichiers d'entrée, journaux complets et relevés précédents ne sont pas joints ; ces résultats ne sont pas reproduits indépendamment dans cet audit.

### A-24 · Le tirage annoncé renforce la procédure, sans rendre tout l'échantillon aléatoire

Catégorie : methode · nature : declaration_site · gravité : info · concerne l’éditeur : oui

Un engagement préalable suivi d'un aléa public est un argument contre la sélection opportuniste des seuls cas favorables. Cependant, les 43 fiches de registre forment un échantillon mixte, et les 20 barèmes ne permettent pas d'extrapoler directement un taux d'erreur aux 92 agences. Le décalage temporel de neuf à dix jours entre observation tarifaire et relecture limite les conclusions historiques.

Preuves : echantillon : snapshot engagé menton/2026-11-29, tirage prévu le 01/12 à 06:00 UTC, graine et tour drand publiés. ; bls_reverified et bls_signature_verified_at_draw : true. ; echantillon.agencies : 20 agences marquées tirage_aleatoire et 23 anciennete_comparable. ; Relectures tarifaires du 01/12 ; observations publiées des 21 et 22/11.

Incertitude : Le code de sélection, l'engagement préalable et les signatures ne sont pas revérifiés ici. Le sous-échantillon d'ancienneté est ciblé.

## Points favorables au classement

- Les résultats fournis annoncent 92 notes reproduites et aucun rang divergent ; les poids totalisent 100 % et les critères 19.
- Les variations de pondération conservent neuf ou dix membres du top 10.
- Les 29 rapprochements de dates réussis sont conformes ; les agences d'un même SIREN ont une ancienneté uniforme.
- Plusieurs barèmes confirment les points publiés, y compris des zéros justifiés chez Immobilia et Sunrise.
- Les sociétés de moins de dix ans sont mieux notées en moyenne que les plus anciennes malgré leur désavantage sur l'ancienneté.
- Les contrôles fournis ne signalent ni incohérence de comptage des plateformes intégrales ni anomalie de journalisation ou d'évolution des données.
- Le tirage annoncé repose sur un snapshot engagé et un aléa public ; aucune agence de l'éditeur n'est classée à Menton.

## Points défavorables au classement

- 75,5 % des avis comptés ont un profil non précisé ; leur exclusion déplace jusqu'à 42 places.
- Immotop et Immobiltrend ont des barèmes lisibles dans les pièces actuelles malgré le forfait publié de 20/100 pour illisibilité.
- Le zéro TTC d'Olmeta est contredit par une mention explicite du document relu.
- La validation des profils, problèmes signalés, doublons et avis partagés n'est pas possible avec les pièces individuelles disponibles.
- L'éditeur reste un concurrent intéressé, même sans agence classée dans cette ville.
- Les dates manquantes reçoivent l'équivalent de dix ans d'ancienneté et la date juridique peut différer de celle de l'enseigne.
- Le volume d'avis est récompensé explicitement ; les écarts observés avec les réseaux et les agences mieux documentées sont importants.
- La référence niçoise de 4,47 n'est pas recalculable et plusieurs formulations méthodologiques restent ambiguës.

## Instructions suspectes repérées dans les données


## Limites

- Audit du seul paquet fourni : aucune consultation externe ni exécution du code de calcul.
- Absence de la table complète des notes, rangs et critères individuels des 92 agences : impossible de recalculer intégralement les résultats ou de chiffrer les corrections par agence.
- Absence des notes globales contemporaines des agences niçoises nécessaires au recalcul indépendant de la référence de lissage.
- Les textes de barèmes relus le 01/12 ne sont pas accompagnés des versions observées les 21 et 22/11 ; une différence temporelle ou technique reste possible.
- Une extraction sans tarifs ou un HTTP 200 ne démontre ni l'absence ni la lisibilité du document pour un utilisateur.
- Les définitions opérationnelles complètes des critères TTC, payeur et complétude ne sont pas reproduites ; les réserves sur les bornes de prix et les montants calculables sont explicitées.
- Les écarts de groupes sont descriptifs et non causaux ; aucun groupe d'agences sans site n'est fourni.
- Les tests contrefactuels et vérifications cryptographiques sont rapportés par le paquet, sans reproduction indépendante.
- Aucune preuve suffisante ne permet de conclure à une manipulation intentionnelle.
