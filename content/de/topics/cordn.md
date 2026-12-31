---
title: "Cordn"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cordn.md
translationDate: 2026-12-30
---

Cordn ist ein koordinatorgestütztes [MLS](/de/topics/mls/)-Nachrichtenprotokoll, das über [ContextVM](/de/topics/contextvm/) und Nostr läuft und im [Cordn-Repository](https://github.com/Cordn-msg/cordn) entwickelt wird. Trotz des ähnlichen Namens ist es ein von Concord getrenntes Projekt. Nutzer können ein Last-Resort-KeyPackage auf einem oder mehreren Koordinatoren veröffentlichen, damit andere sie einladen können.

## Geräteübergreifende Koordinatorangaben

Die Geräte eines Nutzers teilen sich ein verschlüsseltes Metadokument, das das Last-Resort-KeyPackage und die Menge der Koordinatoren enthält, auf denen es derzeit veröffentlicht ist. [PR #12](https://github.com/Cordn-msg/cordn/pull/12), am 30. Oktober gemergt, stellt diese Menge von einer anwachsenden Vereinigungsmenge auf eine aktuelle Veröffentlichungsangabe um. Die Übernahme der Menge eines Peers ersetzt lokale Angaben und schließt auch Rücknahmen ein, sodass verknüpfte Geräte entfernte Koordinatorbeziehungen nicht mehr wiederbeleben.

Ein fehlendes Feld `coordinators` kennzeichnet einen Legacy-Eintrag oder einen unbekannten Eintrag und DARF NICHT als Rücknahme gewertet werden. Ein explizit leeres Array bedeutet, dass das KeyPackage nirgends veröffentlicht ist. Um die Veröffentlichung vollständig aufzuheben, behält das Gerät denselben KeyPackage-Eintrag mit einer leeren Menge an Veröffentlichungsangaben bei. Enthält ein neuerer Eintrag Veröffentlichungsangaben, handelt es sich um eine explizite Rotation, die den alten Eintrag ablöst, während eine einfache unveröffentlichte Neuerzeugung die aktuelle Einladungsbasis nicht verdrängt.

Bis die eigene Veröffentlichung abgeschlossen ist, stellt ein Gerät mit einer unveröffentlichten lokalen Rücknahme oder Rotation die Übernahme älterer Veröffentlichungsangaben eines Peers zurück. Jede Rücknahme ist die vorherige explizite Menge an Veröffentlichungsangaben abzüglich der neuen, keine veränderliche lokale Markierung.

Nicht erreichbare Koordinatoren können weiterhin eine verwaiste entfernte Kopie vorhalten. Eine Rücknahme beweist nicht, dass diese Kopie gelöscht wurde, und die automatische Auflösung DARF sie NICHT erneut übernehmen. Ein explizites erneutes Hinzufügen kann sie später abgleichen. Clients DÜRFEN eine übernommene Rücknahme mit dem Beenden der automatischen Abdeckung verbinden, was Sache der lokalen Richtlinie ist.

Die Änderung ist gemergter Protokolltext und entspricht keinem Client-Release.

---

**Primärquellen:**
- [Entwurf für Live-Gruppensignale](https://github.com/Cordn-msg/cordn/pull/19)
- [Cordn-Repository](https://github.com/Cordn-msg/cordn)
- [Cordn PR #12](https://github.com/Cordn-msg/cordn/pull/12) - Mengen von Koordinatorangaben, die über Geräte hinweg konvergieren

**Erwähnt in:**

- [Newsletter #55](/de/newsletters/2026-12-30-newsletter/#cordn-group-live-signals)

- [Newsletter #53: Hushroom](/en/newsletters/2026-12-16-newsletter/#hivetalk-hushroom)

- [Newsletter #52: Cordn-Koordinator und Ad-hoc-CVM](/en/newsletters/2026-12-09-newsletter/#cordn-msg-cordn)
- [Newsletter #52: Staircase](/en/newsletters/2026-12-09-newsletter/#opensauce-staircase)
- [Newsletter #52: Hushroom](/en/newsletters/2026-12-09-newsletter/#hivetalk-hushroom)
**Siehe auch:**
- [MLS (Message Layer Security)](/de/topics/mls/)
- [ContextVM](/de/topics/contextvm/)
