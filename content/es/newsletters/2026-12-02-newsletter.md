---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-02-newsletter.md
translationDate: 2026-12-02
---

**Esta semana:** [Satori Desktop](#letdown2491-satori-desktop) sincroniza cada borrador como un event cifrado propio. [GRAIN](#0ceanslim-grain) da a cada filtro de una solicitud multifiltro a un relay su propio límite. [White Noise](#marmot-protocol-mdk) añade la firma remota a su CLI y a su daemon.

## Noticias destacadas

### Satori Desktop 0.15.0 sincroniza los borradores como events NIP-37 cifrados {#letdown2491-satori-desktop}

Satori Desktop 0.15.0, publicado el 29 de noviembre, sincroniza los borradores como events [NIP-37](/es/topics/nip-37/) cifrados individuales. Si dos ediciones ocurren a la vez, conserva ambas versiones. Los borradores que no puede editar de forma segura los abre en modo de solo lectura. Si una cuenta tiene una lista privada de relays `kind 10013`, Satori envía los borradores solo a esos relays. La versión también reemplaza una ruta de guardado con el compositor vacío que podía borrar los borradores antes de que se cargaran. [Versión de Satori Desktop](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### GRAIN 0.8.4 da a cada filtro de un REQ su propio límite {#0ceanslim-grain}

La versión 0.8.4 de GRAIN, publicada el 30 de noviembre, aplica un `limit` de [NIP-01](/es/topics/nip-01/) independiente a cada filtro de un `REQ` multifiltro, hasta `max_limit`. Así se corrige el límite de búsqueda compartido de la 0.8.3, que dejaba sin resultados a los filtros posteriores. Cuando un event reemplazable o direccionable ha sido sustituido, el relay ahora responde `OK` `false` con un motivo `duplicate:`, y los events eliminados siguen bloqueados. GRAIN también agrupa en lotes las escrituras de conexión e indexa las suscripciones activas por autor, kind y tag ([versión 0.8.4 de GRAIN](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)).

### Bitchat añade DMs NIP-17 y repara el traspaso de mensajes en la red mesh {#permissionlesstech-bitchat}

[Bitchat 2.1.0](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0) para plataformas de Apple, publicado el 30 de noviembre, envía mensajes directos [NIP-17](/es/topics/nip-17/) estándar. Además, guarda copias de los mensajes enviados para que lleguen a los dispositivos vinculados del remitente. La [versión 2.1.1](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1) llegó el 1 de diciembre con correcciones para el traspaso de DMs de Bluetooth Low Energy a Nostr y para la difusión a varios relays. Una [corrección en el código fuente](https://github.com/permissionlesstech/bitchat/pull/2149) del 2 de diciembre recurre a servidores [Blossom](/es/topics/blossom/) predeterminados que aceptan las subidas cifradas que rechazaba el servidor de Primal. Si se configura un servidor personalizado, solo se usa ese servidor.

### Rust Nostr Dev Kit publica cuatro correcciones de seguridad {#nostrdevkit-nostr}

El Rust Nostr Dev Kit publicó crates parcheados el 28 de noviembre, y las aplicaciones que se actualicen obtienen cuatro correcciones de seguridad. `nostr` 0.45.8 endurece la validación de nombres y dominios de NIP-05 ([aviso sobre la validación de NIP-05](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)). `nostr-sdk` 0.45.7 aplica el control de acceso de NIP-42 a los DMs envueltos con gift wrap en su relay integrado ([aviso sobre el acceso al relay integrado](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)). `nostr-connect` 0.45.4 vincula las respuestas de NIP-46 al firmante emparejado ([aviso sobre la vinculación de respuestas de NIP-46](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)). Después de la versión 0.45.2 que cubrimos en Compass #50, `nostr-browser-signer-proxy` 0.45.3 corrige el manejo de tokens y añade validación de host y de origen ([aviso sobre el proxy del firmante de navegador](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)).

### El CLI y el daemon de White Noise añaden la firma remota NIP-46 {#marmot-protocol-mdk}

La [versión estable de código fuente MDK 0.20.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.20.0), del 1 de diciembre, añade cuentas remotas [NIP-46](/es/topics/nip-46/) al cliente de línea de comandos `wn` y al daemon `wnd` ([implementación fusionada](https://github.com/marmot-protocol/mdk/pull/3816)). `wn` puede usar un firmante remoto aprobado sin importar la clave privada del usuario. Tras un reinicio, `wnd` reanuda por separado cada cuenta remota guardada. Los XCFrameworks de Apple ahora incluyen slices de biblioteca estática. Las apps de Apple que actualicen [MarmotKit](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0) necesitan el wrapper de Swift y el archivo de privacidad correspondientes para que la declaración de privacidad del SDK siga incluida en sus compilaciones.

## Versiones etiquetadas

### Nostream 3.17 publica una lista opcional de miembros NIP-43 {#cameri-nostream}

Nostream 3.17.0, publicado el 28 de noviembre, añade una lista opcional de miembros [NIP-43](/es/topics/nip-43/) que hay que activar expresamente. El event firmado `kind 13534` se actualiza con cada alta, cada baja y cada solicitud de desaparición aceptada, hasta un máximo de 10 000 entradas. El tag de protección de [NIP-70](/es/topics/nip-70/) restringe quién puede enviar el event, y los lectores pueden ver las claves de la lista. La versión 3.17.1 conserva el estado de admisión y de desaparición cuando se crea una factura de renovación. [Implementación de la lista de miembros](https://github.com/cameri/nostream/pull/1199), [versión 3.17.1](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### La versión preliminar 7.0.0-pre6 de Amber agrupa por app las aprobaciones en escritorio {#greenart7c3-amber}

Amber, un firmante para Android y escritorio, publicó la versión preliminar 7.0.0-pre6 el 27 de noviembre. Es la primera compilación publicada que incluye la [corrección de las suscripciones compartidas por relay](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber). En escritorio, las solicitudes de aprobación ahora llegan en lotes agrupados por app y método. Los usuarios pueden decidir solicitud por solicitud o para una sección entera. El comando `amber switch-relays` guarda los relays que devuelve el firmante en el perfil de CLI emparejado. La versión preliminar también corrige las reconexiones excesivas y los clientes Tor que seguían activos en Android y en escritorio. [Notas de la versión preliminar de Amber](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### Fire Wisp 1.3.7 reintenta las solicitudes NIP-46 tras reconectarse {#mptfire-wisp}

Fire Wisp, un fork de Wisp para Android, publicó la versión 1.3.7 el 1 de diciembre. Tras una reconexión, reintenta las solicitudes [NIP-46](/es/topics/nip-46/) que estaban en curso y corrige condiciones de carrera en las suscripciones. También amplía los tiempos de espera cuando se usa Tor y muestra los fallos del firmante dentro de la app. Las vistas previas de enlaces ahora vienen desactivadas por defecto en los feeds y en los DMs. Si un usuario las activa en modo Tor, las vistas previas se descargan teniendo en cuenta Tor. Ya no recurre automáticamente a un servidor [Blossom](/es/topics/blossom/) público, así que las subidas muestran los errores del servidor configurado, según las [notas de la versión 1.3.7 de Fire Wisp](https://github.com/mptfire/wisp/releases/tag/v1.3.7).

### Sidecar 1.19.4 responde a notas abiertas en pestañas del navegador {#dmnyc-sidecar}

La [versión 1.19.3](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3) de la extensión de navegador de Sidecar, del 30 de noviembre, añadió a la pestaña Perfil listas de silenciados públicos y privados. La [versión 1.19.4](https://github.com/dmnyc/sidecar/releases/tag/v1.19.4), publicada el 2 de diciembre, puede responder a una nota abierta en una pestaña de un cliente web. Los tags root y reply de [NIP-10](/es/topics/nip-10/) se rellenan automáticamente. Los compositores cambian de cuenta sin perder el texto escrito, y **Check my note** muestra qué relays de escritura tienen la nota publicada. Las referencias salientes a events pueden incluir pistas de relay y la pubkey del autor citado.

### Flotilla 1.16.0 amplía el feed social {#coracle-social-flotilla}

Flotilla es un cliente para espacios y chat de Nostr, y su versión 1.16.0 se publicó el 26 de noviembre. Su feed social ahora puede mostrar publicaciones que las cuentas que sigues marcaron con me gusta, compartieron o a las que enviaron un zap. Las páginas de perfil ahora incluyen las publicaciones de un usuario en espacios, y los enlaces a notas pueden abrir el hilo completo. Las páginas cortas ya no hacen que se pierda el historial de las salas, según las [notas de la versión 1.16.0 de Flotilla](https://github.com/coracle-social/flotilla/releases/tag/1.16.0).

### Citrine 3.3.5 reduce la actividad en segundo plano en Android {#greenart7c3-citrine}

Citrine, un relay personal para Android, publicó la versión 3.3.5 el 27 de noviembre. Esta versión alarga el intervalo de keepalive de WebSocket de 5 a 60 segundos. El cliente Tor integrado ya no construye circuitos inactivos por adelantado, usa menos relleno (padding) y se apaga junto con el relay. La versión también agrupa los registros y programa el mantenimiento con menos frecuencia. [Notas de la versión de Citrine 3.3.5](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0 conserva las estadísticas y las instantáneas del directorio entre reinicios {#hzrd149-nsite-gateway}

nsite Gateway 3.8.0, publicado el 27 de noviembre, guarda en SQLite las estadísticas de sitios y autores, separadas de la caché desechable de relays. También guarda la última instantánea del directorio. Así, tras un reinicio, las páginas del directorio pueden cargarse mientras se sincronizan los relays. El endpoint `/health` ahora informa de los recuentos, y `STATS_PATH` define dónde se almacenan los datos persistentes. Si se vuelve a una versión anterior después de la migración, el historial de contadores empieza de nuevo desde cero, según las [notas de la versión de nsite Gateway 3.8.0](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0).

### El adaptador de TypeScript de Hashtree lee un archivo firmado de events junto con los relays {#mmalmi-hashtree}

[Hashtree 0.5.3](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3), publicado el 30 de noviembre, agrupa las lecturas de Blossom y las publicaciones de refs en su helper remoto de Git. En los servidores Blossom estándar, recurre a solicitudes individuales. La [versión 0.5.57](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.57) del runtime de TypeScript, del 2 de diciembre, permite que las consultas y suscripciones públicas lean el archivo firmado de events predeterminado de Hashtree junto con los relays mediante filtros Nostr normales. La [0.5.58](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.58) puede terminar de buscar la raíz firmada del índice del archivo sin esperar al relay más lento.

### White Noise para escritorio añade temporizadores predeterminados de desaparición y reintento de mensajes {#marmot-protocol-whitenoise-linux}

La versión de White Noise para escritorio Linux del 27 de noviembre permite fijar un temporizador predeterminado de mensajes efímeros para los chats nuevos y reintentar los mensajes que no se enviaron. Las respuestas pueden citar encuestas y stickers. La compilación estable del 26 de noviembre añadió las notas y fotos de contactos conocidas localmente, además de los detalles de los relays de cada conversación. Estas compilaciones son para la app de escritorio para Linux, que se distribuye por separado de los clientes móviles, según la [versión v2026.11.27-build.2](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2) y la [versión v2026.11.26-build.1](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1).

### Nostr Navigator 0.48.7 ofrece un panel prototipo de White Noise Companion {#imattau-ncc-browser}

Nostr Navigator 0.48.7, publicado el 29 de noviembre, añade un prototipo instalable de chat Marmot mediante la extensión White Noise Companion. En la versión 0.44.4, la conversación se pasaba a la app White Noise, que es independiente. El mantenedor grabó una invitación a un grupo y un intercambio de citas con White Noise Android en un emulador aislado. Se instala desde Ajustes, en Extensiones. El emparejamiento entre varios dispositivos y la sincronización de la lista de miembros y del historial quedan fuera del prototipo. [Versión de escritorio](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7), [prueba en el emulador](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb), [limitaciones pendientes](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0 traslada su runtime de WebAssembly a un worker del navegador {#qntx-marmot}

La versión 0.6.0 de la biblioteca Marmot de qntx, publicada el 30 de noviembre, saca su runtime de WebAssembly del hilo de la interfaz y lo pasa a un worker del navegador. También añade moderación de grupos tipada. La versión anterior, la 0.5.0, ya había empezado a pasar los adjuntos al runtime como datos binarios. [Versión de la biblioteca](https://github.com/qntx/marmot/releases/tag/v0.6.0), [implementación del worker del navegador](https://github.com/qntx/marmot/pull/72)

### Quartz lleva las cargas útiles preparadas para el firmante hasta la aprobación {#vitorpamplona-quartz}

Quartz 2.32.0, la biblioteca de Kotlin publicada el 28 de noviembre, lleva su cliente Git de NIP-34 a los targets multiplataforma ([versión v2.32.0 de Quartz](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)). En la 2.33.0, publicada el 30 de noviembre, puede haber una solicitud NIP-55 de Android cuya carga útil grande ya está preparada. Esa solicitud puede pasar la referencia de la petición en segundo plano a la aprobación interactiva con un firmante compatible. Así, el firmante no tiene que transferir otra vez los mismos datos ([versión v2.33.0 de Quartz](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0), [pull request del traspaso de la carga útil al firmante](https://github.com/vitorpamplona/quartz/pull/172)).

### Applesauce limita la autenticación de relays a cada sincronización {#hzrd149-applesauce}

El kit de herramientas de TypeScript Applesauce publicó versiones en npm el 30 de noviembre. `applesauce-relay` 7.2.0 conserva entre operaciones las identidades de autenticación de relay aceptadas y da a cada sincronización su propio presupuesto de autenticación. Además, añade por separado `receiveFilter` para relays protegidos. `applesauce-extra` 7.4.1 mantiene los selectores de quien hace la llamada al obtener el historial de gift-wrap y de DM antiguos. Estos cambios buscan evitar desafíos de identidad innecesarios y dejar los events no relacionados fuera del historial obtenido ([commit del ámbito de autenticación de relays](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb), [applesauce-relay 7.2.0 en npm](https://registry.npmjs.org/applesauce-relay/7.2.0)).

### Pollerama añade ajedrez con resultados firmados {#formstr-hq-nostr-polls}

Pollerama 2.5.0, publicado el 29 de noviembre, añade partidas de ajedrez en local o a través de Nostr, con resultados firmados y puntuaciones Elo que calcula el cliente. Un verificador puede reconstruir el tablero a partir de un solo resultado firmado para confirmar un jaque mate o unas tablas por reglamento. Los abandonos y las tablas acordadas necesitan la firma de los dos jugadores. Los enlaces de invitación privados pueden incluir una clave que cifra las jugadas. Al publicar un resultado puntuable se revela esa clave para que otros puedan reproducir la partida ([versión v2.5.0 de Pollerama](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)).

### Satori Android 1.4.0 comprueba los pagos y limita la carga automática de contenido multimedia {#letdown2491-satori-android}

[Satori Android 1.4.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.4.0), publicado el 2 de diciembre, pone Follows como opción predeterminada y elimina For You. El cliente bloquea las imágenes y las vistas previas que vienen de direcciones de red local o por HTTP sin cifrar. En los DM, no carga las imágenes hasta que el usuario las toca. Comprueba las facturas antes de pagarlas y verifica los reposts y los recibos de zap antes de mostrarlos. El modo anónimo no deja que los relays vean la clave pública de la cuenta, ni siquiera en las solicitudes en cola.

### KithMoot para escritorio diagnostica las salas guardadas que no aparecen {#forgesworn-kithmoot}

Las versiones de escritorio de KithMoot del 2 de diciembre añadieron ayuda para las salas guardadas que no aparecen. La [0.1.204](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.204) añade **Run diagnostics**. Con la [0.1.205](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.205), esta herramienta puede comprobar la cuenta con la sesión iniciada y los marcadores de las salas guardadas desde una pantalla de Chats vacía. Cuando se recupera el acceso a la cuenta o al firmante, **Retry room sync** vuelve a mostrar las salas recuperadas. La [0.1.206](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.206) carga las salas guardadas cuando un relay devuelve registros de marcadores vacíos. Antes, esto provocaba un error de descifrado del firmante que confundía al usuario.

### Self-Sown 1.1.0 agrupa el inicio de sesión con Nostr en Android {#shopstr-eng-self-sown}

[La versión 1.1.0 de Self-Sown para Android](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.1.0) ofrece a los vendedores opciones separadas para correo electrónico, Google, Apple y Nostr. Si se elige Nostr, la app ofrece importar una clave, conectar un firmante remoto o crear una nueva clave de vendedor. El [código fuente de la versión](https://github.com/shopstr-eng/self-sown/commit/6171de130cbbd4beb58d25dce0bfe4fe0499c44b) también añade un traspaso de OAuth para móviles. La versión del 2 de diciembre incluye un APK firmado y un app bundle en GitHub.

### My Signet 0.33.0 mejora la recuperación del firmante remoto {#forgesworn-signet-app}

[My Signet 0.33.0](https://github.com/forgesworn/signet-app/releases/tag/v0.33.0), publicada el 2 de diciembre, abre enlaces y códigos QR de [Nostr Connect](/es/topics/nip-46/) procedentes de otras apps. Sus [notas de versión firmadas en Zapstore](https://zapstore.dev/apps/app.mysignet) indican que la app puede volver a emparejarse con un firmante Heartwood que ya no reconoce el teléfono y conservar la misma identidad y los datos locales. Ahora la app también explica por qué se rechazó un código de emparejamiento.

### ZephCore-BitChat conecta MeshCore con teléfonos Bitchat cercanos {#jooray-zephcore-bitchat}

[ZephCore-BitChat v0.9](https://github.com/jooray/zephcore-bitchat/releases/tag/v0.9-zephcore-bitchat), publicado el 26 de noviembre, es el primer firmware público de un puente basado en Zephyr que permite a los teléfonos Bitchat cercanos intercambiar mensajes del canal público #mesh con MeshCore. Un dispositivo companion de MeshCore se conecta por USB o UART, y los teléfonos se conectan por Bluetooth Low Energy. Una delimitación regional opcional limita dónde retransmite el puente esos mensajes. El mantenedor informa de una verificación de extremo a extremo en un dispositivo Heltec con la CLI y la app de Android. Las demás plataformas de destino pasaron comprobaciones de compilación y pruebas en el host.

### nostr-status-lastfm añade ListenBrainz como fuente de reproducción actual {#mattn-nostr-status-lastfm}

[nostr-status-lastfm v0.0.23](https://github.com/mattn/nostr-status-lastfm/releases/tag/v0.0.23), publicado el 27 de noviembre, añade [ListenBrainz](https://github.com/mattn/nostr-status-lastfm/commit/e9311abc1c84930b70a8794061b3c86078b2ee26) como otra fuente de reproducción actual, además de Last.fm. Esta pequeña herramienta autoalojada publica la pista que está sonando en el reproductor como un [event de estado kind 30315](/es/topics/nip-38/) de Nostr, que puede alimentar un panel o la visualización del estado en un perfil. La versión ofrece compilaciones para Linux, macOS y Windows.

## En desarrollo

### few.chat permite a los pares reenviar cambios de grupo MLS que faltan {#941design-few-chat}

few.chat es un cliente Marmot para navegador. El código fuente del 30 de noviembre, aún sin una versión publicada, permite a los pares enviar los cambios de grupo MLS firmados originales a través de un relay configurado compartido cuando el historial habitual de los relays no los contiene. El par que los proporciona conserva hasta cinco transiciones y necesita el estado de partida del solicitante. Los nuevos perfiles de grupo requieren clientes compatibles, unirse a un grupo con el nuevo perfil hace que volver a una versión anterior sea inseguro, y los grupos existentes mantienen sus perfiles anteriores, según consta en el [commit de recuperación](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2) y en el [registro de cambios del proyecto](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md).

### BitPolito Hub añade presencia en la oficina y avisos de timbre con Marmot {#giancpl-bitpolito-app}

El 26 de noviembre, el código fuente de BitPolito Hub incorporó MarmotKit a su app nativa de Android para la coordinación de equipos, con presencia compartida en la oficina y avisos de timbre. Un miembro que está en la oficina acusa recibo del aviso y, a continuación, el miembro que llega confirma la entrada. La vista previa en el navegador simula este flujo. El comportamiento en segundo plano y con los relays en dispositivos Android reales aún estaba pendiente de una prueba piloto, y el trabajo todavía no tiene tag, según el [commit de MarmotKit](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700) y el [README del proyecto](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md).

### NostrAuction añade un aviso del último bloque para subastas por altura de bloque {#thebutterzone-nostrauction}

NostrAuction publicó el 25 de noviembre su primer anuncio público de repositorio firmado con NIP-34. Una actualización del código fuente del 28 de noviembre añade un sonido opcional que se reproduce cuando a una subasta por altura de bloque le queda un solo bloque, siempre que la página esté en primer plano. El visor web sigue las respuestas kind 1 y kind 1111 a las notas y obtiene las alturas de bloque de un WebSocket de Mempool. No tiene ninguna versión con tag y no verifica las firmas de forma independiente en el cliente, según el [commit del aviso](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba) y el [anuncio de repositorio firmado](https://njump.me/nevent1qqsq63l9sh3q7s7jglmdvrchzp5cmhe562ndz2aegf7etsstj9hvr3gpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrsz3rgmrr).

### Amethyst añade una bandeja de entrada de Git y silenciamiento compartido de palabras {#vitorpamplona-amethyst}

El panel de Git de Amethyst se abre en su [bandeja de entrada «Needs you»](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c). La bandeja destaca los elementos abiertos que no son borradores y en los que participa el usuario, siempre que otra persona haya actuado después de la última acción de este. Al actuar sobre el elemento, se marca como leído.

[Hidden Words Lists](https://github.com/vitorpamplona/amethyst/pull/4942) permite a los usuarios publicar listas de palabras y suscribirse a ellas. Las palabras de las listas suscritas ocultan las publicaciones que las contienen. Amethyst cifra las suscripciones de cada usuario con NIP-44. Ambos cambios están en el código fuente de Amethyst y están pendientes de una versión de la app.

### Alby Hub rechaza las solicitudes de billetera caducadas {#getalby-hub}

Dos cambios de Alby Hub se fusionaron el 1 de diciembre y solo están disponibles en el código fuente. El hub rechaza las solicitudes NIP-47 con marcas de tiempo caducadas antes de guardarlas o ejecutarlas, lo que abarca el caso de una solicitud de pago que un relay entrega con retraso ([pull request sobre la caducidad de las solicitudes](https://github.com/getAlby/hub/pull/2755)). Además, crear, liquidar y cancelar facturas retenidas (hold invoices) pasan a ser permisos de conexión de billetera independientes de la creación estándar de facturas ([pull request sobre los permisos de facturas retenidas](https://github.com/getAlby/hub/pull/2760)).

### diVine restablece las suscripciones del firmante remoto tras las reconexiones {#divinevideo-divine-mobile}

El 1 de diciembre, diVine [corrigió las reconexiones en móviles](https://github.com/divinevideo/divine-mobile/pull/11711) para que la app restablezca su suscripción al firmante [NIP-46](/es/topics/nip-46/) y reenvíe las solicitudes perdidas una vez que se ha puesto al día. Por otra parte, un nuevo [manejo de errores](https://github.com/divinevideo/divine-mobile/pull/11709) informa ahora de un rechazo de cifrado antes de que la solicitud agote el tiempo de espera.

Una [fusión del 2 de diciembre](https://github.com/divinevideo/divine-mobile/pull/11732) limita la pantalla de una serie a sus propios episodios al mostrar el recuento, listar los vídeos y reproducirlos en secuencia.

### Shopstr pone en cola los events que ningún relay acepta {#shopstr-eng-shopstr}

Una [corrección fusionada el 1 de diciembre](https://github.com/shopstr-eng/shopstr/pull/753) en el marketplace para navegador de Shopstr cuenta cuántos relays aceptan un event saliente. Antes, un relay inalcanzable podía contarse como una entrega. Las publicaciones normales, los reintentos y los mensajes gift-wrapped conservan el event o lo ponen en cola cuando ningún relay lo acepta. Un reintento con éxito lo elimina de la cola. Ponerlo en cola tras cero entregas puede hacer que un firmante de extensión o de bunker pida una firma adicional.

## Proyectos nuevos

### Pinosu sincroniza suscripciones a feeds RSS y marcadores a través de Nostr {#pinosu}

Pinosu, un lector de RSS y Atom para Android con marcadores, alcanzó su versión estable 1.0 el 29 de noviembre, y la versión 1.2 llegó el 30 de noviembre. Las suscripciones a feeds se sincronizan como events NIP-78 kind 30078, y los marcadores, como events kind 39701. Los feeds en sí siguen siendo RSS y Atom. Pinosu usa un firmante de Android NIP-55. [Versión 1.0 de Pinosu](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0), [versión firmada por el desarrollador](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure lleva los grupos Marmot en beta a Android {#hagakure}

El 28 de noviembre, Hagakure publicó su primera instantánea pública del código fuente con licencia MIT y su primera versión para Android en Zapstore, la 0.2.4. Los grupos seguros están en beta. El código usa un fork de la implementación de Marmot en Kotlin, entiende el componente account-devices de White Noise y verifica las pruebas de identidad de cuenta. El desarrollador afirma que se ha restablecido el manejo de las invitaciones de White Noise, y nadie ha confirmado de forma independiente una compatibilidad más amplia, según el [listado de Zapstore](https://zapstore.dev/apps/dev.hagakure.app), la [versión firmada por el desarrollador](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8) y la [instantánea del código fuente](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286).

### nostter deck lleva feeds de varias columnas a la web y al escritorio {#snowcait-nostter-deck}

nostter deck 1.0.0, publicado el 30 de noviembre, es un nuevo proyecto hermano del cliente nostter, construido en torno a feeds personalizables de varias columnas. Los paquetes de escritorio incluyen un actualizador. Están disponibles para Windows x64, Macs con Apple Silicon, Macs con Intel y Linux x64 basado en Debian. [Versión 1.0.0 de nostter deck](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris guarda enlaces y publica destacados desde macOS {#flyingisawol-boris}

Boris es una app para macOS en Apple Silicon que sirve para guardar enlaces web y publicar destacados y marcadores. Su primera versión, la 0.1.0, llegó el 27 de noviembre, y la 0.1.1 añadió la firma remota el 1 de diciembre. El Llavero de macOS conserva el emparejamiento. El firmante guarda la clave privada y descifra los marcadores privados. Una extensión de navegador opcional permite guardar enlaces, según se indica en la [versión v0.1.1](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1) y la [versión v0.1.0](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0).

### Noscat usa grupos Marmot para gestionar una malla privada de dispositivos {#letdown2491-noscat}

Noscat 0.8.0 y 0.8.1 se publicaron el 29 de noviembre. Los grupos MLS de Marmot coordinan la membresía de una malla privada de dispositivos, mientras que el tráfico en sí circula por rutas FIPS y QUIC separadas. La versión 0.8.0 puede readmitir un dispositivo que se queda demasiado rezagado o que pierde una bifurcación del grupo. Usa NIP-77 para ponerse al día en relays compatibles. La versión 0.8.1 corrige las primeras conexiones retransmitidas y requiere que ambos lados actualicen, según la [versión v0.8.0](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0) y la [versión v0.8.1](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1).

### Pregonero replica órdenes de Mostro en canales de Telegram {#mostrop2p-pregonero}

Pregonero 0.1.0, publicado el 30 de noviembre, replica las órdenes públicas peer-to-peer de Mostro en canales de Telegram. Lee los events de órdenes desde los relays y enlaza cada publicación con el cliente web de Mostro. Pregonero elimina las publicaciones de las órdenes tomadas, canceladas o caducadas. Cada cinco minutos comprueba el estado de los relays y, si no se puede acceder a ninguno, conserva las publicaciones existentes, según se describe en la [versión v0.1.0](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0).

### El Scheduler DVM de Nmail anuncia un servicio de programación {#nogringo-scheduler-dvm}

El Scheduler DVM de Nmail publicó su código fuente el 28 de noviembre y un anuncio de servicio NIP-89 firmado el 30 de noviembre, sin ninguna versión etiquetada. Un cliente envía un event ya firmado dentro de un trabajo cifrado de kind 5905, con una marca de tiempo futura y los relays de destino, y el servicio pone en cola la publicación sin que el cliente tenga que permanecer en línea. El README fijado documenta las actualizaciones de estado de kind 7000 y la cancelación mediante kind 5. La entrega programada aún no se ha probado ([README fijado del Scheduler DVM](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md), [anuncio firmado del handler](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)).

### Plebeian Signer lanza una extensión de navegador reescrita {#plebeianapp-plebeian-signer-v3}

La [versión reescrita de Plebeian Signer](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.1) publicó compilaciones para Chrome y Firefox en GitHub el 2 de diciembre. Su [documentación del código fuente](https://github.com/PlebeianApp/plebeian-signer-v3/blob/v1.5.1/README.md) describe una bóveda protegida con frase de contraseña para varias identidades de Nostr, aprobaciones de firma por sitio y alertas de pedidos y subastas de Plebeian. Las claves y los fondos de Cashu de la extensión original permanecen en esa extensión. Los mantenedores señalan que su implementación de secp256k1 no se ha sometido a ninguna auditoría independiente.

### Payrelay mide el uso del relay y patrocina a las cuentas que siguen sus miembros {#giszmo-payrelay}

[Payrelay](https://github.com/Giszmo/payrelay/blob/2e3978278fa94f06c6e10f8bb63ee954b2b754e4/README.md) es un nuevo relay basado en Khatru cuyo código fuente apareció el 27 de noviembre. Los miembros de pago recargan un saldo, y una porción de cada recarga va a un fondo separado que cubre parte del uso del relay de las cuentas a las que siguen. Los lectores que no pertenecen a esos grupos pueden leer mientras el relay tenga capacidad disponible. Las respuestas breves les ofrecen una vía limitada para contactar con un miembro de pago. Una [actualización del código fuente del 2 de diciembre](https://github.com/Giszmo/payrelay/commit/2e3978278fa94f06c6e10f8bb63ee954b2b754e4) estima cuánto durará una recarga a partir del crecimiento de los events almacenados a medida que el miembro sigue publicando.

### Nostr Business Card convierte un perfil público en un acceso directo en la pantalla de inicio {#dmcarrington-nostr-business-card}

Nostr Business Card publicó su código fuente el 2 de diciembre y cuenta con una [aplicación web pública](https://nostr-business-card.vercel.app/). Una npub pegada o un firmante proporciona la clave pública de la tarjeta, y la página obtiene los campos del perfil desde relays públicos. Cada tarjeta tiene su propio enlace y su propio icono en la pantalla de inicio. Su código QR abre el perfil en Primal. El [código fuente](https://github.com/dmcarrington/nostr-business-card/blob/2f24a9c80ea861c568104aa0047dd4d655d36f63/README.md) documenta la compatibilidad con firmantes de navegador, Amber y firmantes remotos.

### nostr-agent-bridge conecta los DMs de NIP-17 con un asistente local {#smartalb-nostr-agent-bridge}

nostr-agent-bridge publicó tres versiones alfa el 2 de diciembre, la más reciente de ellas [v0.3.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.3.0-alpha). El puente establece conexiones salientes con los relays para que su propietario pueda hablar desde un cliente [NIP-17](/es/topics/nip-17/) con un asistente de línea de comandos que se ejecuta en local. Lleva un registro de los mensajes procesados para no gestionar dos veces un mismo DM cuando lo entregan varios relays. El [README del proyecto](https://github.com/SmartALB/nostr-agent-bridge/blob/f2a7428e9c4705b7a42b0c188d4188aeed65f922/README.md) indica que sus pruebas automatizadas todavía no cubren el transporte con relays reales.

### Nostr for Home Assistant hace seguimiento de la actividad de perfiles públicos {#mroxso-ha-nostr}

Nostr for Home Assistant lleva la actividad de perfiles públicos de Nostr a los paneles y automatizaciones de Home Assistant. La [versión 0.1.1](https://github.com/mroxso/ha-nostr/tree/v0.1.1), publicada el 28 de noviembre tras la v0.1.0 inicial, se instala como repositorio personalizado de HACS. Cada perfil público que se añade se convierte en un dispositivo con sensores para publicaciones, respuestas, me gusta, republicaciones y zaps. El README de la v0.1.1 indica que los [recibos de zap](/es/topics/nip-57/) se cuentan sin verificarlos contra el servicio LNURL del destinatario, por lo que los totales pueden incluir recibos falsos.

### gittr-git-bridge da a los repositorios de Nostr un remoto de Git {#arbadacarbayk-gittr-git-bridge}

gittr-git-bridge da a los repositorios anunciados en Nostr un remoto de Git accesible por SSH o HTTPS, para que los desarrolladores puedan usar herramientas de Git que ya conocen. El puente almacena repositorios bare en disco. Los anuncios de repositorio y los events de estado de [NIP-34](/es/topics/nip-34/) permiten a los clientes de Nostr encontrar cada repositorio y seguir sus actualizaciones. El [código fuente del puente y su documentación](https://github.com/arbadacarbaYK/gittr-git-bridge/commit/87098da2d86eeba69c9fd03137943603677101b0) se publicaron en GitHub el 29 de noviembre.

### Mostromancer genera la configuración de un nodo de Mostro {#mostrop2p-mostromancer}

Mostromancer es un asistente web que genera una configuración para ejecutar un nodo en Mostro, el mercado basado en Nostr. Publicado en el [repositorio de código fuente](https://github.com/MostroP2P/mostromancer/tree/ac20b7b10cb12ee3806cfcf3e8e122c940b14b22) el 25 de noviembre, produce un script de shell o una configuración cloud-init. Los operadores pueden reutilizar un nodo LND existente o generar un despliegue que incluya LND junto a Mostro. La configuración recomendada genera la clave de Nostr del nodo en el propio servidor.

### Golazo sigue los objetivos de financiación de Mostro a partir de informes firmados en relays {#mostrop2p-golazo}

Golazo es un tablero de progreso que compara las estadísticas mensuales de Mostro con sus objetivos publicados de financiación del desarrollo. El tablero inicial, fusionado el 27 de noviembre en la [pull request #1](https://github.com/MostroP2P/golazo/pull/1), es un frontend estático que obtiene de Nostr las estadísticas ya existentes de Bestiario. Comprueba el firmante esperado y las firmas, compara el hash del payload con el índice firmado y, después, mide las cifras mensuales frente a los objetivos. Los meses incompletos siguen siendo provisionales hasta que llegan los datos de cierre.

## Trabajo en el protocolo y las especificaciones

### Marmot vincula la clave de un dispositivo recién enlazado a su hoja MLS {#marmot-device-linking}

Una fusión en la especificación de Marmot del 25 de noviembre vincula la clave de firma de tags de un nuevo dispositivo al Add de MLS que lo incorpora. Gracias a ese vínculo, una eliminación posterior puede identificar la hoja de dispositivo correcta. [Vinculación de claves de dispositivo](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot muestra qué bloquea el enlace de dispositivos en los grupos {#marmot-device-link-blockers}

Una fusión del 30 de noviembre muestra a todos los miembros el motivo, a nivel de grupo, por el que la activación está bloqueada. Los administradores pueden ver qué cuentas siguen bloqueándola, y el inventario de enlaces `kind 477` incluye los chats cerrados. [Inventario de enlaces y avisos de elegibilidad](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot da a los clientes de los administradores una regla de activación automática {#marmot-device-auto-activation}

Una segunda fusión del 30 de noviembre establece que el cliente de un administrador active los dispositivos de cuenta (account-devices) una vez que todas las hojas del grupo anuncien compatibilidad. El cliente espera un intervalo aleatorio y vuelve a comprobar la elegibilidad antes de activarlos. [Regla de activación automática](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42 aclara cuándo los relays envían desafíos de autenticación {#nip-42-authentication-timing}

Una [actualización de NIP-42](https://github.com/nostr-protocol/nips/pull/2563) del 2 de diciembre establece que los relays que anuncian `auth_required: true` deben enviar un desafío `AUTH` inmediatamente después de la conexión. Los clientes deberían esperar a recibirlo antes de enviar solicitudes o events. Los relays que [exigen autenticación](/es/topics/nip-42/) solo para algunas solicitudes o escrituras pueden seguir enviando el desafío bajo demanda.

### Una propuesta para NIP-5A permite la compresión tras verificar el blob {#nip-5a-gateway-compression}

Un gateway de nsite podría negociar compresión HTTP después de comprobar un blob de Blossom. El hash firmado de la ruta seguiría identificando los bytes originales, mientras que la longitud de la respuesta reflejaría los datos codificados. [Enmienda sobre compresión en gateways](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-51 añade conjuntos de silenciamiento que se pueden compartir {#nip-51-shareable-mute-sets}

Una [actualización de NIP-51](https://github.com/nostr-protocol/nips/pull/2564) del 2 de diciembre añade [conjuntos de silenciamiento](/es/topics/nip-51/) direccionables `kind 30029` para pubkeys, hashtags, palabras e hilos. Una lista reemplazable `kind 10026` contiene tags `a` que apuntan a los conjuntos que el usuario aplica junto con sus silenciamientos personales. Los curadores pueden cambiar lo que ven los suscriptores editando un conjunto. NIP-51 pide a los curadores que describan qué oculta el conjunto y cómo se eligen sus entradas. [Amethyst](#vitorpamplona-amethyst) usa estos dos kinds para listas de palabras en su rama de desarrollo.

### NIP-D5 propone pruebas DNSSEC para direcciones de pago BIP 353 {#nip-d5-dnssec-proofs}

La propuesta NIP-D5 define events de kind 9364 que incorporan registros firmados con DNSSEC como datos RFC 9102. De este modo, los lectores, incluidos los clientes de navegador, podrían verificar a partir de la cadena guardada una vinculación histórica entre una dirección BIP 353 y una oferta BOLT12, siempre dentro de su periodo de validez. El autor publicó un zap de demostración usando el [event de kind 9736](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd) de la propuesta y un [event de prueba firmado](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h). Ambas firmas de Nostr se verificaron correctamente, aunque las pruebas DNSSEC y de pago no se comprobaron. El [formato del event DNSSEC](https://github.com/nostr-protocol/nips/pull/2560) sigue abierto.

### NIP-5E propone agregación SELECT del lado del relay {#nip-5e-select}

Una propuesta abierta, NIP-5E, añade una solicitud SELECT que pide a los relays agregar datos sobre events mediante expresiones JMESPath. Los clientes pueden solicitar muestras de evidencia, que les ayudan a comparar o combinar resultados de varios relays y pueden delatar muestras falsificadas. Según la [pull request #2557](https://github.com/nostr-protocol/nips/pull/2557), las muestras no ofrecen ninguna prueba de exhaustividad cuando un relay omite events.

### Marmot esboza kinds de mensaje para agentes en los chats {#marmot-agent-items}

Una fusión del 28 de noviembre introdujo `kind 1201` para llamadas a herramientas, aprobaciones y otros elementos tipados de los agentes, además de `kind 1202` para respuestas y controles. Los mensajes conversacionales ordinarios de los agentes siguen siendo `kind 9`. [Formatos de mensajes de agentes](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot adopta la función de chat con agentes {#marmot-agent-adoption}

Una segunda fusión del 28 de noviembre incorporó la función a la especificación de Marmot. Compass #50 cubrió la implementación en MDK. La especificación deja la autorización en manos del cliente o del runtime y considera meramente informativos los permisos de los agentes que se muestran. [Adopción del chat con agentes](https://github.com/marmot-protocol/marmot/pull/525)

## NIP a fondo: canales públicos y mensajes de chat

Tanto los canales de [NIP-28](/es/topics/nip-28/) como los mensajes de chat de [NIP-C7](/es/topics/nip-c7/) transportan chat, pero con kinds y tags diferentes. Una consulta `kind 9` no encuentra ninguna transcripción de NIP-28, porque los mensajes de canal son `kind 42` y localizan su sala mediante un tag `e`. [Especificación de NIP-C7](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### Canales públicos de NIP-28 {#nip-28}

Christopher David añadió NIP-28 en septiembre de 2022 para dar a las salas de chat públicas un formato definido. Este borrador opcional lleva ahora una etiqueta que lo marca como no recomendado y remite a los implementadores a NIP-29. [Commit de Christopher David que añadió NIP-28](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

Un event `kind 40` crea un canal con metadatos JSON. Su ID de event sirve también como ID del canal. `kind 41` actualiza esos metadatos y debería provenir de la misma clave. Un mensaje `kind 42` apunta al `kind 40` en un tag `e` marcado como `root`, y una respuesta añade un tag `reply` `e` para el mensaje padre, además de un tag `p` para su autor. [Kinds de event de NIP-28](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Filtrar por `kind 42` y por el ID del canal en `#e` acota la consulta del historial. Los relay hints sugieren dónde buscar. Los mensajes con referencias raíz malformadas no pueden ubicarse con confianza. `kind 43` y `kind 44` ocultan un mensaje o silencian a un usuario del lado del cliente, se vuelven públicos una vez difundidos y no conllevan ningún requisito de aplicación por parte del relay. [Relay hints y moderación en NIP-28](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

El mensaje kind 42 del 1 de diciembre es texto plano público. Su único tag `e` apunta al `kind 40` que comienza por `79fd1c61`, con un relay hint vacío y el marcador `root`, y ese mensaje padre se verificó por separado. Los dos mensajes de ejemplo mencionados aquí se recuperaron de nos.lol, y en cada uno el `id` coincide con el hash SHA-256 de su serialización NIP-01, con un `sig` válido según BIP-340 para su `pubkey`. La firma vincula el contenido y los tags a la clave firmante. `created_at` es la hora de creación declarada, en segundos Unix. [Validación de events en NIP-01](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

```json
{
  "kind": 42,
  "id": "31e6b09db7952c193d994f4b92ec410ed275347bfa12486956784d2ff677f8b0",
  "pubkey": "480f0f56b94f11d2d3923272760ab6a3e840f7a9e20edbb8edb0296f177f6c69",
  "created_at": 1796129546,
  "tags": [
    [
      "e",
      "79fd1c61d1785466c23a9eaf1a553fc22d60488f54c2b37dff2ce5a3cc3ae681",
      "",
      "root"
    ]
  ],
  "content": "なんか話そう",
  "sig": "4362c9aff09e186db16662f4d99ec1b13986f921cf0bf17a0af0de912f8703f8b1d1829bd0bd40e358b30d072c0ac4f20ac24a3302740fa28d644bbdbf3f3393"
}
```

### Mensajes de chat de NIP-C7 {#nip-c7}

Hodlbod separó el chat de NIP-29 en NIP-C7 en noviembre de 2024. Una vista de chat obtiene `kind 9` como su flujo de mensajes. Un tag `q` puede citar un mensaje padre con su ID, un relay hint opcional y la clave de su autor. [Commit que separa el chat en NIP-C7](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

Un tag `q` no contiene ninguna dirección de sala ni puede demostrar que el mensaje padre exista, por lo que los clientes deberían validar cualquier padre obtenido y mostrar una alternativa clara cuando la referencia esté malformada. NIP-29 sitúa `kind 9` en un grupo mediante un tag `h`, el relay anfitrión y su política de grupo. NIP-C7 por sí solo no establece ninguna dirección de sala ni ningún acceso de lectura. [Grupos basados en relays de NIP-29](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

La respuesta kind 9 del 27 de noviembre contesta una pregunta sobre las notificaciones de Anagram en Android. Su tag `a` apunta a una definición de comunidad NIP-72 (`34550:`), una convención de cliente para `kind 9`. Su tag `q` apunta a un mensaje padre `kind 9` que comienza por `2f4dd904`, con el relay hint `wss://relay.nostr.com/` y la clave del autor del padre. Tanto la respuesta como el mensaje padre se recuperaron de nos.lol y se verificaron, y ambos son texto plano público. [Comunidades moderadas de NIP-72](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

```json
{
  "kind": 9,
  "id": "926cd71470c07546144bd325018106fda982fbe6b54b186b5227b73fa0801714",
  "pubkey": "29e764dceac9a27cef83c2e13b72c6e1b000de2c47a5fce77e54611491595a36",
  "created_at": 1795786742,
  "tags": [
    [
      "a",
      "34550:c1fc7771f5fa418fd3ac49221a18f19b42ccb7a663da8f04cbbf6c08c80d20b1:c609a674-94c2-4af3-a810-ffbbdd7ac4cb"
    ],
    [
      "q",
      "2f4dd904b3d1dfe759374e64b33c6487b2d33c933a7c1163b1f2168cbb1e1608",
      "wss://relay.nostr.com/",
      "6c273d00ba7e5246147bb6028667d8f6c348ccb759fa0918e795aea6d47e1fe5"
    ]
  ],
  "content": "yes,\nif you have relays added to Settings -> Notifications\nIf there is no relay selected then there will be no forgrond service",
  "sig": "d45b175f12c8018442e250f3f69ef352ec3ac67742bd30c813e3b08d83503a72ac719b19427aed5f64573baa879074cc9d012015ede1bdce3366a6c8e16950e7"
}
```

### Cómo funcionan juntos {#public-channels-and-chat-messages}

Un cliente que admita ambos lee los marcadores `root` `e` en `kind 42` y las citas `q` en `kind 9`. Modificar un kind o un tag cambia el ID e invalida la firma, por lo que una vista combinada debería conservar cada event tal como se firmó, junto con su origen. [Especificación de NIP-28 fijada](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md) y [especificación de NIP-C7 fijada](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### Implementaciones

Smirk v0.3.3 lee salas NIP-28 y envía respuestas, una función que procede de un [commit del 28 de noviembre](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc) y que se incluyó en la [versión v0.3.3](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3). Flotilla 1.16.0 publica `kind 9` con contexto `h` y citas `q` en su [código de publicación](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142). El código de Grimoire, en un commit del 27 de noviembre, muestra un puntero `q` como cita anidada solo cuando el mensaje padre es a su vez `kind 9`. [Renderizador de mensajes de chat de Grimoire](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
