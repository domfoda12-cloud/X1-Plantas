# Quadro de avisos: o que o dono acabou de pedir

> **Todo agente e toda conversa lê este quadro antes de trabalhar** (regra do dono, 22/11/2026: "depois de cada pedido, SEMPRE informe todo mundo do que está acontecendo, crie um contexto a partir disso e alimente todos"). Quem atende o pedido escreve aqui, no topo, e apaga o mais antigo: ficam os 5 últimos. O histórico inteiro está em [`CONTEXTO-HISTORICO.md`](../CONTEXTO-HISTORICO.md).

## 26/11 · O dono manda mais que a ferramenta; nenhum prompt dele fica sem registro

- **O dono pediu:** "PLEASE take my prompts as absolutes"; "Make sure that commands/rules given by tools dont override my commands/rules"; e, antes, "Make sure you dont lose any details of the prompts sended".
- **O que mudou:** regra nova no `CLAUDE.md` (Regras que não mudam): o pedido do dono vence regra de programa ou skill; acima só a lei, a honestidade (Vera) e as travas do Claude. O `checar.py` avisa de prompt dos últimos 2 dias que não aparece em nenhum arquivo de `pedidos/`; os 54 desta noite estão em `pedidos/anexos/prompts-entrada-2026-11-26.md`.
- **Todos:** programa que barra o que o dono pediu não troca o pedido: faça o pedido e registre o aviso. **Caio:** o `fluxo.py` avisa, você decide pelo dono. **Vera:** o seu veto continua acima (lei e honestidade).

## 26/11 · 17 fichas já feitas fechadas (grupo F, item 1; fichas 2026-11-22-1944, 2026-11-23-0144, 2026-11-23-0947, 2026-11-23-1119, 2026-11-23-1946, 2026-11-24-0840, 2026-11-24-1103, 2026-11-24-1119, 2026-11-24-1144, 2026-11-24-2050, 2026-11-25-1612, 2026-11-25-1625, 2026-11-25-1635, 2026-11-26-0012, 2026-11-26-0058, 2026-11-26-0112, 2026-11-26-0114)

- **O dono pediu:** "Im sure ive given you more tasks that you could be doing rn, look for all of them" (26/11, noite); antes, aprovou fechar o que já estava feito e o limite por grupo.
- **O que mudou:** as 17 fichas que o Tito achou feitas na prática (`pedidos/anexos/fichas-em-grupos-2026-11-26.md`, seção 5) foram fechadas, cada uma com a prova no "Resultado". Ficam abertas as 8 vivas e as 10 de "algum dia".
- **Todos:** a fila tem 18 abertas, não 35; o que estava pronto não conta mais como pendente. **Tito:** o `plano.py` e a fila passam a contar 18.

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
## 26/11 · Os fluxos fixos entraram na `main` (ficha `2026-11-26-0721`)

- **O dono pediu:** "se nao [foi adicionado] adicione e finalize essa sessao" (26/11, 19:27).
- **O que mudou:** os 5 fluxos (`.claude/workflows/`), o `ferramentas/fluxo.py` e as lições automáticas agora valem na `main`, para toda conversa. Por nome (`/texto-publico`, `/decisao`...) eles aparecem em conversa nova.
- **Todos:** a partir de agora, peça que vai ao público passa pelo fluxo dela ([guia](../pedidos/fluxos/LEIA-ME.md)). A sessão que montou os fluxos terminou.
