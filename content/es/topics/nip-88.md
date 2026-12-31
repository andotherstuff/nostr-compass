---
title: "NIP-88: Encuestas"
date: 2026-10-21
draft: false
categories: ["NIPs"]
translationOf: /en/topics/nip-88.md
translationDate: 2026-12-30
---

NIP-88 es un NIP opcional en borrador fusionado en el repositorio nostr-protocol/nips. Una encuesta de kind 1068 coloca su enunciado en `content` y enumera las opciones como etiquetas `option`, cada una de las cuales empareja un ID alfanumérico con un texto. Las etiquetas `relay` indican adónde van las respuestas. `polltype` selecciona `singlechoice` (el valor predeterminado) o `multiplechoice`, y `endsAt` fija el límite de cierre.

Una respuesta de kind 1018 hace referencia a la encuesta con una etiqueta `e` y enumera los ID elegidos en etiquetas `response`. Los clientes la publican en los relays de la encuesta. Los recuentos contabilizan un voto por clave pública, tomando el más reciente dentro de los límites de la encuesta. La prueba de un voto por persona o el voto secreto requiere mecanismos independientes.

Fuente principal: el [texto de NIP-88](https://github.com/nostr-protocol/nips/blob/master/88.md). El boletín 45 cubre la implementación de Feather. El boletín 48 compara cómo Amethyst, noStrudel, Coracle y Wisp para iOS contabilizan las respuestas.

## Fuentes principales

- [NIP-88: Encuestas](https://github.com/nostr-protocol/nips/blob/master/88.md)

## Mencionado en

- [Boletín #55](/es/newsletters/2026-12-30-newsletter/#lkjsxc-lava89)

- [Boletín #54](/en/newsletters/2026-12-23-newsletter/#kojira-nosnya)

- [Boletín #53: iris-kit comparte encuestas, reportes, artículos y un puente de billetera Cashu](/en/newsletters/2026-12-16-newsletter/#mmalmi-iris-kit)
- [Boletín #49](/en/newsletters/2026-11-18-newsletter/#schmidt1024-monostr)

- [Boletín 45](/en/newsletters/2026-10-21-newsletter/#feather)
- [Boletín 48](/en/newsletters/2026-11-11-newsletter/#nip-deep-dive-nip-88-polls)
