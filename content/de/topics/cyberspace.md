---
title: "Cyberspace-Protokoll"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cyberspace.md
translationDate: 2026-12-30
---

Cyberspace ist ein Nostr-Protokoll für einen gemeinsamen 3D-Raum, das im [Repository arkin0x/cyberspace](https://github.com/arkin0x/cyberspace) spezifiziert und mit dem ONOSENDAI-Client verbunden ist. Signierte Nostr-Events platzieren Objekte im Raum und zeichnen Avatar-Bewegungen als Kette von Hops auf, wobei jeder Hop einen Beweis mitführt, den Verifizierer prüfen.

## Objekte und Türen

Mit dem [Merge zu mitgeführten Objekten](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e) werden Objekte, die ein SNO-Objekt mitführt, Teil der übergeordneten Payload. Eine Root-Tabelle löst Platzierungen über `a`-Adressen vor jedem Relay-Abruf auf, wobei jeder Eintrag unter dem Autorenschlüssel des Trägerobjekts indiziert ist. Dadurch hat die Root-Kopie Vorrang vor einer abgerufenen Referenz. Ein vorhandener, aber ungültiger Eintrag liefert einen Platzhalter und löst keinen Abruf aus. Mitgeführte Objekte sind im Bag versiegelt. Wird ein Objekt aus einem Bag erneut veröffentlicht, entfällt seine Tabelle, sofern Nutzer nichts anderes wählen.

Der [Merge zu Türen und Truhen-Looks](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f) fügt Türen mit Kind `3341` hinzu. Jede Tür identifiziert einen Raum auf einer bestimmten Höhe, und der Raumschlüssel leitet sich aus dem Ortsschlüssel und einem Türgeheimnis ab. Der Raum-Bag ist versiegelt, und mehrere oder verschachtelte Türen werden unterstützt. Wer ein Schloss rotiert, SOLLTE das Geheimnis rotieren und den Raum neu versiegeln. Eine Truhe verwendet das erste Look-Tag, das für ihre geschlossene oder offene Form wohlgeformt ist. Schlägt eine Payload fehl, gibt es keinen Look. Testvektoren für Türen warten auf eine erste Implementierung.

Beide Änderungen waren im Oktober offene Vorschläge und sind nun normativer Spezifikationstext.

## Bewegungsbeweise

Die [Überarbeitung für stichprobenartig geprüfte Reste](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879) stellt das Commitment für Hop-Beweise auf Merkle-versiegelte modulare Reste mit 16 stichprobenartigen Öffnungen um. Ein Verifizierer prüft wortgroße Reste, ohne die großen Wurzeln zu rekonstruieren. Bäume und Ortsschlüssel bleiben unverändert, und die neuen Tags `proof`, `mn` und `mp` sind verpflichtend.

Die einzige Ausnahme ist eine [Liste exakter IDs für Legacy-Hops](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6) mit 2658 Hop-IDs der Version 1, die das veröffentlichte Audit des Projekts bestanden haben, wobei 8 fehlgeschlagene Hops ausgelassen wurden. Es gibt keine datumsbasierte Übergangsfrist. Die Erhebung dieses Audits las ein einzelnes Relay aus und erfasste ein Feeds-Relay nicht, sodass die Liste keine vollständige historische Abdeckung beweist.

[Normative signierte Kettenvektoren](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1) legen Prüfergebnis, Position und Fehlerpunkt für 158 synthetische Bewegungsketten fest, davon 140 portiert und 18 neu. Separate [nicht-normative Referenzvektoren für Hop-Beweise](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd) decken 7 Prover-Hops und 26 Verifizierer-Fälle ab, damit Portierungen in anderen Sprachen exakte Kodierungen vergleichen können. Bei Abweichungen hat der Spezifikationstext Vorrang.

Diese Merges ändern die Spezifikation. Sie zeigen nicht, welche Clients die neuen Beweise verifizieren oder Türen darstellen, und enthalten keine Aussage zur Hardware-Leistung.

---

**Primärquellen:**
- [Entwurf zu Regionsmarkern](https://github.com/arkin0x/cyberspace/pull/159)
- [Zugangsregeln in signierten Weltdaten](https://github.com/arkin0x/cyberspace/pull/104)
- [Verpflichtende und optionale Weltregeln](https://github.com/arkin0x/cyberspace/pull/105)
- [Schlüsseldienste und verschlüsselte Objektvorschauen](https://github.com/arkin0x/cyberspace/pull/70)
- [Repository der Cyberspace-Spezifikation](https://github.com/arkin0x/cyberspace)
- [Mitgeführte SNO-Objekte in der übergeordneten Payload](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)
- [Türen und Truhen-Looks](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)
- [Hop-Beweise mit stichprobenartig geprüften Resten](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)
- [Auditierte Liste von Legacy-Hop-IDs](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)
- [Normative signierte Kettenvektoren](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)
- [Portierbare Referenzvektoren für Hop-Beweise](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)

**Erwähnt in:**

- [Newsletter #55](/de/newsletters/2026-12-30-newsletter/#onosendai-signed-entry-regions)

- [Newsletter #54](/en/newsletters/2026-12-23-newsletter/#arkin0x-cyberspace)

- [Newsletter #53: Cyberspace indexiert Bewegungen und Erbauernamen](/en/newsletters/2026-12-16-newsletter/#cyberspace-142)
- [Newsletter #49](/en/newsletters/2026-11-18-newsletter/#arkin0x-cyberspace-111)
- [Newsletter #46](/en/newsletters/2026-10-28-newsletter/)
