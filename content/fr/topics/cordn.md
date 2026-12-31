---
title: "Cordn"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cordn.md
translationDate: 2026-12-30
---

Cordn est un protocole de messagerie [MLS](/fr/topics/mls/) assisté par coordinateur, qui fonctionne sur [ContextVM](/fr/topics/contextvm/) et Nostr. Il est développé dans le [dépôt Cordn](https://github.com/Cordn-msg/cordn). C'est un projet distinct de Concord malgré la proximité de leurs noms. Les utilisateurs peuvent publier un KeyPackage de dernier recours sur un ou plusieurs coordinateurs afin que d'autres puissent les inviter.

## Déclarations de coordinateurs entre appareils

Les appareils d'un utilisateur partagent un métadocument chiffré qui contient le KeyPackage de dernier recours et l'ensemble des coordinateurs sur lesquels il est actuellement publié. La [PR #12](https://github.com/Cordn-msg/cordn/pull/12), fusionnée le 30 octobre, fait passer cet ensemble d'une union cumulative à une déclaration de publication actuelle. L'adoption de l'ensemble d'un pair remplace les déclarations locales, y compris les rétractations, de sorte que les appareils liés cessent de ressusciter des relations supprimées avec des coordinateurs.

L'absence du champ `coordinators` signale une entrée héritée ou inconnue et NE DOIT PAS être interprétée comme une rétractation. Un tableau vide explicite signifie que le paquet n'est publié nulle part. Pour une dépublication complète, l'appareil conserve la même entrée KeyPackage avec un ensemble de déclarations vide. Lorsqu'une entrée plus récente comporte des déclarations, il s'agit d'une rotation explicite qui remplace l'ancienne, tandis qu'une simple génération non publiée ne supplante pas la surface d'invitation actuelle.

Tant que sa propre publication n'a pas abouti, un appareil ayant une rétractation ou une rotation locale non publiée diffère l'adoption d'un ensemble de déclarations plus ancien provenant d'un pair. Chaque rétractation correspond à l'ensemble de déclarations explicite précédent moins le nouveau, et non à un marqueur local mutable.

Les coordinateurs injoignables peuvent encore conserver une copie distante orpheline. La rétractation ne prouve pas que cette copie ait été supprimée, et la résolution automatique NE DOIT PAS la réadopter. Un nouvel ajout explicite peut la réconcilier ultérieurement. Les clients PEUVENT associer une rétractation adoptée à l'arrêt de la couverture automatique, ce qui relève de la politique locale.

Cette modification est du texte de protocole fusionné et ne correspond pas à une sortie de client.

---

**Sources principales :**
- [Brouillon sur les signaux de groupe en direct](https://github.com/Cordn-msg/cordn/pull/19)
- [Dépôt Cordn](https://github.com/Cordn-msg/cordn)
- [PR #12 de Cordn](https://github.com/Cordn-msg/cordn/pull/12) - Ensembles de déclarations de coordinateurs convergeant entre appareils

**Mentionné dans :**

- [Bulletin #55](/fr/newsletters/2026-12-30-newsletter/#cordn-group-live-signals)

- [Bulletin #53 : Hushroom](/en/newsletters/2026-12-16-newsletter/#hivetalk-hushroom)

- [Bulletin #52 : coordinateur Cordn et CVM ad hoc](/en/newsletters/2026-12-09-newsletter/#cordn-msg-cordn)
- [Bulletin #52 : Staircase](/en/newsletters/2026-12-09-newsletter/#opensauce-staircase)
- [Bulletin #52 : Hushroom](/en/newsletters/2026-12-09-newsletter/#hivetalk-hushroom)
**Voir aussi :**
- [MLS (Message Layer Security)](/fr/topics/mls/)
- [ContextVM](/fr/topics/contextvm/)
