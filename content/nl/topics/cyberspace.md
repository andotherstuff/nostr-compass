---
title: "Cyberspace-protocol"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cyberspace.md
translationDate: 2026-12-30
---

Cyberspace is een Nostr-protocol voor een gedeelde 3D-ruimte, gespecificeerd in de [repository arkin0x/cyberspace](https://github.com/arkin0x/cyberspace) en verbonden met de ONOSENDAI-client. Ondertekende Nostr-events plaatsen objecten in de ruimte en leggen bewegingen van avatars vast als een keten van hops, elk voorzien van een bewijs dat verifiers controleren.

## Objecten en deuren

De [merge voor meegedragen objecten](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e) maakt objecten die een SNO-object meedraagt onderdeel van de bovenliggende payload. Een roottabel lost plaatsingen met een `a`-adres op voordat een relay wordt bevraagd, met elke vermelding geïndexeerd onder de sleutel van de auteur van het dragende object. Daardoor krijgt de rootkopie voorrang op een opgehaalde verwijzing. Is een vermelding aanwezig maar ongeldig, dan levert die een placeholder op en wordt er niets opgehaald. Meegedragen objecten zijn in de bundel verzegeld, en bij het opnieuw publiceren van een object uit een bundel blijft de tabel achterwege, tenzij de gebruiker anders kiest.

De [merge voor deuren en het uiterlijk van kisten](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f) voegt deuren van kind `3341` toe. Elke deur identificeert één kamer op een specifieke hoogte, en de kamersleutel wordt afgeleid uit de locatiesleutel plus een deurgeheim. De bundel van de kamer is verzegeld en meerdere of geneste deuren worden ondersteund. Bij het roteren van een slot behoort het geheim geroteerd en de kamer opnieuw verzegeld te worden. Een kist gebruikt de eerste look-tag die correct is opgebouwd voor de gesloten of open vorm. Bij een falende payload krijgt de kist geen uiterlijk. Testvectoren voor deuren wachten op een eerste implementatie.

Beide wijzigingen waren in oktober open voorstellen en vormen nu normatieve specificatietekst.

## Bewegingsbewijzen

De [herziening met steekproefsgewijze residuen](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879) wijzigt het commitment voor het hopbewijs in Merkle-verzegelde modulaire residuen met 16 via een steekproef gekozen openingen. Een verifier controleert residuen van woordgrootte zonder de grote roots opnieuw op te bouwen. Bomen en locatiesleutels blijven ongewijzigd, en de nieuwe tags `proof`, `mn` en `mp` zijn verplicht.

De enige uitzondering is een [lijst met exacte ID's van legacy-hops](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6). Die lijst bevat 2658 hop-ID's van versie 1 die de gepubliceerde audit van het project doorstonden, waarbij 8 falende hops zijn weggelaten. Er is geen overgangsperiode op basis van datum. De inventarisatie voor die audit las één relay uit en miste een feeds-relay, dus de lijst bewijst geen volledige historische dekking.

[Normatieve ondertekende ketenvectoren](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1) leggen het oordeel, de positie en het faalpunt vast voor 158 synthetische bewegingsketens, waarvan 140 geporteerd en 18 nieuw. Afzonderlijke [niet-normatieve gouden vectoren voor hopbewijzen](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd) omvatten 7 prover-hops en 26 gevallen voor verifiers, zodat ports in andere talen exacte coderingen kunnen vergelijken. Bij verschillen geeft de specificatietekst de doorslag.

Deze merges wijzigen de specificatie. Ze laten niet zien welke clients de nieuwe bewijzen verifiëren of deuren weergeven, en bevatten geen claim over hardwareprestaties.

---

**Primaire bronnen:**
- [Concept voor regiomarkeringen](https://github.com/arkin0x/cyberspace/pull/159)
- [Toegangsregels in ondertekende wereldgegevens](https://github.com/arkin0x/cyberspace/pull/104)
- [Verplichte en optionele wereldregels](https://github.com/arkin0x/cyberspace/pull/105)
- [Sleuteldiensten en versleutelde objectpreviews](https://github.com/arkin0x/cyberspace/pull/70)
- [Repository van de Cyberspace-specificatie](https://github.com/arkin0x/cyberspace)
- [Meegedragen SNO-objecten in de bovenliggende payload](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)
- [Deuren en het uiterlijk van kisten](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)
- [Hopbewijzen met steekproefsgewijze residuen](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)
- [Gecontroleerde lijst met ID's van legacy-hops](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)
- [Normatieve ondertekende ketenvectoren](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)
- [Overdraagbare gouden vectoren voor hopbewijzen](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)

**Genoemd in:**

- [Nieuwsbrief #55](/nl/newsletters/2026-12-30-newsletter/#onosendai-signed-entry-regions)

- [Nieuwsbrief #54](/en/newsletters/2026-12-23-newsletter/#arkin0x-cyberspace)

- [Nieuwsbrief #53: Cyberspace indexeert beweging en namen van bouwers](/en/newsletters/2026-12-16-newsletter/#cyberspace-142)
- [Nieuwsbrief #49](/en/newsletters/2026-11-18-newsletter/#arkin0x-cyberspace-111)
- [Nieuwsbrief #46](/en/newsletters/2026-10-28-newsletter/)
