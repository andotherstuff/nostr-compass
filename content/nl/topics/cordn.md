---
title: "Cordn"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cordn.md
translationDate: 2026-12-30
---

Cordn is een door coördinatoren ondersteund [MLS](/nl/topics/mls/)-berichtenprotocol dat over [ContextVM](/nl/topics/contextvm/) en Nostr draait en in de [Cordn-repository](https://github.com/Cordn-msg/cordn) wordt ontwikkeld. Ondanks de vergelijkbare naam is het een ander project dan Concord. Gebruikers kunnen een last-resort-KeyPackage op een of meer coördinatoren publiceren, zodat anderen hen kunnen uitnodigen.

## Coördinatorclaims tussen apparaten

De apparaten van een gebruiker delen een versleuteld metadocument met het last-resort-KeyPackage en de set coördinatoren waarop dat pakket momenteel is gepubliceerd. [PR #12](https://github.com/Cordn-msg/cordn/pull/12), samengevoegd op 30 oktober, verandert die set van een cumulatieve vereniging in een actuele publicatieclaim. Door de set van een peer over te nemen worden lokale claims vervangen, inclusief intrekkingen, zodat gekoppelde apparaten verwijderde coördinatorrelaties niet langer laten herleven.

Het ontbreken van het veld `coordinators` markeert een verouderde of onbekende vermelding en MAG NIET als een intrekking worden gelezen. Een expliciete lege array betekent dat het pakket nergens is gepubliceerd. Om de publicatie volledig ongedaan te maken, behoudt het apparaat dezelfde KeyPackage-vermelding met een lege claimset. Wanneer een nieuwere vermelding claims bevat, is dat een expliciete rotatie die de oude vervangt, terwijl een nieuw aangemaakt, ongepubliceerd pakket op zichzelf het huidige uitnodigingsoppervlak niet verdringt.

Een apparaat met een ongepubliceerde lokale intrekking of rotatie stelt het overnemen van een oudere claimset van een peer uit totdat de eigen publicatie is doorgevoerd. Elke intrekking is de vorige expliciete claimset minus de nieuwe, geen wijzigbare lokale markering.

Onbereikbare coördinatoren kunnen nog steeds een verweesde externe kopie bewaren. Een intrekking bewijst niet dat die kopie is verwijderd, en automatische afhandeling MAG deze NIET opnieuw overnemen. Expliciet opnieuw toevoegen kan dit later weer gelijktrekken. Clients MOGEN een overgenomen intrekking koppelen aan het beëindigen van automatische dekking, wat lokaal beleid is.

De wijziging betreft samengevoegde protocoltekst en hoort niet bij een clientrelease.

---

**Primaire bronnen:**
- [Concept voor live groepssignalen](https://github.com/Cordn-msg/cordn/pull/19)
- [Cordn-repository](https://github.com/Cordn-msg/cordn)
- [Cordn PR #12](https://github.com/Cordn-msg/cordn/pull/12) - Coördinatorclaimsets die tussen apparaten convergeren

**Vermeld in:**

- [Nieuwsbrief #55](/nl/newsletters/2026-12-30-newsletter/#cordn-group-live-signals)

- [Nieuwsbrief #53: Hushroom](/en/newsletters/2026-12-16-newsletter/#hivetalk-hushroom)

- [Nieuwsbrief #52: Cordn-coördinator en ad-hoc-CVM](/en/newsletters/2026-12-09-newsletter/#cordn-msg-cordn)
- [Nieuwsbrief #52: Staircase](/en/newsletters/2026-12-09-newsletter/#opensauce-staircase)
- [Nieuwsbrief #52: Hushroom](/en/newsletters/2026-12-09-newsletter/#hivetalk-hushroom)
**Zie ook:**
- [MLS (Message Layer Security)](/nl/topics/mls/)
- [ContextVM](/nl/topics/contextvm/)
