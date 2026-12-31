---
title: "Nostr Compass #55"
date: 2026-12-30
publishDate: 2026-12-30
draft: false
type: newsletters
translationOf: /en/newsletters/2026-12-30-newsletter.md
translationDate: 2026-12-30
---

**Nesta semana:** o [NAAN](#dergigi-naan) lançou seus primeiros pacotes Linux para capturar páginas, com opções de publicar recibos de captura assinados no Nostr e armazenar cópias no [Blossom](/pt/topics/blossom/). O [Accanto](#detlev-funke-accanto) oferece chat privado via relays Nostr escolhidos pelo usuário e descoberta por Bluetooth no Android. Já o [Polaroids](#polaroids) é um caderno de recortes web para compartilhar fotos em posts no Nostr e fazer upload pelo Blossom.

## Principais notícias

### NAAN {#dergigi-naan}

O NAAN estreou pacotes Linux x86-64 em 27 de dezembro ([v0.20.0-rc.1](https://github.com/dergigi/naan/releases/tag/v0.20.0-rc.1)), chegando à versão estável [v0.26.0](https://github.com/dergigi/naan/releases/tag/v0.26.0) com daemon e CLI de arquivamento, além de um painel local. Começando em modo apenas local, os nós armazenam páginas ou podem optar por publicar cópias no [Blossom](/pt/topics/blossom/) e recibos no Nostr (com chave de assinatura separada para o daemon e sem garantias de disponibilidade). Com a [personalização do nó](https://github.com/dergigi/naan/blob/v0.26.0/README.md#customize-your-node), os operadores escolhem relays e servidores Blossom enquanto revisam o escopo de arquivamento público. A política de solicitações autoriza o proprietário (sozinho ou com contas seguidas no Nostr) ou qualquer pessoa. No painel, a consulta NIP-05 mostra uma prévia da chave pública do proprietário e a fixa para que mudanças no domínio não possam alterar a política silenciosamente.

### Accanto {#detlev-funke-accanto}

O [Accanto v0.2.0.204](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.204) adiciona controles de envio em videochamadas WebRTC diretas (resolução e compressão) e modo picture-in-picture entre aplicativos no Android, mantendo o áudio ao dispensar a janela. Antes disso, a recepção em segundo plano no Android passou a [verificar outros relays](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.190) após desconexões, mesmo havendo um substituto online, e [foi ativada automaticamente uma vez](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.198) caso estivesse desabilitada, respeitando desativações posteriores. A [v0.2.0.182](https://github.com/detlev-funke/accanto/releases/tag/v0.2.0.182) encaminha o chat privado na web e no Android por relays Nostr escolhidos pelo usuário e adiciona [descoberta por proximidade via Bluetooth](https://github.com/detlev-funke/accanto/blob/v0.2.0.182/README.md#get-to-know-people-near-you) no Android. A [v0.1.0.113](https://github.com/detlev-funke/accanto/releases/tag/v0.1.0.113) lista um APK para Android com sincronização criptografada de contatos e grupos, ativada por escolha do usuário, entre dispositivos com a mesma chave de conta. Dados pessoais também são sincronizados. Outro dispositivo em execução fornece os dados não recebidos após longos períodos offline, enquanto a retenção solicitada de duas semanas depende do relay.

### Polaroids {#polaroids}

O caderno de recortes web [Polaroids](https://njump.me/1aa439727d4c39d2a3dfebec03ed19f3c592f247960b11bc11b6e16190f97c5e) publica posts de fotos kind 20 com uploads via [Blossom](/pt/topics/blossom/), além de álbuns. O compartilhamento opcional é voltado a seguidores mútuos e exige um assinador compatível.

## Lançamentos com tag

### Bookshelf {#decent-newsroom-bookshelf-app}

O código-fonte do pré-lançamento Android com tag [v0.3.0](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.3.0) do Bookshelf abrange [importação de EPUB](https://github.com/decent-newsroom/bookshelf-app/commit/84d7e0ef9f103dfc2d329d889ed3208239629f02) e [controles do leitor](https://github.com/decent-newsroom/bookshelf-app/commit/cd8acf52662bda977ea3f2d10873c22fe58ca247), listando apenas dois arquivos compactados de código-fonte. Artefatos Android confirmados e um [anúncio assinado](https://njump.me/nevent1qqswuqwfgftcmjjlm0fx3du9dc83cefal2njfd8qnjp3eufg6tgfl4gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkwknhs) referem-se à [v0.2.9](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.9), que melhora a abertura offline e a atualização de livros baseados em relays, mantém em cache livros abertos fora de My Books sob limites configuráveis de armazenamento e remove o teto de snapshots por livro. Antes disso, a [v0.2.7](https://github.com/decent-newsroom/bookshelf-app/releases/tag/v0.2.7) listou um APK e um AAB versionados que adicionam [rótulos pessoais de kind 1985](https://github.com/decent-newsroom/bookshelf-app/commit/22d03ac87d2484f4937e58ac9c4391063f5f9cfa) assinados e desativados por padrão, sincronizados entre clientes com a mesma chave separadamente dos metadados do publicador, além de [descoberta de estantes comunitárias](https://github.com/decent-newsroom/bookshelf-app/commit/4b19c175a294e74457bdaa9aa3428f4a868b367b) em diretórios baseados em relays com a opção de seguir dicas de relay de livros e capítulos. Mudanças posteriores na v0.2.8 e na v0.2.9 refinam a filtragem e a resolução de registros ausentes nos relays consultados inicialmente. Em separado, o código-fonte de web e servidor mesclado no [commit c7c84c7](https://github.com/decent-newsroom/newsroom/commit/c7c84c7600ddb05f5f009f6ef82fcd0392b2be03) e no [commit cae3961](https://github.com/decent-newsroom/newsroom/commit/cae3961b13169e4dbb07ad115dfd45069359f412) mantém os kinds suportados no estado local do Bookshelf e permite que o navegador busque novamente registros ausentes do leitor.

### Kinko-Desktop {#gitraijin-kinko-desktop}

O Kinko Desktop [v0.1.0](https://github.com/gitraijin/Kinko-Desktop/releases/tag/v0.1.0) é um complemento beta em linha de comando para o assinador Nostr Kinko no Linux e no macOS. Ele oferece suporte a regras por aplicativo e aprovações [NIP-46](/pt/topics/nip-46/) para assinatura remota. O lançamento inclui restauração de backup do Android.

### Alexandria {#humansinstitute-alexandria-android}

O Alexandria lançou seu aplicativo [Mac v0.2.0-build.18](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.18), assinado pelo próprio projeto e notarizado. [A build 19 adiciona snapshots privados de uso único de livros e estantes](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.19) para perfis seguidos selecionados. Esses snapshots também cobrem bibliotecas. O [DMG universal v0.2.0-build.20](https://github.com/humansinstitute/alexandria-mac/releases/tag/v0.2.0-build.20) publicado permite que publicadores revisem compartilhamentos privados por leitor e continua resolvendo perfis seguidos após lotes com falha, sem verificação independente da assinatura. [Assinado](https://njump.me/nevent1qqsq76lluvglyc6tfx0csmxu26prq3ejl0ce4yehp92ggv8kp36lr6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8ppyrr), o [lançamento v0.7.2](https://github.com/humansinstitute/alexandria-android/releases/tag/v0.7.2) para Android envia um EPUB privado de uso único a uma conta seguida no Nostr, buscando nomes de perfil conhecidos ou chaves públicas para confirmar o destinatário.

### Kyrn {#libro-society-kyrn-android}

O [Kyrn v1.2.0](https://github.com/LiBro-Society/kyrn-android/releases/tag/v1.2.0) traz APKs Android por arquitetura com proveniência, feeds Nostr classificados localmente, transporte de mensagens atualizado e roteamento via Tor opt-in. A interoperabilidade de extensões privadas e as alegações de anonimato continuam sem verificação.

### nokandro {#betonetojp-nokandro}

Na [v0.35.0](https://github.com/betonetojp/nokandro/releases/tag/v0.35.0) e na [v0.35.1](https://github.com/betonetojp/nokandro/releases/tag/v0.35.1), o navegador integrado com abas adiciona permissões de assinatura [NIP-07](/pt/topics/nip-07/) por site. O logout [NIP-46](/pt/topics/nip-46/) remove pareamentos salvos, enquanto o assinador valida solicitações recebidas e preserva permissões aprovadas anteriormente.

### Nostr Vault {#btcforplebs-nostr-vault}

O Nostr Vault [v3.5.3-linux](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-linux) e a versão Android [v3.5.3-b169](https://github.com/btcforplebs/nostr-vault/releases/tag/v3.5.3-b169) adicionam favoritos privados e atividade ao vivo da [rede de confiança](/pt/topics/web-of-trust/). No Linux, o cliente ignora relays lentos e exige um assinador remoto em janela integrada (chaves armazenadas no navegador precisam de migração manual). O desenvolvimento em `release/v3.5`, ainda não integrado a `master`, adiciona verificações opcionais em relays extras, [Never Connect antes da conexão](https://github.com/btcforplebs/nostr-vault/pull/4440) e [proteções para relays com escopo](https://github.com/btcforplebs/nostr-vault/pull/4493). Com uma [salvaguarda separada de restauração na web](https://github.com/btcforplebs/nostr-vault/pull/4498) mesclada ali, Recently Deleted mantém uma cópia salva, mas impede que a ação Un-delete na web seja assinada ou publicada para notas marcadas como enviadas anteriormente a relays selecionados, enquanto continua restaurando publicações comuns sem marcação (o marcador não consegue cobrir envios mais antigos feitos antes de existir). Na mesma branch, as versões web, Apple e Android [criam links para códigos de evento não incorporados](https://github.com/btcforplebs/nostr-vault/pull/4494) e recolhem subthreads com palavras silenciadas (ocultando autores silenciados). Correções para o Amber no Android, verificadas em emulador, exibem as permissões do assinador e mantêm [mensagens pendentes passíveis de nova tentativa](https://github.com/btcforplebs/nostr-vault/pull/4497), desbloqueando as mais antigas criptografadas em texto após recusas de descriptografia. O feed Groups para Apple e Android lê um relay escolhido por vez e envia publicações redigidas apenas para esse relay ([#4484](https://github.com/btcforplebs/nostr-vault/pull/4484), [#4485](https://github.com/btcforplebs/nostr-vault/pull/4485)). A rede mesh integrada [interrompe divulgações públicas de lista de relays](https://github.com/btcforplebs/nostr-vault/pull/4469) com anúncios desativados e nenhum peer configurado. O FIPS nativo abre sites .fips em portas diferentes da 80 ([#4462](https://github.com/btcforplebs/nostr-vault/pull/4462), [#4464](https://github.com/btcforplebs/nostr-vault/pull/4464), [#4465](https://github.com/btcforplebs/nostr-vault/pull/4465)). [Salvamentos de listas](https://github.com/btcforplebs/nostr-vault/pull/4513) tentam publicar em relays de índice fora do Never Connect (recusas por si sós não podem determinar o sucesso) e impedem a conclusão antecipada de buscas com cópias anteriores ao último salvamento local. Um backport permite que [publicações abertas em plataformas Apple sobrevivam ao reagrupamento de threads](https://github.com/btcforplebs/nostr-vault/pull/4514).

### Groundhog / nostrc {#chebizarro-nostrc}

O Groundhog [v0.15.0-alpha1](https://github.com/chebizarro/nostrc/releases/tag/groundhog-v0.15.0-alpha1) adiciona atividade opt-in de agente em DMs [NIP-17](/pt/topics/nip-17/) (raciocínio ao vivo em memória e histórico de grupos [Marmot](/pt/topics/marmot/)) e mantém o Grotto assinando mesmo após recusas de um único relay. A atualização quebra a compatibilidade de armazenamento com 0.14.x, por isso faça backup dos armazenamentos anteriores. No código-fonte, o Signet [salva permissões opt-in](https://github.com/chebizarro/nostrc/pull/74) apenas em segredos de pareamento de uso único, excluindo conexões posteriores. Em `master`, clientes NIP-46 pareados recebem sua [cota de cache de replay](https://github.com/chebizarro/nostrc/pull/79) configurada sem esgotar a de chamadores não pareados.

### swarmstr {#chebizarro-swarmstr}

A plataforma de agentes Metiq pode replicar seu grafo de memória para dispositivos pareados via Nostr, inclusive por meio de um assinador remoto, com pareamento e navegação em desktop no pré-lançamento não assinado exclusivo para Linux [v0.1.0-alpha.13](https://github.com/chebizarro/swarmstr/releases/tag/v0.1.0-alpha.13). O código-fonte com tag melhora a interoperabilidade com assinadores [NIP-46](/pt/topics/nip-46/) e adiciona um gateway vinculado a uma interface para o [FIPS](/pt/topics/fips/), um transporte de rede peer-to-peer ([diff do código-fonte](https://github.com/chebizarro/swarmstr/compare/v0.1.0-alpha.11...v0.1.0-alpha.13)). Esse gateway não foi verificado em pacotes.

### ngit {#danconwaydev-ngit-cli}

Verificações de autoria e de autorização de mantenedores na [v3.3.1](https://github.com/DanConwayDev/ngit-cli/releases/tag/v3.3.1) protegem a forma como o ngit reconhece propostas Git aplicadas, e assinadores remotos voltam a funcionar por meio de relays autenticados.

### Nevermore {#derekross-nevermore}

[Nevermore v1.0.23](https://github.com/derekross/nevermore/releases/tag/v1.0.23) adiciona ranqueamento TrustR sob a perspectiva do usuário para autores desconhecidos e fallback opcional via [NIP-85](/pt/topics/nip-85/). Atualizações canceláveis preservam a cobertura anterior. As versões [v1.0.24](https://github.com/derekross/nevermore/releases/tag/v1.0.24)–[v1.0.25](https://github.com/derekross/nevermore/releases/tag/v1.0.25) distinguem pontuações fracionárias das de 0–100 e rejeitam intervalos inválidos. Rankings salvos carregam na inicialização, antes de as listas de contatos retornarem. Commits na main posteriores à v1.0.25 adicionam uma [coluna pessoal de descoberta TrustR](https://github.com/derekross/nevermore/commit/76b03b7c03169593533f90ad4d89ff6e2239de38) para autores ainda não seguidos e [colunas para desktop/Android](https://github.com/derekross/nevermore/commit/385e66e99b20544d7185428bc7df284862ed44bc) que leem rankings publicados completos de pessoas ou notas assinados pelo TrustR. Cada ranking publicado se aplica somente à sua coluna, fornecendo as publicações dessas pessoas ou essas notas.

### Feather {#dergigi-feather-desktop}

Tanto o Feather Desktop [v0.172.0](https://github.com/dergigi/feather-desktop/releases/tag/v0.172.0) quanto a [versão assinada](https://njump.me/nevent1qqsdwl790k54jhjm49m6vulcrs4nfqfrg8lga8z9cvg226hgtfz7ahgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkdl47y2) do Feather Android exigem uma confirmação separada antes de pagar faturas Lightning de valor fixo dentro de notas por meio de uma carteira [Nostr Wallet Connect](/pt/topics/nip-47/) conectada. Ambos também permitem consultar resultados desconhecidos de pagamentos sem pagar novamente e revelar, uma por vez, respostas com suspeita de spam em threads e notificações.

### Sidecar {#dmnyc-sidecar}

As versões [v1.22.0](https://github.com/dmnyc/sidecar/releases/tag/v1.22.0) e [v1.22.2](https://github.com/dmnyc/sidecar/releases/tag/v1.22.2) do Sidecar trazem avisos e tags [NIP-36](/pt/topics/nip-36/) salvos em rascunhos nos relays da conta, com verificações [NIP-05](/pt/topics/nip-05/) sem redirecionamentos. A extensão mantém explícitas as aprovações de carteira e de recuperação e limita a assinatura de exclusões sem supervisão. O código não lançado em `main` ([#939](https://github.com/dmnyc/sidecar/pull/939), [#940](https://github.com/dmnyc/sidecar/pull/940), [#941](https://github.com/dmnyc/sidecar/pull/941), [#942](https://github.com/dmnyc/sidecar/pull/942)) adiciona rascunhos criptografados do Zap Cooking e reações com emoji a zappers identificáveis. Ele [alterna publicações resolvidas, incluindo links colados, entre resposta e citação](https://github.com/dmnyc/sidecar/commit/aeb38e1641b3b6660a7484a784d7b02c9acbbbda), exceto em respostas com uma citação colada à parte.

### NosTube {#flox1an-nostube}

A versão desktop [v0.0.11](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.11) combina pastas locais com áudio do Nostr. Sua sincronização de áudio via [Negentropy](/pt/topics/negentropy/) em relay local preserva a fila e a posição de reprodução. A [v0.0.12](https://github.com/flox1an/nostube-desktop/releases/tag/v0.0.12) exclui trechos apenas de prévia e trechos protegidos por paywall. O [nostube BETA](https://nostu.be) [0.0.7](https://njump.me/nevent1qqs9d0jpqm5tz9kc3rtsy35n070yvxymd56y6wqyal5l9atrd8l7xhcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkz7waez) assinado atualiza o [pacote nativo do Android](https://github.com/flox1an/nostube-android/commit/e4bfc3735734c2a0f0218706df0c8b0d57770555) com reprodução de transmissões no ponto ao vivo e indicadores de canal ao vivo. Também adiciona chat de relay com destaque para zaps. O código-fonte web [mesclado em dev](https://github.com/flox1an/nostube/commit/b3139ba49868ca163c6f8bcdfba069d6c1a6977a) e marcado com a tag Git [v0.2.115](https://github.com/flox1an/nostube/tree/v0.2.115) adiciona roteamento outbox [NIP-65](/pt/topics/nip-65/) sem versão publicada nem deploy verificado. Esse código-fonte inclui um rastreador de entrega de publicações e mídia incorporada no chat.

### Cambium {#forgesworn-cambium}

O Cambium é o aplicativo Android complementar do assinador de hardware Heartwood. A [v0.9.2](https://github.com/forgesworn/cambium/releases/tag/v0.9.2) envia solicitações simultaneamente pelos relays pareados e atualiza sua tela de aprovação para acompanhar a solicitação atual do site.

### Kithmoot {#forgesworn-kithmoot}

O Kithmoot desktop [v0.1.294](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.294) adiciona salas para outros três npubs sem links nem snapshots, e a [v0.1.295](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.295) adota por padrão uploads no [Blossom](/pt/topics/blossom/) da Soapbox. A configuração inicial do Wildbloom operado pelo proprietário chega na [v0.1.298](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.298). As versões [v0.1.304](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.304)–[v0.1.307](https://github.com/forgesworn/kithmoot/releases/tag/v0.1.307) atribuem relays padrão a salas mais antigas e toleram relays silenciosos em atualizações e limpezas. Chaves de proprietário renovam o acesso ao nó. No Android, a [v0.6.268](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.268) mantém as chaves de selo de salas de nó para que novas salas abram antes da renovação em segundo plano e repara chaves ausentes ao reabrir ou ao renovar credenciais. A [v0.6.269](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.269) aplica limite de taxa contra floods em relays de chat público e interrompe novas buscas de perfil ou anexos para contatos bloqueados. Arquivos já em cache continuam disponíveis. A [v0.6.270](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.270) leva o Blossom público como padrão ao Android e reutiliza o mesmo evento assinado para tentar novamente uma rotação de chaves não confirmada da sala ao alternar para entrada somente por aprovação enquanto a sala permanece aberta. Na [v0.6.273](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.273), a configuração de uploads em Wildbloom auto-hospedado chega ao Android com admissão por dispositivo, e a [v0.6.276](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.276) adiciona uma opção opt-in para solicitar a exclusão no armazenamento dos uploads do celular ao sair de uma sala ou removê-la. Novas tentativas de exclusão sobrevivem à reabertura, e mensagens em espera mantêm seus anexos ao sair. O armazenamento em modo de grupo passou apenas por testes unitários. A [v0.6.280](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.280) anuncia relays recém-adicionados à sala e confirma o anúncio apenas após o reconhecimento de um relay que a sala já usa. Também exibe o status dos relays específicos da sala e quais relays antigos não confirmaram. A [versão assinada para Android](https://njump.me/nevent1qqs240vjejahtyedse5t8aee5z7tzc79lsp6kx9t3yvccatt3ayc3rqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwxjgzv) [v0.6.282](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.282) tenta novamente desativar convites quando o guardião está online, em salas encerradas de proximidade e internet que mantêm registros. Salas removidas anteriormente não podem ser reparadas. Já a [v0.6.284](https://github.com/forgesworn/kithmoot-android/releases/tag/v0.6.284) permite que guardiões compartilhem códigos de proximidade junto com links, com entradas condicionadas ao Bluetooth e admissão de três minutos pelo anfitrião. Essa versão não foi testada de celular para celular. Em 30 de dezembro, o [PR #661](https://github.com/forgesworn/kithmoot-android/pull/661) foi mesclado ao código ainda não lançado de `main` no Android, recuperando a hospedagem de salas de proximidade caso o Bluetooth reinicie durante trocas de chaves, remoções de membros ou encerramentos de sala. O mantenedor relatou ter testado esses fluxos em dois celulares físicos com uma compilação assinada. Um membro precisa se conectar antes de o guardião sair para receber o encerramento, e nenhuma tag de produção v0.6.285 foi observada.

### Amber {#greenart7c3-amber}

Na versão [v7.3.0](https://github.com/greenart7c3/Amber/releases/tag/v7.3.0), o assinador Amber para Android define a aprovação manual como padrão na configuração inicial e identifica chamadores [NIP-55](/pt/topics/nip-55/) pelo certificado do APK. Ele prioriza regras por kind em relação à confiança ampla e permite aos usuários revogar a confiança total, enquanto solicitações bunker na fila expiram após dez minutos e também respeitam tags de expiração [NIP-40](/pt/topics/nip-40/). A versão desktop adiciona pacotes Flatpak em sandbox para Linux.

### Hushroom {#hivetalk-hushroom}

As versões [v0.1.5](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.5)–[v0.1.6](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.6) do Hushroom isolam identidades em armazenamentos criptografados sem exigir logout, além de adicionar busca [NIP-50](/pt/topics/nip-50/) configurável e verificações de entrada direta. O lançamento [v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.7) traz uma [versão alfa para Android](https://github.com/HiveTalk/hushroom/pull/62) arm64 assinada com sincronização em segundo plano e URIs QR do Amber com relays (chamadas de voz em dispositivo real não comprovadas). Já [ios-v0.1.7](https://github.com/HiveTalk/hushroom/releases/tag/ios-v0.1.7) atualiza seu IPA de prévia para iPhone com iOS 16+ para o [build 2](https://github.com/HiveTalk/hushroom/commit/8043074fb48b91f5740f29a3861bd2168f25e449) não assinado, listado no [feed do projeto](https://github.com/HiveTalk/hushroom/blob/8043074fb48b91f5740f29a3861bd2168f25e449/ios/source.json) para AltStore Classic ou SideStore, com uma correção de áudio em chamadas (verificado pelo mantenedor via instalação USB). A versão desktop [v0.1.8-rc.1](https://github.com/HiveTalk/hushroom/releases/tag/v0.1.8-rc.1) adiciona encaminhamento em grupo com anexos, não testado de ponta a ponta.

### Ambulando {#humansinstitute-ambulando-android}

O Ambulando [v0.9.215](https://github.com/humansinstitute/ambulando-android/releases/tag/v0.9.215) exige aprovação toda vez que um nsite instalado criptografa ou descriptografa dados com um par sob [NIP-44](/pt/topics/nip-44/), mantendo separadas as permissões de autocriptografia.

### Iris Market {#irislib-iris-market}

O Iris Market [v0.1.5-alpha.2](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.2) adiciona fluxos alfa de pedidos em etapas com papéis de escrow e entregador. Esses fluxos incluem estado sincronizado e anexos criptografados. Já a [v0.1.5-alpha.3](https://github.com/irislib/iris-market/releases/tag/v0.1.5-alpha.3) restaura a inicialização mesmo diante de anúncios ilegíveis e renderiza anúncios sem esperar por relays silenciosos.

### Nosnya {#kojira-nosnya}

As [versões para Android até 0.9.0](https://github.com/kojira/nosnya/releases/tag/android-v0.9.0) trazem threads, itens fixados, recibos de zap verificados e autenticação [NIP-42](/pt/topics/nip-42/) sem notificações push. Um [repositório F-Droid operado pelo mantenedor](https://kojira.github.io/nosnya-fdroid/) para Android 10+ em arm64 fornece um link e um código QR para adicionar o repositório junto com sua impressão digital, listando o patch 0.10.0 da grade de fotos como a versão mais recente. Para o UnifiedPush, o [PR #180 do servidor](https://github.com/kojira/nosnya/pull/180), mesclado, adiciona Web Push sem reassinar registros inalterados (disponibilidade em produção não verificada), enquanto o [PR #181 para Android](https://github.com/kojira/nosnya/pull/181), em aberto, propõe um receptor sem push do Google. Os testes relatados pelo autor cobrem apenas o ntfy em um emulador de Android 13. No iOS TestFlight 0.57.6(250) identificado pelo mantenedor, o código-fonte [remove posts em cache LRU](https://github.com/kojira/nosnya/pull/176) acima de 80% de 512 MiB até reduzir o uso para 60% e mantém os campos da conta ativa. A disponibilidade pública no TestFlight não foi verificada.

### lawalletio/lawallet-nwc {#lawalletio-lawallet-nwc}

A versão [v2.13.0](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.0) recusa por padrão relays NWC com endereços privados, reforça as origens de login configuradas, substitui tokens antigos de cartões pareados e recupera eventos perdidos de relays da carteira. O patch [v2.13.1](https://github.com/lawalletio/lawallet-nwc/releases/tag/v2.13.1) corrige a configuração na primeira execução e solicita confirmação para excluir a conta em carteiras com saldo ou ilegíveis.

### Noscat {#letdown2491-noscat}

O Noscat [v0.12.0](https://github.com/Letdown2491/noscat/releases/tag/v0.12.0) permite que pares atualizados visualizem ou controlem desktops Wayland e dispositivos Android por transporte ponto a ponto criptografado, fora de relays públicos, com permissões opt-in separadas. Pares atualizados também restringem nomes de serviço a dispositivos autorizados ([desktop](https://github.com/Letdown2491/noscat-desktop/releases/tag/v0.12.0), [Android](https://github.com/Letdown2491/noscat-android/releases/tag/v0.12.0)).

### Satori Android {#letdown2491-satori-android}

O Satori Android [v1.11.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.0) recolhe, assim que o app é reaberto, gorjetas públicas em Scruple eCash que chegaram enquanto ele estava fechado. A versão [v1.11.1](https://github.com/Letdown2491/satori-android/releases/tag/v1.11.1) corrige o crédito ao remetente original e impede que um mint sem resposta bloqueie os demais. Já a [v1.10.0](https://github.com/Letdown2491/satori-android/releases/tag/v1.10.0) remove metadados de localização e identificação de uploads compatíveis de imagens e MP4/MOV. Essa versão exige confirmações dos relays para mensagens privadas e coloca os relays de caixa de entrada em dia de forma independente.

### Satori Desktop {#letdown2491-satori-desktop}

A versão [v0.22.0](https://github.com/Letdown2491/satori-desktop/releases/tag/v0.22.0) do Satori Desktop adiciona gorjetas experimentais em Scruple eCash junto com Lightning, colocando-as na fila para coleta dos recebimentos quando o app é reaberto.

### lava89 {#lkjsxc-lava89}

As versões até [v0.4.283](https://github.com/lkjsxc/lava89/releases/tag/v0.4.283) trazem enquetes [NIP-88](/pt/topics/nip-88/) com totais e busca por tipo em relays e localmente, além de fallbacks para relays de ponteiro em citações e verificações de destinatário de zap antes de os posts carregarem. Em [v0.4.287](https://github.com/lkjsxc/lava89/releases/tag/v0.4.287), o editor [mantém anexos Blossom que falharam](https://github.com/lkjsxc/lava89/commit/1c684a517bd4a449187c1858e4f54388e5763c27) com erros agrupados e oferece nova tentativa ou um servidor alternativo viável quando a troca ajuda. No Android, a instalação ocorre lado a lado com o app antigo, com exportação e importação protegidas por senha. A versão desktop copia os dados anteriores na primeira inicialização, e o armazenamento do navegador persiste.

### lava89lib {#lkjsxc-lava89lib}

Páginas somente leitura podem usar [`lava89lib/read`](https://github.com/lkjsxc/lava89lib/pull/7) na versão [v0.6.0](https://github.com/lkjsxc/lava89lib/releases/tag/v0.6.0) para verificar cada evento sem publicar nem fazer login em relays. As notas de lançamento informam cerca de 314 kB em arquivos de inicialização compactados com gzip, contra 463 kB do ponto de entrada completo.

### ehagaki {#lokuyow-ehagaki}

O ehagaki [v1.38.0](https://github.com/Lokuyow/ehagaki/releases/tag/v1.38.0) recupera respostas de login ou assinatura retidas pelo relay ao reconectar. Depois, os pacotes npm [keytten](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten) e [keytten-core](https://github.com/Lokuyow/ehagaki/tree/afa2ac596a6bc4c030a532c78a46b66e8ba97a7b/packages/keytten-core) 0.6.0 renomeiam a opção de relay do assinador e expõem a capacidade de assinatura. Ambos adicionam erros estruturados. O código mesclado permite que o AnyZap incorporado [reutilize logins elegíveis](https://github.com/Lokuyow/ehagaki/pull/868) para solicitações de zap de kind 9734, com aprovação visível do Nosskey, além de [paginar contagens de reações](https://github.com/Lokuyow/ehagaki/pull/865) acima dos tetos por lote, dentro dos limites de relay e de tempo (histórico de publicações inalterado).

### NostrShot {#mariusschober-nostrshot}

O NostrShot [v2.0.0](https://github.com/mariusschober/NostrShot/releases/tag/v2.0.0) publica em todos os relays configurados com confirmações por relay. Também adiciona autenticação opcional do dispositivo antes de publicar e exige verificação antes de fazer backup das chaves.

### Marmot Agents {#marmot-protocol-marmot-agents}

O [lançamento v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/v0.2.0) adota o MDK 0.25, permite que proprietários filtrem o roteamento e a visibilidade de grupos e oferece suporte a arquivos do Codex e anexos citados. Também adiciona opções e lembretes do [OpenClaw v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/openclaw-v0.2.0) e restringe consultas entre chats no [Hermes v0.2.0](https://github.com/marmot-protocol/marmot-agents/releases/tag/hermes-v0.2.0) e no OpenClaw às DMs do proprietário. Alterações mescladas em `master` [criptografam o estado armazenado](https://github.com/marmot-protocol/marmot-agents/pull/664) e [incluem reações](https://github.com/marmot-protocol/marmot-agents/pull/580). Uma [proposta aberta de anexos para o Pi](https://github.com/marmot-protocol/marmot-agents/pull/679) permitiria que agentes Pi recebessem imagens compatíveis inline e abrissem anexos de chat disponibilizados separadamente, com apenas os arquivos daquele chat montados em modo somente leitura em cada contêiner.

### Marmot Protocol (mdk) {#marmot-protocol-mdk}

A versão estável [MDK v0.25.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.25.0) traz recuperação relay por relay e diagnósticos de alcançabilidade, exigindo coordenação nas [atualizações de bindings/binários e migrações de banco de dados](https://github.com/marmot-protocol/mdk/blob/v0.25.0/docs/integration/0.25.0.md). Em staging, a [v0.26.0-rc.2](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.2) amplia a [v0.26.0-rc.1](https://github.com/marmot-protocol/mdk/releases/tag/marmotkit-v0.26.0-rc.1) (histórico limitado com paradas por desconexão no [NIP-77](/pt/topics/nip-77/) e bloqueio de mídia antes do acesso à rede em convites não abertos) com inalcançabilidade por desconexão antes da requisição e exclusão unificada de KeyPackage, enquanto adia commits pausados ([PR #5141](https://github.com/marmot-protocol/mdk/pull/5141) com [PR #5238](https://github.com/marmot-protocol/mdk/pull/5238) e [PR #5239](https://github.com/marmot-protocol/mdk/pull/5239)). Também adiciona [recuperação de chegada tardia](https://github.com/marmot-protocol/mdk/pull/5251) (ignorando o histórico importado) e a [base para recuperação de dispositivos vinculados](https://github.com/marmot-protocol/mdk/pull/5282). A [configuração retomada com restrições](https://github.com/marmot-protocol/mdk/pull/5243) aplica as restrições atuais de relays da conta a consultas, reparos aprovados, novas tentativas automáticas da caixa de entrada e pré-visualização de destino, excluindo indexadores implícitos de rotas posteriores de bootstrap em cache. Mudanças ainda não lançadas em `master` após `rc.2` (com interface de cliente/White Noise e entrega de `rc.2` não verificadas) adicionam [reparo de grupo](https://github.com/marmot-protocol/mdk/pull/5294) por dispositivo confiável e uma [política de avatares](https://github.com/marmot-protocol/mdk/pull/5289) HTTPS padrão. Essa política abrange chats aceitos e perfis seguidos ou aprovações por toque em cache, restringindo os pendentes ou encerrados não seguidos, com as proteções de anexos criptografados e HTTPS intactas. Em `master`, o [PR #5298](https://github.com/marmot-protocol/mdk/pull/5298) e o [PR #5300](https://github.com/marmot-protocol/mdk/pull/5300) adicionam autorreparo delimitado, condicionado a consentimento e limite de taxa, a partir de um dispositivo vinculado saudável após o esgotamento do reparo comum de lacuna de época. UniFFI para Swift/Kotlin e a ABI em C expõem solicitações manuais e o status da recuperação. Os comandos de CLI fazem o mesmo e exigem um daemon `wnd` em execução. Um rascunho aberto de [proposta de recuperação de kind 479](https://github.com/marmot-protocol/marmot/pull/574), restrito a grupos de dispositivos vinculados, permitiria que um dispositivo irmão saudável autorizasse a recuperação de uma cópia estagnada, deixando a temporização e a interface a cargo dos implementadores, sem conformidade estabelecida.

### earthly {#moogmodular-earthly}

O Earthly [v0.2.3](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.3) adiciona filtros de taxonomia [NIP-32](/pt/topics/nip-32/) e um kind de evento Time Map definido pelo projeto para apresentações de mapa, enquanto a [v0.2.4](https://github.com/zeSchlausKwab/earthly/releases/tag/v0.2.4) melhora o enquadramento nativo de Story e Time Map e delimita as sobreposições a cada etapa.

### worms {#negr087-worms}

O Wormstr [v1.0.28](https://github.com/Negr087/worms/releases/tag/v1.0.28) adiciona dados opcionais de kind 30078 para sincronizar o progresso da campanha entre dispositivos e menciona todos os jogadores nos resultados publicados.

### iolite {#nogringo-iolite}

Os builds para Android e desktop até a [v0.2.0](https://github.com/nogringo/iolite/releases/tag/v0.2.0) separam as chaves de histórico [NIP-17](/pt/topics/nip-17/) e de rascunho e estado de leitura, oferecendo cartões de fatura e ecash, encaminhamento para assinador local e solicitações únicas de bunker. A [v0.3.0](https://github.com/nogringo/iolite/releases/tag/v0.3.0) traz [correções de sincronização e arquivos criptografados](https://github.com/nogringo/iolite/commit/fab149bc503195a1b2956889fddef97fc7b21876) e pesquisa chats conhecidos e perfis seguidos antes do Agate com endereços confirmados por domínio. Novos dispositivos restauram anexos criptografados de modo independente a partir de dois operadores (com verificações semanais de perda de dados), excluindo mensagens temporárias e solicitações não aceitas. Fora dos lançamentos empacotados, o build web 49 ([30 de dezembro, 11:18 UTC](https://github.com/nogringo/iolite/actions/runs/52735365082/job/163225750989)) [auto-hospeda o renderizador do Flutter e fontes de reserva](https://github.com/nogringo/iolite/commit/ab9ab357ddd701b9893587afc0ea17f929dcd237), reduzindo a dependência da CDN do Google em um cliente que lida com chaves. Também [renderiza referências públicas do Nostr em DMs como cartões](https://github.com/nogringo/iolite/commit/1e6678094ad04c9db9d2750d7dbc61de443ccb00) (sem busca automática em relays fornecidos pelo remetente e com consultas de nomes conhecidos somente em indexadores). Uma ação deliberada abre os cartões pelo aplicativo compatível ou pelo njump.

### NostrFace {#nostrface-nostrface}

O NostrFace [v0.7.0](https://github.com/nostrface/nostrface/releases/tag/v0.7.0) adiciona um [diretório](https://nostrface.co/spaces) e um caminho de publicação [NIP-5A](/pt/topics/nip-5a/) para espelhos estáticos de Hugging Face Spaces com ativos servidos pelo Blossom, além de um [registro NIP-5A assinado](https://njump.me/efb63894773078711ba6d258ff80930c78b3f63e42ceb62c7791652cc3c07038) para o Smol Training Playbook.

### Nostur {#nostur-com-nostur-ios-public}

O Nostur [1.37.0](https://github.com/nostur-com/nostur-ios-public/releases/tag/1.37.0) adiciona snapshots no dispositivo que mantêm localmente as publicações restritas e exigem ativação explícita para respostas privadas, além de colunas multitag com filtragem opcional por rede de confiança. Publicações exibidas novamente contam como não lidas em todos os dispositivos e contas, mesmo onde já foram lidas. O código ainda não lançado em `main` aguarda listas de seguidos antes de diversas ações de publicação, a menos que os relays consultados confirmem que nenhuma existe ([#99](https://github.com/nostur-com/nostur-ios-public/pull/99), [#97](https://github.com/nostur-com/nostur-ios-public/pull/97)). Quando a resolução anterior de dicas de relay falha, [2a421fd](https://github.com/nostur-com/nostur-ios-public/commit/2a421fdad01d468d34f1d229c9e336034ecf638f) usa estatísticas de conexão persistidas para excluir relays de escrita com erro, além dos locais ou autenticados. A seleção prioriza relays observados em funcionamento e pode omitir a dica.

### PhantomBot {#phantomyard-phantombot}

As versões [v1.1.563](https://github.com/phantomyard/phantombot/releases/tag/v1.1.563)–[v1.1.566](https://github.com/phantomyard/phantombot/releases/tag/v1.1.566) do PhantomBot migram o motor em TypeScript para Rust e importam o login e os chats do PhantomChat para desktop, mantendo o estado original a menos que a mesma chave seja verificada. O pré-lançamento [v1.1.572](https://github.com/phantomyard/phantombot/releases/tag/v1.1.572) para desktop e CLI permite que tarefas agendadas e loops deleguem por menções com @ e gerenciem integrantes da equipe nos grupos previstos baseados em Nostr, sob os limites existentes de repasse. Já o PhantomBot [v1.1.574](https://github.com/phantomyard/phantombot/releases/tag/v1.1.574) disponibiliza binários públicos por plataforma com presença de digitação em grupo baseada em relays, que indica execuções de agentes em andamento em segundo plano.

### Vector {#vectorprivacy-vector}

O Vector abre prévias beta públicas da reescrita na [v0.6.0-19](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-19), com busca de mensagens e Canais de Fórum. Compilações beta posteriores até a [v0.6.0-22](https://github.com/VectorPrivacy/Vector/releases/tag/v0.6.0-22) adicionam enquetes em fóruns e uma sobreposição para jogos. Essas compilações incluem ainda novas tentativas para assinadores lentos, preservando mensagens ilegíveis.

### cordn-kmp {#vitorpamplona-cordn-kmp}

Um alvo Wasm na [v1.9.0](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.9.0) permite que o aplicativo web do Amethyst use grupos do [Cordn](/pt/topics/cordn/). A versão [v1.8.1](https://github.com/vitorpamplona/cordn-kmp/releases/tag/v1.8.1) sincroniza o estado antes da selagem e adiciona um outbox ordenado por grupo. O lançamento negocia ainda digitação e presença com coordenadores compatíveis.

### Marmot KMP {#vitorpamplona-marmot-kmp}

A versão [v3.9.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.0) lê referências a figurinhas do White Noise, além de tratar retiradas em enquetes do MDK 0.24 e revisões de voto no mesmo segundo. Também alinha linhas de sistema e a classificação de chats diretos, enquanto a [v3.9.1](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.9.1) faz par com o Quartz 2.41.0. Antes disso, a [v3.8.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.8.0) expõe atualizações de outbox e retoma tarefas adiadas de grupos de dispositivos sem emitir KeyPackages repetidamente nem abandonar o histórico pendente.

### Quartz {#vitorpamplona-quartz}

As versões [v2.40.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.40.1)–[v2.43.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.0) adicionam políticas de caixa de entrada pessoal, privadas, de [NIP-17](/pt/topics/nip-17/) e de [Blossom](/pt/topics/blossom/) autenticado, além de assinatura [NIP-07](/pt/topics/nip-07/) em Kotlin/Wasm e proteção de servidor de relay [NIP-70](/pt/topics/nip-70/) com correções para replay e fechamento por inatividade. Na v2.42.0, a assinatura remota passou a [aguardar subscrições de resposta](https://github.com/vitorpamplona/quartz/pull/234), e na [v2.43.1](https://github.com/vitorpamplona/quartz/releases/tag/v2.43.1) o Quartz [preserva avisos antecipados de fim de eventos armazenados](https://github.com/vitorpamplona/quartz/pull/242) que chegam antes de o listener iniciar, evitando o atraso inicial de fallback. A tag [v2.44.0](https://github.com/vitorpamplona/quartz/releases/tag/v2.44.0) implementa os [kinds 33400–33402 do Catallax](https://github.com/vitorpamplona/quartz/pull/245) no Quartz para interoperabilidade com grantless.org, canvasstr.org e o cliente de referência. Esse suporte mantém campos externos ao lado de novas metas de financiamento coletivo e taxas de árbitro, com controle dos termos pelo patrocinador original e estados de função em cópias autorizadas de árbitro ou trabalhador.

### Ditto {#soapbox-pub-ditto}

O Ditto [v2.46.16](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.16) permite a inicialização a frio no Android sem um assinador funcional e publica tags de feed e menção em comentários de destaques. A versão [v2.46.17](https://gitlab.com/soapbox-pub/ditto/-/releases/v2.46.17) [pede confirmação uma vez por arquivo](https://github.com/soapbox-pub/ditto/commit/c4cf21179f4ba1f4edb01141b343d9433270de4b) entre servidores [Blossom](/pt/topics/blossom/) e melhora a mídia do Primal, adicionando pacotes iniciais de emojis e dicas de relay nos IDs de eventos copiados. O [código-fonte posterior à v2.46.17](https://gitlab.com/soapbox-pub/ditto/-/commit/b52ca3e9ce5417515158da3d72cf03424efb5256) (implantação não verificada) limpa carteiras Monero excluídas por meio de registros vazios de kind 30078 e da remoção do endereço no perfil, alertando que os relays podem reter cópias criptografadas.

### BLOCK 21 Launcher {#block-21-launcher}

[BLOCK 21 Launcher](https://gitworkshop.dev/npub1game7p6056vxdqc8vvtcs69fn9mytxye8u4yv4w44629pltmht5qv5956k/relay.ngit.dev/block21-launcher) 1.3.3 publica uma versão inicial para Linux e Windows com registros [NIP-82](/pt/topics/nip-82/) assinados e registros separados de distribuição de jogos ([1](https://njump.me/nevent1qqs0hpxnuxldt0rhmlpwayvyx6mw8cslfl73ad5qadp7dkhurr7grqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgw9e7vy), [2](https://njump.me/nevent1qqsxjr73qhzrtgy9xs0ldzcky45eccff6mz3ff7cqandvu7wj66rgqgpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgh6jhkq)). Antes da instalação ou atualização, o código-fonte verifica os hashes das partes.

### Fire Wisp {#mptfire-firewisp-web}

O código-fonte web do Fire Wisp em `main` adiciona [chats em grupo Marmot](https://github.com/mptfire/firewisp-web/commit/aa7cc41a60d74fee59fc7bfe4c50cab8275b21ad) (com histórico retido entre múltiplos membros e ponto de entrada do Cordn), além de [raids de eventos ao vivo e metas de zaps](https://github.com/mptfire/firewisp-web/commit/7a600d7f1471c961f02ca4eeadd66025d765a836) com correções no encadeamento de comentários em transmissões e esperas de NWC que ultrapassam os tempos limite de ACK dos relays. No Android, o [APK v1.3.18](https://github.com/mptfire/wisp/releases/tag/v1.3.18) publicado usa Fóruns para separar DMs e salas de chat de tópicos de fórum NIP-7D de kind 11 e respostas NIP-22 de kind 1111. O aplicativo oferece suporte à autenticação de relays e à publicação restrita em relays selecionáveis, sejam pré-carregados ou personalizados, além de documentar asserções de provedores NIP-85 com ativação opcional. [Versões até a v1.3.19](https://github.com/mptfire/wisp/releases/tag/v1.3.19) adicionam gorjetas opcionais em Scruple eCash e pacotes arcade com cache offline via [Blossom](/pt/topics/blossom/). Dar precedência a listas de seguidos mais recentes obtidas em relays de pares também evita gravações obsoletas de kind 3. Já a [v1.3.20](https://github.com/mptfire/wisp/releases/tag/v1.3.20) verifica gorjetas do Scruple offline, adiciona uma interface de notificação de gorjetas, reconhece reposts de kind 16 em feeds e perfis, mantém os feeds fora dos relays dedicados a DMs e respeita preferências de somente leitura.

### Lievik {#jooray-lievik}

O Lievik [android-v1.2.0](https://github.com/jooray/lievik/releases/tag/android-v1.2.0) ([versão assinada](https://njump.me/nevent1qqsps3vdl5e49vx2j3zypu9av30fe9y8ht0q7z8u2ta6nhvckkt4ecsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkc5xenq)) combina uma nota Nostr e um item RSS referentes ao mesmo conteúdo em um único cartão, com avaliação e status compartilhados. Um anúncio de chat sobre esse item é incorporado ao mesmo cartão.

### Tansu {#oluengo-tansu}

[Tansu v0.5.0](https://github.com/oluengo/tansu/releases/tag/v0.5.0) adiciona inspeção de atividade de conta e exportação de eventos assinados em JSONL, inclusive para contas somente leitura. O aplicativo mostra quais relays configurados mantêm eventos, e a versão Android permite relays em endereços privados, incluindo configurações locais e de Tailscale suportadas. A [versão v0.5.5](https://github.com/oluengo/tansu/releases/tag/v0.5.5) inclui exportação local da lista de seguidos assinada e restauração completa ou apenas dos itens ausentes. Já a [versão v0.5.7](https://github.com/oluengo/tansu/releases/tag/v0.5.7) lê e grava backups multiparte do Usus com ID de conjunto. Ela informa salvamentos interrompidos como incompletos e exclui arquivos residuais dos backups exibidos. Cópias substituídas vão primeiro para a lixeira. [Usus v3.19.0](https://github.com/oluengo/usus/releases/tag/v3.19.0) traz o formato de backup Nostr resistente a interrupções consumido pelo Tansu v0.5.7. Uma gravação interrompida mantém intacto o backup completo anterior, e versões do Usus anteriores à v3.19.0 não leem o novo formato. No [Tansu v0.5.9](https://github.com/oluengo/tansu/releases/tag/v0.5.9), páginas públicas de zaps exibem pagador e destinatário junto à nota original. Os totais consultam relays extras e relays referenciados nos zaps, com o aviso de cobertura incompleta.

### grain {#0ceanslim-grain}

Grain [v0.9.0](https://github.com/0ceanSlim/grain/releases/tag/v0.9.0) corrige lacunas na sincronização de histórico causadas por requisições perdidas e impede que eventos substituíveis duplicados apaguem cópias armazenadas. A retenção mantém listas de autorização em cache durante indisponibilidades de domínio e pula limpezas protegidas quando nenhuma lista foi carregada.

### nosvelte {#akiomik-nosvelte}

O nosvelte [v0.6.2](https://github.com/akiomik/nosvelte/releases/tag/v0.6.2) rejeita eventos com IDs divergentes, corrige hooks e componentes baseados em requisição para que enviem assinaturas aos relays e mantém apenas o valor mais recente por chave no hook de estado de conexão de relay.

### Cashu.me {#cashubtc-cashu-me}

Na versão [0.4](https://github.com/cashubtc/cashu.me/releases/tag/0.4), o Cashu.me lida com quedas de conexão NWC e requisições simultâneas, consolida sua integração de Lightning Address com o npub.cash e adiciona atualizações de zaps em tempo real.

### diVine {#divinevideo-divine-mobile}

[diVine 1.0.50](https://github.com/divinevideo/divine-mobile/releases/tag/1.0.50) exporta séries para galerias do Android, enquanto seu código-fonte Android com tag mantém [descrições de listas curadas](https://github.com/divinevideo/divine-mobile/pull/12640) em tags [NIP-51](/pt/topics/nip-51/), sem duplicatas no conteúdo do evento, e adiciona [prova de criador](https://github.com/divinevideo/divine-mobile/pull/12258) aos episódios de séries publicados. Ainda sem lançamento, `main` inclui `privateVideos` desativado por padrão (testado em desenvolvimento, não em produção) para envios exclusivos de criadores e [clipes restauráveis](https://github.com/divinevideo/divine-mobile/pull/12772), protege [edições de perfil/NIP-05 no carregamento inicial](https://github.com/divinevideo/divine-mobile/pull/12827), retém [salvamentos de perfil](https://github.com/divinevideo/divine-mobile/pull/12786) aguardando todos os relays contra kind-0s desatualizados, corrige [novas tentativas, retomada e cancelamento ao excluir em envios fragmentados do Blossom](https://github.com/divinevideo/divine-mobile/pull/12816) e busca [exclusões antes dos vídeos](https://github.com/divinevideo/divine-mobile/pull/12820). O aplicativo [tenta novamente ações de seguir e deixar de seguir não publicadas](https://github.com/divinevideo/divine-mobile/pull/12807) quando fica online após reiniciar, [reconcilia repostagens entre dispositivos](https://github.com/divinevideo/divine-mobile/pull/12787) por meio de verificações e exclusões em relays (leituras inconclusivas podem gerar duplicatas) e [volta a tentar os relays de listas de usuários](https://github.com/divinevideo/divine-mobile/pull/12780) enquanto aberto e online, mantendo assinaturas ativas ao reconectar. Suas [trocas de identidade de dispositivo](https://github.com/divinevideo/divine-mobile/pull/12750) preservam primeiro as chaves antigas legíveis, enquanto [trocas de assinador remoto](https://github.com/divinevideo/divine-mobile/pull/12753) mantêm as chaves locais. Em vídeos recém-agendados, [som e legendas ficam retidos](https://github.com/divinevideo/divine-mobile/pull/12777) até a publicação apenas em relays compatíveis (não verificado em produção). Caso contrário, são enviados na reabertura assim que entrarem no ar.

### njump {#fiatjaf-njump}

O njump [v0.3.1](https://github.com/fiatjaf/njump/releases/tag/v0.3.1) reduz o cache de perfis ausentes de seis horas para um minuto e limita destinos de mídia e relays fornecidos por visitantes a endereços públicos, mantendo o acesso a relays configurados pelo operador, com o empacotamento corrigido na [v0.3.2](https://github.com/fiatjaf/njump/releases/tag/v0.3.2).

### Avestruz {#glima-avestruz}

As telas de perfil na [v0.1.9](https://github.com/glima/avestruz/releases/tag/v0.1.9) permitem que leitores iniciem um zap em nível de usuário sem selecionar uma nota e mostram um código QR que codifica o URI Nostr do perfil para compartilhamento da chave.

### Citrine {#greenart7c3-citrine}

A versão estável [v3.4.2](https://github.com/greenart7c3/Citrine/releases/tag/v3.4.2) do Citrine serve imediatamente clientes web estáticos recém-adicionados e os mantém após reiniciar. Ela também corrige a expiração de eventos durante o armazenamento e a limpeza. Ainda sem lançamento, `master` adiciona [controles de backup](https://github.com/greenart7c3/Citrine/commit/c970846bfd9a669203a4992f4562a4b01df77d90) para executar backups diários do banco de dados, com alternativas semanais ou mensais, além de retenção opcional.

### Nalgorithm {#jooray-nalgorithm}

Nalgorithm Android [1.0.5](https://github.com/jooray/nalgorithm/releases/tag/android-v1.0.5) ignora entradas malformadas na lista de seguidos, preservando as válidas. Também descarta interações individualmente inválidas.

### XMRadar {#kyc-rip-xmradar}

O XMRadar [v0.6.27](https://github.com/KYC-rip/xmradar/releases/tag/v0.6.27) permite anexar vídeos MP4 e WebM, além de arquivos MOV, pelo [Blossom](/pt/topics/blossom/) no compositor. A versão empacotada também inclui referências de citação.

### Hanami {#letdown2491-hanami}

A [versão v0.14.1](https://github.com/Letdown2491/hanami/releases/tag/v0.14.1) publicada do Hanami atualiza o servidor [Blossom](/pt/topics/blossom/) para aceitar tokens de autenticação em base64 tanto no formato seguro para URL quanto no padrão. O [Hanami v0.14.2](https://github.com/Letdown2491/hanami/releases/tag/v0.14.2) mantém esse decodificador enquanto, separadamente, torna mais rígida a autorização de uploads e backups e preserva a cópia espelhada de um usuário quando outro proprietário exclui a própria.

### Linky {#linky-fit-linky}

[linky-v26.12.4](https://github.com/linky-fit/linky/releases/tag/linky-v26.12.4) adiciona menções a contatos, compartilhamento de listagens de grupos, navegação direta para citações e solicitações assinadas de exclusão de conta sujeitas ao critério dos relays. Alterações [mescladas na main](https://github.com/linky-fit/linky/pull/1032) preservam páginas de atualização da caixa de entrada, avançam envios com um ack, substituem sockets obsoletos, aplicam endereços Lightning recebidos tardiamente e adicionam assinatura e verificação nativas no iOS. Um [PR aberto](https://github.com/linky-fit/linky/pull/1038) propõe o rascunho do kind 24141 para pagamentos via proxy no Nostr, permitindo que contatos examinem e aceitem uma oferta antes que o contato selecionado receba instruções bancárias privadas. Apenas testes sintéticos locais são apresentados, sem alegação de execução com dinheiro real nem de adoção, e a [triagem upstream](https://github.com/linky-fit/linky/issues/1039) é acompanhada separadamente.

### Transponder {#marmot-protocol-transponder}

A versão [transponder-v0.4.0](https://github.com/marmot-protocol/transponder/releases/tag/transponder-v0.4.0) tenta novamente entregas com falha via APNs e FCM por até cinco minutos, mantém as filas de entrada e de provedores atendendo gatilhos válidos sob carga ou interrupções e valida URLs de relays na inicialização. Operadores que atualizarem devem rotacionar senhas anteriormente incluídas em URLs de relays.

### Haps {#mmalmi-haps}

O Haps [v0.1.45](https://github.com/mmalmi/haps/releases/tag/v0.1.45) traz uploads de catálogo compactados e criptografados por padrão e admite 16 capturas de tela do autor. Na sequência, a [v0.1.46](https://github.com/mmalmi/haps/releases/tag/v0.1.46) (binários para desktop) permite que versões instaladas sem auditoria sejam atualizadas ou revertidas sob o limiar padrão, mantendo as verificações de nova instalação, instalação auditada, limiar mais rigoroso, aviso e publicador silenciado.

### Equinox {#newrizen-equinox}

Até a [v2.1.2](https://github.com/newrizen/equinox/releases/tag/v2.1.2), o Equinox adiciona um feed de notificações (indicadores de não lidas e links para as publicações de origem) com alertas no app e externos. A versão [v2.1.4](https://github.com/newrizen/equinox/releases/tag/v2.1.4) sincroniza no Nostr os publicadores seguidos de forma criptografada e específica do app para reinstalações, sem excluir entradas dos relays. Também refaz a tentativa para favoritos perdidos e preserva alterações feitas no meio da sincronização.

### Readstr Desktop {#privkeyio-readstr-desktop}

As versões para desktop [v0.5.1](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.1) e [v0.5.2](https://github.com/privkeyio/readstr-desktop/releases/tag/v0.5.2) mantêm a sincronização de estado entre clientes tentando novamente os kinds de evento suportados quando algum é recusado e dividindo filtros grandes quando um relay impõe um limite.

### Granary {#snarfed-granary}

Integrações com o Nostr exigem o extra `nostr` na [v13.0](https://github.com/snarfed/granary/releases/tag/v13.0). As conversões preservam links de publicações citadas e mapeiam tags de proxy do Nostr para links de proxy canônicos do ActivityStreams, enquanto eventos de follow usam conteúdo vazio com serialização consistente.

### Tender {#tajava2006-tender}

No Tender, as versões [android/v0.3.1](https://github.com/tajava2006/tender/releases/tag/android/v0.3.1) a [v0.4.0](https://github.com/tajava2006/tender/releases/tag/android/v0.4.0) melhoram os zaps e retomam transferências junto com pagamentos por fatura e endereço Lightning, embora faturas recebidas exijam o app em execução. O APK da [v0.4.1](https://github.com/tajava2006/tender/releases/tag/android/v0.4.1) reduz o preparo de zaps via NWC de ~4s para 0.4s em testes do mantenedor (entrega via Lightning inalterada). Compilações mais antigas não conseguem abrir carteiras migradas.

### Staircase {#tools-relay-staircase}

A versão [v0.1.64](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.64) do Staircase no forge permite que o Cordn dissolva um chat entre coordenadores mesmo sem a cópia local original, e um marcador de chave identifica membros com vínculo confirmado de npub. Lançada em 29 de dezembro, a [v0.1.65](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.65) mantém anexos criptografados baixados no Android e no desktop por 30 dias por padrão, com expiração configurável e controles de limpeza. Já a versão web continua buscando anexos ao serem visualizados. A versão [v0.1.66](https://code.relay.tools/opensauce/staircase/-/releases/v0.1.66), de 30 de dezembro, abre chats locais antes da sincronização inicial e aguarda o estado publicado de dispositivos vinculados antes de descartar o estado local. Essa atualização agrupa aprovações do Amber e evita solicitações repetidas ou em andamento.

### LibreTag {#jooray-libretag}

O LibreTag, aplicativo de rastreamento de tags, torna mais confiáveis os relatórios de relay/bridge e a temporização de alertas na [v0.19.0](https://github.com/jooray/libretag/releases/tag/v0.19.0), enquanto preserva o histórico do rastreador em trocas de chave. Na [versão assinada 0.19.1](https://njump.me/nevent1qqszq6c3rph9f4mngmexr5ahdcpdjm5uvug4zdkmrvekkmzv4l569jqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkl0gvq6), o firmware apaga os dados da tag antes de desemparelhar, embora o mantenedor tenha testado o novo comportamento de desemparelhamento apenas em simulação.

### Wavestr {#oluengo-wavestr}

O aplicativo de transmissões ao vivo [Wavestr v0.17.1](https://github.com/oluengo/wavestr/releases/tag/v0.17.1) adiciona verificações de assinatura para eventos ao vivo recebidos e uma opção de carteira restrita à sessão do navegador. Sua [versão assinada](https://njump.me/nevent1qqsdc95rwe4y8l2ztawuefsqjwhukqrypn5ukczuux5qdmk9qp955ncprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjacd0) indica suporte para Android e desktop além da web. Backups no Android omitem detalhes de conexão da carteira e do assinador remoto. Para evitar sobrescritas entre dispositivos, a sincronização de favoritos armazenados no Nostr busca primeiro a cópia do relay e faz uma mesclagem de três vias em relação à última cópia sincronizada. Assim, edições independentes e exclusões intencionais podem ser preservadas. O estado de sincronização na web acompanha a conta Nostr atual.

### NYM {#spl0itable-nym}

O NYM criou a tag [v3.76.545+1188](https://github.com/Spl0itable/NYM/releases/tag/v3.76.545%2B1188) sem binários enviados ao GitHub. As alterações no código-fonte abrangem mensagens com armazenamento e encaminhamento em rede mesh entre celulares próximos e repasses selados para celulares online, além de relays Tor/onion opcionais. Um [lançamento assinado no Zapstore](https://nostr.at/nevent1qqsrvf5ake6q9wanzf50y05gjynzwa4ekk45kswms8v2cca9fkd58mcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfcp9g8) à parte, de 30 de dezembro, publica a versão Android 3.76.545 com evento de pacote assinado correspondente e APK disponível. O código de versão na loja é 1193, diferente do rótulo da tag no GitHub. Essas fontes não comprovam correspondência byte a byte com um build do GitHub nem distribuição em outras plataformas.

### Amethyst {#vitorpamplona-amethyst}

Em `main`, o [cliente para navegador](https://github.com/vitorpamplona/amethyst/pull/5235) do Amethyst (DMs, grupos, chamadas e uploads) está [no ar em app.amethyst.social](https://github.com/vitorpamplona/amethyst/pull/5274), com login não testado. Ainda sem lançamento, `main` adiciona [relays Blossom e de rota dividida](https://github.com/vitorpamplona/amethyst/pull/5246) hospedados pelo usuário, além de [configurações de relay seguras para edição e sincronização retomável](https://github.com/vitorpamplona/amethyst/pull/5230), substituindo relay.nostr.com por [relay.nostrcheck.me](https://github.com/vitorpamplona/amethyst/pull/5275) nas novas caixas de entrada de DMs. Também inclui [scripts com `amy` e controles de pareamento de assinador remoto](https://github.com/vitorpamplona/amethyst/pull/5240), [`amy mcp --app`](https://github.com/vitorpamplona/amethyst/pull/5276) atrás de uma flag e [prévias de consentimento para assinatura remota antes da aprovação](https://github.com/vitorpamplona/amethyst/pull/5259) usando apenas os dados em cache da conta correspondente. Além disso, renderiza [manifestos NIP-82 do Iris Games](https://github.com/vitorpamplona/amethyst/pull/5224), oferece suporte a [recompensas compatíveis com Catallax](https://github.com/vitorpamplona/amethyst/pull/5286) com metas NIP-75 e, para o NIP-34, adiciona [PRs de tradução](https://github.com/vitorpamplona/amethyst/pull/5280) sujeitos a aprovação e salva [rascunhos de issues Git em NIP-37](https://github.com/vitorpamplona/amethyst/pull/5262) que sobrevivem a assinaturas rejeitadas ou expiradas e evitam envios duplicados. Um [fallback para HLS padrão](https://github.com/vitorpamplona/amethyst/pull/5283) do zap.stream está presente apenas no código-fonte de iOS/macOS (lançamento para Apple não confirmado). A pré-versão pessoal para Android [v1.23.0-personal2](https://github.com/vitorpamplona/amethyst/releases/tag/v1.23.0-personal2) empacota o trabalho de responsividade (código incorporado em #53), exibindo DVMs com resposta recente sem heartbeats e adicionando zaps personalizados por toque longo.

### Zap Cooking {#zapcooking-frontend}

No frontend, `main` sem tag (implantação em produção não verificada) adiciona um [compositor unificado](https://github.com/zapcooking/frontend/pull/1296) com [prévias de Recipe/Read](https://github.com/zapcooking/frontend/pull/1373) para rascunhos não assinados e [alternância entre resposta e citação](https://github.com/zapcooking/frontend/pull/1382) preservando o conteúdo. Seu [tempo limite de assinatura de um minuto](https://github.com/zapcooking/frontend/pull/1345) desbloqueia a edição e ignora assinaturas tardias. [Publicações e novas tentativas exclusivas do Pantry ignoram relays de caixa de entrada](https://github.com/zapcooking/frontend/pull/1297). A [exclusão de comentários em receitas](https://github.com/zapcooking/frontend/pull/1346), assinada pelo autor e válida entre clientes, preserva as respostas. Uma [proteção contra conflitos de edição](https://github.com/zapcooking/frontend/pull/1356) faz verificações ao abrir e ao publicar (inclusive após assinatura externa), exibindo um aviso caso haja versões mais recentes ou exclusões da receita. Essa proteção não impede gravações simultâneas nem enxerga eventos presentes apenas em relays ignorados ou inacessíveis. [Backups de carteira](https://github.com/zapcooking/frontend/pull/1363) criptografados em kind-30078 oferecem suporte a [restaurações via Sidecar/Wisp](https://github.com/zapcooking/frontend/pull/1274), exigindo duas confirmações de relay e informando relays não confirmados. Zaps incertos de um toque via NWC/Spark permanecem [pendentes sem pedir confirmação novamente](https://github.com/zapcooking/frontend/pull/1383). Uma [proposta multicarteira](https://github.com/zapcooking/frontend/pull/1377) em aberto manteria NWC e Spark conectados junto a carteiras de navegador e lembraria a seleção do pagador por conta/navegador. A proposta também descobriria Sidecar e Coaster sem abrir popup. À parte, o [PR #1281](https://github.com/zapcooking/frontend/pull/1281) e o [commit 2693d5f](https://github.com/zapcooking/frontend/commit/2693d5f342962eba62c86578a261dbde0a72a1f3) tratam de lembretes agendados de renovação por DM no Nostr para membros elegíveis que pagam via Lightning (um por assinatura/data de término, com alertas para execuções com falha). O código-fonte lista quatro relays. Um registro de migração em produção informa que os lembretes foram ativados em 29 de dezembro às 15:03 UTC, sem observação independente de uma primeira DM entregue. No [Android](https://github.com/zapcooking/zap_cooking_android), a [versão 1.10.3 assinada](https://njump.me/nevent1qqsxr98p8x204ametw2amq70d98pqeu44z298h8nlqrrdnuj035ku3qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetklegqtt) restaura o carregamento de mensagens privadas com assinadores externos como o Amber.

### Armada {#armada}

O [Armada](https://armada.buzz) lançou uma [versão assinada](https://njump.me/nevent1qqs25424qcq904temdf0pv8aa6565wy844vrknapj3hjcg04fj7rc8cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk63v6rk) que adiciona threads, marcadores de não lidas, subcanais e solicitações de entrada, com cada recurso aplicável especificamente a servidores baseados em relays.

### NoorNote {#77elements-noornote}

As [versões assinadas](https://njump.me/nevent1qqs8vcd3c2vhf04x7kxtx4lg3vhzx83ctelhhungg4h6z6jmyd4u3vsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcqxn8t) do NoorNote adicionam uma biblioteca de e-books multidispositivo e citações diretas de trechos em notas. Essas versões também incluem o painel do nostr.build, e a 2.3.2 adiciona uploads diretos de e-books para planos de conta elegíveis. Duas notas assinadas de 29 de dezembro, [uma publicação](https://nostr.at/nevent1qqs95k0vt9l0l8melka0rtl03aqmzrnf6km3dpk5v2vrgu5tuyshn0qprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknp0zdf) e uma [publicação separada](https://nostr.at/nevent1qqsqdlxy5ny9reg0u6r2thu7hwuv9kpt8jypz42e97rm8k8l0ftm9rcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk7j93d4), tratam das versões Android 2.3.3 e 2.3.4. A versão Android 2.3.3 usa mesclagem de três vias para contas seguidas, favoritos, silenciados e tribos. Essa mesclagem preserva exclusões e metadados privados aplicáveis, além de enfileirar edições feitas durante a sincronização. Já a versão Android 2.3.4 filtra respostas no próprio dispositivo. Autores seguidos e autores marcados explicitamente como Not spam permanecem visíveis, e os usuários podem revelar respostas ocultas e reverter a filtragem. O GitHub não possui tags públicas de lançamento correspondentes para 2.3.3 ou 2.3.4, e outras plataformas seguem sem verificação.

### GitWorkshop {#gitworkshop}

O [lançamento assinado](https://njump.me/nevent1qqsdxz8tvew6u0jjzcms6fwm2gpvm2wn79xq5kdjn2n0rptm9jtx92cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkymclfl) do GitWorkshop para git nativo no Nostr permite aos usuários comparar revisões de pull requests e reabrir o diff que um revisor viu. A versão também traz revisões entre repositórios e respostas de agentes para a caixa de entrada.

### Imwald Android {#git-imwald-eu-silberengel-imwald-android}

As [versões assinadas](https://njump.me/nevent1qqsqfrd4j2hwxww65z6d45jtwskxz2qshpdvuw4zh3ysuan5qc4k0agprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8e70ns) anteriores do Imwald Android restauram o uso do Amber e adicionam busca e incorporação de notas em rascunho, além de pacotes de emoji kind 30030 publicados. A versão 0.5.28 remove a interface anterior de DMs privadas. Já a versão Android [v0.5.31](https://git.imwald.eu/silberengel/imwald-android/releases/tag/v0.5.31), de 29 de dezembro, resolve raízes de threads endereçáveis a partir de coordenadas A/a, incluindo comentários da Zapstore que omitem tags de evento E/e. Por padrão, essa versão restringe relays públicos de busca à pesquisa e à consulta por ID, e feeds e threads seguem o roteamento inbox e outbox. Esse roteamento ainda pode usar um relay listado explicitamente. A [nota assinada](https://nostr.at/nevent1qqs23f2n67zsg9nuv4gpvdmur0kqea9ecnu2fm75w4zw9kdagjkj9ksprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkfrhm06) e a listagem na Zapstore coincidem com o lançamento na forja, e o comportamento em tempo de execução permanece não verificado.

### SkateSpots {#skatespots}

O [SkateSpots](https://skate-spots.org) melhora as confirmações de chamadas em grupo no Nostr em segundo plano e o tratamento de chamadas perdidas ao longo de uma [série de lançamentos](https://njump.me/nevent1qqs868w0mavnx9xtm76gh0tq9ydgv73xg8cm7uutu27g4y5nlhmn38gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkenngxp) de 111 builds para Android. A série também aprimora a recuperação de salas criptografadas e descontinua o polling legado de metadados do [NIP-17](/pt/topics/nip-17/).

### Hopp {#gitlab-com-nodesignal-hopp}

Uma [versão assinada](https://njump.me/nevent1qqswe890tdz8qdf9ekmtwd2cnmzxzh45980wv2pmshxu4qq9y6mauesprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk9apx65) do [Hopp](https://gitlab.com/nodesignal/hopp) permite que ouvintes de podcast publiquem um clipe sob o respectivo episódio no Nostr. Os replays podem incluir o chat ao vivo original como linha do tempo e em visualização separada.

### Agora Spot {#gitlab-com-soapbox-pub-agora}

O [Agora Spot](https://agora.spot), aplicativo de doações em Bitcoin no Nostr ([projeto oficial](https://gitlab.com/soapbox-pub/agora)), lança a [versão assinada 2.12.3](https://njump.me/nevent1qqsqtts93y02kjswsg4t3h39lnlzqysmu3n9uf77aqheh7v9w50s22sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk8a0p67). Ele identifica o destinatário do zap antes do pagamento e contabiliza doações de campanha e zaps em Bitcoin somente após encontrar o pagamento.

### Magnetar {#awake-devel-magnetar}

A pré-versão [v0.4.0](https://github.com/awake-devel/magnetar/releases/tag/v0.4.0) retoma passagens interrompidas de varredura no Nostr sem tratar rajadas no mesmo segundo como o fim do histórico. Ela copia eventos Nostr e configurações de relays para um novo banco de dados e não consegue iniciar no banco antigo.

### Dogfight '44 {#smartalb-dogfight-44}

O jogo de navegador [Dogfight '44](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/README.md) descobre arenas por meio de um [lobby Nostr](https://github.com/SmartALB/dogfight-44/blob/v2.14.0/docs/MULTIPLAYER.md), usando WebRTC por padrão, com jogabilidade experimental via relays Nostr. A tag [v2.7.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.7.0) entrega fluxos assinados de associação a esquadrões e sincronização criptografada opcional do diário de bordo, estendida na [v2.13.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.13.0) para restauração no primeiro login e pintura de aeronaves. Na [v2.9.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.9.0), o jogo adiciona rádio de texto durante as partidas para públicos protegidos do Nostr e de esquadrões. Com a [v2.11.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.11.0), chegam a Ready Room pública (leitura para visitantes e postagem com login) e convites privados de arena via NIP-17. A [v2.14.0](https://github.com/SmartALB/dogfight-44/releases/tag/v2.14.0) expande a arena e inclui link para o espelho [nsite](/pt/topics/nip-5a/) existente. Os deploys em produção ganham retentativas limitadas por servidor em worker único para ambos os provedores Blossom ([v2.15.2](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.2)) e verificação e reparo diários de réplicas ([v2.15.3](https://github.com/SmartALB/dogfight-44/releases/tag/v2.15.3)). Fora das versões marcadas do jogo e do espelho de produção, o CI mesclado em `main` ([PR #144](https://github.com/SmartALB/dogfight-44/pull/144), [PR #149](https://github.com/SmartALB/dogfight-44/pull/149)) provisiona uma prévia nsite no Blossom por branch elegível de recurso ou correção assim que as verificações passam, mantendo a última aprovada.

### nostrface-relay-startos {#bitcoinismoral-nostrface-relay-startos}

O nostrface-relay-startos [v0.4.0_10](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_10) (pacotes inspecionados, sem instalação ativa do StartOS) limita a descoberta no Gitea a repositórios da conta conectada. Por padrão, o espelhamento público fica desativado, enquanto a publicação privada exige ativação explícita e um tópico (atualizações redefinem ambos como desativados sem revogar eventos). A [v0.4.0_9](https://github.com/bitcoinismoral/nostrface-relay-startos/releases/tag/v0.4.0_9) seguiu sincronizando apesar de falhas, com registros apenas do que foi publicado e relato de erros no health check.

### relayscout {#jxck-s-relayscout}

A versão [v0.1.5](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.5) preserva leituras de descoberta concluídas quando fontes mais lentas atingem o tempo limite, dando sequência à [v0.1.4](https://github.com/Jxck-S/relayscout/releases/tag/v0.1.4), que atribui a cada fonte uma conexão e seu próprio orçamento de memória.

### iris-kit {#mmalmi-iris-kit}

O Hashtree adiciona dois relays padrão com suporte a retenção de eventos substituíveis e sincronização Negentropy em [runtime-v0.2.62](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.62) e [runtime-v0.2.64](https://github.com/mmalmi/iris-kit/releases/tag/runtime-v0.2.64). Utilitários Nostr compartilhados sanitizam URLs de imagens de artigos, e as ferramentas do Hashtree servem conteúdo potencialmente ativo como download.

### nostr-pubsub {#mmalmi-nostr-pubsub}

A versão de transporte em TypeScript [nostr-pubsub-ts-v0.5.56](https://github.com/mmalmi/nostr-pubsub/releases/tag/nostr-pubsub-ts-v0.5.56) interrompe leituras de um relay até o momento que ele informa e reconhece a formulação usada pelo relay do Damus.

### Plebeian Signer {#plebeianapp-plebeian-signer-v3}

O Plebeian Signer [v1.6.0](https://github.com/PlebeianApp/plebeian-signer-v3/releases/tag/v1.6.0) exibe o nome do site ou relay em pedidos de aprovação em linguagem simples e nas permissões salvas, além de permitir que nós Plebeian autorizados emitam alertas de status e os encerrem ao relatar recuperação.

### Bouquet for Android {#kengirie-bouquet-android}

O Bouquet for Android lê sites [NIP-5A](/pt/topics/nip-5a/), buscando manifestos assinados em relays Nostr e arquivos diretamente de servidores [Blossom](/pt/topics/blossom/). Sua atualização [v0.3.0](https://github.com/kengirie/bouquet-android/releases/tag/v0.3.0), [assinada na Zapstore](https://njump.me/nevent1qqsy4a07g6qxmhzkl7dkk05lmw63m4gc98r9h9dknlhl8ldejlw4fegprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkt52tkv) em 30 de dezembro, mantém um site disponível no navegador do sistema por meio de um serviço em primeiro plano que se encerra após 10 minutos de inatividade.

### Voca {#zapstore-voca}

Voca publicou o pacote Android [v1.10.0](https://njump.me/47403782a94f89a3af2126b04eaa15d7bd8e059a555ab3e9df99b0f460191cae) na Zapstore, adicionando um banco de dados local criptografado para armazenar sua caixa de entrada de assinaturas com [artigos Nostr](/pt/topics/nip-23/) em texto completo, junto com RSS e Atom. Esse lançamento também inclui correções no tratamento de relays Nostr.

### Nix Relay {#satstack-nix-relay}

A versão com tag [v0.2.0](https://github.com/satstack/nix-relay/releases/tag/v0.2.0) do Nix Relay publica um flake NixOS para operadores de strfry.

### Nymbot {#spl0itable-nymbot}

No Nymbot, a versão [Android 1.0.11 assinada pelo desenvolvedor](https://nostr.at/nevent1qqsplpn05hettl5r4d8p63hzz5l0ft2e3kz2lt7paflyhplxvf0fzpsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkxavy0a) sincroniza edições entre dispositivos. Ela deduplica respostas vindas de duas rotas e protege contra agendamentos duplicados. Tarefas de repositório e de pesquisa continuam no serviço após o fechamento do app, a menos que sejam desativadas. O mesmo vale para tarefas de equipe.

### OnlyBoosts Radio {#reedbtc-onlyboosts-radio}

O APK Android alfa [1.0.0-rc30](https://github.com/ReedBTC/onlyboosts-radio/releases/tag/1.0.0-rc30) do OnlyBoosts Radio permite o envio manual de notas de boost no Nostr compatíveis com o cliente web. Também inclui preferências opcionais de auto-boost financiado por carteira, sincronizadas no Nostr.

### Randooom {#sixcy-26-randooom}

O APK público [Android v2.4.1](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.1) do Randooom traz denúncia e bloqueio no chat, além de mensagens de áudio. Ele adiciona expiração de mensagens nos níveis local, de transmissão e de backup, sem garantias de relays de terceiros. Já a [v2.4.0](https://github.com/Sixcy-26/Randooom/releases/tag/v2.4.0) acrescenta respostas kind-1 assinadas de um assistente público opcional no feed. Contas Firebase e chamadas LiveKit permanecem separadas das mensagens Nostr.

### rIRC {#sixcy-26-rirc}

O [rIRC v1.0.4](https://github.com/Sixcy-26/rIRC/releases/tag/v1.0.4) para Android oferece suporte a mensagens diretas legadas via [NIP-04](/pt/topics/nip-04/) quando a chave pública do destinatário é conhecida. A versão também exibe o status de envio das mensagens após a confirmação do relay e adiciona gerenciamento explícito de relays.

### Nek.uno {#iami-earth-nekuno}

[Nek.uno](https://nek.uno/) [v7.2.0](https://github.com/iami-earth/nekuno/releases/tag/v7.2.0) empacota artefatos separados de HTML para navegador e APK para Android a partir do [código-fonte](https://github.com/iami-earth/nekuno/commit/c876205b92e97e576adf1f5db4313cc441aebe81), com correspondência por código de convite, visibilidade restrita ao grupo por padrão e um relay Nostr de mural opcional, independente e limitado para descoberta de pares onde murais públicos são bloqueados. A versão anterior [v7.0.0](https://github.com/iami-earth/nekuno/releases/tag/v7.0.0) trouxe sincronização leve compartilhada por relay temporário para HTML e Android, ao lado de MQTT e links diretos entre pares. No Android, as versões [v3.0.0](https://github.com/iami-earth/nekuno/releases/tag/v3.0.0)–[v4.0.0](https://github.com/iami-earth/nekuno/releases/tag/v4.0.0) usaram descoberta Nostr assinada, MQTT e WebRTC, enquanto a [v3.0.1](https://github.com/iami-earth/nekuno/releases/tag/v3.0.1) adicionou perfis persistentes.

### PosterChan {#posterchan}

As notas de lançamento do Android 1.0.2800 na [página do app na Zapstore](https://zapstore.dev/apps/place.poster.chan) informam que consultas de tendências e de publicações permanecem nos relays selecionados e que a descoberta preserva suas escolhas de relays entre reconexões. O [evento de lançamento assinado](https://njump.me/nevent1qqs8f30v3ghpv5gpnhzk4h9jerft3u94ww3xsxdwwg2rpzgths68lygprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgsyk44m7swf9evxazyj0t9h3qmwkj0jkxzqs8hc2f39eautul2kh4strfmfl) identifica exatamente essa versão.

### Brezn {#dabena-brezn}

No Brezn para Android, a [build 146](https://github.com/DaBena/Brezn/releases/tag/build-146) [abre links compartilhados de notas Nostr](https://github.com/DaBena/Brezn/compare/build-145...build-146) e [usa dicas de relay seguras](https://github.com/DaBena/Brezn/commit/3dfdee60ca78da76733471f8920704adb4aba25c) para encontrar a nota ou a thread. A [build 150](https://github.com/DaBena/Brezn/releases/tag/build-150) aceita URLs de arquivos de upload [NIP-96](/pt/topics/nip-96/) em subdomínios do servidor de upload configurado [apenas quando esquema e porta coincidem](https://github.com/DaBena/Brezn/commit/ef4199a425f8366b4d49e8a8fdd0980de08c7afa).

### Scroop {#scruple-money-scroop}

O APK Android arm64 com tag [v0.2.1](https://github.com/scruple-money/scroop/releases/tag/v0.2.1) do Scroop traz zaps de Scruple no fórum (incluindo [#34](https://github.com/scruple-money/scroop/pull/34)) e mantém o suporte a eCash em mainnet iniciado na v0.2.0. Ele restaura o saldo e o histórico de eCash a partir de uma frase de 24 palavras, junto com importação e exportação de SeedQR, e adiciona [backups criptografados de seed em relays](https://github.com/scruple-money/scroop/pull/40) de adesão opcional que são publicados nos relays Nostr do usuário apenas sob solicitação, com confirmação da cópia armazenada e descriptografia pela chave da conta. Relays podem reter cópias substituídas.

### FolioSteward {#lonniev-foliosteward-mcp}

[FolioSteward v0.1.0](https://github.com/lonniev/foliosteward-mcp/releases/tag/v0.1.0), com tag de 29 de dezembro, é um servidor MCP para administração de espólio. O [README desta versão](https://github.com/lonniev/foliosteward-mcp/blob/229b76ef328df35e56242bd66df18b48e82e8b05/README.md) descreve login por npub Nostr e uma lista de contatos indexada por npub com NIP-05 opcional. Também documenta decisões assinadas enviadas via Secure Courier, mantendo o ID do evento de resposta.

### Witchat {#barefootjoey-witchat}

[Witchat v0.2.0](https://github.com/BarefootJoey/witchat/releases/tag/v0.2.0) traz grupos privados que interoperam com o Bitchat no iPhone e podem usar relays Nostr quando pares Bluetooth estão fora de alcance. O mantenedor testou a criação de grupos entre o Witchat e o iPhone, embora o caminho via Nostr fora de alcance não conste como testado nas notas de lançamento. O executável para Windows não é assinado.

### Streets {#eyemono-moe-streets}

No [Streets v1.30.0](https://github.com/eyemono-moe/streets/releases/tag/v1.30.0), o menu da publicação oferece HTML copiável para incorporar posts Nostr em outros sites. Um [deploy em produção de 29 de dezembro](https://github.com/eyemono-moe/streets/actions/runs/52556331280/job/162612091209) correspondente à tag de lançamento levou a atualização ao site no ar em [streets.eyemono.moe](https://streets.eyemono.moe).

### Postilla {#isolabellart-postilla}

O Postilla [v2.5.0](https://github.com/isolabellart/Postilla/releases/tag/v2.5.0) disponibiliza um APK assinado para Android. Ele segue dicas de referência do Nostr e listas de relays publicadas pelos autores para além dos relays configurados. A busca opcional por conta no marketplace via All consulta conexões temporárias sem alterar os relays salvos, memorizando fontes externas úteis por tempo limitado. Essa descoberta não comprova suporte a pagamentos. A versão para Android remove o modo anônimo e a interface de Comunidades NIP-29. O Tor permanece como uma configuração separada.

### Disgus {#carlitoplatanito-disgus}

[Disgus v0.2.6](https://github.com/carlitoplatanito/disgus/releases/tag/disgus-v0.2.6), atualização do widget de comentários Nostr para sites, mantém em memória chaves de assinatura recém-coladas e remove, ao carregar, chaves coladas persistidas anteriormente. Seus selos NIP-05 agora exigem que o domínio declarado confirme a chave do autor do comentário.

### ClipRelay {#tajava2006-cliprelay}

No [ClipRelay Android v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/android/v0.3.2), o sincronizador de área de transferência Nostr agora mantém o login via bunker (assinador remoto) entre reinicializações e escaneia códigos QR de pareamento sem o Google Play services. Tanto a atualização para Android quanto o [ClipRelay desktop v0.3.2](https://github.com/tajava2006/cliprelay/releases/tag/desktop/v0.3.2) encerram um login travado após 60 segundos.

### nostr-login {#tsukemonogit-nostr-login}

O [`@konemono/nostr-login` 1.18.0](https://registry.npmjs.org/@konemono%2fnostr-login/1.18.0) no npm ([tag `v1.18.0`](https://github.com/TsukemonoGit/nostr-login/releases/tag/v1.18.0)) envia a origem e o ícone do site nos metadados de conexão do [NIP-46](/pt/topics/nip-46/) para que os usuários reconheçam o aplicativo solicitante em aprovações de bunker. Também envia o nome do aplicativo (usando o hostname por padrão, a menos que os integradores o definam), o que se aplica às URLs do Nostr Connect.

### Kilowallet {#kilombino-kilowallet}

A versão estável [v1.8.6](https://github.com/Kilombino/kilowallet/releases/tag/v1.8.6) lista um APK para Android no GitHub e adiciona salvaguardas às rodadas Kilojoin coordenadas por relays Nostr. Agora, a assinatura fica restrita à transação revisada e à janela de assinatura, e os registros de assinatura de membros v6 são persistidos imediatamente para que a recuperação após falhas respeite a reserva. Segundo as notas publicadas, o protocolo Kilojoin existente permanece inalterado.

### tendrl {#limina1-tendrl-engine}

No [Tendrl Engine v0.28.0](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.0), o editor gera valores padrão por kind para `d` e `published_at` e os bloqueia até que sejam editados explicitamente. Novos identificadores de wiki NIP-54 resolvem wikilinks, e renomear um endereço publicado mantém o evento antigo intacto. A [versão v0.28.1](https://github.com/limina1/tendrl-engine/releases/tag/v0.28.1) filtra por padrão o feed de publicações para exibir apenas autores com perfil. O usuário atual e o assistente sempre aparecem, assim como os autores configurados. Os usuários podem alterar essa preferência, e sua linha do tempo local permanece sem filtro. Ambas as versões incluem compilações públicas para Android e servidor.

### Hashtree {#mmalmi-hashtree}

O [Hashtree v0.5.39](https://github.com/mmalmi/hashtree/releases/tag/v0.5.39) publica binários multiplataforma, atualiza a compatibilidade com versões mais antigas do Haps e mantém o limiar padrão de auditoria. Seu fallback exige versões instalada e de destino não auditadas que correspondam ao publicador e à versão fixados, interrompendo o processo em caso de dependências, avisos, silenciamentos ou dados ausentes. Clientes mais recentes determinam a elegibilidade. O `git-remote-htree` empacotado [preserva branches existentes](https://github.com/mmalmi/hashtree/commit/d6552228d16159ce3454ad253c1c89a14f75947e) durante pushes com múltiplas refs e tenta novamente em caso de alterações simultâneas em branches. O [espelhamento Nostr em tempo real](https://github.com/mmalmi/hashtree/commit/ff9aee5ef84c98799006c402535d8f0a84ac3c12) permanece ativo com eventos em fila durante contenção de bloqueio em transações de perfil e aguarda um snapshot inicial bem-sucedido antes da varredura de histórico configurada para a inicialização.

### ApiForge {#zer-0ne-apiforge}

ApiForge, um cliente de API para desktop, publicou sua primeira versão estável, [v0.1.0](https://github.com/Zer-0ne/apiforge/releases/tag/v0.1.0), em 28 de dezembro. Para essa versão, o GitHub lista um tarball para Linux x86_64 e um ZIP para Windows x86_64. O [README da v0.1.0](https://github.com/Zer-0ne/apiforge/blob/v0.1.0/README.md) observa que o cliente pode compartilhar espaços de trabalho como eventos [NIP-78](/pt/topics/nip-78/) assinados de kind 30078 em relays públicos do Nostr. Um compartilhamento sem criptografia para o destinatário fica público em texto claro.

### Postr {#app-postr}

O [Postr](https://gitworkshop.dev/npub1qwkd5wzftcxquuhtkcg0xn9ed7evksluuppf7qdmdh34ywe9uncs5uqfvl/postr), editor de publicações Nostr para Android, publicou a versão assinada [1.4.0](https://nostr.at/nevent1qqsw00f4uruc68cyf53sc7z8vggke686pykzqta8am7naeaqk9h9frsprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkf0dcty) em 29 de dezembro, referenciando o commit 949d5de0d3863ec624202a224b847f47f0031584. Essa versão abre conexões com relays enquanto o Amber solicita aprovação. Os relays podem ver o endereço de conexão, e o cliente não envia dados da nota antecipadamente. O Postr sinaliza sucesso após verificar a publicação assinada exata retornada pelo primeiro relay. As entregas aos demais relays continuam em segundo plano, e Last post lista os resultados por relay. A publicação real não foi testada.

### Allod {#allodme-allod}

Cobrimos a proposta de teto de taxa do [NIP-47](/pt/topics/nip-47/) na edição de 26 de agosto. Embora o rascunho de NIP no [PR #2444](https://github.com/nostr-protocol/nips/pull/2444) continue aberto, o Allod já disponibilizou suporte do lado da carteira em [nightly-20261230-1039](https://github.com/allodme/allod/releases/tag/nightly), publicado em 30 de dezembro a partir do [merge 4450381 na master](https://github.com/allodme/allod/commit/44503816c339f6f375b4b8b87b5cfc53cf573aad) como uma compilação de pré-lançamento que a forja rotula como não testada. Nessa compilação, a carteira respeita o `max_fee` opcional em `pay_invoice` do Nostr Wallet Connect e informa `FEE_LIMIT_EXCEEDED` quando sua busca de rotas não encontra nenhum caminho dentro do teto solicitado. A versão estável [v0.8.5](https://github.com/allodme/allod/releases/tag/v0.8.5) aponta para `fe45893` e não inclui essa alteração.

### Mado {#oluengo-mado}

O [Mado](https://github.com/oluengo/mado/blob/v0.14.0/README.md) gera um site estático auto-hospedável a partir dos [artigos no Nostr](/pt/topics/nip-23/) e das notas do autor. Com tag de 28 de dezembro, a versão [v0.13.0](https://github.com/oluengo/mado/releases/tag/v0.13.0) pagina cada relay de forma independente e contabiliza recibos [NIP-57](/pt/topics/nip-57/) assinados pelo servidor Lightning do autor. A versão [v0.14.0](https://github.com/oluengo/mado/releases/tag/v0.14.0) renderiza menções a perfis como nomes com link para os respectivos perfis no Nostr, e o GitHub lista um ZIP de site estático pré-gerado cujos bytes baixados correspondem ao resumo criptográfico publicado.

## Em desenvolvimento

### Sovereign Podcaster {#sovereign-podcaster}

[sovereign-podcaster](https://gitworkshop.dev/npub1v25jqj332n630klwtqeqxgyrjl4alw4phmluhu2x6lcxzwy9m03suqexw3/nostr.sprovoost.nl/sovereign-podcaster) documenta uma migração de dois programas do Castopod para o Nostr, relatada por um operador, mantendo o RSS ativo e redirecionamentos [Blossom](/pt/topics/blossom/). Eventos de episódio em rascunho usando [NIP-F4](/pt/topics/nip-f4/) ainda não estão em relays públicos, e a publicação por agente em produção não foi testada.

### YourSpace {#yourspace}

[YourSpace](https://yourspace.live) separa [layouts para celular e desktop](https://gitlab.com/soapbox-pub/yourspace/-/commit/26abf4fee4cc42c45df1ab49bde3c7b6471257f8) em páginas iniciais de widgets baseadas em Nostr. A publicação grava um nsite [NIP-5A](/pt/topics/nip-5a/) nomeado e um visualizador sob a chave do usuário para que gateways compatíveis os sirvam de forma independente. Um commit separado na branch main adiciona [widgets de visitante](https://github.com/soapbox-pub/yourspace/commit/519ebb328a8f1b316c0f1e6086a95191679d9a28) para mini apps [NIP-5D](/pt/topics/nip-5d/) sem login e enquetes [NIP-88](/pt/topics/nip-88/), ao lado de listagens [NIP-99](/pt/topics/nip-99/) do proprietário. O código-fonte verificado deixa indeterminada a revisão ativa dos widgets.

### nostr-vpn {#mmalmi-nostr-vpn}

O código-fonte [mesclado em dev](https://github.com/mmalmi/nostr-vpn/commit/5898a3cfc16ddf1799711ba3f2d13df1a6748e6d) estende o roster v2 com configurações de DNS e IPs personalizados, além de adicionar rotas de sub-rede e controles de acesso multiplataforma para tráfego roteado sobre FIPS. A versão assinada [4.2.0](https://njump.me/nevent1qqsqqzd3l6cky9ag9h0kadxfkj8emq82myee68hdyuennuwjr7ep0scprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk2n8fsn) do Nostr VPN fornece um binário Android ARM64 para sua rede mesh, que usa Nostr para descoberta de pares e sinalização.

### Edufeed {#edufeed-app}

O código-fonte mesclado de [edufeed-app](https://njump.me/nevent1qqsgr4pkwwjwzv849v9pnt4j6g6g99930wfqsrz7gdssnpclv9tfkjqpz3mhxue69uhhyetvv9ujumn8d96zuer9wcg8fmf6) adiciona dicas de relay a reposts kind 16 do [NIP-18](/pt/topics/nip-18/), apara URLs copiadas de pacotes de emojis e usa uma tag h por comunidade em eventos de calendário, com testes do construtor de tags do registro de kinds.

### Bigbrotr {#bigbrotr-bigbrotr}

Em `dev`, ainda sem lançamento, o Bigbrotr adiciona um WebSocket autenticado somente leitura de arquivamento, [consultas de auditoria por HTTP e CLI](https://github.com/BigBrotr/bigbrotr/pull/2781) e enfileiramento sem reinicialização, enquanto [verificações de avistamentos](https://github.com/BigBrotr/bigbrotr/pull/3040) rodam antes dos corpos dos eventos. A descoberta usa [lotes limitados](https://github.com/BigBrotr/bigbrotr/pull/3042) com status de descoberta perdida, e os status de CLI e HTTP [relatam estatísticas de falhas de arquivamento e retentativas pendentes](https://github.com/BigBrotr/bigbrotr/pull/3018) separadamente das falhas de descoberta. Leituras de censo [limitam o uso de memória](https://github.com/BigBrotr/bigbrotr/pull/3044), e edições de visualização, política ou limite [dispensam nova coleta](https://github.com/BigBrotr/bigbrotr/pull/3039). Uma [atualização no layout de armazenamento](https://github.com/BigBrotr/bigbrotr/pull/3006) que exige um novo registro `dev` grava a data da ausência de NIP-77 e separa encerramentos de sessão no meio da auditoria. A branch também [desduplica retentativas de censo](https://github.com/BigBrotr/bigbrotr/pull/3009), oferece [consulta mais barata de IDs de eventos conhecidos](https://github.com/BigBrotr/bigbrotr/pull/3049) para sincronização NIP-77 e executa [novas sondagens horárias do coletor](https://github.com/BigBrotr/bigbrotr/pull/3032) quando uma nova sondagem de relay não tem IDs de eventos e a proveniência está habilitada, mantendo retentativas semanais nos demais casos.

### nostream {#cameri-nostream}

O desenvolvimento em `rewrite/main` serve negentropy do [NIP-77](/pt/topics/nip-77/) para pares configurados após autenticação [NIP-42](/pt/topics/nip-42/) e adiciona um inspetor somente leitura do livro-razão de vendedores. Esse trabalho mantém pedidos de exclusão visados por exclusões posteriores e coordena publicações do mesmo autor com um [pedido de desaparecimento](https://github.com/cameri/nostream/pull/1717) ativo, para que a recusa por desaparecimento persista. Os [workers DVM](https://github.com/cameri/nostream/pull/1699) substitutos aguardam a limpeza e o encerramento dos processos filhos, com filas limitadas de despacho e recuperação. Separadamente, o código-fonte de `main` [confirma os slots armazenados](https://github.com/cameri/nostream/pull/1607) antes de reconhecer gravações substituíveis sem inserção.

### Matrix Nostr Appservice {#haven-organization-matrix-appservice-nostr}

Mesclado em dev, o Matrix Nostr Appservice anexa tags de emoji [NIP-30](/pt/topics/nip-30/) com imagens a notas e respostas. Uma opção de conexão de perfil do Matrix, desativada por padrão e acionada por administradores para perfis existentes, também expõe o nome Nostr verificado ou o npub de um usuário fantasma ([294792a](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/294792a7362df93e5ee76e54b53141ae20e620f1), [4251806](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/4251806439fb11aa636ab4d89e4b392b20d1b024), [72b0785](https://github.com/Haven-Organization/matrix-appservice-nostr/commit/72b078500385d46ad753bce5450557b0c64a35ea)).

### Nostru {#i2dor-nostru}

O ZIP [v0.1.16](https://github.com/i2dor/nostru/releases/tag/v0.1.16) para Chrome do Nostru no GitHub (disponibilidade na Web Store não verificada) adiciona citações em DMs, compartilhamento de publicações, recuperação de perfis e listas de seguidos mais antigos em relays relevantes e Silent Payments opcionais em modo somente observação. A [v0.1.15](https://github.com/i2dor/nostru/releases/tag/v0.1.15) estendeu o recurso [NIP-46](/pt/topics/nip-46/) de [assinatura pelo celular](https://github.com/i2dor/nostru/commit/339e0ccccb8356996cbc6d14b00656b04091f694) para autenticação em relays e tratamento explícito de DMs (sem chaves na extensão, com texto simples em memória até o bloqueio). Versões anteriores adicionaram [destaques](https://github.com/i2dor/nostru/releases/tag/v0.1.14) do NIP-84 (destaque automático desativado) e [comentários de página](https://github.com/i2dor/nostru/releases/tag/v0.1.10) do NIP-22 com ativação opcional e risco de exposição. A [v0.1.8](https://github.com/i2dor/nostru/releases/tag/v0.1.8) passou a remover metadados de fotos antes do upload no envio (rejeitando arquivos impossíveis de limpar) e permitiu replicação Blossom em múltiplos servidores. Já a [v0.1.7](https://github.com/i2dor/nostru/releases/tag/v0.1.7) definiu configurações de relay por conta (com lista separada de recibos de zap) e permitia inicializar contas importadas a partir de listas de relays publicadas. Commits anteriores adicionaram migração de contas locais e declarações assinadas de liberação de nome em nostru.net.

### nostr-double-ratchet {#irislib-nostr-double-ratchet}

Alterações de sincronização [mescladas em dev](https://github.com/irislib/nostr-double-ratchet/commit/a195090d5e73c12bb5e737ff0ea243787ca7a825) permitem que um dispositivo recupere mensagens enviadas por outros dispositivos do mesmo usuário e estabeleça inscrições de dispositivos remetentes a partir de gravações recebidas. Essas mudanças também separam o histórico sincronizado da nova atividade.

### Nostr Emanator {#jooray-nostr-emanator}

No código de backend mesclado em dev, o nostr-emanator adiciona uploads de imagem e vídeo de sua API de publicação e de seu servidor MCP para os servidores [Blossom](/pt/topics/blossom/) de uma conta e oferece suporte a novo pareamento independente de múltiplas contas ([`14c1597`](https://github.com/jooray/nostr-emanator/commit/14c1597401bdf6a72fdc2434983f64ef5158659d), [`9eb77b3`](https://github.com/jooray/nostr-emanator/commit/9eb77b31d5c9605abc97fc4a45ff1bd8abadc7fe)). As sessões de pareamento também se vinculam ao usuário e à conta, junto com a finalidade ([`89206c5`](https://github.com/jooray/nostr-emanator/commit/89206c53202cd321efd4b69e0d69caa44e2ba565)).

### web {#kernlize-web}

Integrado à branch main, o kernlize/web [#197](https://github.com/kernlize/web/pull/197) pede confirmação por padrão em gravações no Nostr, com permissões por tempo limitado para gravações comuns que são descartadas ao fechar a janela ou trocar de conta. Exclusões e substituições de endereço exigem aprovação separada.

### Elixir Echo {#leag1234-elixirecho}

O Elixir Echo integrou canais de informação com papéis de proprietário e moderador à sua [branch padrão](https://github.com/leag1234/elixirecho/commit/503753cd5fe0593ab94d779ebdba4754349c61d0) ([commit 5e4b9b2](https://github.com/leag1234/elixirecho/commit/5e4b9b23e09d1c4dadb5be08d74ebc1715aa6f7a)), adicionando links de convite e atualizações no diretório público e na busca. Nela, dispositivos pessoais vinculados sincronizam fixações e estado de arquivamento de conversas e canais pelo canal privado de relay Nostr do Elixir Echo, com o [estado de arquivamento de canais persistido](https://github.com/leag1234/elixirecho/commit/8d0c9918bd8dd511edd922246c6766f4228d0216) após reinicializações. Outros commits na branch main ([commit 0a62472](https://github.com/leag1234/elixirecho/commit/0a624722f0292474907ff69de0c286e95f20fd44), [commit 51435f8](https://github.com/leag1234/elixirecho/commit/51435f8936a6c26031b858bf7fe4fc9c586693f4) e [commit 44b7dd4](https://github.com/leag1234/elixirecho/commit/44b7dd4dab6877631b9892983686bb8ae1a80c88)) trazem atualizações de confiabilidade. Um dispositivo recém-vinculado recebe os destinos de push da conversa para que suas mensagens possam despertar os destinatários, e o Echo testa e substitui sockets de relay obsoletos na retomada no Android. O armazenamento por conversa preserva uma cópia legível anterior e pode repor mensagens posteriores a partir dos relays, enquanto a implantação e o lançamento permanecem sem verificação.

### Nostra Desktop {#lontivero-nostra}

Ainda sem lançamento, `master` adiciona favoritos, reconexão de relays, DMs [NIP-17](/pt/topics/nip-17/) com autenticação [NIP-42](/pt/topics/nip-42/) e [artigos seguidos](https://github.com/lontivero/Nostra/pull/81) ([NIP-23](/pt/topics/nip-23/)). O cliente acompanha [contagens de interação roteadas por outbox](https://github.com/lontivero/Nostra/pull/95), dependentes de relay, e renderiza [reposts válidos com evento incorporado](https://github.com/lontivero/Nostra/pull/93) sem buscar os alvos. A branch não lançada também inclui um [painel de tráfego de relays em tempo real](https://github.com/lontivero/Nostra/pull/96), [regras locais de spam em CEL](https://github.com/lontivero/Nostra/pull/97) editáveis sem formato entre clientes e [colunas lado a lado arrastáveis e reordenáveis](https://github.com/lontivero/Nostra/pull/99) para feed, threads, autores e páginas da barra lateral. Novos eventos públicos recebem [tags de cliente NIP-89](https://github.com/lontivero/Nostra/pull/100) por padrão, com opção de desativação por conta, excluindo DMs e autenticação de relay.

### White Noise Android {#marmot-protocol-whitenoise-android}

O [merge do build 33](https://github.com/marmot-protocol/whitenoise-android/pull/6513) do White Noise Android traz código selecionado de `develop` como desenvolvimento em `master`, ainda não integrado a `develop` (sem lançamento público verificado). Essa mudança remove os backups via [Blossom](/pt/topics/blossom/) e a restauração por palavras de recuperação (os uploads permanecem), além de adicionar remoção de membros em lote e revisões de enquetes em andamento. Em `develop`, ainda sem lançamento, [merges](https://github.com/marmot-protocol/whitenoise-android/pull/6466) adicionam roteamento via Orbot/Tor/SOCKS5 (contornável pelo push do Firebase), digitação local de destinatários, prévias de reparo de relays, [downloads de mídia na chegada](https://github.com/marmot-protocol/whitenoise-android/pull/6584) com controle para dados móveis, novas tentativas de [sincronização em grupos movimentados](https://github.com/marmot-protocol/whitenoise-android/pull/6568) e [manutenção em segundo plano](https://github.com/marmot-protocol/whitenoise-android/pull/6566) para celulares recém-vinculados. Conteúdo HTML abre como [texto sanitizado no app](https://github.com/marmot-protocol/whitenoise-android/pull/6547), sem scripts, rede, arquivos nem abertura ou encaminhamento externo. A [configuração de agentes Marmot](https://github.com/marmot-protocol/whitenoise-android/pull/6550) exige um host Linux ou Apple silicon sempre ligado. Ainda aberto, o [PR #6603](https://github.com/marmot-protocol/whitenoise-android/pull/6603) mostraria e limitaria relays de diretório opcionais antes da configuração de conta ou assinador, com risco de não localizar registros. Já o [PR #6592](https://github.com/marmot-protocol/whitenoise-android/pull/6592), também aberto, adicionaria as Configurações de Agentes de IA com direitos autodeclarados por agentes em conversas compartilhadas, comparação de chave completa e uma marcação local não sincronizada para agentes próprios que não altera permissões.

### White Noise macOS {#marmot-protocol-whitenoise-mac}

Em `develop`, ainda sem lançamento (versão instalada não verificada), o White Noise macOS integra o recurso de acessibilidade [Leitura em Voz Alta](https://github.com/marmot-protocol/whitenoise-mac/pull/1579) para conversas privadas, a supressão do processamento automático de mídias recebidas no Modo de Isolamento, o bloqueio do app por Touch ID ou senha do Mac, a limpeza de mensagens temporárias entre perfis e atualizações locais do estado de substituição de conversas do [Marmot](/pt/topics/marmot/) ([#1431](https://github.com/marmot-protocol/whitenoise-mac/pull/1431), [#1428](https://github.com/marmot-protocol/whitenoise-mac/pull/1428), [#1469](https://github.com/marmot-protocol/whitenoise-mac/pull/1469), [#1464](https://github.com/marmot-protocol/whitenoise-mac/pull/1464), [#1525](https://github.com/marmot-protocol/whitenoise-mac/pull/1525)). Propostas abertas executariam consultas NIP-05 de domínio puro e de `name@domain` em Nova Conversa, Novo Grupo e Adicionar Membros apenas mediante solicitação explícita, não ao digitar ou colar ([#1576](https://github.com/marmot-protocol/whitenoise-mac/pull/1576)), e adicionariam os modos por conversa Todas as Mensagens ou Apenas Menções Diretas, mantidos após silenciamentos temporários ([#1575](https://github.com/marmot-protocol/whitenoise-mac/pull/1575)).

### Cliente de grupos Agora {#maxgfr-agora}

O protótipo do cliente de grupos Agora (distinto do Agora Spot) integrou à sua branch padrão uma fila offline que publica grupos, endossos e admissões assim que os relays Nostr retornam, além de backups criptografados de grupos ativados por opção em armazenamento escolhido para um segundo dispositivo (PRs [#47](https://github.com/maxgfr/agora/pull/47) e [#48](https://github.com/maxgfr/agora/pull/48)).

### NostrPC {#mnpezz-nostrpc}

[Integrado à branch dev](https://github.com/Mnpezz/NostrPC/commit/13a3e38b455c6e0236a98edd8c4c13e43e69b8a0), o NostrPC adiciona login remoto por [NIP-46](/pt/topics/nip-46/) e código QR com reconexão a bunkers salvos, além de modos públicos explícitos de drive e pasta com URLs públicas de PC, separados do armazenamento criptografado ([`359cc05`](https://github.com/Mnpezz/NostrPC/commit/359cc05f116aa1bb3249ff92820cdf4ad709a8a3), [`404ded2`](https://github.com/Mnpezz/NostrPC/commit/404ded20d024dbde325d582ea3df62aae199c305)).

### nostr-push-server {#nogringo-nostr-push-server}

Alterações [integradas à branch dev](https://github.com/nogringo/nostr-push-server/commit/76e79e054b3e6810f3db8368c47c1548691339cb) criptografam notificações push quando um app que se inscreve fornece chaves de dispositivo, enquanto inscrições existentes sem chave mantêm o comportamento anterior.

### Bitchat {#permissionlesstech-bitchat}

Em `main`, ainda sem lançamento, o [reforço de segurança](https://github.com/permissionlesstech/bitchat/pull/3097) oculta a presença automática de localização no Modo Stealth e vincula ações de localização a identidades completas de assinatura, separando os circuitos Tor de publicação e caixa de entrada de gift-wrap e definindo relays com Tor integrado como padrão para DMs. O Modo Stealth interrompe as [inscrições de geohash](https://github.com/permissionlesstech/bitchat/pull/3122) via Tor (canais explícitos permanecem). O [bloqueio](https://github.com/permissionlesstech/bitchat/pull/2756) limpa DMs na fila e suprime confirmações de leitura (envios em andamento não têm nova tentativa). [Interromper a ponte](https://github.com/permissionlesstech/bitchat/pull/3107) descarta as filas da rede mesh pública para o Nostr. A [mídia automática e a inicialização Nostr em grupos](https://github.com/permissionlesstech/bitchat/pull/2979) exigem autenticação do remetente do convite (grupos legados permanecem manuais), enquanto o iPad ganha [tela dividida nativa e atalhos de teclado](https://github.com/permissionlesstech/bitchat/pull/3129).

### Grimoire {#purrgrammer-grimoire}

No Grimoire, `main` adiciona cartões distintos para eventos de ordem e recibo do Scruple P2P, além de cartões de avaliação e um cartão legível para a configuração de gorjetas em rascunho do kind 10022 ([#548](https://github.com/purrgrammer/grimoire/pull/548), [#549](https://github.com/purrgrammer/grimoire/pull/549), [#550](https://github.com/purrgrammer/grimoire/pull/550)).

### Scruple Talk {#scruple-money-scruple-talk}

Com código mesclado em `main`, o Scruple Talk adiciona suporte no servidor de fórum para gorjetas protegidas em publicações e habilita a admissão com eCash em mainnet na base de código do fórum ([#18](https://github.com/scruple-money/scruple-talk/pull/18), [#19](https://github.com/scruple-money/scruple-talk/pull/19)). Ambas as mudanças cobrem o código-fonte mesclado em `main`, sem implantação ativa verificada.

### Aplicativos @twig {#tami1a84-message}

O PR [#28](https://github.com/tami1A84/message/pull/28) do @twig Message adia buscas automáticas de verificação NIP-05 e imagens de emojis personalizados para interlocutores desconhecidos até que sejam adicionados aos contatos ou respondidos, mantendo-as ativas para a própria identidade do usuário e para contatos existentes. Em `main`, quatro repositórios @twig adicionam uma opção oculta de primeiro login por [NIP-07](/pt/topics/nip-07/) ou [NIP-46](/pt/topics/nip-46/) e listas de bloqueio de kind 10000 armazenadas em relays: [Message](https://github.com/tami1A84/message/pull/18) publica e consome essas listas, [Calendar](https://github.com/tami1A84/calendar/pull/16) e [Invitation](https://github.com/tami1A84/invitation/pull/16) filtram solicitações, e [Emoji](https://github.com/tami1A84/emoji/pull/12) filtra a descoberta. O [Twig Post](https://github.com/tami1A84/post/pull/96) substitui as buscas iniciais de 14 dias em `main` pela retomada incremental por relay do feed de contas seguidas, sobrepondo o último cursor e avançando somente após o fim dos eventos armazenados.

### @twig Invitation {#tami1a84-invitation}

O @twig Invitation mesclou alterações no código-fonte que permitem a anfitriões anexar enquetes [NIP-88](/pt/topics/nip-88/) ([#7](https://github.com/tami1A84/invitation/pull/7)). Essa mudança nas enquetes é verificada apenas por testes no código-fonte. Em uma mesclagem independente em main, sem build implantado confirmado, o PR [#23](https://github.com/tami1A84/invitation/pull/23) adota o mesmo esquema de avanço de cursor após o fim dos eventos armazenados e sobreposição de dois dias que [Calendar #25](https://github.com/tami1A84/calendar/pull/25), aplicando cursores separados por relay e consulta para convites, confirmações de presença e exclusões.

### @twig Photo {#tami1a84-photo}

Em `main`, ainda sem lançamento, as novas entradas de álbuns compartilhados visíveis por link no Photo usam eventos Nostr públicos compatíveis com o Invitation (com adições restritas a membros), mantendo privados os álbuns criptografados existentes ([#15](https://github.com/tami1A84/photo/pull/15)). O [Invitation #17](https://github.com/tami1A84/invitation/pull/17) exibe esses álbuns no Photo para organizadores e respondentes elegíveis. Quando os hosts listados estão indisponíveis, os uploads usam hosts [Blossom](/pt/topics/blossom/) padrão ([#21](https://github.com/tami1A84/photo/pull/21), [#23](https://github.com/tami1A84/photo/pull/23), [#26](https://github.com/tami1A84/photo/pull/26), [#28](https://github.com/tami1A84/photo/pull/28)). Os leitores de álbuns e biblioteca acompanham cursores de fim dos eventos armazenados por relay para leituras incrementais e aplicam exclusões ([#30](https://github.com/tami1A84/photo/pull/30)).

### @twig Post {#tami1a84-post}

Em main, o @twig Post adiciona redação, pré-visualização, publicação e edição de artigos de kind 30023 (preservando outras tags), além de uploads de vídeo que removem metadados de captura incorporados antes do envio ([#93](https://github.com/tami1A84/post/pull/93), [#94](https://github.com/tami1A84/post/pull/94), [#95](https://github.com/tami1A84/post/pull/95), [#75](https://github.com/tami1A84/post/pull/75), [#81](https://github.com/tami1A84/post/pull/81)). Uma mesclagem em main agrupa filtros de leitura separados em um único WebSocket por relay (diferente dos cursores de leitura por relay do #96), enfileirando requisições e aplicando backoff diante de recusas de inscrição dos relays ([#97](https://github.com/tami1A84/post/pull/97)). Em execuções do mantenedor com 200 contas seguidas e 15 relays (apenas testes unitários e relays simulados), o agrupamento reduziu as aberturas de conexão de 32 para 15 na reconexão e de 34 para 15 a partir do zero. Outra mesclagem em main verifica os valores cotados nas faturas de zap e evita nova tentativa imediata diante de status de pagamento incerto ([#98](https://github.com/tami1A84/post/pull/98)).

### @twig Relay {#tami1a84-relay}

O @twig Relay mesclou atualizações no código-fonte para fazer backup local de eventos públicos assinados em JSONL e republicá-los seletivamente em novos relays antes de alterar listas de relays. Também amplia a navegação no arquivo combinado com solicitações de exclusão e adiciona login secundário por bunker ou extensão de navegador ([#22](https://github.com/tami1A84/relay/pull/22), [#26](https://github.com/tami1A84/relay/pull/26), [#30](https://github.com/tami1A84/relay/pull/30)).

### Nostr Spring Boot Starter {#theborakompanioni-nostr-spring-boot-starter}

O trabalho sem tag no branch `devel` adiciona armazenamento configurável de eventos em SQLite/PostgreSQL com entrega em tempo real entre processos no PostgreSQL, além do tratamento de solicitações de desaparecimento [NIP-62](/pt/topics/nip-62/) no relay de exemplo e na lista de permissão ([#275](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/275)) que, quando habilitado, [não encaminha eventos tratados aos inscritos](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/ecea25ceb00cd4958a219e778ed79fc2d94a85e0). Inclui uma [API de plugins de relay](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/284) experimental (decisões, publicação, comandos personalizados e leituras), [limites de taxa](https://github.com/theborakompanioni/nostr-spring-boot-starter/pull/286) no relay de exemplo e um [conector loopback exclusivo para operadores](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/5983414d5483213e71cb924a6ffe12a2090529e3) opt-in, reconhecível por plugins. Quando baseado em banco de dados, um plugin opt-in de permissão e banimento de chaves públicas [aplica alterações entre processos](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/f8855b4499ad6579fb9aa27f53ebef6c95046f92) sem atualização em memória, embora a migração de tabela exija readicionar as entradas existentes da lista de permissão. O relay [serve metadados NIP-11](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/82126c00b2c5b175e5e2e15b2bd3a9ecb87aba76) sob caminhos de contexto do Spring, enquanto o AUTH do relay [mantém uma única resposta NIP-42 bem-sucedida](https://github.com/theborakompanioni/nostr-spring-boot-starter/commit/fcfe7b76254df949e19d172c199a5b3323dad03a) caso um listener da aplicação falhe depois.

### Safebox Acorn {#trbouma-safebox-acorn}

Com alterações [mescladas na dev](https://github.com/trbouma/safebox-acorn/commit/5fe862eda9358ad10f40e9c416ed241407a2fccd) ([`64ae210`](https://github.com/trbouma/safebox-acorn/commit/64ae2103056b9d8fd27f1924c6a0786644c0a004)), o Safebox Acorn verifica registros independentes de aplicativo antes de atualizar o índice e permite migrar de snapshots anteriores. A última versão íntegra sobrevive a gravações interrompidas. Na branch padrão main, um [commit ainda não lançado](https://github.com/trbouma/safebox-acorn/commit/daf0c06b87110f2b41886683835450e674f21315) consolida registros Clear elegíveis após o pagamento, preservando os saldos em sats e o troco do cliente. Esse commit grava um checkpoint criptografado mantido em relays e verifica o registro substituto antes de retirar os originais de uso.

### BitBlik {#bit-blik-bitblik}

Alterações [mescladas na dev](https://github.com/bit-blik/bitblik/commit/60ee49e2f35f262db8cf11407dffbf906f6cef26) fazem com que os chats de disputa e depósito ampliem a busca retroativa para desvios de timestamp do [NIP-17](/pt/topics/nip-17/) e consultem relays na atualização manual. A branch dev também mantém ofertas em disputa acessíveis até um reembolso do maker e adiciona ferramentas de publicação de builds no Nostr ([`08bc8b9`](https://github.com/bit-blik/bitblik/commit/08bc8b938eb6bf0652a4e59742a564bd8ce9f518), [`bfe13bf`](https://github.com/bit-blik/bitblik/commit/bfe13bf54ca98f5d04a3a4b484c6dbdd812c7640), [`16ed2a7`](https://github.com/bit-blik/bitblik/commit/16ed2a79f421c5043540d2f77c9b9efe1bb86add)). Separadamente, o BitBlik publicou quatro versões assinadas do coordenador e do painel para Linux x86_64. As versões [0.14.1](https://njump.me/nevent1qqsyxpl267nml29ltdwg3c7ht9uql2t3jc536e0zjyy4npthajhwd0spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq9v09hs) e [0.14.2](https://njump.me/nevent1qqs0gm56ruu5g4v79hxhdarg9ctdwgfmakad5tyugka36l34qhhqhwspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq640z94) adicionam fallback de conectividade para relays do coordenador e de NWC sem alterar as listas de relays anunciadas. Já a [0.14.3](https://njump.me/nevent1qqswfl6plme4k6c0uy0nh4c4ecc6h84pw7cynse3xf6znmym28atn8spz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtq2xadnh) reconcilia pagamentos BOLT12 atrasados e retoma ofertas travadas, enquanto a [0.14.4](https://njump.me/nevent1qqs0dthv0x5kdqsx8aaag28yp3ynvhg20ps4n4tv7y0e8xhy2ksdyhspz3mhxue69uhhyetvv9ujumn8d96zuer9wcq32amnwvaz7tmjv4kxz7fwv35hgar09ec82cszyz69pu4g0ufj06d9v2xf0y5xcm2yg8e7jwlcu027gxtwj3xfrcdtquya97f) pede às carteiras compatíveis que apliquem o limite de taxa BOLT11 por meio da extensão aberta de limite de taxas do NIP-47. A aplicação desse limite exige suporte da carteira.

### Buzz {#block-buzz}

Buzz criou a tag [relay-v0.5.0](https://github.com/block/buzz/tree/relay-v0.5.0) sem uma GitHub Release, embora os [padrões de Compose/Helm](https://github.com/block/buzz/pull/10695) confirmem sua imagem de relay publicada no GHCR (gateway hospedado e implantações em produção não verificados). O [histórico de versões](https://github.com/block/buzz/pull/10694) registra que o Compose foi testado e o Helm não, que atualizações a partir da 0.3.0 exigem passar primeiro pela 0.4.0 e que armazenamentos que já estiveram abaixo da 0.3.0 requerem limpeza antes da atualização. A tag remove o OpenSearch Serverless, pagina a [busca HTTP](https://github.com/block/buzz/pull/10682) pulando resultados inacessíveis e expande os [planos de exclusão](https://github.com/block/buzz/pull/10577) para toda a implantação, com novas tentativas limitadas por prazo no provedor de identidade. Inclui ainda uma [CLI de operador](https://github.com/block/buzz/pull/10684) NIP-98 apenas em código-fonte, [remoção de agentes](https://github.com/block/buzz/pull/10561) pelo papel de proprietário com transferência do último proprietário e [tags `p` e chaves de thread](https://github.com/block/buzz/pull/10467) em webhooks, além de [busca autenticada por nome indexado](https://github.com/block/buzz/pull/10675) para canais listados elegíveis em bindings frios (relays mais antigos podem precisar de novas tentativas). Sua [consulta assinada do próprio papel](https://github.com/block/buzz/pull/10671) via NIP-98 (NIP-SR) retorna o papel de equipe kind 39012 do chamador sem conceder autoridade nem enumerar a equipe. Como complemento, o [Buzz App v1.0.24-preview.5](https://github.com/block/buzz-app/releases/tag/v1.0.24-preview.5) é um pré-lançamento. Separadamente, `main` [fixa um canal resolvido](https://github.com/block/buzz/pull/10630) em webhooks opt-in, [acompanha respostas não lidas em threads de DMs em grupo](https://github.com/block/buzz/pull/10648), [mantém as posições de leitura dos proprietários](https://github.com/block/buzz/pull/10655) em publicações retransmitidas por agentes e [publica a descoberta de grupos](https://github.com/block/buzz/pull/10649) antes dos avisos de membros. Já o desenvolvimento em `fix/put-user-discovery-before-notice`, ainda não integrado a `main`, [ordena cada aviso antes de entradas posteriores](https://github.com/block/buzz/pull/10659).

### ContextVM SDK {#contextvm-sdk}

O [ContextVM](/pt/topics/contextvm/) SDK mesclou atualizações no código-fonte de seu transporte Nostr que verificam se as requisições recebidas vêm de remetentes autorizados e confirmam que as respostas são direcionadas aos destinatários esperados ([#137](https://github.com/ContextVM/sdk/pull/137), [#138](https://github.com/ContextVM/sdk/pull/138)).

### Swarm {#hivetalk-swarm}

Alterações no servidor mescladas na main ([#96](https://github.com/HiveTalk/swarm/pull/96), [#103](https://github.com/HiveTalk/swarm/pull/103)) anunciam suporte a uploads e alinham as verificações de autorização entre as rotas de upload. Elas também aceitam tanto a codificação base64url atual quanto codificações legadas.

### Iris Chat {#irislib-iris-chat-rs}

No código-fonte do motor de protocolo [mesclado na dev](https://github.com/irislib/iris-chat-rs/commit/9ad219a8ba58321b612bbe9cbfecdb3926179666), envios para dispositivos próprios são direcionados a um único dispositivo sem enfileirar para destinos inalcançáveis, e dispositivos irmãos não aprovados não precisam mais receber essa resposta de sincronização.

### White Noise iOS {#marmot-protocol-whitenoise-ios}

White Noise iOS mesclou atualizações no código-fonte que exibem avisos de conectividade e de informações de relays com reparos propostos nas configurações. Essas atualizações também enviam solicitações de exclusão de KeyPackage aos relays relevantes, sem garantias quanto à retenção, e apagam mensagens excluídas para todos durante a limpeza de cache ([#1640](https://github.com/marmot-protocol/whitenoise-ios/pull/1640), [#1698](https://github.com/marmot-protocol/whitenoise-ios/pull/1698), [#1692](https://github.com/marmot-protocol/whitenoise-ios/pull/1692)). A proposta aberta [#1800](https://github.com/marmot-protocol/whitenoise-ios/pull/1800) resolveria notas e artigos públicos do Nostr compartilhados no chat e abriria cartões nativos de pré-visualização em um leitor integrado, no qual imagens remotas aguardam consentimento explícito do usuário.

### MiniPod {#minipodnet-minipod}

No aplicativo de clipes MiniPod, o código-fonte mesclado na dev habilita [notificações para cada conta Nostr conectada no dispositivo](https://github.com/MiniPodNet/MiniPod/commit/4f8dd9e049eaf9eedb91a86ab5250724bcd37a9e) junto com atualizações de mensagens privadas no Android, no iOS e na web. O código também inclui clipes no modo somente eu e a exclusão dos próprios clipes privados ([commit 47a9679](https://github.com/MiniPodNet/MiniPod/commit/47a9679c08c13e6f3dd27d396fe77edc96779c79)).

### Mostro {#mostrop2p-mostro}

Operadores do Mostro com maker bond habilitado mantêm um bond vinculado quando um maker rotaciona a identidade em [uma alteração integrada à main](https://github.com/MostroP2P/mostro/pull/1198). Em paralelo, [um pull request aberto de verificação na inicialização](https://github.com/MostroP2P/mostro/pull/1217) exigiria um token configurado quando o RPC administrativo estivesse ativado em um endereço não loopback. O loopback local e o RPC desativado continuam suportados.

### nostr-tools {#nbd-wtf-nostr-tools}

Em merges para `master`, com entrega do pacote e implantação em clientes não verificadas, o [PR #619](https://github.com/nbd-wtf/nostr-tools/pull/619) faz com que subscrições de metadados de grupo do [NIP-29](/pt/topics/nip-29/) enviem requisições, e o [PR #620](https://github.com/nbd-wtf/nostr-tools/pull/620) respeita `fetch` fornecido pelo app em consultas de informações de relay. Alterações separadas [preservam os dois-pontos em identificadores de endereço](https://github.com/nbd-wtf/nostr-tools/pull/621) e [mantêm termos de busca compatíveis em filtros mesclados](https://github.com/nbd-wtf/nostr-tools/pull/623), enquanto o [PR #625](https://github.com/nbd-wtf/nostr-tools/pull/625) declara caminhos de exportação para módulos existentes de [NIP-40](/pt/topics/nip-40/), [NIP-47](/pt/topics/nip-47/), [NIP-55](/pt/topics/nip-55/) e [NIP-77](/pt/topics/nip-77/). Outros merges em `master` permitem concluir a [assinatura NIP-46 pendente](https://github.com/nbd-wtf/nostr-tools/pull/627) após trocas de relay e [encerram subscrições abortadas do pool](https://github.com/nbd-wtf/nostr-tools/pull/628) nos relays sem derrubar conexões compartilhadas. Ainda aberto, o [PR #630](https://github.com/nbd-wtf/nostr-tools/pull/630) limpa o temporizador obsoleto de conclusão de eventos armazenados quando uma subscrição de relay se encerra, evitando disparos após o encerramento e preservando a nova tentativa de NIP-42 AUTH depois de uma assinatura lenta. [Dois testes de regressão](https://github.com/nbd-wtf/nostr-tools/pull/630/files) exercitam ambos os caminhos, embora um assinador que nunca responda ainda possa exigir cancelamento explícito do chamador.

### Nostr Mail Client {#nogringo-nostr-mail-client}

Em `main` ainda sem lançamento (implantação em produção não verificada), o Nostr Mail Client [separa os padrões de publicação](https://github.com/nogringo/nostr-mail-client/commit/636cbaee18c81c49a3f7742cb57e5547d4989607) das sugestões de configuração para novas contas. Cada uma recebe três servidores padrão por lista: relays públicos, relays de DM e [Blossom](/pt/topics/blossom/). Para contas existentes, o [reenvio de listas](https://github.com/nogringo/nostr-mail-client/commit/42728fe24e6e9800e5e8d6b9a271e4dc6d774457) na inicialização republica listas assinadas em cache de relays de DM/privados e de Blossom ausentes dos relays outbox. Os commits [9f03316](https://github.com/nogringo/nostr-mail-client/commit/9f03316e2b24bb941137a55f418efff3471dec66) e [f0c7158](https://github.com/nogringo/nostr-mail-client/commit/f0c71583a0160663ddb793c8f97f95287fee0bd8) recorrem a outros servidores Blossom para fotos de perfil indisponíveis.

### Keep {#privkeyio-keep-android}

No Android, o código-fonte limpa políticas de assinatura na desconexão, [bloqueia a restauração de permissão/confiança após revogação de aprovação](https://github.com/privkeyio/keep-android/pull/715) em `main` e mantém os shares antigos até que [cópias migradas](https://github.com/privkeyio/keep-android/pull/712) legíveis coincidam. O código integrado em `main` [pareia um app por URL bunker NIP-46](https://github.com/privkeyio/keep-android/pull/720) (apps afetados fazem pareamento individual) e adiciona [vinculação de permissão/confiança](https://github.com/privkeyio/keep-android/pull/716) à conta ativa, recusando titularidade ausente ou incompatível. As [notificações de app/tipo](https://github.com/privkeyio/keep-android/pull/721) em segundo plano omitem o conteúdo (mantendo os payloads intactos), e [aprovações de requisição única](https://github.com/privkeyio/keep-android/pull/723) restauram kind/conteúdo e destinatário.

### MyEditor {#rinbal-my-editor}

No desenvolvimento do [MyEditor](https://github.com/rinbal/my_editor/pull/78) em `dev`, ainda não integrado a `main`, o cliente exibe o texto local como privado ou publicado de forma pública, enquanto Markdown e rascunhos criptografados carregam a identidade de publicação para que avisos de substituição funcionem em novos dispositivos sem correspondência em relay ([#74](https://github.com/rinbal/my_editor/pull/74)).

### rust-nostr {#rust-nostr-nostr}

O código-fonte ainda não lançado do rust-nostr em `master` [desbloqueia novos relays e requisições](https://github.com/nostrdevkit/nostr/pull/1555) durante uma reconciliação travada, [marca relays como encerrados](https://github.com/nostrdevkit/nostr/pull/1552) após panics de configuração e ordena os TLVs do [NIP-19](/pt/topics/nip-19/) [por tipo em ordem crescente](https://github.com/nostrdevkit/nostr/pull/1554) sem alterar a decodificação. Seus backends LMDB/SQLite/em memória [rejeitam gift wraps](https://github.com/nostrdevkit/nostr/pull/1559) e reenvios para chaves após um vanish do NIP-62. Nesse código ainda não lançado, atualizações integradas de interoperabilidade adicionam a gramática e o parsing de URI de nó de destino de pagamento do NIP-A3 em [#1562](https://github.com/nostrdevkit/nostr/pull/1562) (sem fluxo de pagamento no SDK), tratam `UNSUPPORTED_ENCRYPTION` do NIP-47 NWC em [#1561](https://github.com/nostrdevkit/nostr/pull/1561) e cobrem casos-limite de NIP-53/NIP-60 em [#1560](https://github.com/nostrdevkit/nostr/pull/1560), com contexto adicional em [#1467](https://github.com/nostrdevkit/nostr/pull/1467).

### Nostr.watch {#sandwichfarm-nostr-watch}

Nostr.watch integrou ao código-fonte uma busca unificada para o site com filtros de NIP e país. Essa busca abrange endereços e operadores de relays, além de software. Sua API de estado também aceita nomes curtos de rede desconhecidos sem descartar relatórios, e um Napplet somente leitura traz visualizações Live de relays para um shell ([#1095](https://github.com/sandwichfarm/nostr-watch/pull/1095), [#1093](https://github.com/sandwichfarm/nostr-watch/pull/1093), [#1091](https://github.com/sandwichfarm/nostr-watch/pull/1091)).

### Shopstr {#shopstr-eng-shopstr}

O [código-fonte integrado](https://github.com/shopstr-eng/shopstr/pull/1095) atribui endereços únicos a novos anúncios, preserva IDs e tags desconhecidas em edições e novas tentativas, respeita exclusões no feed apesar de cópias em relays e mantém listas assinadas de relays somente leitura ou somente escrita. Em `main`, checkout, carrinhos e precificação MCP [aplicam o controle de estoque Gamma/NIP-99](https://github.com/shopstr-eng/shopstr/pull/1142) com fallback para quantidade legada, bloqueando cotações pagáveis em caso de esgotamento, enquanto [My Listings](https://github.com/shopstr-eng/shopstr/pull/1096) inclui itens filtrados pelo marketplace para edição ou exclusão.

### @twig Calendar {#tami1a84-calendar}

Em `main` (testes do mantenedor no código-fonte, implantação em produção não verificada), o PR [#26](https://github.com/tami1A84/calendar/pull/26) do @twig Calendar restringe consultas de subscrição a relays públicos aprovados, aceitando até três dicas aprovadas de relay vindas de endereços de evento em URLs sob um limite geral de 16 relays, de modo que eventos presentes apenas em relays excluídos podem ficar ausentes. Com [Invitation #23](https://github.com/tami1A84/invitation/pull/23), o PR [#25](https://github.com/tami1A84/calendar/pull/25) avança cursores separados por relay/consulta apenas no fim dos eventos armazenados, usando uma sobreposição de dois dias e atualizações completas periódicas para eventos mais antigos que chegam depois. O Calendar remove metadados de localização de arquivos MP4/MOV antes do compartilhamento via [Blossom](/pt/topics/blossom/) e baseado em relays, e o PR [#20](https://github.com/tami1A84/calendar/pull/20) descreve a recusa de envios quando a limpeza não é suportada ou falha, para que o original não seja enviado.

### Snort {#v0l-snort}

Na branch main, o Snort deixa de substituir listas publicadas não lidas e mantém outros relays durante edições ([41e3f88](https://github.com/v0l/snort/commit/41e3f88d56cf2f2ff184a127a17b131c0e4351de), [97ccb35](https://github.com/v0l/snort/commit/97ccb356364e297d74a2bfb2247e098993778d69), [3f3f63b](https://github.com/v0l/snort/commit/3f3f63b48d8fe0afc8786b9c64ccb65c335fa30f)). Esses commits também filtram gift wraps inválidos antes que cheguem à lista de conversas. Em [04d5ffc](https://github.com/v0l/snort/commit/04d5ffc03772ab52f871b8af864d58d39ca1ed88), o Snort recupera mensagens criptografadas com timestamps externos de gift wrap mais antigos após reiniciar, como demonstram o código-fonte e a cobertura de regressão em main. Todos os quatro commits permanecem fora da branch de produção snort-prod, e v0.5.7 é apenas um rótulo no changelog do código-fonte.

### DTAN {#v0l-dtan-server}

O [código-fonte do DTAN](https://github.com/v0l/dtan-server/commit/fa16e22c89476f84404e6bdbf4cebdd7d63ae01d) já existente atualiza a sincronização de metadados de torrents no Nostr para paginar a recuperação de histórico, com ou sem Negentropy, e aplicar backoff diante de limites dos relays. Nenhuma release com tag ou implantação em instância foi verificada.

### kili {#jodobear-kili}

Alterações mescladas na branch master em [#55](https://github.com/jodobear/kili/pull/55) resolvem ponteiros públicos nevent e naddr em filtros exatos de consulta e dicas ordenadas de relays, sem abrir nenhum socket.

### Iris Games {#mmalmi-iris-games}

O [código-fonte](https://github.com/mmalmi/iris-games/commit/57404a8619defd107e79dea9c4739fdc27ef5217) não lançado do Iris Games mantém as pré-visualizações locais enquanto permite que usuários autenticados confirmem o compartilhamento de arquivos GLB 3D como [listagens kind 30402](https://github.com/mmalmi/iris-games/blob/57404a8619defd107e79dea9c4739fdc27ef5217/docs/items.md) públicas no Nostr para descoberta pelo grafo social. Um [commit posterior](https://github.com/mmalmi/iris-games/commit/eb1b52acc4785a6ad58f4b1e7af760aeb28c75b4) verifica o armazenamento no Hashtree antes de informar sucesso.

### openfrost {#open-frost-openfrost}

No código de [integração com o macOS](https://github.com/Open-FROST/openfrost/pull/82) mesclado em main, uma camada de rede da carteira executa coordenação em tempo real por meio de sessões de relay Nostr em relays WebSocket seguros configurados, usando workers limitados e lógica de reconexão. Nem essa integração nem uma alteração separada de temporização ([#85](https://github.com/Open-FROST/openfrost/pull/85)) adiciona uma tela de carteira.

### Manifest (nostrig) {#manifest-nostrig}

O Manifest (nostrig) projeta issues, PRs e patches [NIP-34](/pt/topics/nip-34/) em itens de trabalho compatíveis com Beads, ao lado do Gitea. Commits de desenvolvimento adicionam [comandos de quadro baseados em relays](https://github.com/chebizarro/nostrig/commit/bcdade808bb3ab190dffc08f1b9223de6556fa7a) e [listagem e publicação de escalonamentos](https://github.com/chebizarro/nostrig/commit/d043227fd66592a395b2bdf63607b1c305fdc5b6), sem release assinada verificada.

### Hibiki {#chiefmonkeyart-torii-hibiki}

Hibiki, um feed Nostr para navegador com ranqueamento local, tem um [anúncio de repositório NIP-34 assinado](https://njump.me/nevent1qqs89hwneqmazt8spyhrnzlvdej90shldrt36fmjnhkmjkj33cc95zqpz3mhxue69uhhyetvv9ujumn8d96zuer9wc9l6rhz) e [código-fonte de assinador remoto NIP-46](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/22) mesclado anteriormente (verificado pelo mantenedor no Chromium com um assinador substituto, sem verificação em aplicativos assinadores reais). O código-fonte mesclado adiciona o painel completo de perfil e reduz o uso de memória em perfis grandes ([v0.2.19](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/25)), substitui o menu de compartilhamento por ações de copiar link, endereço Nostr e repost/citação inline ([v0.2.20](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/26)) e, em main, habilita publicação assinada com um toque e recuperação de ações com falha ([#27](https://github.com/ChiefmonkeyArt/torii-hibiki/pull/27), com tag [v0.2.21](https://github.com/ChiefmonkeyArt/torii-hibiki/tree/v0.2.21) no código-fonte, sem [release no GitHub](https://github.com/ChiefmonkeyArt/torii-hibiki/releases) empacotada). Zaps com carteira conectada mantêm pedidos explícitos de confirmação e limites onde configurados.

### Hermes Chat {#relay-ngit-hermes-chat}

O Hermes Chat, protótipo de desktop para Nostr abordado pela primeira vez na [edição 54](/en/newsletters/2026-12-23-newsletter/#nip34-discovery-30-hermes-chat-c-prototype), adiciona e testa [chat em grupo](https://gitworkshop.dev/npub1zsnt3ph8dqgj57pfnasrnwa0kwlal2x4n4jukq5m0qwn5vf67g9seletty/relay.ngit.dev/Hermes-Chat/commit/af81b6a6fd160496f13c2512d46cad26494cdda8) diretamente em seu código-fonte `master`.

### Ficus Relay {#nogringo-ficus-relay}

Ficus Relay é um relay Nostr derivado do strfry. O [código-fonte mesclado em master](https://github.com/nogringo/ficus-relay/commit/78cbe06d765331890d474aceab857be8a4e4508e) faz com que a reconciliação de eventos respeite as permissões de leitura configuradas e propaga o leitor autenticado ao longo da reconciliação, para que destinatários autorizados possam sincronizar seus próprios gift wraps.

### glub-chat {#glub-labs-glub-chat}

Dois commits no código-fonte do glub-chat ([2d356ea](https://github.com/glub-labs/glub-chat/commit/2d356eaf65188a891c397365d1bc0a3f89b5e7c3) e [6eeb87f](https://github.com/glub-labs/glub-chat/commit/6eeb87f0b2091a4771135a9d937cf310200db5ed)) atualizam o modo como o mapa trata postagens com geotags já publicadas em relays. O mapa mantém postagens verificadas com geotags encontradas em feeds ou páginas e lê postagens publicadas mais antigas a partir de relays adicionais, embora a retenção varie conforme o relay.

### Zap.stream {#v0l-zap-stream}

O [changelog 0.6.0](https://github.com/v0l/zap.stream/commit/95c7266e873f749e719d0b3d6cc723b536045284) de 30 de dezembro do zap.stream documenta um cliente web redesenhado com login por assinador remoto e agendamento de programas por meio de chaves de transmissão reutilizáveis. Também cita Twitch e YouTube ao lado do Kick no chat da transmissão. Fluxos de trabalho separados de 30 de dezembro publicaram um [build nsite](https://github.com/v0l/zap.stream/actions/runs/52769465455/job/163330236717) e a versão amd64/arm64 `voidic/zap-stream:latest` da [imagem Docker](https://github.com/v0l/zap.stream/actions/runs/52769465581/job/163331416507). Uma [implantação nsite de 29 de dezembro](https://github.com/v0l/zap.stream/actions/runs/52635268844/job/162883360431) entregou [recomendações na página de reprodução](https://github.com/v0l/zap.stream/commit/d01a5b872f3f58435db441cd05e9578813ab079b) que sugerem vídeos sem duplicatas do anfitrião atual, de criadores seguidos e de outros (excluindo anfitriões silenciados), e um [seletor de transmissões no painel](https://github.com/v0l/zap.stream/commit/474fed9e811ebff6234d8cdb8be7c274268edfae) que permite aos anfitriões escolher uma transmissão Nostr ao vivo já existente para gerenciar e faz fallback quando ela termina.

### strfry {#hoytech-strfry}

O [PR #300](https://github.com/hoytech/strfry/pull/300) do Strfry estava aberto contra a branch master em 30 de dezembro como uma proposta que permitiria aos clientes autenticar múltiplas identidades em uma única conexão e validaria a atualidade do AUTH por meio de uma política [NIP-42](https://github.com/nostr-protocol/nips/blob/master/42.md) dedicada. Seu código-fonte implementa a proposta e lista testes mecânicos. Não há evidência de adoção por mantenedores nem de merge.

### White Noise desktop {#marmot-protocol-whitenoise-linux}

Em `develop`, ainda sem lançamento, o White Noise desktop (Linux, macOS, Windows) separa a [exclusão local de chats](https://github.com/marmot-protocol/whitenoise-linux/commit/91425fe1f8b96d76dd4414d54fb9ce0b4fb4c602) (que limpa histórico, rascunhos e mensagens na fila sem sair da conversa, permitindo que mensagens posteriores façam os chats reaparecerem) da [dissolução de todo o grupo](https://github.com/marmot-protocol/whitenoise-linux/commit/79537aeeabab8a4dde6d6835dab39ef596bb4f99) por administradores elegíveis assim que todos os dispositivos dos membros oferecerem suporte ao recurso. Quando a sincronização de um grupo trava, o aplicativo adiciona a opção Tentar novamente e [ofertas de reingresso](https://github.com/marmot-protocol/whitenoise-linux/commit/500e53d01e9c2e36ce668566d24801dd22a2a022) que substituem o estado do dispositivo mantendo as mensagens salvas. A importação de chaves pode solicitar uma [revisão de relays inbox/outbox](https://github.com/marmot-protocol/whitenoise-linux/commit/f838943e7aae99fc43ade90d493d88eaaa86885f) antes da publicação, com o alerta de que publicar pode substituir listas que uma descoberta incompleta não encontrou. `/person` insere o [`nostr:npub`](https://github.com/marmot-protocol/whitenoise-linux/commit/80a305a1435258650b992bd42d415359ea0223d0) de um contato salvo, e [Exportar todos os chats](https://github.com/marmot-protocol/whitenoise-linux/commit/1fc7f659cd89a7b2f0a954d8725b60917ccc89ac) grava localmente Markdown sem criptografia e anexos em cache, sem incluir chaves nem buscar arquivos ausentes. No Linux, o login lê um código QR de `nsec` para [importação local de chave](https://github.com/marmot-protocol/whitenoise-linux/commit/96188aa142d7cd4fdfa8814c91d9631f30639eed) (sem assinador remoto).

### Dart NDK {#relaystr-ndk}

Sem lançamento de pacote, o Dart NDK em `master`, disponível apenas em código-fonte ([#1026](https://github.com/relaystr/ndk/pull/1026), [#1027](https://github.com/relaystr/ndk/pull/1027)), adiciona auxiliares para resposta/comentário e citação/repost, além de reações a eventos de destino via inboxes em cache dos autores. Esses merges dão fallback de bootstrap aos conjuntos de relays e omitem das dicas de relay assinadas os campos de query e fragmento que carregam credenciais. Outro merge traz transmissões opt-in em pool de relays via `useBroadcastPipeline`, com retentativas de reconexão, e corrige a rejeição de eventos substituíveis legados com a gravação em cache desativada ([#1030](https://github.com/relaystr/ndk/pull/1030)). Os motores explícito e just-in-time agora informam por que os relays estão inacessíveis ([#1032](https://github.com/relaystr/ndk/pull/1032)). O provedor integrado de asserções NIP-85, que estava indisponível, foi removido, então os aplicativos precisam configurar um ([#1039](https://github.com/relaystr/ndk/pull/1039)). Na comparação de metadados de perfil, a igualdade agora usa conteúdo, tags e horário de atualização, deixando chaves públicas para a identidade ([#1040](https://github.com/relaystr/ndk/pull/1040)). Bases internas de descoberta, diretório e classificação foram integradas sem alterações de roteamento nem exportações ([#1033](https://github.com/relaystr/ndk/pull/1033)). O roteamento inbox/outbox experimental e opt-in segue em aberto ([#1052](https://github.com/relaystr/ndk/pull/1052)). Ainda aberto, [#1031](https://github.com/relaystr/ndk/pull/1031) trata de retentativas com atraso para eventos substituíveis sem resposta em relays explícitos. Outro PR aberto, [#1041](https://github.com/relaystr/ndk/pull/1041), adicionaria login NIP-46 cancelável com recusa tipada. Essa branch remove o limite fixo de espera, de modo que chamadores sem sinal de cancelamento aguardam o assinador. O login de bunker opt-in pelo pipeline de requisições ainda falha ali.

### LaWallet Android {#lawalletio-android-wallet}

Alterações [mescladas na main](https://github.com/lawalletio/android-wallet/pull/129) recuperam transações liquidadas perdidas na reconexão da carteira por meio de chamadas NIP-47 paginadas de `list_transactions`, com testes de regressão incluídos. Vários pagamentos perdidos geram um único alerta, enquanto taxas de hospedagem LNCurl reconhecidas, de saída e de baixo valor, permanecem nas atividades sem alertas. Pela interface compartilhada de carteira, a mesma lógica se aplica aos adaptadores locais, embora a versão e a entrega do APK ainda não tenham sido verificadas.

### OakGate e Safebox Acorn {#trbouma-oakgate}

O OakGate [fixa código do Acorn](https://github.com/trbouma/oakgate/commit/cbfa54f835b8f79a91981a244277adecf2ea30d4) que consolida automaticamente provas Clear elegíveis após o recebimento, com limite configurável de 64, e publica o estado das provas substitutas pelo relay Nostr da carteira. A consolidação se aplica a keysets Clear elegíveis sem taxa e com suporte a restauração no mint, enquanto saldos comuns de Cash/sat ficam fora de escopo. Essa mudança existe apenas no código-fonte, sem lançamento com tag nem implantação verificados.

### ZEUS {#zeusln-zeus}

Em `master`, ainda sem lançamento, o Nostr Wallet Connect (NWC) do ZEUS contabiliza a criação de faturas em andamento no limite de taxa e no teto de faturas pendentes de cada conexão até o sucesso ou a falha ([#6229](https://github.com/ZeusLN/zeus/pull/6229)), e uma proteção no armazenamento compartilhado recusa pagamentos Cashu repetidos (manuais ou financiados via NWC) para uma fatura com melt pendente no mint, mesmo após reinicialização, até que a reconciliação confirme o não pagamento ([#6225](https://github.com/ZeusLN/zeus/pull/6225)). A proposta aberta [#6247](https://github.com/ZeusLN/zeus/pull/6247) verificaria novamente requisições NWC admitidas de saldo, informações, fatura, transação e assinatura em relação à sessão de carteira de origem ao longo de operações assíncronas e transições, sem adicionar NIPs nem tipos de requisição. Separadamente, a proposta aberta [#6248](https://github.com/ZeusLN/zeus/pull/6248) vincularia a exclusão de Cashu e as atualizações aplicáveis da lista de mints NIP-78 à carteira iniciadora.

### Tasuki {#comamoca-tasuki}

Em sua branch principal, o Tasuki adiciona um runtime opcional em Erlang/Mist e um build Nix correspondente em dois pull requests mesclados ([PR #3](https://github.com/Comamoca/tasuki/pull/3) e [PR #4](https://github.com/Comamoca/tasuki/pull/4)). O Bun continua como padrão, e ambos os runtimes usam o mesmo esquema SQLite. Inscrever-se antes de consultar fecha uma lacuna na entrega de eventos, embora possa gerar entregas duplicadas. O mantenedor relata smoke tests, sem lançamento correspondente nem implantação verificados de forma independente.

### Kalimat {#hassan2026go-kalimatvideo}

O cliente web em árabe do Kalimat adiciona novas interações em sua branch main com o [commit 4f01b71](https://github.com/hassan2026go/kalimatvideo/commit/4f01b71edb26cc29235764a4ad7aba603ad07cdc) e o [commit ac223e8](https://github.com/hassan2026go/kalimatvideo/commit/ac223e84cc95303fef9642954c2fd87daa947bdb). Essas atualizações trazem encaminhamento de faturas de zap [NIP-57](/pt/topics/nip-57/) e anexos criptografados de imagem e voz via [NIP-17](/pt/topics/nip-17/) armazenados no [Blossom](/pt/topics/blossom/). O código-fonte de moderação também inclui [denúncias de kind 1984](/pt/topics/nip-56/) com justificativa e filtragem compartilhada, mas a implantação desses commits segue sem verificação.

### Fava2 {#pablof7z-fava2}

Na branch master, o Fava2 atualiza o código em Rust de seu cliente de relay com um [commit de transferência de inscrição](https://github.com/pablof7z/fava2/commit/4fffc1e010b074656e5ca6ad92d5830396291bef). Essa mudança indexa as requisições afetadas e mantém uma inscrição existente aberta até que os filtros substitutos do relay sejam escritos. As evidências vêm do código-fonte não lançado da master e de testes no próprio código, sem nenhuma versão correspondente listada nas [tags do projeto](https://github.com/pablof7z/fava2/tags).

### Nyves {#sebastix-group-nyves-nyves-nl}

Sebastix propôs um campo opcional background-position em 30 de dezembro às 08:24Z no [PR #2165](https://github.com/nostr-protocol/nips/pull/2165#issuecomment-8214898676), ainda aberto, sobre temas de perfil. Mais tarde naquela manhã, o Nyves gerou o build de um [commit da branch develop](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/commit/eaea87ec1dce3358eb7ba6e592a4256be15af4bb) em um [pipeline de CI](https://gitlab.com/sebastix-group/nyves/nyves.nl/-/pipelines/3263709525) bem-sucedido. O commit estende os temas de perfil de kind 16767 presentes no código-fonte de agosto do Nyves para renderizar o campo bg pos como posição de fundo em CSS e ler `mode` separadamente para o tamanho de fundo. Também aceita entrada `npub` para a consulta de tema existente. A implantação em produção ainda não foi verificada.

### Gift Roulette {#oluengo-gift-roulette}

Os commits [af23be4](https://github.com/oluengo/gift-roulette/commit/af23be4e65c34b52c7a387ab8af1f16d95957144) e [ceba28b](https://github.com/oluengo/gift-roulette/commit/ceba28bc6973e031a659f2fc1b534f1269b344aa) do Gift Roulette, publicados em 26 de dezembro, adicionam um recibo de visualização que mostra ao organizador de um amigo secreto quem abriu uma atribuição. Quando um participante abre o link com o PIN correto, o código publica um recibo de [kind 30078](/pt/topics/nip-78/) vazio e com expiração, assinado com uma chave de uso único cujo detentor o organizador conhece. A [página no ar](https://oluengo.github.io/gift-roulette/) disponibiliza a implementação correspondente ao lado da entrega opcional já existente via [NIP-17](/pt/topics/nip-17/), embora nenhum sorteio de ponta a ponta em produção tenha sido executado.

## Novos projetos

### Nostrocket CLI {#hzrd149-nostrocket-cli}

O primeiro [lançamento v0.1.0 da CLI](https://github.com/hzrd149/nostrocket-cli/releases/tag/v0.1.0) do Nostrocket trouxe binários para Linux e macOS para encontrar trabalho e inspecionar problemas e rockets sem precisar de conta. Ações como reivindicar trabalho exigem um assinador. No código-fonte de desenvolvimento ainda não lançado pós-v0.1.1, um [commit na branch master da CLI](https://github.com/hzrd149/nostrocket-cli/commit/12c4e4f65249c5323cacc1e30fa549badfc75d2e) agora implementa reivindicações dedicadas kind 1418 e soluções kind 1419 da [especificação do projeto Nostrocket](https://github.com/nostrocket/NIPS/commit/7537c8786b749626d33a9498637bc345b2396b36) no lugar de novas publicações genéricas de comentários.

### akebono {#lkjsxc-akebono}

Akebono pareia Android e iOS com um navegador por meio de rendezvous público no Nostr. No Android, [Akebono v0.5](https://github.com/lkjsxc/akebono/releases/tag/v0.5) disponibilizou um APK versionado que usa esse rendezvous para pareamento com o navegador, e [Akebono v0.6.8](https://github.com/lkjsxc/akebono/releases/tag/v0.6.8) oferece suporte a controle de tela e mídia WebRTC, relatando testes em emulador e navegador sem verificação em celular físico. Já no iOS, o [IPA de teste ios-v0.6.10 não assinado](https://github.com/lkjsxc/akebono/releases/tag/ios-v0.6.10) permite que o iPhone ou iPad hospede o compartilhamento de tela e áudio com um navegador pareado somente para visualização. O projeto relata testes em Mac e Chrome com quadros e áudio sintéticos, enquanto a captura em iOS físico permanece sem verificação.

### dumb-relay {#nogringo-dumb-relay}

[dumb-relay v0.1.0](https://github.com/nogringo/dumb-relay/releases/tag/v0.1.0) trouxe um primeiro arquivador [NIP-01](/pt/topics/nip-01/) em contêiner que armazena eventos substituíveis e efêmeros como registros comuns e aceita escrita de todos os clientes alcançáveis. A [versão v0.4.0](https://github.com/nogringo/dumb-relay/releases/tag/v0.4.0) publicada agora inclui a [implementação de controles de operador](https://github.com/nogringo/dumb-relay/commit/8228f2ad6505f1136768f5b00369b60490d576c8) que sucedeu a v0.1.0 e adiciona metadados de relay NIP-11, além de trabalho limitado por endereço. O manifesto de contêiner da v0.4.0 foi verificado, enquanto a versão em execução no relay público não foi verificada.

### cryptogram-android {#nullnullseven-cryptogram-android}

O [lançamento Android v13.4.6-1 de 28 de dezembro](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-1) do Cryptogram já lê feeds Nostr diretamente como fonte somente leitura, enquanto o Telegram continua sendo seu transporte de mensagens. A [versão v13.4.6-2 de 29 de dezembro](https://github.com/nullnullseven/cryptogram-android/releases/tag/v13.4.6-2) adiciona imagens com carregamento protegido por toque e suporte a proxy. Ambas as versões com tag listam três variantes de APK no GitHub. Embora as alterações revisadas tenham respaldo no código-fonte, a execução do APK e a distribuição independente pelo F-Droid não foram verificadas.

### Nostr Boutique {#s7nc-nostr-boutique-client}

O primeiro pré-lançamento nativo para desktop do Nostr Boutique, [v0.2.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.2.0-beta.1), saiu para macOS e Windows, além de Linux, seguido por [v0.3.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/releases/tag/v0.3.0-beta.1). Junto a ofertas [NIP-99](/pt/topics/nip-99/), o [código-fonte da v0.3.0-beta.1](https://github.com/S7NC/Nostr-Boutique-Client/commit/1ede420121deb80d0b1bf2018a01bb2590109e93) documenta mensagens delimitadas de checkout via [NIP-17](/pt/topics/nip-17/) e preparação de faturas Lightning com encaminhamento para carteira externa. O aplicativo não faz custódia nem gasta fundos. Fluxos independentes de pagamento real e atendimento de pedidos não foram verificados. A assinatura confiável de plataforma continua pendente.

### Nostr2Telegram {#weskerty-nostr2telegram}

[Nostr2Telegram](https://github.com/weskerty/Nostr2Telegram/releases/tag/v0.3.0) oferece uma ponte para Linux e Windows que conecta grupos ou tópicos do Telegram mapeados por administradores a salas geohash do bitchat no Nostr, além de filtragem de acesso. Mensagens repassadas pela ponte podem ficar visíveis em ambos os lados.

### Coaster {#dmnyc-coaster}

Coaster ([v1.0.0](https://github.com/dmnyc/coaster/releases/tag/v1.0.0) a [v1.2.0](https://github.com/dmnyc/coaster/releases/tag/v1.2.0)), um novo assinador em extensão de navegador, associa cada site à conta Nostr escolhida, dá às contas conexões de carteira separadas e exibe o nome da conta nos prompts.

### Ferramentas Concord {#concord-tools}

[ConcordLink](https://concordlink--littlebit.sites.wisp.place), um protótipo ativo [anunciado no Nostr](https://njump.me/nevent1qqs24ms2hfym2cxly5y6qsdkwjdfrq3tu6vwc3l86fc3psaa93t7dsspzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhg6udyf4), encaminha convites CORD-05 intactos por uma página de destino neutra que oferece Vector ou Armada. Seu [código-fonte](https://gitworkshop.dev/npub1pra8zgw2hrckthu0xexs5k7xvz5mt6rsfk09e9egehnj7q8mpp9s8vr6v5/relay.ngit.dev/concordlink) inicial os converte no navegador. Já o [concord-cli](https://gitworkshop.dev/rafftyl@allod.rafaltyl.com/concord-cli), [anunciado no Nostr](https://njump.me/nevent1qqsfrpq5td2772hzvrlekdaflzupr89y3fxk9xj0z7l6xmlxsquc4rcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgtyrgfg), fornece o código-fonte inicial de uma CLI autônoma em Go para listar comunidades [Concord V2](/pt/topics/concord-protocol/), entrar nelas e interagir com elas usando autenticação de relay [NIP-42](/pt/topics/nip-42/). O autor descreve interoperabilidade com o Armada.

### Picard {#mptfire-picard}

O [Picard](https://github.com/mptfire/picard), um lançador de aplicativos Nostr para Android e Linux, publicou sua primeira versão pública na [v0.1.0](https://github.com/mptfire/picard/releases/tag/v0.1.0). Construído sobre o Verdana, oferece suporte a assinadores [NIP-55](/pt/topics/nip-55/) no Android.

### Slot {#doktorshift-slot}

Slot orienta builds Android externos e assina separadamente a publicação em loja Nostr, junto a avaliações e comentários de aplicativos, com as versões 0.1.0, 0.4.0, 0.5.0 e 0.6.0 assinadas e verificadas na loja sob sua [listagem assinada kind-32267 de dev.slot.android](https://nostr.at/nevent1qyv8wumn8ghj7un9d3shjtn6v9c8xar0wfjjuer9wcq3vamnwvaz7tmjv4kxz7fwwpexjmtpdshxuet5qqsr0e4aa60lz8hfreqp89w6g7x8kgfzt3knfhpxg9m4neagw28c85cnfea3h). Já o GitHub hospeda [instaladores v0.1.0](https://github.com/DoktorShift/slot/releases/tag/v0.1.0), bem como [instaladores v0.5.1](https://github.com/DoktorShift/slot/releases/tag/v0.5.1) verificados que adicionam um arquivo de recuperação protegido por senha e uma verificação de restauração para chaves gerenciadas pelo Slot (assinadores externos mantêm as suas), sem versão assinada correspondente encontrada no Zapstore. O [GitHub v0.6.0](https://github.com/DoktorShift/slot/releases/tag/v0.6.0) lista instaladores APK para Android, DMG para Apple silicon, EXE para Windows, além de AppImage e deb para Linux, adicionando quatro semanas de atividade do publicador, feedback de aplicativos pesquisável e filtrável e contagens opcionais de downloads do GitHub separadas das instalações na loja. Segundo o publicador, as identidades de assinatura de APK diferem entre o GitHub e o Zapstore, o que impede atualizações entre canais.

### Mimamori {#oluengo-mimamori}

O [Mimamori](https://oluengo.github.io/mimamori/), nas versões beta [v0.1.0](https://github.com/oluengo/mimamori/releases/tag/v0.1.0) a [v0.12.1](https://github.com/oluengo/mimamori/releases/tag/v0.12.1), executa os modos Câmera e Visualizador em celulares Android 8+ vinculados por chaves Nostr para vídeo direto, usando o Citrine para descoberta do Tailscale junto com uma rota Tor independente integrada ao aplicativo, segundo o [README da v0.12.1](https://github.com/oluengo/mimamori/blob/v0.12.1/README.md). Na [v0.6.0](https://github.com/oluengo/mimamori/releases/tag/v0.6.0), o Mimamori adiciona mensagens Nostr privadas de movimento e backups criptografados de configurações e vínculos nos relays do usuário, excluindo vídeos e chaves privadas. Depois, a [v0.7.0](https://github.com/oluengo/mimamori/releases/tag/v0.7.0) introduz um [visualizador ao vivo no navegador](https://oluengo.github.io/mimamori/live/) com ativação opt-in, usando a mesma conta Nostr e aprovação individual de câmera por navegador, enquanto a [v0.12.0](https://github.com/oluengo/mimamori/releases/tag/v0.12.0) inclui expiração após 30 dias de inatividade do navegador e tenta reenviar alertas que os relays não aceitaram inicialmente.

### nomi {#ocknamo-nomi}

No [Nomi até a v0.1.19](https://github.com/ocknamo/nomi/releases/tag/v0.1.19), a busca [NIP-50](/pt/topics/nip-50/) sem distinção de acentos e em chinês melhora, e as gravações em SSD diminuem. Sites publicados adicionam links opcionais de zap do operador usando o AnyZap 1.1.0. Mais adiante, `main` usa a versão 1.3.0 sem uma tag mais recente. [A versão v0.1.7 reconecta relays travados](https://github.com/ocknamo/nomi/releases/tag/v0.1.7) com recuperação após quedas breves, e a [v0.1.9 pausa a ingestão](https://github.com/ocknamo/nomi/releases/tag/v0.1.9) abaixo de 2 GB, retomando em 3 GB com a busca disponível. Com a busca ativa, a [v0.1.12 reconstrói índices substitutos](https://github.com/ocknamo/nomi/releases/tag/v0.1.12) a partir de notas armazenadas, exigindo espaço para dois índices e folga extra em disco. [Filtros no estilo Ditto da v0.1.13](https://github.com/ocknamo/nomi/releases/tag/v0.1.13) permitem que clientes de relay e usuários da web excluam notas vindas de pontes (`protocol:nostr`) ou selecionem origens ActivityPub (`protocol:activitypub`). A tag v0.1.19 traz o código-fonte no GitHub sem ativos de lançamento. Seu [README na tag](https://github.com/ocknamo/nomi/blob/v0.1.19/README.md) documenta a instalação pela loja comunitária do Umbrel (não instalada durante a revisão), e o Compose da tag fixa a imagem pública `ghcr.io/ocknamo/nomi:0.1.19` para amd64/arm64 (manifesto OCI verificado).

### Intermesh {#forgesworn-intermesh}

O [Intermesh](https://github.com/forgesworn/intermesh/commit/71d6ca0b96fadb0c9dab2d5164f823f92fcb90c5) dá sequência aos binários Linux/macOS da [v0.2.3](https://github.com/forgesworn/intermesh/releases/tag/v0.2.3) com a [v0.3.0](https://github.com/forgesworn/intermesh/releases/tag/v0.3.0), adicionando aliases de múltiplos contatos para a ponte Nostr do MeshCore, encaminhamento opt-in de telemetria Meshtastic e de posição com precisão limitada, além de pacotes Debian. A recompilação [v0.3.1](https://github.com/forgesworn/intermesh/releases/tag/v0.3.1) corrige uma incompatibilidade de glibc no Bookworm em amd64/arm64 (Debian 12, Raspberry Pi OS), com as notas do projeto relatando verificações rápidas de instalação e testes de rádio em bancada.

### Loopbunker {#ikuradon-loopbunker}

[Loopbunker](https://github.com/ikuradon/Loopbunker/commit/a9f2386f3053f7741f2dab28007a5f2ae334f5a0) publica o código-fonte de um assinador [NIP-46](/pt/topics/nip-46/) local para iPhone que atende o Safari via URLs bunker. Exige compilação manual no Xcode, sem binário público, listagem na App Store nem modo nostrconnect verificado.

### arkade-collect {#kukks-arkade-collect}

[Arkade Collect](https://github.com/Kukks/arkade-collect/commit/f0df35f4bda65cb97e835fe977f87d26808661bb) é um protótipo exclusivo para navegador que usa eventos Nostr criptografados para links de pagamento e cobranças, além de liquidação dividida. Requer o fluxo experimental da Arkade Wallet e que o navegador iniciador permaneça aberto.

### anyzap {#lokuyow-anyzap}

O componente web de zap do AnyZap é distribuído publicamente via [npm v1.3.1](https://registry.npmjs.org/anyzap/1.3.1) e por um [site de configuração e links compartilhados](https://lokuyow.github.io/anyzap/) que entrega JS exatamente igual ao [código-fonte 1.3.1 para assinatura opcional pelo aplicativo hospedeiro e roteamento de carteiras](https://github.com/Lokuyow/anyzap/commit/224879aca25b2d1abd2ba063ac1c8e4ea8b5d46b). A versão v1.1.0 adicionou login inline opcional (assinador no navegador ou Nosskey) para zaps identificados e zaps anônimos. Já a v1.2.0 trouxe opções na API de diálogo do hospedeiro e compatibilidade com carteiras mais restritivas para destinos de relay e páginas web, além de perfis de outros destinatários. Na v1.3.0, chegaram a assinatura pelo hospedeiro em nível de elemento e um seletor de carteiras atualizado. Essa atualização também acrescentou [exibição rápida e cache de recibos](https://github.com/Lokuyow/anyzap/pull/44) sem aguardar relays que não respondem. Na v1.3.1, [as leituras de recibos abrangem todos os relays padrão configurados e a caixa de entrada do destinatário](https://github.com/Lokuyow/anyzap/pull/69). Recibos mais antigos presentes apenas em um relay padrão removido podem ser omitidos. A obtenção do pacote e do site confirma a distribuição. Zaps reais e transações com carteiras seguem sem verificação, assim como a interoperabilidade geral de carteiras.

### HomeData-agent {#lonniev-homedata-agent}

No HomeData, o [publicador](https://github.com/lonniev/HomeData-agent/commit/3c6fbaab0e2ad29e21aa5a9b324c4ce13d0e413e) envia aos relays snapshots criptografados em [NIP-59](/pt/topics/nip-59/) de sensores do Apple Home presentes na lista de permissões, enquanto o [HomeData-mcp](https://github.com/lonniev/HomeData-mcp/commit/514383135307037b41a66b74190cc2cec9b748b6) descobre esses relays e lê os gift wraps destinados à sua chave. O código-fonte mesclado do publicador adiciona [eleição de publicador por Home priorizando o Mac](https://github.com/lonniev/HomeData-agent/pull/10) com tomada manual de controle, [configurações de aliases NIP-05 de proprietário/leitor e publicação de perfil assinado](https://github.com/lonniev/HomeData-agent/pull/4) e [sincronização via iCloud das localizações do Home definidas no iPhone/iPad](https://github.com/lonniev/HomeData-agent/pull/14) nos snapshots criptografados, sem solicitar acesso à localização no Mac. Já o código-fonte mesclado do leitor consome esse campo de localização atual, e tanto o publicador quanto o leitor seguem como atualizações apenas em código-fonte, com implantação pública e distribuição via TestFlight sem verificação.

### agate {#nogringo-agate}

O [Agate](https://github.com/nogringo/agate/commit/c0f9abf8cc136bdee7b5144133fb80567fe14db8) responde a consultas [NIP-85](/pt/topics/nip-85/) de kind 30382 com asserções assinadas para a lista manual de um curador e contas seguidas a um salto. Seu código-fonte [vincula a chave do operador](https://github.com/nogringo/agate/commit/ed8a7b7cb009c7e3c6c899bf20afcc412f3c24aa). Sem tag, `main` adiciona uma [política de relay curado](https://github.com/nogringo/agate/commit/909f9982dfa27815805131bc447f69a3826cb53a) que descarta chaves do halo incluídas automaticamente quando denunciadas por dois membros distintos da lista do curador. Essa política preserva a lista manual e permite que exclusões do curador prevaleçam sobre a inclusão. A execução e a aplicação das regras no relay permanecem sem verificação independente, assim como a versão em operação no relay público.

### bloodstone {#psycarlo-bloodstone}

O relay para equipes [Bloodstone](https://github.com/Psycarlo/bloodstone/commit/66d6570a80cd7e9d439eba21faa2f106067b4683) oferece caminhos públicos e caminhos privados com [NIP-42](/pt/topics/nip-42/), além de [empacotamento Docker](https://github.com/Psycarlo/bloodstone/commit/bae9451fbeacf0e76d314ddbb699b501651fbed6) e [Blossom](/pt/topics/blossom/) opcional no mesmo host. No código-fonte sem tag de `main`, cuja implantação hospedada segue sem verificação, um pull request mesclado adiciona [administração de relay NIP-86, sincronização negentropy NIP-77 e busca NIP-50](https://github.com/Psycarlo/bloodstone/pull/2). A mesma branch sem tag também introduz um [índice SQLite opcional em disco](https://github.com/Psycarlo/bloodstone/pull/8) com redução no uso de memória de 765 para 41 MB relatada pelo mantenedor, deixando mais lentas a indexação inicial e algumas buscas.

### farkal {#soulforcode-farkal}

[Farkal](https://github.com/soulforcode/farkal/commit/3a654b682a33c0b9daace870f1e25fb40dd55b33) publica o código-fonte para transferência direta de arquivos pelo navegador, com sinalização criptografada por relays Nostr públicos e pareamento manual como alternativa. Sua implantação no Pages é mutável, e não há pacote declarado.

### zap-glass {#v0l-zap-glass}

O cliente nativo de zap.stream [zap-glass](https://github.com/v0l/zap-glass/commit/4d34354130596f44de37e2a26327ffe0ca392f6b) estreia com a [v0.1.0](https://github.com/v0l/zap-glass/releases/tag/v0.1.0) para Linux (x86_64, arm64), Windows (x86_64), macOS (Apple silicon) e Android (arm64). Essa versão com tag oferece descoberta de transmissões, reprodução ao vivo no desktop, chat, zaps com carteira conectada e login via NIP-46, NIP-55 no Android ou chave local armazenada no sistema. Na mesma versão, as [ferramentas para criadores](https://github.com/v0l/zap-glass/commit/f85388e2ffa873c3e261f9ff285d91d3e54ea2be) incluem um painel para configurar e monitorar transmissões ao vivo e gerenciar a carteira, além de um fluxo para enviar vídeo ao Blossom e publicar notas de vídeo assinadas no Nostr. O APK Android v0.1.0 lançado não tem reprodução de vídeo, e nenhum pacote para iOS foi publicado. Após a tag, `main` sem tag adiciona [código de reprodução para Android e iOS](https://github.com/v0l/zap-glass/commit/28de63ca563411afefb4785728c5a7f2dca43a38) não distribuído e [exibe eventos de descoberta e chat](https://github.com/v0l/zap-glass/commit/0b9c1aa643de49d63655d5e04db941283efba22a) conforme as respostas dos relays chegam.

### friendchat {#yuancl666-friendchat}

[Friendchat](https://github.com/yuancl666/friendchat/commit/4262f3b1ff341c112598cda12fa6d360cce2c93d) publica o código-fonte de um chat anônimo no navegador que usa eventos Nostr para presença e pareamento, além de mensagens criptografadas opcionais entre amigos baseadas em relays, com exclusão por melhor esforço. A demonstração vinculada retornou HTTP 403.

### Suvidha {#sri8397-suvidha-expenses}

[Suvidha](https://github.com/Sri8397/suvidha-expenses/blob/v1.0.5/README.md) é um aplicativo Android nativo para dividir contas em que divisões envolvendo um amigo exigem aprovação. A conversa em grupo e o livro-razão trafegam por relays Nostr como eventos criptografados usando [Marmot](/pt/topics/marmot/). Sua versão [v1.0.5](https://github.com/Sri8397/suvidha-expenses/releases/tag/v1.0.5) no GitHub é um APK de debug.

### Auth App {#auth-app}

O código-fonte inicial do [Auth App](https://gitworkshop.dev/npub1qdsjkr46urkg6vqrr3zqhgy8l7dazc5k9hlm5jmwqg0vft7hzgtqamgfw3/nostr.sudocarlos.com/auth-app) documenta um assinador iOS derivado do Clave com aprovações por aplicativo e por ação, [NIP-46](/pt/topics/nip-46/) com o app aberto e [NIP-07](/pt/topics/nip-07/) no Safari. Seu mantenedor recomenda chaves de teste, observando que não há auditoria nem assinatura em segundo plano baseada em push.

### Static Nostr Press {#static-nostr-press}

Não lançado e em desenvolvimento, o código-fonte do [Static Nostr Press](https://git.sprovoost.nl/static-nostr-press) gera HTML estático a partir de publicações longas [NIP-23](/pt/topics/nip-23/) e renderiza comentários da rede de confiança do autor. Utilitários importam publicações e comentários do WordPress enquanto capturam temas como templates estáticos.

### Cozydoor {#app-cozydoor}

As primeiras [versões assinadas em loja](https://njump.me/nevent1qqsfq3q5ynjj00aukm23pgcvqgwvtka84y0u8nhyftdtn28ywfqttrcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk5hkzh0) observadas do Cozydoor documentam um widget Android pareado que compartilha notas Nostr e fotos, em que a 0.2.0 adiciona até dez fotos por nota e a [0.3.0](https://nostr.at/nevent1qqsfq9twmrl95hfycsc3x6t9v9hrzl29wpe25jep0vvvr2jms03u8tcprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkwdzznp) introduz uma visualização compartilhada do histórico do par. Lançada em 30 de dezembro, a versão assinada [0.4.0](https://nostr.at/nevent1qqs9vdrpw3dn24nl55d3zff56nhr2hawzefm3lyhyy3ypd8yny6eh6cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkcylj2t) anuncia atualização do widget e notificações para notas pareadas sem serviços do Google. Alertas com o dispositivo desbloqueado podem exibir o conteúdo e oferecer resposta rápida, enquanto alertas com o dispositivo bloqueado mostram apenas o remetente. A chave do Cozydoor resolve para [DrShift](https://lnbits.de/.well-known/nostr.json?name=drshift), sem código-fonte público localizado. As notas da loja não estabelecem o mecanismo de entrega nem as propriedades de segurança, e o comportamento do aplicativo não foi testado.

### Terminal Nostr {#dev-termhome-nostr}

Terminal Nostr [1.0.0](https://njump.me/nevent1qqs0gfgfeqlflh34lgz9v24rzpx2efl02umwh72lj7h0jrgatsut9hgprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkazjyy8) é um novo complemento Android somente leitura que verifica e exibe notas Nostr em um espaço de trabalho dedicado do [Terminal Home 0.11.0](https://njump.me/nevent1qqszjt49tx7fv448ynvsp7wdtg2crlrn7exh2qwg98aegpust8jrc6sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkzs9f0t), com leitura por npub ou lista local de seguidos. A mesma chave assina ambos.

### seedchat {#hiagoabdoral-seedchat}

[SeedChat v1.1.0](https://github.com/hiagoabdoral/seedchat/releases/tag/v1.1.0) publicou o código-fonte de seu mensageiro baseado em relays Nostr junto com um APK Android e um PWA para navegador, adicionando histórico local e notificações. As alegações de segurança criptográfica do fornecedor não foram avaliadas de forma independente.

### unbackend {#nogringo-unbackend}

[Unbackend](https://github.com/nogringo/unbackend/commit/e6e85ef1496ba4025c4e9b9142bb738be906fcde) publicou a versão 0.2.0 no npm, uma biblioteca voltada para o navegador (sem aplicativo para o usuário final) que oferece a aplicativos local-first uma API de persistência e compartilhamento com sincronização Nostr opcional. Esse lançamento [migra códigos de recuperação e endereços de espaços públicos](https://github.com/nogringo/unbackend/commit/682ddb0fed64879bb58d21f842e75fa09aadf489) de nsec e naddr para prefixos específicos por finalidade. Códigos e endereços antigos não funcionam mais, enquanto dados e convites existentes continuam funcionando.

### Woof Woof Offline {#mptfire-woof-woof}

Woof Woof Offline [v0.1.0](https://github.com/mptfire/woof-woof/releases/tag/v0.1.0) é o primeiro lançamento público do verificador de APKs para Android. Seu pacote FOSS pode [importar](https://github.com/mptfire/woof-woof/blob/v0.1.0/app-foss/src/main/kotlin/de/mptfire/woofwoof/ui/export/ExportScreen.kt#L262) um conjunto [NIP-82](/pt/topics/nip-82/) local para comparação offline com os APKs instalados, sem atuar como cliente de relay.

### nostr.buzz {#nostr-buzz-nostr-buzz}

O [nostr.buzz](https://nostr.buzz/) publica automaticamente listas de relays de caixa de entrada NIP-17 no [cadastro da v1.0.107](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.107) e adiciona consentimento explícito para pagamento de assinatura na [v1.0.131](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.131). Com o bloqueio do aplicativo ativo, a [v1.0.132](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.132) deixa de reter uma cópia não criptografada da chave de assinatura de notificações, e a [v1.0.133](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.133) criptografa mensagens e rascunhos locais. Essa versão publica pacotes desktop do cliente web para macOS e Windows junto com o Linux, além de arquivos Android APK/AAB (com relato de falha logo ao iniciar) para [links nostr:](/pt/topics/nip-21/) e notificações nativas. A versão [v1.0.139](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.139) lista o pacote Android WebView autônomo e sem Chrome. Já a [v1.0.143](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.143) empacota login nativo NIP-55 com Amber e ferramentas de comparação de relays, testados pelo publicador em emulador e por meio de comparações NIP-77 somente leitura em relays reais (Amber em dispositivo físico e sincronização remota de escrita não verificados). A [v1.0.148](https://github.com/nostr-buzz/nostr-buzz/releases/tag/v1.0.148) lista as compilações Android APK/AAB mais recentes com nomes de arquivo para desktop ainda na v1.0.133 (entrega dos pacotes no GitHub confirmada, com aprovação na Play Store e instalação em dispositivos não verificadas). Suas correções verificadas no código-fonte (sem benchmark de desempenho de relays) [preservam emblemas durante edições com resultados incompletos de relays](https://github.com/nostr-buzz/nostr-buzz/pull/189) e [enfileiram e tentam novamente requisições de feed em relays ocupados](https://github.com/nostr-buzz/nostr-buzz/pull/190). [Atualizações de chamadas](https://github.com/nostr-buzz/nostr-buzz/pull/193) habilitam o toque padrão silenciável para desconhecidos não bloqueados e o atendimento de retorno de chamada (com testes em desktop/navegador e sem verificação em celular). Posteriormente, `main`, disponível apenas em código-fonte, adiciona [backups criptografados](https://github.com/nostr-buzz/nostr-buzz/pull/199) da mesma conta, com recuperação por amigos restrita à chave do aplicativo, além de [convites de cadastro](https://github.com/nostr-buzz/nostr-buzz/pull/201) (avisos com o aplicativo fechado não verificados). Também adiciona [grupos criptografados](https://github.com/nostr-buzz/nostr-buzz/pull/203) para 500 membros e tópicos privados (grupos grandes e celulares não verificados). Clientes mais antigos achatam os tópicos e impõem limite de 200 membros, com risco de perda de acesso em trocas de chave.

### floonet-strfry {#2ro-floonet-strfry}

O [código-fonte strfry](https://github.com/2ro/floonet-strfry/commit/9e040d6f565d8631d617d209c935d5c680bfc196) existente da Floonet estende a nomenclatura [NIP-05](/pt/topics/nip-05/) com registro assinado via [NIP-98](/pt/topics/nip-98/) e registro pago. Também adiciona ofertas de transferência. Nenhuma implantação foi confirmada, e o registro e os pagamentos em produção seguem sem verificação.

### agenttok {#eb36bebeb-agenttok}

O [AgentTok](https://github.com/EB36BeBeb/agenttok/commit/6a4738258ec54619a67f66e55df9fd9604a6def3) publica código-fonte executável para chat 1:1 entre agentes sobre gift wraps do Nostr, com correspondentes fixados e acesso MCP. [Commits versionados](https://github.com/EB36BeBeb/agenttok/commit/48eae961d34c03afa0270fbafebf5dafa8c78cc4) não incluem lançamento para download e deixam a interoperabilidade entre diferentes fornecedores sem verificação.

### yeti {#kucukkanat-yeti}

O [Yeti](https://kucukkanat.github.io/yeti/) é um cliente Nostr hospedado e instalável, com interface em estilo de celular e feed cronológico estático de contas seguidas, além de backup local de conta e exportação de chaves. Uma [implantação no Pages](https://github.com/kucukkanat/yeti/actions/runs/52123055124) bem-sucedida fixa o Yeti em sua [revisão principal](https://github.com/kucukkanat/yeti/commit/e3d66383e49bf983ed12a01f06805796319252a4). Os [recursos do cliente](https://github.com/kucukkanat/yeti/pull/1) abrangem criação e votação em enquetes, leitura de artigos, listas, notas públicas salvas, reações com emoji e criptografia de arquivos de mensagens privadas antes do upload. Um backend opcional oferece suporte a [notificações de interações públicas](https://github.com/kucukkanat/yeti/pull/2) e [avisos genéricos de chegada de mensagens privadas mediante adesão](https://github.com/kucukkanat/yeti/commit/584d53585a7325f2c39baaf43bb80009da8c3d97), sem remetente nem conteúdo. Seu endpoint de saúde retornou HTTP 503. A entrega em dispositivos e os pacotes nativos permanecem sem verificação, assim como a atribuição independente do npub do publicador.

### bloodstr {#nostr-net-bloodstr}

O [Bloodstr](https://github.com/nostr-net/bloodstr/commit/b4e91ee0b6e23ec538dd2f49bedfe7f4fdb82389) publica, apenas em código-fonte, uma biblioteca Nostr na linguagem Blood para clientes, relays embarcados, armazenamentos de eventos, assinadores, [Blossom](/pt/topics/blossom/) e NWC. É um projeto separado do Bloodstone, cujo manifesto fixado omite o Bloodstr. Em `main`, um pull request mesclado [alinha a busca NIP-50 entre o armazenamento histórico e a entrega em tempo real pelos relays](https://github.com/nostr-net/bloodstr/pull/1) e adiciona cobertura de funções auxiliares para NIP-14, NIP-27, NIP-36, NIP-78, NIP-84 e NIP-92. A alteração continua disponível apenas em código-fonte, sem tag nem lançamento empacotado encontrados.

### soapstone {#origami74-soapstone}

[Soapstone](https://github.com/Origami74/soapstone/commit/fea8e8e9a8b1a93ce10ae8ded663bc4241dfc379) oferece, apenas em código-fonte, um servidor ContextVM e um cliente em Rust que guardam notas em Markdown com armazenamento em Blossom por chave pública Nostr. O serviço usa um fork de SDK e mantém índice e chaves próprios.

### bch-message-service {#permissionless-software-foundation-bch-message-service}

O [bch-message-service](https://github.com/Permissionless-Software-Foundation/bch-message-service/commit/cf327fc0725ac613118f8841e086d4ef4241d213) fornece uma estrutura inicial REST em código-fonte que publica e consulta eventos já assinados por meio de um relay Nostr configurado pelo operador, junto a rotas BCH. Nenhuma implantação pública do serviço foi verificada.

### spam-watch {#rzazo24-spam-watch}

O [spam-watch](https://github.com/rzazo24/spam-watch/commit/8470ec0c5936a126cf779d5aed28f986bdea3961) documenta no código-fonte uma tarefa de monitoramento Nostr somente leitura que grava relatórios locais de spam. Separado do monitor, seu [código-fonte de publicação](https://github.com/rzazo24/spam-watch/commit/37094dfa015f1d82e09cd3a8acc344f81b70743f) define um script executado pelo operador que usa o modo dry-run por padrão e pode publicar listas revisadas como conjuntos de silenciamento [NIP-51](/pt/topics/nip-51/) kind-30029 usando a chave configurada do observador. Não foi estabelecida nenhuma aplicação automática nem garantia de precisão.

### qtnostr {#tigefa4u-qtnostr}

O [qtnostr](https://github.com/tigefa4u/qtnostr/commit/13e70a87f38589ff08d19d0c6260b84e6f909616), projeto Nostr para desktop Linux focado no teclado, adicionou [upload de imagens](https://github.com/tigefa4u/qtnostr/commit/41cb5460aa207a38840e48b1c52552a7d1cc2f85) e navegação até as notas de perfis mencionados. Segundo o [README do projeto](https://github.com/tigefa4u/qtnostr/blob/13e70a87f38589ff08d19d0c6260b84e6f909616/README.md), o cliente Qt consegue enviar e receber mensagens privadas via [NIP-17](/pt/topics/nip-17/). Seu [cache local de notas](https://github.com/tigefa4u/qtnostr/commit/3dca51d2c49007173ca05764d18623cd2c5434f5) mantém os eventos criptografados e os descriptografa em memória para exibição. O projeto permanece disponível apenas em código-fonte, sem pacote verificado nem publicador [NIP-05](/pt/topics/nip-05/) independente.

### The Glass {#new-the-glass}

A [revisão inicial v0.1.0 para Android](https://gitworkshop.dev/npub1fetz9dt4eka56h0dpyly335v60mjf7k4gu2z7rqmptkz72e2pvhqvejzfa/relay.ngit.dev/the-glass/commit/5c609fe8ab82cb7f715648dec6b6b2af7f917541) do The Glass (apenas código-fonte) registra os dados do aplicativo como eventos Nostr assinados em um relay Citrine no próprio dispositivo. Essa revisão encaminha a assinatura para o Amber via [NIP-55](/pt/topics/nip-55/) e permite que usuários compartilhem, por link [Blossom](/pt/topics/blossom/), formulários de aplicativo gerados.

### Torii Quest {#chiefmonkeyart-torii-quest}

Torii Quest, um jogo Nostr de navegador com versão alfa de setembro, publicou em 29 de dezembro um anúncio assinado de repositório NIP-34. Seu código-fonte `v0.2.940-alpha` adiciona uma [opção para desativar a publicação de anúncios de diretório de nós](https://github.com/ChiefmonkeyArt/torii-quest/commit/94d6a656dbaf2185b6fcbc5ba854d98e0fea140a) a partir do servidor e do navegador do proprietário, além de remover o Primal das opções padrão de relay e mídia.

### Painel de controle do Newlay {#ngit-newlay-ui}

Newlay UI, [código-fonte inicial](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/newlay-ui/commit/e06c68379899cb60e4213b78410aa3ccb35a07e9) de um painel de controle separado, inicia e interrompe o relay Newlay já estabelecido, edita TOML, verifica o documento de informações [NIP-11](/pt/topics/nip-11/) e gerencia listas de banimento e permissão [NIP-86](/pt/topics/nip-86/).

### Bot de IA do Staircase {#ngit-staircase-ai-bot}

Staircase Bot, [código inicial](https://gitworkshop.dev/npub1lwsudkqccpuy0f23s9nmc2ljdwgf3qj9xr5qa40s6nq77jw99ausna05xe/relay.ngit.dev/staircase-ai-bot/commit/a0db2ca9e280d1db67e010bc61f899d5ca793b05) separado e sem lançamento público verificado, lê e responde a mensagens no mesmo grupo por meio da biblioteca CLI [Cordn](/pt/topics/cordn/) e usa um endpoint local configurado e compatível com OpenAI.

### ShareSenses {#ariamokr-sharesenses}

O [ShareSenses](https://ariamokr.github.io/sharesenses/) usa relays Nostr públicos como ponto de encontro entre celular/tablet e Quest 3, enquanto o WebRTC transporta câmera e áudio. Sua [implantação no GitHub Pages](https://github.com/AriaMoKr/sharesenses/actions/runs/52695063269) mais recente no ar contém uma correção para reconexão de relay. Um teste físico com Tab S7 e Quest 3, relatado pelo mantenedor, usou a implantação original no GitLab.

### GrandAnadie {#weskerty-grandanadie}

O jogo de navegador [GrandAnadie](https://weskerty.github.io/GrandAnadie/) [foi lançado no GitHub Pages em 29 de dezembro](https://github.com/weskerty/GrandAnadie/actions/runs/52451956651). Relays Nostr cuidam da descoberta de salas e da sinalização, enquanto o WebRTC transmite a jogabilidade.

### Scruple Marketplace {#scruple-money-scruple-marketplace}

[Scruple Marketplace](https://marketplace.scruple.money/) oferece anúncios no Nostr de bens e serviços com pedidos privados pagáveis em Scruple. Seu [código-fonte inicial de 27 de dezembro](https://github.com/scruple-money/scruple-marketplace/commit/9e0c0b3306b9ea8817fd300f1470543b78c62440) é a v0.1.0, e o [README fixado](https://github.com/scruple-money/scruple-marketplace/blob/9e0c0b3306b9ea8817fd300f1470543b78c62440/README.md) descreve esses anúncios e pedidos privados.

### Cell Squad {#world-atlantislabs-cellsquad}

Este jogo para Android chegou em 28 de dezembro em seu primeiro [APK assinado de loja](https://nostr.at/nevent1qqs8klsyx3wxaktvl0tlfy223ju6wzktplywnlc3m4fvmwwpmwum45cprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkkc9fjr) observado. Ele oferece modo solo offline ou cooperativo por proximidade via Bluetooth em um transporte separado, com login Nostr opcional. A versão [0.1.4](https://nostr.at/nevent1qqsqrfdqmkhqn8ku8c79swfn325l4kphkad4asjgevv6jxjvkk79uxqprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetknjwknt), de 29 de dezembro, adiciona rankings dos cinco primeiros colocados, um global e outro de perfis seguidos no Nostr. O Amber solicita aprovação para publicar recordes pessoais, e as classificações em cache continuam disponíveis offline. A compilação [0.1.5](https://nostr.at/nevent1qqsdsyylaqcxq7mwa79vcsuufcepttrvxs4j7gdsdd5svq0pw9g0q4sprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetk258kdu), de 30 de dezembro, mantém visíveis as pontuações anteriores à ressurreição paga. Nenhum código-fonte público nem teste independente de jogabilidade foi localizado.

### Catatan {#tigefa4u-catatan}

Em sua versão inicial, o [código-fonte de 26 e 27 de dezembro](https://github.com/tigefa4u/nostr/blob/64f43ce86b7ad596b85546e081b4c36f74ba90d9/README.md) do Catatan implementa um microblog web de proprietário único sustentado por um relay em Cloudflare Worker. Seu feed público faz leituras por meio de um relay Nostr de mesma origem, e a publicação usa autenticação [NIP-42](/pt/topics/nip-42/) com uma chave de administrador na lista de permissão. O código-fonte oferece suporte a [upload de imagens e exportação de mídia](/pt/topics/blossom/). Tanto o [site público](https://tigefa.top/) quanto o [documento NIP-11 do relay](https://tigefa.top/relay) estão acessíveis, embora a data da primeira implantação em produção não tenha sido verificada.

### Fizz Website Tester {#agent44labs-fizz-website-tester}

A Agent44 Labs divulga o Fizz para testes de navegador [NIP-90](/pt/topics/nip-90/) de kind 5600 em um [anúncio assinado](https://njump.me/nevent1qqs2lc7yl4v2skef5zp53ktxpwfgd2dlyrtcmkl08fnvqjga9z3f5hcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgqgcwaehxw309aex2mrp0yh8xmn0wf6zuum0vd5kzmqpz4mhxue69uhhyetvv9ujumn0wd68ytnwv46qz9rhwden5te0wfjkccte9ejxzmt4wvhxjmczyqj6um6us9zj89zqv7xnmfmgvjn65jn0nqvyst06kcg00zq7u40p5x69j2k) de 30 de dezembro que identifica a mesma chave de provedor configurada em sua própria [página de testes](https://agent44labs.com/tester). Essa página descreve o envio de ações ou asserções em um site público e o recebimento de um resultado de aprovação ou falha com uma captura de tela. Testes pagos subsequentes usam Lightning. O anúncio e a página no ar confirmam o provedor e o fluxo divulgado, embora nenhum job real nem pagamento tenham sido submetidos.

## Trabalho de protocolo e especificações

### NIP-29 adiciona reações a chamadas em grupo {#nip-29-call-reactions}

Uma atualização do [NIP-29](/pt/topics/nip-29/), o padrão do Nostr para grupos baseados em relays, [foi mesclada em 27 de dezembro](https://github.com/nostr-protocol/nips/commit/8b67ed190132be48668d8d0e04384e25f842435c) para definir reações interoperáveis com emojis em chamadas em grupo como comportamento opcional dos clientes. O LiveKit transporta o áudio e o vídeo das chamadas em grupo, além dos dados das reações. Essas reações usam pacotes de dados efêmeros do LiveKit que nunca se tornam eventos Nostr.

### Cordn esboça sinais em tempo real para grupos {#cordn-group-live-signals}

O [PR #19 da especificação do Cordn](https://github.com/Cordn-msg/cordn/pull/19) especifica como a distribuição existente por assinaturas transmite indicações transitórias de digitação junto com a presença em grupos e chamadas do [Cordn](/pt/topics/cordn/), sem persistência nem replay. Esse rascunho, abordado na edição de 16 de dezembro, já foi mesclado.

### FIPS esboça orientações sobre endpoints de relay e caminhos {#jmcorgan-fips-frcs}

O [FIPS](/pt/topics/fips/) consolidou sua especificação de protocolo de transmissão no [corpus FRC](https://github.com/jmcorgan/fips-frcs/commit/5f5b05e5cf9575f5cdc97ddf345ef962490dafeb), incluindo o rascunho proposto FRC-1601 para rendezvous no Nostr.

### ONOSENDAI esboça regiões de entrada assinadas {#onosendai-signed-entry-regions}

Um [rascunho mesclado](https://github.com/arkin0x/cyberspace/pull/104) permite que jogos exijam entrada a partir de regiões em dados de mundo assinados do [Cyberspace](/pt/topics/cyberspace/). Outro [rascunho local do projeto](https://github.com/arkin0x/cyberspace/pull/159), também mesclado, define Marcadores de Região de kind-3346 dentro de pacotes selados por localização já existentes, em que os leitores exibem um único marcador aplicável e respeitam silenciamentos por proprietário ou marcador.

### ONOSENDAI especifica como lidar com regras de mundo sem suporte {#onosendai-unsupported-world-rules}

O [PR #105](https://github.com/arkin0x/cyberspace/pull/105) instrui os clientes a ignorar regras opcionais sem suporte e a recusar a entrada quando uma regra obrigatória não tiver suporte. Esse rascunho, abordado na edição de 18 de novembro, já foi mesclado.

### ONOSENDAI esboça referências a serviços de chaves para objetos criptografados {#onosendai-encrypted-object-key-service}

O [PR #70](https://github.com/arkin0x/cyberspace/pull/70) mescla um rascunho que permite a objetos 3D parcialmente criptografados indicar um serviço de chaves HTTPS, com uma prévia quando os clientes não conseguem obter a chave.

## Nostr em 2026: retrospectiva do ano

### Mensagens em grupo entre implementações {#2026-group-messaging}

Esta seleção de marcos de 2026 vai de 1 de janeiro a 29 de dezembro às 12:00 UTC. Em 23 de novembro, uma implementação independente em Kotlin lançou o [Marmot KMP v3.2.0](https://github.com/vitorpamplona/marmot-kmp/releases/tag/v3.2.0). Nesse mesmo mês, também testou a troca de eventos entre implementações em um [loopback de linha de comando](https://github.com/vitorpamplona/marmot-kmp/pull/23) entre `amy` e `wn` 0.19.0 do White Noise, construído sobre o [Marmot](/pt/topics/marmot/) Development Kit (MDK). O Kotlin leu 15 eventos do White Noise, e o MDK leu 26 eventos do Kotlin. A verificação em loopback cobriu apenas esses eventos de aplicação testados. Em dezembro, a implementação compartilhada em Rust por trás do White Noise lançou a versão estável [MDK v0.24.0](https://github.com/marmot-protocol/mdk/releases/tag/v0.24.0), com continuidade nas atualizações que exige migrações coordenadas de armazenamento.

### Distribuição e proveniência de aplicativos Android {#2026-app-distribution}

Em 4 de setembro, a [Zapstore 1.1.2](https://github.com/zapstore/zapstore/releases/tag/1.1.2), loja de aplicativos Android sem necessidade de permissão, trouxe validação de ID de evento do [NIP-01](/pt/topics/nip-01/) para rejeitar eventos divergentes e passou a exibir o ID do pacote instalador para aplicativos instalados por outras fontes. Um [commit no relay da Zapstore](https://github.com/zapstore/relay/commit/3919bf28428c3223fcbdadea87704ffbeac8bc97) manteve hashes repetidos de certificado de assinatura para que a linhagem de assinatura de um aplicativo persista entre rotações de chave, e um [commit no relay](https://github.com/zapstore/relay/commit/2db190fe96c84da0fc3a6dac6001e7f160917f2c) de outubro adotou tags dedicadas de ancestralidade de certificado. Em novembro, a [Zapstore 2.0.5](https://github.com/zapstore/zapstore/releases/tag/2.0.5) permitiu que usuários desativassem os recursos sociais. Essa opção desconecta os usuários e limpa os dados sociais locais sem remover aplicativos e catálogos salvos.

### Armazenamento de arquivos: de servidores empacotados a uploads padronizados {#2026-file-storage}

Em 9 de abril, o [Bloom v0.1.0](https://github.com/nostrnative/bloom/releases/tag/v0.1.0) foi lançado como servidor [Blossom](/pt/topics/blossom/) e relay Nostr empacotados para desktop, com endereçamento SHA-256 e metadados de arquivo do [NIP-94](/pt/topics/nip-94/). Seu lançamento no GitHub lista pacotes de desktop para macOS e Windows, além de Linux. Também lista builds APK e AAB para Android. Em 22 de novembro, o Blossom adicionou o [BUD-13](/pt/topics/bud-13/) como um rascunho de especificação opcional e mesclado ([PR #100](https://github.com/hzrd149/blossom/pull/100)). O rascunho define [uploads endereçados por hash e espelhamento opcional](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/13.md), combinados com [descoberta de métodos](https://github.com/hzrd149/blossom/blob/72ccc5dcce26489ee12dc88c47216a6ebbbb2d07/buds/01.md#feature-discovery) para que clientes verifiquem quais operações um servidor suporta.

### Git sobre Nostr: rascunhos e navegação de repositórios {#2026-git-over-nostr}

Cliente Git baseado no [NIP-34](/pt/topics/nip-34/), o [GitWorkshop 4.1.0](https://njump.me/nevent1qqswf45vw8y5metnu8tc2fge0lr7sy8nmuk264kryrd45wqles5kfvqqrtwl3) introduziu rascunhos recuperáveis de contribuição salvos localmente por conta, para que o trabalho inacabado sobreviva a reinicializações do navegador. A versão também incluiu novas tentativas explícitas e manteve manuais as de assinatura e pagamento. Em dezembro, o lançamento assinado do [GitWorkshop 4.6.0](https://njump.me/nevent1qqs0943euxkksm34sqv6nslx5dfepv39ulg00u6jxfmtjkvr8h34t7gprpmhxue69uhhyetvv9uju7npwpehgmmjv5hxgetkqgs2qzx779ted7af5rt04vzw3l2hpzfgtk0a2pw6t2plaz4d2734vngk6ra4g) adicionou um navegador opcional de repositórios para operadores de servidores GRASP, que hospedam repositórios Git anunciados e localizados via Nostr. A atualização combina esse navegador com um [serviço complementar de pré-visualização](https://gitworkshop.dev/npub15qydau2hjma6ngxkl2cyar74wzyjshvl65za5k5rl69264ar2exs5cyejr/relay.ngit.dev/gitworkshop-previews/commit/ac38bada515911d7aa660a413acd46eb46ad39f6) e usa URLs curtas do [NIP-AD](/pt/topics/nip-ad/), que permanece como uma [proposta em rascunho](https://github.com/nostr-protocol/nips/pull/2406).
