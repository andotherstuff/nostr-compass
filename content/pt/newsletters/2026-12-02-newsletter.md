---
title: "Nostr Compass #51"
date: 2026-12-02
publishDate: 2026-12-02
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-02-newsletter.md
translationDate: 2026-12-02
---

**Nesta semana:** O [Satori Desktop](#letdown2491-satori-desktop) sincroniza cada rascunho como um event criptografado próprio. O [GRAIN](#0ceanslim-grain) dá a cada filtro de uma requisição de relay com vários filtros o seu próprio limite. O [White Noise](#marmot-protocol-mdk) adiciona assinatura remota à sua CLI e ao seu daemon.

## Principais destaques

### O Satori Desktop 0.15.0 sincroniza rascunhos como events NIP-37 criptografados {#letdown2491-satori-desktop}

O Satori Desktop 0.15.0, lançado em 29 de novembro, sincroniza rascunhos como events [NIP-37](/pt/topics/nip-37/) criptografados individuais. Ele mantém as duas versões após edições simultâneas e abre em modo somente leitura os rascunhos que não consegue editar com segurança. Se uma conta tiver uma lista de relays privados `kind 10013`, o Satori envia os rascunhos apenas para esses relays. A versão também substitui um caminho de salvamento com o compositor vazio que podia apagar rascunhos antes de eles serem carregados. [Versão do Satori Desktop](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.15.0)

### O GRAIN 0.8.4 dá a cada filtro de REQ o seu próprio limite {#0ceanslim-grain}

A versão 0.8.4 do GRAIN, de 30 de novembro, aplica um [NIP-01](/pt/topics/nip-01/) `limit` separado a cada filtro de um `REQ` com vários filtros, até `max_limit`, o que corrige o limite de busca compartilhado da 0.8.3, que deixava os filtros seguintes sem resultados. Quando um event substituível ou endereçável já foi suplantado, o relay agora responde `OK` `false` com um motivo `duplicate:`, e os events excluídos continuam bloqueados. O GRAIN também agrupa em lotes as escritas nas conexões e indexa as inscrições ativas por autor, kind e tag ([versão 0.8.4 do GRAIN](https://github.com/0ceanSlim/grain/releases/tag/v0.8.4)).

### O Bitchat adiciona DMs NIP-17 e corrige o repasse pela rede mesh {#permissionlesstech-bitchat}

O [Bitchat 2.1.0](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.0) para plataformas Apple, lançado em 30 de novembro, envia mensagens diretas padrão [NIP-17](/pt/topics/nip-17/) e mantém cópias para o próprio remetente, destinadas aos dispositivos vinculados. A [versão 2.1.1](https://github.com/permissionlesstech/bitchat/releases/tag/v2.1.1) veio em 1º de dezembro com correções para o repasse de DMs do Bluetooth Low Energy para o Nostr e para a distribuição entre relays (fan-out). Uma [correção no código-fonte](https://github.com/permissionlesstech/bitchat/pull/2149) de 2 de dezembro recorre aos servidores [Blossom](/pt/topics/blossom/) padrão, que aceitam os uploads criptografados rejeitados pelo servidor do Primal. Um servidor personalizado configurado continua sendo usado com exclusividade.

### O Rust Nostr Dev Kit lança quatro correções de segurança {#nostrdevkit-nostr}

O Rust Nostr Dev Kit publicou crates corrigidos em 28 de novembro, e os aplicativos que atualizarem recebem quatro correções de segurança. O `nostr` 0.45.8 torna mais rigorosa a validação de nome e domínio do NIP-05 ([aviso de segurança sobre a validação do NIP-05](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-53fv-7574-cr4w)), e o `nostr-sdk` 0.45.7 impõe o controle de acesso do NIP-42 para DMs com gift wrap em seu relay embutido ([aviso de segurança sobre o acesso ao relay embutido](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-fhcf-2mvp-h7w4)). O `nostr-connect` 0.45.4 vincula as respostas NIP-46 ao assinador pareado ([aviso de segurança sobre a vinculação de respostas NIP-46](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-p75g-5jp7-w3wj)). Depois da versão 0.45.2, abordada na Compass #50, o `nostr-browser-signer-proxy` 0.45.3 corrige o tratamento de tokens e adiciona validação de host e de origem ([aviso de segurança sobre o proxy do assinador de navegador](https://github.com/nostrdevkit/nostr/security/advisories/GHSA-3wv7-w4w3-vc96)).

### A CLI e o daemon do White Noise adicionam assinatura remota NIP-46 {#marmot-protocol-mdk}

O [lançamento estável do código-fonte do MDK 0.20.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.20.0), em 1º de dezembro, adiciona contas remotas [NIP-46](/pt/topics/nip-46/) ao cliente de linha de comando `wn` e ao daemon `wnd` ([implementação mesclada](https://github.com/marmot-protocol/mdk/pull/3816)). O `wn` pode usar um assinador remoto aprovado sem importar a chave privada do usuário, e o `wnd` retoma de forma independente cada conta remota persistida após uma reinicialização. Os XCFrameworks para Apple agora incluem fatias de biblioteca estática. Apps para Apple que atualizarem o [MarmotKit](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.20.0) precisam do wrapper Swift e do arquivo de privacidade correspondentes para manter a declaração de privacidade do SDK em seus builds.

## Lançamentos com tag

### O Nostream 3.17 publica uma lista de membros NIP-43 opcional {#cameri-nostream}

O Nostream 3.17.0, lançado em 28 de novembro, adiciona uma lista de membros [NIP-43](/pt/topics/nip-43/) opcional (opt-in). O event `kind 13534` assinado é atualizado após adesões, saídas e pedidos de desaparecimento (vanish) aceitos, com até 10.000 registros. A tag de proteção do [NIP-70](/pt/topics/nip-70/) restringe o envio, e os leitores podem ver as chaves listadas. A versão 3.17.1 preserva o estado de admissão e de desaparecimento quando uma fatura de renovação é criada. [Implementação da lista de membros](https://github.com/cameri/nostream/pull/1199), [versão 3.17.1](https://github.com/cameri/nostream/releases/tag/nostream%403.17.1)

### A pré-versão 7.0.0-pre6 do Amber agrupa por app as aprovações no desktop {#greenart7c3-amber}

O Amber, um assinador para Android e desktop, publicou a pré-versão 7.0.0-pre6 em 27 de novembro. Esta é a primeira build publicada com a [correção da inscrição compartilhada por relay](/en/newsletters/2026-11-25-newsletter/#greenart7c3-amber). No desktop, as solicitações de aprovação agora chegam em lotes agrupados por app e por método, e os usuários podem decidir solicitação por solicitação ou para uma seção inteira. O comando `amber switch-relays` salva os relays retornados pelo assinador no perfil da CLI pareada. A pré-versão também corrige reconexões excessivas e clientes Tor que continuavam ativos no Android e no desktop. [Notas da pré-versão do Amber](https://github.com/greenart7c3/Amber/releases/tag/v7.0.0-pre6)

### O Fire Wisp 1.3.7 reenvia requisições NIP-46 após a reconexão {#mptfire-wisp}

O Fire Wisp, um fork do Wisp para Android, lançou a versão 1.3.7 em 1º de dezembro. Após uma reconexão, ele reenvia as requisições [NIP-46](/pt/topics/nip-46/) que estavam em andamento e corrige condições de corrida nas inscrições. Ele também ajusta os timeouts proporcionalmente para o Tor e mostra as falhas do assinador no fluxo do app. As prévias de links agora vêm desativadas por padrão nos feeds e nas DMs, e os usuários que as ativarem no modo Tor contam com uma busca adaptada ao Tor. O fallback automático para um servidor [Blossom](/pt/topics/blossom/) público foi removido, então os uploads mostram os erros do servidor configurado, conforme as [notas da versão 1.3.7 do Fire Wisp](https://github.com/mptfire/wisp/releases/tag/v1.3.7).

### O Sidecar 1.19.4 responde a notas abertas em abas do navegador {#dmnyc-sidecar}

A extensão de navegador do Sidecar adicionou à aba Perfil listas de silenciamentos públicos e privados na [versão 1.19.3](https://github.com/dmnyc/sidecar/releases/tag/v1.19.3), em 30 de novembro. A [versão 1.19.4](https://github.com/dmnyc/sidecar/releases/tag/v1.19.4), lançada em 2 de dezembro, consegue responder a uma nota aberta em uma aba de cliente web, com as tags root e reply do [NIP-10](/pt/topics/nip-10/) já preenchidas. Os compositores trocam de conta sem perder o texto já escrito, e **Check my note** mostra quais relays de escrita têm a nota publicada. As referências a events enviadas podem incluir dicas de relay e a pubkey do autor de destino.

### O Flotilla 1.16.0 amplia o feed social {#coracle-social-flotilla}

O Flotilla é um cliente para espaços e chat do Nostr, e a versão 1.16.0 foi lançada em 26 de novembro. Seu feed social agora pode mostrar posts que as contas que você segue curtiram, repostaram ou para os quais enviaram zaps. As páginas de perfil agora incluem os posts de um usuário feitos em espaços, e links de notas podem abrir a thread completa. O histórico das salas não é mais descartado em páginas curtas, conforme as [notas da versão 1.16.0 do Flotilla](https://github.com/coracle-social/flotilla/releases/tag/1.16.0).

### Citrine 3.3.5 reduz a atividade em segundo plano no Android {#greenart7c3-citrine}

O Citrine, um relay pessoal para Android, lançou a versão 3.3.5 em 27 de novembro. Ela aumenta o intervalo do keepalive do WebSocket de 5 para 60 segundos. O cliente Tor embutido deixa de pré-construir circuitos ociosos, usa menos padding e é encerrado junto com o relay. A versão também agrupa os logs em lotes e agenda manutenções com menos frequência. [Notas de versão do Citrine 3.3.5](https://github.com/greenart7c3/Citrine/releases/tag/v3.3.5)

### nsite Gateway 3.8.0 mantém estatísticas e snapshots do diretório entre reinicializações {#hzrd149-nsite-gateway}

O nsite Gateway 3.8.0, lançado em 27 de novembro, armazena estatísticas de sites e de autores em SQLite, separadamente do cache descartável de relays. Ele também salva o último snapshot do diretório para que as páginas de diretório possam carregar durante a sincronização com os relays após uma reinicialização. O endpoint `/health` agora informa contagens, e `STATS_PATH` define onde os dados persistentes são armazenados. Se você fizer downgrade após a migração, o histórico dos contadores recomeça do zero, segundo as [notas de versão do nsite Gateway 3.8.0](https://github.com/hzrd149/nsite-gateway/releases/tag/v3.8.0).

### O adaptador TypeScript do Hashtree lê um arquivo assinado de events junto com os relays {#mmalmi-hashtree}

O [Hashtree 0.5.3](https://github.com/mmalmi/hashtree/releases/tag/v0.5.3), lançado em 30 de novembro, agrupa em lotes as leituras do Blossom e as publicações de refs no seu helper de remote do Git, recorrendo a requisições individuais em servidores Blossom padrão. A [versão 0.5.57](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.57) do runtime TypeScript, de 2 de dezembro, permite que consultas e subscriptions públicas leiam o arquivo de events assinado padrão do Hashtree junto com os relays, usando filtros comuns do Nostr. A [0.5.58](https://github.com/mmalmi/hashtree/releases/tag/hashtree-ts-runtime-v0.5.58) consegue concluir a busca pela raiz assinada do índice desse arquivo sem esperar pelo relay mais lento.

### White Noise para desktop adiciona timer padrão de mensagens temporárias e reenvio de mensagens {#marmot-protocol-whitenoise-linux}

A versão de 27 de novembro do White Noise para desktop Linux permite que os usuários definam um timer padrão de mensagens temporárias para novos chats e tentem reenviar mensagens que falharam. As respostas podem citar enquetes e figurinhas. O build estável de 26 de novembro adicionou notas e fotos de contatos conhecidas localmente, além de detalhes dos relays de cada conversa. Esses builds se aplicam ao app desktop para Linux, distribuído separadamente dos clientes móveis, conforme listado na [versão v2026.11.27-build.2](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.27-build.2) e na [versão v2026.11.26-build.1](https://github.com/marmot-protocol/whitenoise-linux/releases/tag/v2026.11.26-build.1).

### Nostr Navigator 0.48.7 oferece um painel protótipo do White Noise Companion {#imattau-ncc-browser}

O Nostr Navigator 0.48.7, lançado em 29 de novembro, adiciona um protótipo instalável de chat Marmot por meio da extensão White Noise Companion. A versão 0.44.4 transferia a conversa para o app White Noise, que é separado. O mantenedor registrou um convite de grupo e uma troca de mensagens com citação com o White Noise Android em um emulador isolado. Instale-o em Configurações, na seção Extensões. O pareamento entre vários dispositivos e a sincronização de roster e de histórico continuam fora do protótipo. [Versão desktop](https://github.com/imattau/ncc-browser/releases/tag/v0.48.7), [teste no emulador](https://github.com/imattau/ncc-browser/commit/e198f015cfd2cf44863b5bb132880b0b67ab87cb), [limitações restantes](https://github.com/imattau/ncc-browser/blob/c017dee2a8df9d0aa5860c119e9af0d4d1c48c14/extensions/white-noise-prototype/ISSUE_LOG.md)

### qntx Marmot 0.6.0 move seu runtime WebAssembly para um worker do navegador {#qntx-marmot}

A versão 0.6.0 da biblioteca Marmot da qntx, lançada em 30 de novembro, tira o runtime WebAssembly da thread de UI e o move para um worker do navegador, além de adicionar moderação de grupos tipada. A versão anterior, 0.5.0, já havia começado a passar anexos para o runtime como dados binários. [Versão da biblioteca](https://github.com/qntx/marmot/releases/tag/v0.6.0), [implementação do worker do navegador](https://github.com/qntx/marmot/pull/72)

### Quartz leva payloads do signer já preparados até a aprovação {#vitorpamplona-quartz}

O Quartz 2.32.0, a biblioteca Kotlin lançada em 28 de novembro, estende seu cliente Git NIP-34 para alvos multiplataforma ([versão Quartz v2.32.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.32.0)). Na 2.33.0, lançada em 30 de novembro, uma requisição NIP-55 no Android cujo payload grande já esteja preparado pode levar essa referência da requisição em segundo plano até a aprovação interativa com um signer compatível. Assim, o signer dispensa uma nova transferência dos mesmos dados ([versão Quartz v2.33.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.33.0), [pull request do repasse de payload ao signer](https://github.com/vitorpamplona/quartz/pull/172)).

### Applesauce delimita a autenticação de relays por sincronização {#hzrd149-applesauce}

O toolkit TypeScript Applesauce publicou versões no npm em 30 de novembro. O `applesauce-relay` 7.2.0 mantém as identidades de autenticação de relay já aceitas entre operações, dá a cada sincronização seu próprio orçamento de autenticação e adiciona um `receiveFilter` separado para relays protegidos. O `applesauce-extra` 7.4.1 preserva os seletores de quem faz a chamada ao buscar o histórico de gift-wrap e de DMs legadas. Essas mudanças foram pensadas para evitar desafios de identidade desnecessários e manter events não relacionados fora do histórico buscado ([commit do escopo de autenticação de relay](https://github.com/hzrd149/applesauce/commit/6e05b76daa2c795f5638b6cc435caee7e25145bb), [applesauce-relay 7.2.0 no npm](https://registry.npmjs.org/applesauce-relay/7.2.0)).

### Pollerama adiciona xadrez com resultados assinados {#formstr-hq-nostr-polls}

O Pollerama 2.5.0, lançado em 29 de novembro, adiciona xadrez jogado localmente ou via Nostr, com resultados assinados e ratings Elo calculados pelo cliente. Um verificador pode reproduzir o tabuleiro a partir de um único resultado assinado para confirmar um xeque-mate ou um empate determinado pelas regras, e desistências e empates combinados exigem assinaturas de ambos os jogadores. Links de convite privados podem carregar uma chave que criptografa os lances, e publicar um resultado válido para o rating revela essa chave para que outras pessoas possam reproduzir a partida ([versão Pollerama v2.5.0](https://github.com/formstr-hq/nostr-polls/releases/tag/v2.5.0)).

### Satori Android 1.4.0 verifica pagamentos e limita o carregamento automático de mídia {#letdown2491-satori-android}

O [Satori Android 1.4.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.4.0), lançado em 2 de dezembro, torna Follows o feed padrão e remove o For You. O cliente bloqueia imagens e pré-visualizações vindas de endereços da rede local e via HTTP simples, e espera um toque antes de carregar imagens em DMs. Ele verifica as faturas antes de pagar e verifica reposts e recibos de zap antes de exibi-los. O modo anônimo esconde dos relays a chave pública da conta, inclusive em requisições enfileiradas.

### KithMoot desktop diagnostica salas salvas que não aparecem {#forgesworn-kithmoot}

As versões desktop do KithMoot de 2 de dezembro trouxeram ajuda para salas salvas que não aparecem. A [0.1.204](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.204) adiciona **Run diagnostics**, e a [0.1.205](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.205) permite que o diagnóstico verifique a conta conectada e os bookmarks de salas salvas a partir de uma tela de Chats vazia. Depois que o acesso à conta ou ao signer é restaurado, **Retry room sync** traz de volta as salas recuperadas. A [0.1.206](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.206) carrega as salas salvas quando um relay retorna registros de bookmark vazios, o que antes provocava um erro enganoso de descriptografia no signer.

### Self-Sown 1.1.0 agrupa o login com Nostr no Android {#shopstr-eng-self-sown}

[A versão 1.1.0 do Self-Sown para Android](https://github.com/shopstr-eng/self-sown/releases/tag/mobile-v1.1.0) oferece aos vendedores opções separadas para e-mail, Google, Apple e Nostr. Quem escolhe Nostr pode importar uma chave, conectar um signer remoto ou criar uma nova chave de vendedor. O [código-fonte da versão](https://github.com/shopstr-eng/self-sown/commit/6171de130cbbd4beb58d25dce0bfe4fe0499c44b) também adiciona uma transferência OAuth para dispositivos móveis. A versão de 2 de dezembro disponibiliza no GitHub um APK assinado e um app bundle.

### My Signet 0.33.0 melhora a recuperação do signer remoto {#forgesworn-signet-app}

O [My Signet 0.33.0](https://github.com/forgesworn/signet-app/releases/tag/v0.33.0), lançado em 2 de dezembro, abre links e QR codes do [Nostr Connect](/pt/topics/nip-46/) vindos de outros apps. As [notas de versão assinadas no Zapstore](https://zapstore.dev/apps/app.mysignet) dizem que o app consegue parear novamente com um signer Heartwood que não reconhece mais o celular e ainda preserva a mesma identidade e os dados locais. Agora o app também explica por que um código de pareamento foi recusado.

### ZephCore-BitChat conecta o MeshCore a celulares próximos com Bitchat {#jooray-zephcore-bitchat}

O [ZephCore-BitChat v0.9](https://github.com/jooray/zephcore-bitchat/releases/tag/v0.9-zephcore-bitchat), lançado em 26 de novembro, é o primeiro firmware público de uma ponte baseada em Zephyr que permite que celulares próximos com Bitchat troquem mensagens do canal público #mesh com o MeshCore. Um dispositivo companion do MeshCore se conecta por USB ou UART, e os celulares se conectam por Bluetooth Low Energy. Uma delimitação opcional por região restringe onde a ponte retransmite essas mensagens. O mantenedor relata verificação de ponta a ponta em um dispositivo Heltec com a CLI e o app Android. Os demais alvos passaram por verificações de build e por testes no host.

### nostr-status-lastfm adiciona o ListenBrainz como fonte de "tocando agora" {#mattn-nostr-status-lastfm}

O [nostr-status-lastfm v0.0.23](https://github.com/mattn/nostr-status-lastfm/releases/tag/v0.0.23), lançado em 27 de novembro, adiciona o [ListenBrainz](https://github.com/mattn/nostr-status-lastfm/commit/e9311abc1c84930b70a8794061b3c86078b2ee26) como mais uma fonte de "tocando agora", ao lado do Last.fm. A pequena ferramenta auto-hospedada publica a faixa atual do player como um [event de status kind 30315](/pt/topics/nip-38/) do Nostr, que pode alimentar um painel ou a exibição de status de um perfil. A versão traz builds para Linux, macOS e Windows.

## Em desenvolvimento

### few.chat permite que pares reenviem alterações de grupo MLS ausentes {#941design-few-chat}

O few.chat é um cliente Marmot para navegador. O código-fonte de 30 de novembro, ainda sem uma versão publicada, permite que os pares enviem, por um relay configurado em comum, as alterações de grupo MLS originais e assinadas quando o histórico normal do relay não as contém. O par que atende guarda até cinco transições e precisa do estado inicial do solicitante. Novos perfis de grupo exigem clientes compatíveis, entrar em um grupo com o novo perfil torna inseguro fazer downgrade e grupos existentes mantêm seus perfis anteriores, conforme registrado no [commit de recuperação](https://github.com/941design/few.chat/commit/2952639623ece0ea057ff152a81da94edb4a0ab2) e no [changelog do projeto](https://github.com/941design/few.chat/blob/7cc6dbd2b0146cc26b3e9dc697c6431b94563907/CHANGELOG.md).

### BitPolito Hub adiciona presença no escritório e pedidos de campainha via Marmot {#giancpl-bitpolito-app}

Em 26 de novembro, o código-fonte do BitPolito Hub passou a incluir o MarmotKit no app nativo Android de coordenação de equipes, com presença compartilhada no escritório e pedidos de campainha. Um membro que está no escritório confirma o recebimento do pedido, e depois quem está chegando confirma a entrada. A prévia para navegador simula esse fluxo. O comportamento em segundo plano e o dos relays em dispositivos Android reais ainda aguardavam um piloto, e o trabalho ainda não tem tag, segundo o [commit do MarmotKit](https://github.com/giancpl/bitpolito-app/commit/804c934725cc1b29cdc85622ae02de3e8713c700) e o [README do projeto](https://github.com/giancpl/bitpolito-app/blob/137a9cf85ed5/README.md).

### NostrAuction adiciona um aviso de último bloco para leilões por altura de bloco {#thebutterzone-nostrauction}

O NostrAuction publicou seu primeiro anúncio público de repositório assinado NIP-34 em 25 de novembro. Uma atualização do código-fonte de 28 de novembro adiciona um som opcional que toca quando falta um bloco para um leilão por altura de bloco, desde que a página esteja em primeiro plano. O visualizador web acompanha respostas kind 1 e kind 1111 a notas e lê as alturas de bloco de um WebSocket do Mempool. O projeto não tem versão com tag e o cliente não verifica assinaturas de forma independente, segundo o [commit do aviso](https://github.com/TheButterZone/NostrAuction/commit/6080b0469d57a8e4463a2e4879a7ed91d2e855ba) e o [anúncio de repositório assinado](https://njump.me/nevent1qqsq63l9sh3q7s7jglmdvrchzp5cmhe562ndz2aegf7etsstj9hvr3gpz3mhxue69uhhyetvv9ujumn8d96zuer9wcpzqtshhpkkjtyhnw6m0skah8msuqh8dw7rtzh6jkkxsy6sg7a7zrsz3rgmrr).

### Amethyst adiciona uma caixa de entrada Git e silenciamento compartilhado de palavras {#vitorpamplona-amethyst}

O painel Git do Amethyst abre na [caixa de entrada "Needs you"](https://github.com/vitorpamplona/amethyst/commit/63e2110e6649beabb0503b5536f7e6e2b8753d4c). A caixa de entrada destaca itens abertos que não são rascunhos e que envolvem quem está visualizando, caso outra pessoa tenha agido depois da última ação dessa pessoa. Agir sobre o item o marca como lido.

O recurso [Hidden Words Lists](https://github.com/vitorpamplona/amethyst/pull/4942) permite que usuários publiquem listas de palavras e se inscrevam nelas. As palavras das listas inscritas ocultam os posts correspondentes. O Amethyst criptografa as inscrições de cada usuário com NIP-44. As duas mudanças estão no código-fonte do Amethyst e ainda aguardam uma versão do app.

### Alby Hub rejeita solicitações de carteira expiradas {#getalby-hub}

Duas mudanças no Alby Hub foram mescladas em 1º de dezembro e estão disponíveis apenas no código-fonte. O hub rejeita solicitações NIP-47 com timestamps expirados antes de armazená-las ou executá-las, o que cobre o caso de uma solicitação de pagamento que um relay entrega com atraso ([pull request de expiração de solicitações](https://github.com/getAlby/hub/pull/2755)). Criar, liquidar e cancelar hold invoices também passam a ser permissões de conexão de carteira separadas da criação comum de invoices ([pull request de permissões de hold invoice](https://github.com/getAlby/hub/pull/2760)).

### diVine restaura as inscrições do signer remoto após reconexões {#divinevideo-divine-mobile}

Em 1º de dezembro, o diVine [corrigiu as reconexões em dispositivos móveis](https://github.com/divinevideo/divine-mobile/pull/11711) para que o app restaure a inscrição do signer [NIP-46](/pt/topics/nip-46/) e reenvie as solicitações perdidas depois de se atualizar. Um [tratamento de erros](https://github.com/divinevideo/divine-mobile/pull/11709) separado agora informa uma recusa de criptografia antes que a solicitação expire.

Um [merge de 2 de dezembro](https://github.com/divinevideo/divine-mobile/pull/11732) faz a tela de uma série considerar apenas os próprios episódios ao exibir a contagem, listar os vídeos e reproduzi-los em sequência.

### Shopstr coloca na fila events que nenhum relay aceita {#shopstr-eng-shopstr}

Uma [correção mesclada em 1º de dezembro](https://github.com/shopstr-eng/shopstr/pull/753) no marketplace para navegador do Shopstr conta quantos relays aceitam um event enviado. Antes, um relay inacessível podia contar como entrega. Publicações normais, novas tentativas e mensagens gift-wrapped mantêm o event ou o colocam na fila quando nenhum relay o aceita. Uma nova tentativa bem-sucedida o remove da fila. Colocar o event na fila depois de zero entregas pode fazer um signer de extensão ou bunker pedir mais uma assinatura.

## Novos projetos

### Pinosu sincroniza inscrições em feeds RSS e favoritos via Nostr {#pinosu}

O Pinosu, um leitor de RSS e Atom para Android com favoritos, chegou à versão estável 1.0 em 29 de novembro, e a versão 1.2 saiu logo depois, em 30 de novembro. As inscrições em feeds são sincronizadas como events NIP-78 kind 30078, e os favoritos, como events kind 39701. Os feeds em si continuam sendo RSS e Atom. O Pinosu usa um signer Android NIP-55. [Versão 1.0 do Pinosu](https://github.com/Omochice/Pinosu/releases/tag/v1.0.0), [versão assinada pelo desenvolvedor](https://njump.me/d183e5192fa8be804d3a9207831d0a1a10bf9cefc2ccc2f98d940d120376f3f7)

### Hagakure traz grupos Marmot em beta para o Android {#hagakure}

Em 28 de novembro, o Hagakure publicou seu primeiro snapshot público do código-fonte, sob licença MIT, e sua primeira versão para Android na Zapstore, a 0.2.4. Os grupos seguros estão em beta. O código usa um fork da implementação Marmot em Kotlin, entende o componente de dispositivos da conta (account-devices) do White Noise e verifica provas de identidade da conta. O desenvolvedor relata ter restaurado o tratamento de convites do White Noise, mas uma compatibilidade mais ampla não tem confirmação independente, segundo a [listagem na Zapstore](https://zapstore.dev/apps/dev.hagakure.app), a [versão assinada pelo desenvolvedor](https://njump.me/nevent1qqsyxkf2urw84u09epptzx9yypmzs8kfmq0c432wwumjk2cv0r2gcrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsd03kszje59q2m52wy3u6yne8squ7lsn626kq2u9e48qzp564mdwqt7jwa8) e o [snapshot do código-fonte](https://gitworkshop.dev/npub16lrdq99ng2q4hg5ufre5f8j0qpealp8544vq4ctn2wqyrf4tk6uqn8mfeq/relay.ngit.dev/hagakure/tree/d72c2f4edb3e3eb8f45b9ccf0467c1a042c21286).

### nostter deck traz feeds em várias colunas para a web e o desktop {#snowcait-nostter-deck}

O nostter deck 1.0.0, lançado em 30 de novembro, é um novo projeto irmão do cliente nostter, construído em torno de feeds personalizáveis em várias colunas. Os pacotes para desktop incluem um atualizador. Eles abrangem Windows x64, Macs com Apple Silicon, Macs Intel e Linux x64 baseado em Debian. [Lançamento do nostter deck 1.0.0](https://github.com/SnowCait/nostter-deck/releases/tag/v1.0.0)

### Boris salva links e publica destaques a partir do macOS {#flyingisawol-boris}

O Boris é um app para macOS em Apple Silicon que serve para salvar links da web e publicar destaques e favoritos. Sua primeira versão, a 0.1.0, chegou em 27 de novembro, e a 0.1.1 adicionou assinatura remota em 1º de dezembro. O Keychain do macOS guarda o pareamento. O signer mantém a chave privada e descriptografa os favoritos privados. Uma extensão de navegador opcional salva links, conforme listado na [versão v0.1.1](https://github.com/flyingisawol/Boris/releases/tag/v0.1.1) e na [versão v0.1.0](https://github.com/flyingisawol/Boris/releases/tag/v0.1.0).

### Noscat usa grupos Marmot para gerenciar uma malha privada de dispositivos {#letdown2491-noscat}

As versões 0.8.0 e 0.8.1 do Noscat foram lançadas em 29 de novembro. Grupos MLS do Marmot coordenam a participação em uma malha privada de dispositivos, enquanto o tráfego em si passa por caminhos FIPS e QUIC separados. A versão 0.8.0 consegue readmitir um dispositivo que fica atrasado demais ou que perde um fork do grupo. Ela usa a NIP-77 para se atualizar em relays compatíveis. A versão 0.8.1 corrige as primeiras conexões retransmitidas e exige que os dois lados atualizem, segundo a [versão v0.8.0](https://github.com/Letdown2491/noscat/releases/tag/v0.8.0) e a [versão v0.8.1](https://github.com/Letdown2491/noscat/releases/tag/v0.8.1).

### Pregonero espelha ordens do Mostro em canais do Telegram {#mostrop2p-pregonero}

O Pregonero 0.1.0, lançado em 30 de novembro, espelha ordens públicas peer-to-peer do Mostro em canais do Telegram. Ele lê os events das ordens nos relays e vincula cada post ao cliente web do Mostro. O Pregonero remove os posts de ordens aceitas, canceladas ou expiradas. A cada cinco minutos, ele verifica o estado dos relays e mantém os posts existentes caso todos os relays estejam inacessíveis, conforme descrito na [versão v0.1.0](https://github.com/MostroP2P/pregonero/releases/tag/v0.1.0).

### Nmail Scheduler DVM anuncia um serviço de agendamento {#nogringo-scheduler-dvm}

O Scheduler DVM do Nmail publicou seu código-fonte em 28 de novembro e um anúncio de serviço NIP-89 assinado em 30 de novembro, sem nenhuma versão com tag. Um cliente envia um event já assinado dentro de um job criptografado de kind 5905, com um timestamp futuro e os relays de destino, e o serviço coloca a publicação na fila sem que o cliente precise permanecer online. O README fixado documenta atualizações de status via kind 7000 e cancelamento via kind 5. A entrega agendada ainda não foi testada ([README fixado do Scheduler DVM](https://github.com/nogringo/scheduler-dvm/blob/77a129c3b6f5c007766ad36f1fccd8d5ba3f6e85/README.md), [anúncio assinado do handler](https://njump.me/ab4d2611ba350a49e81f550a6afc1340e1b30195d4b4611f552852d0ffc53131)).

### Plebeian Signer lança uma extensão de navegador reescrita {#plebeianapp-plebeian-signer-v3}

O [Plebeian Signer reescrito](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.5.1) disponibilizou builds para Chrome e Firefox no GitHub em 2 de dezembro. Sua [documentação do código-fonte](https://github.com/PlebeianApp/plebeian-signer-v3/blob/v1.5.1/README.md) descreve um cofre protegido por frase-senha para várias identidades Nostr, aprovações de assinatura por site e alertas para pedidos e leilões do Plebeian. As chaves e os fundos em Cashu da extensão original permanecem nessa extensão. Os mantenedores informam que sua implementação de secp256k1 não passou por nenhuma auditoria independente.

### Payrelay mede o uso do relay e patrocina quem os membros seguem {#giszmo-payrelay}

O [Payrelay](https://github.com/Giszmo/payrelay/blob/2e3978278fa94f06c6e10f8bb63ee954b2b754e4/README.md) é um novo relay baseado no Khatru, cujo código-fonte apareceu em 27 de novembro. Membros pagantes abastecem um saldo, e parte de cada recarga vai para um fundo separado que cobre parte do uso do relay pelas contas que eles seguem. Leitores fora desses grupos podem ler enquanto o relay tiver capacidade sobrando. Respostas curtas lhes dão uma forma limitada de entrar em contato com um membro pagante. Uma [atualização do código-fonte de 2 de dezembro](https://github.com/Giszmo/payrelay/commit/2e3978278fa94f06c6e10f8bb63ee954b2b754e4) estima quanto tempo uma recarga vai durar com base no crescimento dos events armazenados à medida que o membro continua postando.

### Nostr Business Card transforma um perfil público em um atalho na tela inicial {#dmcarrington-nostr-business-card}

O Nostr Business Card publicou seu código-fonte em 2 de dezembro e tem um [web app público](https://nostr-business-card.vercel.app/). Um npub colado ou um signer fornece a chave pública do cartão, e a página busca os campos do perfil em relays públicos. Cada cartão tem seu próprio link e seu próprio ícone na tela inicial. O QR code do cartão abre o perfil no Primal. O [código-fonte](https://github.com/dmcarrington/nostr-business-card/blob/2f24a9c80ea861c568104aa0047dd4d655d36f63/README.md) documenta o suporte a signers de navegador, ao Amber e a signers remotos.

### nostr-agent-bridge conecta DMs NIP-17 a um assistente local {#smartalb-nostr-agent-bridge}

O nostr-agent-bridge publicou três versões alfa em 2 de dezembro, sendo a mais recente a [v0.3.0-alpha](https://github.com/SmartALB/nostr-agent-bridge/releases/tag/v0.3.0-alpha). A ponte abre conexões de saída para os relays, de modo que o proprietário possa conversar, a partir de um cliente [NIP-17](/pt/topics/nip-17/), com um assistente de linha de comando rodando localmente. Ela registra as mensagens já processadas para evitar tratar uma mesma DM duas vezes quando vários relays a entregam. O [README do projeto](https://github.com/SmartALB/nostr-agent-bridge/blob/f2a7428e9c4705b7a42b0c188d4188aeed65f922/README.md) informa que os testes automatizados ainda não cobrem o transporte por relays reais.

### Nostr for Home Assistant acompanha a atividade de perfis públicos {#mroxso-ha-nostr}

O Nostr for Home Assistant leva a atividade de perfis públicos do Nostr para os painéis e automações do Home Assistant. A [versão 0.1.1](https://github.com/mroxso/ha-nostr/tree/v0.1.1), lançada em 28 de novembro, depois da v0.1.0 inicial, é instalada como um repositório personalizado do HACS. Cada perfil público adicionado vira um dispositivo com sensores para posts, respostas, curtidas, reposts e zaps. O README da v0.1.1 diz que os [recibos de zap](/pt/topics/nip-57/) são contabilizados sem verificação junto ao serviço LNURL do destinatário, portanto os totais podem incluir recibos falsos.

### gittr-git-bridge dá aos repositórios do Nostr um remote Git {#arbadacarbayk-gittr-git-bridge}

O gittr-git-bridge oferece aos repositórios anunciados no Nostr um remote Git acessível por SSH ou HTTPS, para que os desenvolvedores possam usar as ferramentas Git que já conhecem. A ponte armazena repositórios bare em disco. Os anúncios de repositório e os events de estado do [NIP-34](/pt/topics/nip-34/) permitem que clientes Nostr encontrem cada repositório e acompanhem suas atualizações. O [código-fonte da ponte e sua documentação](https://github.com/arbadacarbaYK/gittr-git-bridge/commit/87098da2d86eeba69c9fd03137943603677101b0) foram publicados no GitHub em 29 de novembro.

### Mostromancer gera uma configuração de nó Mostro {#mostrop2p-mostromancer}

O Mostromancer é um assistente web que gera uma configuração para rodar um nó no Mostro, o mercado baseado em Nostr. Publicado no [repositório de código-fonte](https://github.com/MostroP2P/mostromancer/tree/ac20b7b10cb12ee3806cfcf3e8e122c940b14b22) em 25 de novembro, ele produz um script de shell ou uma configuração cloud-init. Os operadores podem reaproveitar um nó LND existente ou gerar uma implantação que inclui o LND junto com o Mostro. A configuração recomendada gera a chave Nostr do nó no próprio servidor.

### Golazo acompanha as metas de financiamento do Mostro a partir de relatórios assinados em relays {#mostrop2p-golazo}

O Golazo é um painel de progresso que acompanha as estatísticas mensais do Mostro em relação às metas de financiamento de desenvolvimento publicadas pelo projeto. O painel inicial, incorporado em 27 de novembro no [pull request #1](https://github.com/MostroP2P/golazo/pull/1), é um frontend estático que busca no Nostr estatísticas já existentes do Bestiario. Ele verifica o signatário esperado e as assinaturas, compara o hash do payload com o índice assinado e, então, mede os números mensais em relação às metas. Meses parciais permanecem provisórios até que cheguem os dados de fechamento.

## Trabalho em Protocolo e Especificações

### Marmot associa a chave de um dispositivo recém-vinculado à sua folha MLS {#marmot-device-linking}

Um merge na spec do Marmot em 25 de novembro associa a chave de assinatura de tags de um novo dispositivo ao Add do MLS que o introduz. Com essa associação, uma remoção posterior consegue identificar a folha de dispositivo correta. [Vinculação de chave de dispositivo](https://github.com/marmot-protocol/marmot/pull/521)

### Marmot expõe os bloqueios à vinculação de dispositivos no grupo {#marmot-device-link-blockers}

Um merge de 30 de novembro mostra a todos os membros o motivo, no nível do grupo, pelo qual a ativação está bloqueada. Os administradores podem ver quais contas ainda a bloqueiam, e o inventário de vínculos de `kind 477` passa a incluir chats encerrados. [Inventário de vínculos e avisos de elegibilidade](https://github.com/marmot-protocol/marmot/pull/527)

### Marmot dá aos clientes de administradores uma regra de ativação automática {#marmot-device-auto-activation}

Um segundo merge de 30 de novembro determina que o cliente de um administrador ative account-devices assim que todas as folhas do grupo anunciarem suporte. O cliente aguarda um intervalo aleatório e verifica novamente a elegibilidade antes da ativação. [Regra de ativação automática](https://github.com/marmot-protocol/marmot/pull/528)

### NIP-42 esclarece quando os relays enviam desafios de autenticação {#nip-42-authentication-timing}

Uma [atualização do NIP-42](https://github.com/nostr-protocol/nips/pull/2563) de 2 de dezembro determina que relays que anunciam `auth_required: true` devem enviar um desafio `AUTH` imediatamente após a conexão. Os clientes deveriam aguardá-lo antes de enviar requisições ou events. Relays que [exigem autenticação](/pt/topics/nip-42/) apenas para algumas requisições ou escritas ainda podem enviar o desafio sob demanda.

### Proposta do NIP-5A permite compressão após a verificação do blob {#nip-5a-gateway-compression}

Um gateway nsite poderia negociar compressão HTTP depois de verificar um blob do Blossom. O hash de caminho assinado continuaria identificando os bytes originais, enquanto o tamanho da resposta refletiria os dados codificados. [Emenda sobre compressão no gateway](https://github.com/nostr-protocol/nips/pull/2562)

### NIP-51 adiciona conjuntos de silenciamento compartilháveis {#nip-51-shareable-mute-sets}

Uma [atualização do NIP-51](https://github.com/nostr-protocol/nips/pull/2564) de 2 de dezembro adiciona [conjuntos de silenciamento](/pt/topics/nip-51/) endereçáveis `kind 30029` para pubkeys, hashtags, palavras e threads. Uma lista substituível `kind 10026` contém tags `a` que apontam para os conjuntos que o usuário aplica junto com seus silenciamentos pessoais. Os curadores podem alterar o que os assinantes veem editando um conjunto. O NIP-51 pede que os curadores descrevam o que o conjunto oculta e como as entradas são escolhidas. O [Amethyst](#vitorpamplona-amethyst) usa os dois kinds para listas de palavras em seu branch de desenvolvimento.

### NIP-D5 propõe provas DNSSEC para endereços de pagamento BIP 353 {#nip-d5-dnssec-proofs}

O NIP-D5 proposto define events de kind 9364 que incorporam registros assinados com DNSSEC como dados RFC 9102. Assim, leitores, incluindo clientes de navegador, poderiam verificar uma vinculação histórica entre um endereço BIP 353 e uma oferta BOLT12 a partir da cadeia salva, respeitado o período de validade dela. O autor publicou um zap de demonstração usando o [event de kind 9736](https://njump.me/nevent1qqstf5u0e2av5x4x0w40jqpuaxevjx2ztqvw9dncx4dwc4cqtsph8ugprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnvx0c5dd) da proposta e um [event de prova assinado](https://njump.me/nevent1qqs9phk3dc7faqw8ulfrah40629c4aa0653wqnds5p6s7ua82n5628cprpmhxue69uhkummnw3ezuumswfhhvmm0wd6zumnv3p7t5h). Ambas as assinaturas Nostr foram verificadas, mas as provas DNSSEC e de pagamento não foram testadas. O [formato de event DNSSEC](https://github.com/nostr-protocol/nips/pull/2560) continua em aberto.

### NIP-5E propõe agregação SELECT no lado do relay {#nip-5e-select}

Uma proposta aberta, o NIP-5E, adiciona uma requisição SELECT que pede aos relays que façam agregações sobre events usando expressões JMESPath. Os clientes podem solicitar amostras de evidência, que os ajudam a comparar ou combinar resultados de vários relays e podem expor amostras forjadas. As amostras não oferecem prova de completude quando um relay omite events, conforme o [pull request #2557](https://github.com/nostr-protocol/nips/pull/2557).

### Marmot rascunha kinds de mensagem para agentes em chats {#marmot-agent-items}

Um merge de 28 de novembro introduziu `kind 1201` para chamadas de ferramentas, aprovações e outros itens tipados de agentes, além de `kind 1202` para respostas e controles. A fala comum dos agentes continua sendo `kind 9`. [Formatos de mensagem de agentes](https://github.com/marmot-protocol/marmot/pull/524)

### Marmot adota o recurso de chat com agentes {#marmot-agent-adoption}

Um segundo merge em 28 de novembro incorporou o recurso à especificação do Marmot. O Compass #50 abordou a implementação no MDK. A spec deixa a autorização a cargo do cliente ou do runtime e trata como meramente informativos os direitos de agente exibidos. [Adoção do chat com agentes](https://github.com/marmot-protocol/marmot/pull/525)

## Mergulho em NIP: Canais Públicos e Mensagens de Chat

Os canais do [NIP-28](/pt/topics/nip-28/) e as mensagens de chat do [NIP-C7](/pt/topics/nip-c7/) transportam chat, mas com kinds e tags diferentes. Uma consulta `kind 9` deixa de fora todas as transcrições do NIP-28, porque as mensagens de canal são `kind 42` e encontram sua sala por meio de uma tag `e`. [Especificação do NIP-C7](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

### Canais públicos do NIP-28 {#nip-28}

Christopher David adicionou o NIP-28 em setembro de 2022 para dar às salas de chat públicas um formato definido. O rascunho opcional agora traz o rótulo de não recomendado e direciona os implementadores ao NIP-29. [Commit de Christopher David que adicionou o NIP-28](https://github.com/nostr-protocol/nips/commit/3423a6dfbc36c2039bb32a32e34186af875f820a)

Um event `kind 40` cria um canal com metadados JSON. O ID desse event também serve como ID do canal. `kind 41` atualiza esses metadados e deveria vir da mesma chave. Uma mensagem `kind 42` aponta para o `kind 40` em uma tag `e` marcada como `root`, e uma resposta acrescenta uma tag `reply` `e` para a mensagem pai, além de uma tag `p` para o autor dela. [Kinds de event da NIP-28](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

Filtrar por `kind 42` e pelo ID do canal em `#e` restringe a consulta ao histórico. As dicas de relay sugerem onde procurar. Mensagens com referências raiz malformadas não podem ser posicionadas com segurança. `kind 43` e `kind 44` ocultam uma mensagem ou silenciam um usuário no lado do cliente, tornam-se públicos depois de transmitidos e não impõem nenhuma exigência de aplicação por parte dos relays. [Dicas de relay e moderação na NIP-28](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md)

A mensagem kind 42 de 1º de dezembro é texto simples público. Sua única tag `e` aponta para o `kind 40` que começa com `79fd1c61`, com dica de relay em branco e o marcador `root`, e essa mensagem pai foi verificada separadamente. As duas mensagens de exemplo citadas aqui foram recuperadas do nos.lol, e o `id` de cada uma corresponde ao hash SHA-256 de sua serialização NIP-01, com um `sig` válido segundo o BIP-340 para o respectivo `pubkey`. A assinatura vincula o conteúdo e as tags à chave que assinou. `created_at` é o horário de criação declarado, em segundos Unix. [Validação de events na NIP-01](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/01.md)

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

### Mensagens de chat da NIP-C7 {#nip-c7}

Em novembro de 2024, Hodlbod separou o chat da NIP-29 e o transformou na NIP-C7. Uma visualização de chat busca `kind 9` como seu fluxo de mensagens. Uma tag `q` pode citar uma mensagem pai informando o ID dela, uma dica de relay opcional e a chave do autor. [Commit que separa o chat na NIP-C7](https://github.com/nostr-protocol/nips/commit/1e47fd75572704b84cf484ce52394fc7ea7d4067)

Uma tag `q` não contém endereço de sala nem prova que a mensagem pai existe. Por isso, os clientes deveriam validar toda mensagem pai que buscarem e exibir um fallback claro para referências malformadas. A NIP-29 associa `kind 9` a um grupo por meio de uma tag `h`, do relay que hospeda o grupo e da política de grupo desse relay. Sozinha, a NIP-C7 não define endereço de sala nem acesso de leitura. [Grupos baseados em relay da NIP-29](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/29.md)

A resposta kind 9 de 27 de novembro responde a uma pergunta sobre notificações do Anagram no Android. A tag `a` dela aponta para uma definição de comunidade da NIP-72 (`34550:`), uma convenção de cliente para `kind 9`. A tag `q` aponta para uma mensagem pai `kind 9` que começa com `2f4dd904`, com a dica de relay `wss://relay.nostr.com/` e a chave do autor da mensagem pai. Tanto a resposta quanto a mensagem pai foram recuperadas do nos.lol e verificadas, e as duas são texto simples público. [Comunidades moderadas da NIP-72](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/72.md)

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

### Como funcionam em conjunto {#public-channels-and-chat-messages}

Um cliente que suporta as duas lê os marcadores `root` `e` em `kind 42` e as citações `q` em `kind 9`. Alterar um kind ou uma tag muda o ID e invalida a assinatura, então uma visualização combinada deveria manter cada event exatamente como foi assinado, junto com a origem dele. [Especificação fixada da NIP-28](https://raw.githubusercontent.com/nostr-protocol/nips/bec0fc89e75645e77a06d145598246efca844457/28.md) e [especificação fixada da NIP-C7](https://github.com/nostr-protocol/nips/blob/bec0fc89e75645e77a06d145598246efca844457/C7.md)

#### Implementações

O Smirk v0.3.3 lê salas NIP-28 e envia respostas, um recurso que surgiu em um [commit de 28 de novembro](https://github.com/Such-Software/smirk-monorepo/commit/5b8ce09ffc) e foi lançado na [versão v0.3.3](https://github.com/Such-Software/smirk-monorepo/releases/tag/v0.3.3). O Flotilla 1.16.0 publica `kind 9` com contexto `h` e citações `q` em seu [código de publicação](https://github.com/coracle-social/flotilla/blob/dcebecda5edf24847698dfef6211cd019096b234/src/app/tools/publish.ts#L108-L142). No código do Grimoire, em um commit de 27 de novembro, um ponteiro `q` só é renderizado como citação aninhada quando a própria mensagem pai também é `kind 9`. [Renderizador de mensagens de chat do Grimoire](https://github.com/purrgrammer/grimoire/blob/66058c2960fafce10bc9cbaac44a482e95ebac47/src/components/nostr/kinds/ChatMessageRenderer.tsx#L15-L62)
