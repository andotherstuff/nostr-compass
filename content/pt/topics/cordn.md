---
title: "Cordn"
date: 2026-11-04
draft: false
categories:
  - Protocol
translationOf: /en/topics/cordn.md
translationDate: 2026-12-30
---

Cordn é um protocolo de mensagens [MLS](/pt/topics/mls/) assistido por coordenadores que opera sobre [ContextVM](/pt/topics/contextvm/) e Nostr, desenvolvido no [repositório do Cordn](https://github.com/Cordn-msg/cordn). Apesar do nome parecido, é um projeto separado do Concord. Usuários podem publicar um KeyPackage de último recurso em um ou mais coordenadores para que outros possam convidá-los.

## Declarações sobre coordenadores entre dispositivos

Os dispositivos de um usuário compartilham um metadocumento criptografado que traz o KeyPackage de último recurso e o conjunto de coordenadores em que ele está publicado no momento. O [PR #12](https://github.com/Cordn-msg/cordn/pull/12), mesclado em 30 de outubro, altera esse conjunto de uma união acumulativa para uma declaração de publicação atual. Adotar o conjunto de um dispositivo par substitui as declarações locais, incluindo retratações, de modo que dispositivos vinculados deixem de ressuscitar relações removidas com coordenadores.

A ausência do campo `coordinators` indica uma entrada legada ou desconhecida e NÃO DEVE ser interpretada como retratação. Um array vazio explícito significa que o pacote não está publicado em nenhum lugar. Para uma despublicação completa, o dispositivo mantém a mesma entrada de KeyPackage com um conjunto de declarações vazio. Quando uma entrada mais recente traz declarações, ela representa uma rotação explícita e substitui a anterior, enquanto uma simples emissão não publicada não toma o lugar da superfície de convite atual.

Até que sua própria publicação seja concluída, um dispositivo com retratação ou rotação local não publicada adia a adoção de um conjunto de declarações mais antigo de um dispositivo par. Cada retratação é o conjunto explícito de declarações anterior menos o novo, e não um marcador local mutável.

Coordenadores inalcançáveis ainda podem manter uma cópia remota órfã. A retratação não prova que essa cópia foi excluída, e a resolução automática NÃO DEVE readotá-la. Uma reinclusão explícita pode reconciliá-la mais tarde. Clientes PODEM associar uma retratação adotada ao encerramento da cobertura automática, o que é política local.

A mudança consiste em texto de protocolo mesclado e não corresponde a um lançamento de cliente.

---

**Fontes primárias:**
- [Rascunho de sinais de grupo ao vivo](https://github.com/Cordn-msg/cordn/pull/19)
- [Repositório do Cordn](https://github.com/Cordn-msg/cordn)
- [PR #12 do Cordn](https://github.com/Cordn-msg/cordn/pull/12) - Conjuntos de declarações sobre coordenadores que convergem entre dispositivos

**Mencionado em:**

- [Boletim #55](/pt/newsletters/2026-12-30-newsletter/#cordn-group-live-signals)

- [Boletim #53: Hushroom](/en/newsletters/2026-12-16-newsletter/#hivetalk-hushroom)

- [Boletim #52: Coordenador do Cordn e CVM ad hoc](/en/newsletters/2026-12-09-newsletter/#cordn-msg-cordn)
- [Boletim #52: Staircase](/en/newsletters/2026-12-09-newsletter/#opensauce-staircase)
- [Boletim #52: Hushroom](/en/newsletters/2026-12-09-newsletter/#hivetalk-hushroom)
**Veja também:**
- [MLS (Message Layer Security)](/pt/topics/mls/)
- [ContextVM](/pt/topics/contextvm/)
