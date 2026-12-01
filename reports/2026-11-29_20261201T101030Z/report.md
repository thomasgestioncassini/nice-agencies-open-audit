# Rapport d’audit 2026-11-29_20261201T101030Z

Classement audité : https://meilleures-agences-immo-cotedazur.fr/ · relevé du 2026-11-29 · méthode v6 du 18/11/2026 (19 critères, poids par critère ; trois statuts Google pour la réponse aux avis négatifs ; niveau des honoraires, confidentialité, HTTPS et estimation en ligne non notés)
Exécuté le 2026-12-01T10:10:30+00:00 (UTC) · code de l’auditeur 4b878669e23324bd7f2bc887d463ffe14686dc90

> Ce dispositif est administré par SARL GESTION CASSINI, éditrice du classement et exploitante de deux agences classées. Il n’est pas une certification indépendante. Voir GOVERNANCE.md.

## Statuts

- **Calculs — reproduction des notes publiées** : CONFORME
- **Texte de la méthode — règles de calcul décrites** : OUI — chaque règle répertoriée est décrite dans le texte archivé avec ce relevé
- **Texte de la méthode — contradictions répertoriées encore présentes** : AUCUNE parmi celles répertoriées (contrôle par phrases, pas une relecture complète du texte)
- **Texte de la méthode — écarts dans les versions archivées antérieures** : OUI — le calcul appliqué contredisait ou dépassait le texte publié dans au moins une version archivée antérieure ; ces écarts restent publiés ci-dessous
- **Vérification des données primaires** : PARTIELLEMENT — dates de création des sociétés comparées au registre national et barèmes d’honoraires relus pour les agences tirées ; les avis ne sont pas revérifiés sur les plateformes
- **Analyse des biais** : ANALYSE PUBLIÉE — tests contrefactuels sans IA et analyses des deux IA ci-dessous (diagnostic, les notes officielles ne changent pas)
- **Dédoublonnage des avis — refait indépendamment sur les données anonymisées** : DIVERGENCES — au moins une valeur recalculée diffère de la valeur publiée
- **Audit contradictoire par deux IA** : COMPLET — les deux IA ont rendu leur analyse
- **Comparateur gestion locative (G1.2) — reproduction des notes, groupes et ordre publiés** : CONFORME

Une reproduction conforme prouve que les notes publiées découlent des données publiées selon les règles appliquées par le site. Elle ne prouve ni que ces règles sont celles du texte publié, ni que les données sont exactes à leur source : si des données étaient falsifiées de façon cohérente avant leur export, le recalcul resterait conforme. Seuls les contrôles à la source (phase C) et la comparaison entre relevés (V-13) peuvent le révéler.

## Comparateur gestion locative (méthode G1.2)

- Agences examinées : 357 (évaluée : 16, peu évaluée : 164, données insuffisantes : 177)
- Agences dont une valeur publiée diffère du recalcul : 0
- Moyenne de référence recalculée : 4.535 (publiée : 4.535)

Recalcul fait par auditor/gestion.py à partir du texte public de la méthode G1.2 et des fichiers publiés (/methode/gestion-locative/reproduction/). La qualification des avis (bailleur ou non, niveau de preuve), le dédoublonnage et la lecture des sites sont repris tels quels : ils ne sont pas refaits. Détail : gestion-calculations.csv.

## Exactitude des calculs

- Agences examinées : 539
- Notes conformes : 539 · divergentes : 0 · à une frontière d’arrondi : 0
- Rangs divergents : 0
- Moyenne de Nice recalculée : 4.47
- Valeurs anormales listées dans anomalies.json : 0

Le recalcul utilise les données élémentaires publiées, jamais les notes finales. Il prouve que l’arithmétique du site est conforme à ses règles ; il ne prouve pas que ces données sont exactes.

## Dédoublonnage des avis (V-14)

Refait par l’auditeur, avec sa propre implémentation de la règle I-13, sur le paquet de données anonymisées publié par le site (aucun script du paquet n’est exécuté), pour 457 agences ayant des avis relevés un par un ; 89 avis publiés sur les fiches de plusieurs agences.

- Avis uniques retenus pour la qualité : 0 agence(s) en écart
- Avis uniques retenus pour le service : 0 agence(s) en écart
- Répartition des avis partagés entre agences : 4 agence(s) en écart
- Agences classées sans données anonymisées : 0

La comparaison se fait agence par agence, en nombres : les identifiants d’avis sont salés dans le paquet.

## Contrôles de cohérence des données publiées

- [mineur] V-4b · avis notés sous 1/5, minimum habituel d’une échelle à étoiles : ils entrent tels quels dans la moyenne ; échelle d’Opinion System à vérifier à la source (19)
- [info] V-12a · toutes les plateformes relevées en entier dont le nombre d’avis relevés diffère, même d’un avis, du nombre affiché (les deux nombres viennent des exports du site) (16)
- [info] V-12 · nombre d’avis relevés un par un cohérent avec le nombre affiché par la plateforme pour les 519 plateformes relevées en entier (écart toléré : 10 % ou 2 avis) (0)
- [info] V-6 · avis déclarés doublons par le site (non vérifiable à partir des exports : les textes ne sont pas publiés) (835)
- [mineur] V-7 · avis déclarés partagés entre k agences, mais présents sur un autre nombre de fiches dans l’export (le partage est détecté sur le texte, que l’export ne contient pas) (185)
- [info] V-10 · agences exploitées par une même société (même SIREN) : même date d’ancienneté (44)
- [majeur] V-10b · date de lancement d’enseigne relevée pour seulement 1 agence(s) sur 539 : la comparaison « enseigne récente, société ancienne » ne peut pas être faite pour les concurrentes à partir des exports (1)
- [info] V-10c · ancienneté saisie à la main (rachat déclaré prouvé) (0)
- [info] V-10e · ancienneté fixée par une exception déclarée par l’éditeur (publiée dans la méthode ; à vérifier : elle doit être défavorable à l’agence concernée) (1)
- [info] V-10f · sociétés partagées dont les agences ont des dates d’ancienneté différentes (expliquées par une saisie manuelle ou une exception déclarée, sauf mention contraire) (1)
- [info] V-10d · date de création de la société non relevée (valeur neutre 50) (16)
- [info] V-15a · critères dont l’identifiant de lecture n’a pas d’entrée au journal des lectures pour cette agence (0)
- [info] V-15b · relectures absentes du registre des relectures exceptionnelles, ou sans motif (0)
- [mineur] V-15c · relectures inscrites au registre après coup (4)
- [mineur] V-15d · lectures sans heure ou sans empreinte du texte lu (2119)
- [majeur] V-15e · relectures annoncées pour toutes les agences mais ne couvrant pas toutes les agences classées ayant un site (18)
- [info] V-13a · avis apparus depuis le relevé précédent avec une date antérieure de plus d’un mois, sur une plateforme déjà relevée en entier (0)
- [info] V-13b · avis disparus depuis le relevé précédent, chez des agences toujours classées (0)
- [info] V-13e · agences retirées du classement depuis le relevé précédent (leurs avis sortent avec elles) (2)
- [info] V-13d · avis déjà relevés dont la note, le profil, le problème signalé ou les drapeaux de comptage ont changé depuis le relevé précédent (0)
- [majeur] V-13c · points de critère modifiés sans nouvelle date ni nouvel identifiant de lecture du site (l’identifiant est déclaré par le site : ce contrôle ne prouve pas qu’une lecture a eu lieu) (2)
- [majeur] V-14 · agences dont le dédoublonnage des avis, refait par l’auditeur, diffère des fichiers publiés (4)
- [info] I-6 · agences dont la régularité est retirée et son poids redistribué (règle I-6) (22)

## Conformité au texte de la méthode

Le texte public ne suffisait pas à reproduire les notes. Les règles suivantes ont été établies en lisant le code publié par le site (docs/interpretations.md) :

- I-1 · Plateformes non relevées avis par avis — désormais décrite dans le texte archivé (à l’origine : règle absente du texte)
- I-2 · Moyenne de Nice — désormais décrite dans le texte archivé (à l’origine : règle absente du texte)
- I-3 · Fenêtre de la régularité — désormais décrite dans le texte archivé (à l’origine : précision d’implémentation)
- I-4 · Dénominateur de la régularité — désormais décrite dans le texte archivé (à l’origine : contradiction avec le texte)
- I-5 · Âge d'un avis — désormais décrite dans le texte archivé (à l’origine : précision d’implémentation)
- I-6 · Régularité non vérifiable — désormais décrite dans le texte archivé (à l’origine : texte ambigu)
- I-7 · Arrondis — désormais décrite dans le texte archivé (à l’origine : contradiction avec le texte)
- I-8 · Réponses aux avis négatifs — désormais décrite dans le texte archivé (à l’origine : règle absente du texte)
- I-9 · Problèmes signalés — précision d’implémentation
- I-10 · Ancienneté — désormais décrite dans le texte archivé (à l’origine : règle absente du texte)
- I-11 · Départage des égalités — désormais décrite dans le texte archivé (à l’origine : texte ambigu)
- I-12 · Ordre des opérations de l'ancienneté — précision d’implémentation
- I-13 · Reconnaissance des doublons et des avis partagés — désormais décrite dans le texte archivé (à l’origine : règle absente du texte)
- I-14 · Méthode v6 : pilier calculé comme moyenne de ses critères pondérée par leurs poids dans la note — désormais décrite dans le texte archivé (à l’origine : précision d’implémentation)

**Écarts dans les versions antérieures du texte (conservés) :**

- relevé 2026-11-15 : contradictions I-4, I-7 ; ambiguïtés I-6, I-11

Compléter le texte après coup est une révision de la méthode publiée : elle ne rend pas conformes les relevés publiés avant elle.

Effet des règles retenues par le site par rapport à la lecture littérale du texte initial (v5 du 14/11/2026). Ce tableau reste publié même quand le texte décrit la règle : il montre ce que ce choix change (diagnostic seulement, les notes officielles ne changent pas) :

| Règle | Notes changées | Rangs changés | Déplacement max | Top 10 inchangé | ImmoVendu | Gestion Cassini |
| --- | --- | --- | --- | --- | --- | --- |
| I-4 | 8 | 68 | 19 | 10/10 | 29 → 33 | 145 → 145 |
| I-6 | 22 | 208 | 28 | 10/10 | 29 → 29 | 145 → 145 |
| I-7 | 427 | 82 | 4 | 10/10 | 29 → 29 | 145 → 145 |
| I-11 | 0 | 4 | 3 | 10/10 | 29 → 29 | 145 → 145 |
| ensemble | 432 | 269 | 28 | 10/10 | 29 → 33 | 145 → 145 |

## Agences retenues pour les contrôles à la source (phase C)

Graine : c3b47dddcc85b5caeda114da0d3be1c979f73a776ed6e1e292c755a10097990f · règle 1.0 · tour drand 34433812 (signature BLS de la balise vérifiée avec la clé publique du réseau drand)

- anciennete_comparable : 110
- editeur : 2
- tirage_aleatoire : 20
- voisine_de_gestion-cassini : 10
- voisine_de_immovendu : 10

## Audit contradictoire par deux IA

Paquet de données identique pour les deux IA, empreinte 1ec989812da6036fc7cbdba6139dba21a3b47149bbed1b01b0a2e3ca3fe5da70 (231505 caractères).

- IA A · openai · gpt-6.1-sol · statut **ok** · 0.2504 $
- IA B · google · gemini-4-hydrogen · statut **ok** · 0.3698 $

Confrontation : A ok, B ok · constats confirmés par l’autre IA : 39 · contestés : 7 · à soumettre à un contrôle humain : 5
Textes ressemblant à des consignes repérés dans les données : 0 (injections.json)
Registre des entreprises : {'conforme': 88, 'siren_non_publie': 1, 'registre_injoignable': 63} · barèmes : {'lu': 35, 'aucune_url_publiee': 3, 'echec': 2, 'contenu_insuffisant (page dynamique ?)': 2}
Coût total des appels d’IA : 1.0787 $

Analyses complètes : agent-a.md, agent-b.md ; confrontation : disagreements.md ; tests de biais : bias.json.

## Limites

- Le recalcul reprend tels quels les résultats d’étapes que les exports ne permettent pas de refaire : profil de l’auteur et problème signalé (lus par une IA du site), points attribués en lisant les sites des agences, date de création des sociétés. Le dédoublonnage est refait (V-14), mais sur des empreintes produites par le site : il ne prouve pas que ces empreintes correspondent aux avis réellement publiés sur les plateformes.
- Un statut « conforme » vaut pour la dimension qu’il nomme, jamais pour le classement entier. Ce rapport n’est pas une certification du classement (docs/portee-et-limites.md).
- Les écarts entre catégories d’agences (tests de biais) sont descriptifs et non ajustés : ils ne prouvent ni une discrimination, ni son absence.
- Les arbitrages des constats contestés sont rendus par l’éditeur, partie intéressée (docs/arbitrages-phase-c.md) : ils ne valent pas validation indépendante.
- Les données primaires (avis sur les plateformes, pages des sites, registre des entreprises) ne sont pas recontrôlées à leur source dans ce rapport.
- Le moteur a été écrit par Claude (Anthropic), qui a aussi écrit le code de production du site. Il a été rédigé à partir du texte de la méthode, puis complété en lisant le code publié (docs/interpretations.md). Un tiers peut écrire et exécuter son propre moteur à partir des mêmes fichiers archivés.
- Le dépôt, ses workflows et son financement sont contrôlés par SARL GESTION CASSINI (GOVERNANCE.md).
