---
title: "Protocolo Cyberspace"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cyberspace.md
translationDate: 2026-12-30
---

Cyberspace é um protocolo Nostr para um espaço 3D compartilhado, especificado no [repositório arkin0x/cyberspace](https://github.com/arkin0x/cyberspace) e associado ao cliente ONOSENDAI. Eventos Nostr assinados posicionam objetos nesse espaço e registram o movimento de avatares como uma cadeia de saltos, cada um carregando uma prova que os verificadores conferem.

## Objetos e portas

A [mesclagem de objetos transportados](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e) inclui no payload pai os objetos transportados por um objeto SNO. Uma tabela raiz resolve posicionamentos por endereço `a` antes de qualquer busca em relay, com cada entrada indexada sob a chave do autor do objeto transportador, de modo que a cópia na raiz prevalece sobre uma referência buscada. Quando uma entrada está presente, mas é inválida, ela gera um placeholder e não dispara uma busca. Objetos transportados ficam selados dentro da bolsa, e republicar um objeto a partir de uma bolsa omite sua tabela, a menos que o usuário escolha o contrário.

A [mesclagem de portas e visuais de baús](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f) adiciona portas de kind `3341`. Cada porta identifica uma sala em uma altura específica, e a chave da sala deriva da chave de localização mais um segredo da porta. A bolsa da sala é selada, e há suporte para portas múltiplas ou aninhadas. Rotacionar uma fechadura DEVERIA rotacionar o segredo e selar novamente a sala. Um baú usa a primeira tag de visual bem-formada para seu formato fechado ou aberto, e um payload com falha resulta em ausência de visual. Os vetores de teste para portas aguardam uma primeira implementação.

Ambas as mudanças eram propostas abertas em outubro e agora são texto normativo da especificação.

## Provas de movimento

A [revisão de resíduos amostrados](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879) altera o compromisso da prova de salto para resíduos modulares selados por Merkle com 16 aberturas amostradas. Um verificador confere resíduos do tamanho de uma palavra sem reconstruir as raízes grandes. Árvores e chaves de localização permanecem inalteradas, e as novas tags `proof`, `mn` e `mp` são obrigatórias.

A única exceção é uma [lista de IDs exatos de saltos legados](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6) que reúne 2658 IDs de saltos da versão 1 aprovados na auditoria publicada pelo projeto, omitindo 8 saltos reprovados. Não há período de carência baseado em data. O censo dessa auditoria leu um único relay e deixou de fora um relay de feeds, logo a lista não comprova cobertura histórica completa.

[Vetores normativos de cadeias assinadas](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1) fixam o veredito, a posição e o ponto de falha para 158 cadeias sintéticas de movimento, sendo 140 portadas e 18 novas. Em separado, [vetores de referência não normativos de prova de salto](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd) cobrem 7 saltos de provador e 26 casos de verificador para que implementações portadas para outras linguagens possam comparar codificações exatas. Havendo divergência, prevalece o texto da especificação.

Essas mesclagens alteram a especificação. Elas não mostram quais clientes verificam as novas provas ou renderizam portas, nem trazem qualquer alegação de desempenho de hardware.

---

**Fontes primárias:**
- [Rascunho de marcadores de região](https://github.com/arkin0x/cyberspace/pull/159)
- [Regras de entrada em dados assinados de mundo](https://github.com/arkin0x/cyberspace/pull/104)
- [Regras de mundo obrigatórias e opcionais](https://github.com/arkin0x/cyberspace/pull/105)
- [Serviços de chaves e prévias de objetos criptografados](https://github.com/arkin0x/cyberspace/pull/70)
- [Repositório da especificação do Cyberspace](https://github.com/arkin0x/cyberspace)
- [Objetos SNO transportados no payload pai](https://github.com/arkin0x/cyberspace/commit/9210d6dff16637079c8339a9c957c60cbd3a744e)
- [Portas e visuais de baús](https://github.com/arkin0x/cyberspace/commit/bd9125eea93274ee589657f0bd23203916ead40f)
- [Provas de salto com resíduos amostrados](https://github.com/arkin0x/cyberspace/commit/8b45430af330f6e93ee763716d33868706cc2879)
- [Lista auditada de IDs de saltos legados](https://github.com/arkin0x/cyberspace/commit/957021e2138b1477d2255e2678f0de889eb5fcd6)
- [Vetores normativos de cadeias assinadas](https://github.com/arkin0x/cyberspace/commit/3ffa27552a6f65e75f235a6bea93930333b065b1)
- [Vetores de referência portáteis de prova de salto](https://github.com/arkin0x/cyberspace/commit/06c287332651f99b75e609b7b098e165993750fd)

**Mencionado em:**

- [Boletim #55](/pt/newsletters/2026-12-30-newsletter/#onosendai-signed-entry-regions)

- [Boletim #54](/en/newsletters/2026-12-23-newsletter/#arkin0x-cyberspace)

- [Boletim #53: Cyberspace indexa movimento e nomes de construtores](/en/newsletters/2026-12-16-newsletter/#cyberspace-142)
- [Boletim #49](/en/newsletters/2026-11-18-newsletter/#arkin0x-cyberspace-111)
- [Boletim #46](/en/newsletters/2026-10-28-newsletter/)
