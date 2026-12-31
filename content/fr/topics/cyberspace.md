---
title: "Protocole Cyberspace"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cyberspace.md
translationDate: 2026-12-30
---

Cyberspace est un protocole Nostr pour un espace 3D partagé, spécifié dans le [dépôt arkin0x/cyberspace](https://github.com/arkin0x/cyberspace) et associé au client ONOSENDAI. Des événements Nostr signés placent des objets dans cet espace et enregistrent les déplacements des avatars sous forme de chaîne de sauts, chacun portant une preuve contrôlée par les vérificateurs.

## Objets et portes

La [fusion sur les objets transportés](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e) intègre les objets transportés par un objet SNO à la charge utile parente. Une table racine résout les placements par adresse `a` avant toute récupération sur un relais, chaque entrée étant indexée sous la clé de l'auteur de l'objet porteur, de sorte que la copie racine prime sur une référence récupérée. Une entrée présente mais invalide produit un élément de remplacement et ne déclenche pas de récupération. Les objets transportés sont scellés dans le sac, et la republication d'un objet issu d'un sac omet sa table, sauf choix contraire de l'utilisateur.

La [fusion sur les portes et l'apparence des coffres](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f) ajoute des portes de kind `3341`. Chaque porte identifie une pièce à une hauteur précise, et la clé de la pièce dérive de la clé d'emplacement combinée à un secret de porte. Le sac de la pièce est scellé, et les portes multiples ou imbriquées sont prises en charge. La rotation d'une serrure DEVRAIT renouveler le secret et resceller la pièce. Un coffre utilise la première balise d'apparence bien formée pour sa forme fermée ou ouverte, et une charge utile défaillante se traduit par l'absence d'apparence. Les vecteurs de test des portes attendent une première implémentation.

Ces deux changements étaient des propositions ouvertes en octobre et font désormais partie du texte normatif de la spécification.

## Preuves de déplacement

La [révision sur les résidus échantillonnés](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879) remplace l'engagement de preuve de saut par des résidus modulaires scellés par arbre de Merkle avec 16 ouvertures échantillonnées. Un vérificateur contrôle des résidus de la taille d'un mot machine sans reconstruire les grandes racines. Les arbres et les clés d'emplacement restent inchangés, et les nouvelles balises `proof`, `mn` et `mp` sont obligatoires.

La seule exemption est une [liste de sauts hérités par identifiant exact](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6) contenant 2658 identifiants de saut version 1 validés par l'audit publié par le projet, 8 sauts en échec ayant été omis. Il n'y a aucune période de grâce fondée sur une date. Le recensement de cet audit a lu un seul relais et a manqué un relais de flux, si bien que la liste ne prouve pas une couverture historique complète.

Des [vecteurs normatifs de chaînes signées](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1) figent le verdict, la position et le point d'échec pour 158 chaînes de déplacement synthétiques, dont 140 issues d'un portage et 18 nouvelles. Des [vecteurs de référence non normatifs pour les preuves de saut](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd) distincts couvrent 7 sauts de prouveur et 26 cas de vérificateur afin que les portages dans d'autres langages puissent comparer les encodages exacts. En cas de divergence, le texte de la spécification prévaut.

Ces fusions modifient la spécification. Elles n'indiquent pas quels clients vérifient les nouvelles preuves ou assurent le rendu des portes, et ne comportent aucune affirmation sur les performances matérielles.

---

**Sources principales :**
- [Ébauche sur les marqueurs de région](https://github.com/arkin0x/cyberspace/pull/159)
- [Règles d'entrée dans les données signées du monde](https://github.com/arkin0x/cyberspace/pull/104)
- [Règles obligatoires et facultatives du monde](https://github.com/arkin0x/cyberspace/pull/105)
- [Services de clés et aperçus d'objets chiffrés](https://github.com/arkin0x/cyberspace/pull/70)
- [Dépôt de la spécification Cyberspace](https://github.com/arkin0x/cyberspace)
- [Objets SNO transportés dans la charge utile parente](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)
- [Portes et apparence des coffres](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)
- [Preuves de saut par résidus échantillonnés](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)
- [Liste auditée des identifiants de sauts hérités](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)
- [Vecteurs normatifs de chaînes signées](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)
- [Vecteurs de référence portables pour les preuves de saut](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)

**Mentionné dans :**

- [Bulletin #55](/fr/newsletters/2026-12-30-newsletter/#onosendai-signed-entry-regions)

- [Bulletin #54](/en/newsletters/2026-12-23-newsletter/#arkin0x-cyberspace)

- [Bulletin #53 : Cyberspace indexe les déplacements et les noms de bâtisseurs](/en/newsletters/2026-12-16-newsletter/#cyberspace-142)
- [Bulletin #49](/en/newsletters/2026-11-18-newsletter/#arkin0x-cyberspace-111)
- [Bulletin #46](/en/newsletters/2026-10-28-newsletter/)
