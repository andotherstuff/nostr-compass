---
title: "Cordn"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cordn.md
translationDate: 2026-12-30
---

Cordn es un protocolo de mensajería [MLS](/es/topics/mls/) asistido por coordinadores que funciona sobre [ContextVM](/es/topics/contextvm/) y Nostr, desarrollado en el [repositorio de Cordn](https://github.com/Cordn-msg/cordn). Es un proyecto distinto de Concord pese a la similitud del nombre. Los usuarios pueden publicar un KeyPackage de último recurso en uno o más coordinadores para que otros puedan invitarlos.

## Declaraciones de coordinadores entre dispositivos

Los dispositivos de un usuario comparten un documento meta cifrado que contiene el KeyPackage de último recurso y el conjunto de coordinadores donde está publicado actualmente. El [PR #12](https://github.com/Cordn-msg/cordn/pull/12), fusionado el 30 de octubre, cambia ese conjunto de una unión acumulativa a una declaración de publicación vigente. Adoptar el conjunto de un dispositivo par reemplaza las declaraciones locales, incluidas las retractaciones, por lo que los dispositivos vinculados dejan de resucitar relaciones eliminadas con coordinadores.

La ausencia del campo `coordinators` marca una entrada heredada o desconocida y NO DEBE interpretarse como una retractación. Un arreglo vacío explícito significa que el paquete no está publicado en ninguna parte. Para despublicar por completo, el dispositivo conserva la misma entrada de KeyPackage con un conjunto de declaraciones vacío. Cuando una entrada más reciente incluye declaraciones, es una rotación explícita y sustituye a la anterior, mientras que una simple entrada recién generada y sin publicar no desplaza la superficie de invitación actual.

Hasta que se concrete su propia publicación, un dispositivo con una retractación o rotación local no publicada pospone la adopción de un conjunto de declaraciones más antiguo de un dispositivo par. Cada retractación es el anterior conjunto explícito de declaraciones menos el nuevo, no un marcador local mutable.

Los coordinadores inalcanzables pueden seguir conservando una copia remota huérfana. La retractación no demuestra que esa copia se haya eliminado, y la resolución automática NO DEBE volver a adoptarla. Una reincorporación explícita puede reconciliarla más adelante. Los clientes PUEDEN combinar una retractación adoptada con la retirada de la cobertura automática, lo cual es una política local.

El cambio es texto de protocolo fusionado y no corresponde a un lanzamiento de cliente.

---

**Fuentes principales:**
- [Borrador de señales de grupo en vivo](https://github.com/Cordn-msg/cordn/pull/19)
- [Repositorio de Cordn](https://github.com/Cordn-msg/cordn)
- [PR #12 de Cordn](https://github.com/Cordn-msg/cordn/pull/12) - Conjuntos de declaraciones de coordinadores que convergen entre dispositivos

**Mencionado en:**

- [Boletín #55](/es/newsletters/2026-12-30-newsletter/#cordn-group-live-signals)

- [Boletín #53: Hushroom](/en/newsletters/2026-12-16-newsletter/#hivetalk-hushroom)

- [Boletín #52: Coordinador de Cordn y CVM ad hoc](/en/newsletters/2026-12-09-newsletter/#cordn-msg-cordn)
- [Boletín #52: Staircase](/en/newsletters/2026-12-09-newsletter/#opensauce-staircase)
- [Boletín #52: Hushroom](/en/newsletters/2026-12-09-newsletter/#hivetalk-hushroom)
**Véase también:**
- [MLS (Message Layer Security)](/es/topics/mls/)
- [ContextVM](/es/topics/contextvm/)
