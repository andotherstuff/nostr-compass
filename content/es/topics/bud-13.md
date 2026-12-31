---
title: "BUD-13: Subidas de Blossom basadas en rutas"
date: 2026-10-21
draft: false
categories:
  - Protocols
translationOf: /en/topics/bud-13.md
translationDate: 2026-12-30
---

BUD-13 es una especificación opcional de Blossom para subir un blob con `PUT /<sha256>`, donde la ruta lleva el hash hexadecimal en minúsculas del cuerpo. El servidor calcula el hash de los bytes exactos que recibe. Si el hash no coincide, devuelve `409 Conflict` y debe descartar el blob. Los clientes sondean `OPTIONS /<sha256>`, y se indica compatibilidad cuando tanto `Allow` como `Access-Control-Allow-Methods` incluyen `PUT`. La especificación también define la replicación opcional mediante `POST /<sha256>` desde fuentes remotas. Route96 fusionó en su PR #101 una implementación que calcula el hash de cada subida en un archivo temporal propio de la solicitud antes de consolidarla y mantiene los endpoints heredados. El 22 de noviembre de 2026, el pull request de la [especificación fusionada](https://github.com/hzrd149/blossom/pull/100) añadió al repositorio de Blossom [BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md) para subidas direccionadas por hash y replicación opcional, junto con el [descubrimiento de métodos](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery) para que los clientes puedan comprobar qué operaciones admite un servidor.

## Fuentes principales

- [hzrd149/blossom PR #100: propuesta de BUD-13](https://github.com/hzrd149/blossom/pull/100)
- [Especificación fusionada de BUD-13](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md)
- [v0l/route96 PR #101: subidas basadas en rutas](https://github.com/v0l/route96/pull/101)

## Mencionado en

- [Boletín #55](/es/newsletters/2026-12-30-newsletter/#2026-file-storage)

- [Boletín #45](/en/newsletters/2026-10-21-newsletter/#route96)
