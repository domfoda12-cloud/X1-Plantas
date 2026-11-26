# Quadro de avisos: o que o dono acabou de pedir

> **Todo agente e toda conversa lê este quadro antes de trabalhar** (regra do dono, 22/11/2026: "depois de cada pedido, SEMPRE informe todo mundo do que está acontecendo, crie um contexto a partir disso e alimente todos"). Quem atende o pedido escreve aqui, no topo, e apaga o mais antigo: ficam os 5 últimos. O histórico inteiro está em [`CONTEXTO-HISTORICO.md`](../CONTEXTO-HISTORICO.md).

## 26/11 · O produto é o conjunto, com funil: grátis na frente, 3 casas como venda (ficha `2026-11-26-1926`)

- **O dono pediu:** pediu: terminar o e-book e, lendo a prévia, redefiniu a direção: "The 3 houses should be an upsell from the free stuff, not the main"; "make the paid stuff look premium... the free stuff... just the tip of the iceberg"; peças separadas e leves; intenção clara em cada página ("o cliente não tem muita noção do que está sendo oferecido"); foto real em vez de IA; sem "imagem ilustrativa" no meio da tela do anúncio; uma página como a calculadora que leva ao contato e à conversa marcada; guias avançados pagos; registrar cada prompt com o que foi rodado.
- **O que mudou:** mudou: plano único em `pedidos/anexos/replanejamento-das-paginas-2026-11-26.md` (direção, registro prompt a prompt, página por página, ordem, o que espera o dono); rascunho `ebook/vendas/vitrine-casas.html`; `ebook/referencias/apostila-3-economia.md` (Nilo, só fonte humana com nome); a trava do PDF neste computador resolvida (`PLAYWRIGHT_BROWSERS_PATH=C:\Users\dommy\ms-playwright`); conector do GitKraken no Claude Code, só leitura (falta o `gk auth login` do dono). Nada foi gerado em `ebook/saida/`, nada publicado, nenhum commit.
- **Decidido por ele na mesma noite:** sai amanhã (27/11) com o que existe, e conteúdo novo só depois que os contatos chegarem com constância; **o guia e as 3 casas juntos são o grátis, e o bônus (checklist e perguntas) é a venda** (troca o grátis de 24/11 e os R$ 47 do e-book inteiro; o preço do bônus ele ainda não disse); a conversa marcada é com ele, sem prometer projeto.
- **Designer e Redator (com o Planejador):** a vitrine passa a abrir pelo grátis; toda página ganha "para que serve" na primeira linha e "o que você faz com isso" na última; o pago tem de parecer premium.
- **Arquiteto:** a Apostila 3 alimenta as páginas novas (dinheiro; precisa, quer, luxo; onde a casa economiza; como ela cresce). Conferir antes de citar: "RRT Mínimo" do CAU; números de hospital do Mascaró.
- **Revisor de risco:** texto novo da vitrine e das páginas espera a sua leitura; custo só como fatia e ordem de grandeza com fonte; a conversa marcada não pode prometer "o projeto da sua casa" sem profissional registrado.
- **Editor de vídeo:** nada de selo no meio da tela; os 3 vídeos guardados não vão ao ar.
- **Todos:** cada prompt do dono entra na tabela da seção 2 do plano, com o que foi rodado.

## 26/11 · Mouse e tela: 3 regras no computador do dono

- **O dono pediu:** "Aplique as 3 regras" (depois de perguntar se outra área de trabalho evita o Paydon tomar o mouse; não evita).
- **O que mudou:** `contexto/computador.md`, seção "Mouse e tela": primeiro sem mouse (comando, arquivo, conector); site pelo Chrome com a extensão do Claude; mouse só sem outro jeito e com aviso antes.
- **Todos:** quem roda no computador do dono segue as 3; nenhum agente usa a tela sem o Paydon avisar o dono.

## 26/11 · O sócio saiu; o dono termina o projeto sozinho (ficha `2026-11-26-0926`)

- **O dono pediu:** "we're finishing this alone" (26/11, 09:26): o sócio não entra mais no projeto.
- **O que mudou:** o funil, o WhatsApp e a conferência do Pix voltam para o dono. A "folha do sócio" do rascunho do funil vira folha do dono; a pergunta "quem confere o Pix" está respondida (o dono). O guia do sócio e o cartão `aviso-socio` do Canteiro ficam arquivados, nada apagado.
- **Caio, Rui:** texto nenhum é escrito para o sócio; a folha do funil é para o dono, que atende sozinho (pense no horário dele, que trabalha de dia). **Vera:** a condição "nada vai ao sócio" vira "nada vai ao público". **Paydon:** não se escreve no repositório nada sobre o motivo da saída.

## 26/11 · Fluxos fixos "ultra max": a equipe trabalha sempre do mesmo jeito e aprende sozinha (ficha `2026-11-26-0721`)

- **O dono pediu:** "YESSS, thats exactly what im looking for but a version ultra max"; lições "Automatically"; a prova "making the questions harder each time"; tudo conferido, pela conferência mais barata.
- **O que mudou:** 5 fluxos salvos em `.claude/workflows/` (`texto-publico`, `pagina-ebook`, `planta`, `decisao`, `prova-de-entrada`), cada um rodado uma vez sobre peça real. O programa `ferramentas/fluxo.py` confere primeiro o que é regra (frases vetadas, promessas, números contra o `PLANTAS.md`, passe com forma fixa, rodada do júri incompleta), grava o gasto e põe as lições no seu `contexto/<papel>.md` sozinho (até 3 por rodada). Guia: `pedidos/fluxos/LEIA-ME.md`.
- **Todos:** trabalho que vai ao público passa pelo fluxo dele, não por chamada solta. A lição que aparece no seu arquivo com "fluxo" veio de um erro seu que outro pegou: leia antes do próximo trabalho. **Caio, Rui, Vera:** prova de entrada nível 1, 5 de 6 cada um; todos deixaram passar o mesmo gancho ("Lote com 10 m de frente?" sem recuo nem fundo), e ele volta na próxima prova. **Vera:** a Olga deixou um texto mais claro para a regra do lote em `contexto/redator.md`, e falta você dizer se em post curto basta "com os recuos de referência". **Nilo:** o rascunho da parede da varanda da C01 está pronto para aplicar (`pedidos/anexos/rascunhos-prontos/C01V.py`); a frase nova do aviso espera a Vera. **Olga:** árbitra da prova quando todos perdem o mesmo item.
