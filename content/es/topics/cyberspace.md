---
title: "Protocolo Cyberspace"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cyberspace.md
translationDate: 2026-12-30
---

Cyberspace es un protocolo de Nostr para un espacio 3D compartido, especificado en el [repositorio arkin0x/cyberspace](https://github.com/arkin0x/cyberspace) y asociado al cliente ONOSENDAI. Los eventos de Nostr firmados colocan objetos en el espacio y registran el movimiento de los avatares como una cadena de saltos, cada uno con una prueba que comprueban los verificadores.

## Objetos y puertas

La [fusión de objetos transportados](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e) integra los objetos que transporta un objeto SNO en la carga útil del objeto padre. Una tabla raíz resuelve las colocaciones con dirección `a` antes de cualquier consulta a un relay, con cada entrada indexada bajo la clave del autor del portador, de modo que la copia raíz prevalece sobre una referencia recuperada. Una entrada presente pero inválida genera un marcador de posición y no provoca ninguna consulta. Los objetos transportados están sellados dentro de la bolsa, y volver a publicar un objeto desde una bolsa omite su tabla salvo que el usuario elija lo contrario.

La [fusión de puertas y apariencias de cofres](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f) añade puertas de tipo `3341`. Cada puerta identifica una sala a una altura específica, y la clave de la sala se deriva de la clave de ubicación más un secreto de puerta. La bolsa de la sala está sellada, y se admiten puertas múltiples o anidadas. Rotar una cerradura DEBERÍA rotar el secreto y volver a sellar la sala. Un cofre usa la primera etiqueta de apariencia bien formada para su forma cerrada o abierta, y una carga útil que falla implica que no tiene apariencia. Los vectores de prueba de puertas esperan una primera implementación.

Ambos cambios eran propuestas abiertas en octubre y ahora son texto normativo de la especificación.

## Pruebas de movimiento

La [revisión de residuos muestreados](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879) cambia el compromiso de la prueba de salto a residuos modulares sellados mediante Merkle con 16 aperturas muestreadas. Un verificador comprueba residuos del tamaño de una palabra sin reconstruir las raíces grandes. Los árboles y las claves de ubicación no cambian, y las nuevas etiquetas `proof`, `mn` y `mp` son obligatorias.

La única exención es una [lista de ID exactos de saltos heredados](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6) con 2658 ID de salto de la versión 1 que superaron la auditoría publicada del proyecto. Se omitieron 8 saltos fallidos. No hay ningún periodo de gracia basado en fechas. El censo de esa auditoría leyó un solo relay y pasó por alto un relay de feeds, por lo que la lista no demuestra una cobertura histórica completa.

Los [vectores normativos de cadenas firmadas](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1) fijan el veredicto, la posición y el punto de fallo para 158 cadenas sintéticas de movimiento, 140 portadas y 18 nuevas. Por separado, unos [vectores de referencia no normativos de pruebas de salto](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd) cubren 7 saltos del demostrador y 26 casos del verificador para que las adaptaciones a otros lenguajes puedan comparar codificaciones exactas. Cuando difieren, prevalece el texto de la especificación.

Estas fusiones cambian la especificación. No muestran qué clientes verifican las nuevas pruebas o renderizan puertas, y no incluyen ninguna afirmación sobre rendimiento de hardware.

---

**Fuentes principales:**
- [Borrador de marcadores de región](https://github.com/arkin0x/cyberspace/pull/159)
- [Reglas de entrada en datos firmados del mundo](https://github.com/arkin0x/cyberspace/pull/104)
- [Reglas del mundo obligatorias y opcionales](https://github.com/arkin0x/cyberspace/pull/105)
- [Servicios de claves y vistas previas de objetos cifrados](https://github.com/arkin0x/cyberspace/pull/70)
- [Repositorio de la especificación de Cyberspace](https://github.com/arkin0x/cyberspace)
- [Objetos SNO transportados en la carga útil del objeto padre](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)
- [Puertas y apariencias de cofres](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)
- [Pruebas de salto con residuos muestreados](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)
- [Lista auditada de ID de saltos heredados](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)
- [Vectores normativos de cadenas firmadas](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)
- [Vectores de referencia portables de pruebas de salto](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)

**Mencionado en:**

- [Boletín #55](/es/newsletters/2026-12-30-newsletter/#onosendai-signed-entry-regions)

- [Boletín #54](/en/newsletters/2026-12-23-newsletter/#arkin0x-cyberspace)

- [Boletín #53: Cyberspace indexa el movimiento y los nombres de constructores](/en/newsletters/2026-12-16-newsletter/#cyberspace-142)
- [Boletín #49](/en/newsletters/2026-11-18-newsletter/#arkin0x-cyberspace-111)
- [Boletín #46](/en/newsletters/2026-10-28-newsletter/)
