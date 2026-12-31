---
title: "BUD-13: Pfadbasierte Blossom-Uploads"
date: 2026-10-21
draft: false
categories:
  - Protocols
translationOf: /en/topics/bud-13.md
translationDate: 2026-12-30
---

BUD-13 ist eine optionale Blossom-Spezifikation zum Hochladen eines Blobs per `PUT /<sha256>`, wobei der Pfad den klein geschriebenen Hex-Hash des Bodys enthält. Der Server hasht exakt die Bytes, die er empfängt. Stimmt der Hash nicht überein, gibt der Server `409 Conflict` zurück und muss den Blob verwerfen. Clients fragen `OPTIONS /<sha256>` ab, und Unterstützung wird signalisiert, wenn `Allow` und `Access-Control-Allow-Methods` beide `PUT` enthalten. Die Spezifikation definiert zudem optionales Mirroring aus entfernten Quellen per `POST /<sha256>`. Route96 hat in seinem PR #101 eine Implementierung gemergt, die jeden Upload vor dem Commit in einer anfrageeigenen temporären Datei hasht und Legacy-Endpunkte beibehält. Am 22. November 2026 fügte der Pull Request zur [gemergten Spezifikation](https://github.com/hzrd149/blossom/pull/100) dem Blossom-Repository [BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md) für Hash-adressierte Uploads und optionales Mirroring hinzu, zusammen mit [Methodenerkennung](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery), damit Clients prüfen können, welche Operationen ein Server unterstützt.

## Primärquellen

- [hzrd149/blossom PR #100: BUD-13-Vorschlag](https://github.com/hzrd149/blossom/pull/100)
- [Gemergte BUD-13-Spezifikation](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101: pfadbasierte Uploads](https://github.com/v0l/route96/pull/101)

## Erwähnt in

- [Newsletter #55](/de/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [Newsletter #45](/en/newsletters/2026-10-21-newsletter/#route96)
