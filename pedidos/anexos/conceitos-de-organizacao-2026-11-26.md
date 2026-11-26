# Conceitos gerais de organização que servem a este projeto (26/11/2026)

> Pedido do dono (26/11/2026, palavra por palavra): "Search about how to organize things, Im sure there are general concepts that could be applied to everything(or multiple things) and would be valuable for you". Ficha: [`2026-11-26-1926`](../2026-11/2026-11-26-1926-conjunto-com-funil-gratis-3-casas-avancados-conversa.md). Pesquisa: Ana (Pesquisadora), só fonte com autor, cada página aberta hoje. Isto é proposta: nenhuma regra muda sem o sim do dono.

**O problema real:** muitos prompts curtos seguidos, assuntos misturados (e-book, página, Instagram, agenda, agentes) e mudança de ideia no caminho (ex.: prompt 34 "direto ao WhatsApp", trocado no 40 por "landing page"). O projeto já guarda tudo: gancho que grava cada prompt (`ferramentas/guardar-pedido.py`), fichas (`pedidos/`), quadro (`contexto/QUADRO.md`), registro prompt a prompt (seção 2 do [plano](replanejamento-das-paginas-2026-11-26.md)) e "uma coisa por vez" (`CLAUDE.md`). **O que falta não é guardar, é fechar:** hoje a `pedidos/FILA.md` tem **35 fichas abertas e 29 fechadas** (contado em 26/11).

## Os 8 conceitos

### 1. Capturar e esclarecer (GTD, David Allen)
- **O que é:** tudo o que chama a atenção vai para um lugar só ("Capture: collect what has your attention"); depois, cada item é esclarecido: dá para agir? Se sim, qual a próxima ação e o projeto; se não, é lixo, referência ou "em espera" ("Clarify: process what it means").
- **Fonte:** David Allen Company, "What is GTD?", https://gettingthingsdone.com/what-is-gtd/ (aberta em 26/11/2026). Certeza: confirmado no site do autor.
- **O projeto já faz:** a captura (gancho de entrada, ficha, registro da seção 2). Falha conhecida: na conversa aberta em `claude 1` a captura parou (prompt 25).
- **Como aplicar aqui:** ao registrar cada prompt, dar a ele **um dos 4 destinos** do esclarecer: *ação* (vira tarefa com dono), *referência* (vai para o contexto do papel, sem tarefa), *algum dia* (anotado, fora da fila), *resposta* (respondido, fecha na hora). Pergunta pessoal ("When were you born?") e dúvida rápida fecham como *resposta*; ideia para depois (3D com identidade, prompt 37) vai para *algum dia*, não para a fila.

### 2. A próxima ação concreta (GTD)
- **O que é:** cada projeto aberto tem pelo menos uma ação física e visível marcada; a revisão de Allen manda avaliar os projetos "one by one, ensuring at least one current action item on each".
- **Fonte:** David Allen Company, *GTD Weekly Review* (checklist, © 1990-2006), https://gettingthingsdone.com/wp-content/uploads/2014/10/Weekly_Review_Checklist.pdf (aberto e lido em 26/11/2026). Certeza: confirmado no material do autor.
- **O projeto já faz:** "Pronto quando" (o fim) e "Quem executa". Falta o **próximo passo**: a coluna "Estado" da seção 2 diz "A fazer" ou "Espera o dono" sem dizer o passo seguinte.
- **Como aplicar aqui:** toda ficha aberta e toda linha "A fazer" do registro ganham uma linha `Próximo passo: <verbo> <o quê> · <quem>` (ex.: "Vera relê a vitrine nova"; "dono cola o token no terminal"). Ficha sem próximo passo possível não fica aberta: fecha ou vai para *algum dia*.

### 3. A revisão semanal (GTD)
- **O que é:** a cada 7 a 10 dias, uma revisão em três partes: esvaziar a entrada ("Get IN to Zero"), pôr em dia listas, agenda e o que se espera de outros ("Review Waiting For List"), e reler o "algum dia", ativando ou apagando ("Delete items no longer of interest").
- **Fonte:** o mesmo checklist acima; frequência em Kelly Forrister, "GTD Best Practices: Review (Part 4 of 5)", 21/11/2011, https://gettingthingsdone.com/2011/11/gtd-best-practices-review-part-4-of-5/ ("David Allen recommends leading yourself through this every 7-10 days"). Certeza: checklist confirmado; frequência secundária (colaboradora da empresa citando Allen).
- **O projeto já faz:** a skill `bom-dia` (todo dia), a "Pauta da semana" da `explicar-ao-dono`, e a auditoria a cada 3 fichas fechadas (que olha qualidade, não a fila).
- **Como aplicar aqui:** uma vez por semana, o Maestro passa a `FILA.md` inteira: cada ficha aberta sai com próximo passo, fechada, ou em *algum dia*. A lista "espera o dono" vira uma só pergunta em lote para ele, como já se fez nas [perguntas de direção](perguntas-de-direcao-2026-11-26.md).

### 4. Limite de trabalho em andamento (Kanban)
- **O que é:** controlar de propósito quantos itens estão começados e não terminados ("explicitly control the number of work items in a workflow from started to finished"); item novo só começa quando há vaga, e isso melhora o fluxo e o foco.
- **Fonte:** John Coleman, Daniel Vacanti e outros, *The Kanban Guide*, v2025.5 (maio de 2025), https://kanbanguides.org/english/ (aberto em 26/11/2026). Certeza: confirmado no texto dos autores. (É o guia de Vacanti e Coleman; o *Kanban Method* de David J. Anderson não foi aberto.)
- **O projeto já faz:** "Uma coisa por vez" (`CLAUDE.md`, 20/11) é o mesmo conceito para as frentes; mas nada limita as fichas, e as 35 abertas mostram isso.
- **Como aplicar aqui:** um número máximo de fichas **em andamento** (sugestão, não testada: 3), e um estado novo "em espera" para o resto. Prompt novo que não é correção do que está rodando entra na fila, não abre trabalho, até uma vaga abrir. O número quem decide é o dono.

### 5. O gargalo manda na ordem (Teoria das Restrições, Eliyahu Goldratt)
- **O que é:** num sistema, um ponto limita o resultado; os 5 passos: "IDENTIFY the system's constraint", "EXPLOIT", "SUBORDINATE everything else to the constraint", "ELEVATE", e "PREVENT INERTIA from becoming the constraint" (quebrado o gargalo, outro aparece).
- **Fonte:** TOC Institute, "Five Focusing Steps", https://www.tocinstitute.org/five-focusing-steps.html (aberto em 26/11/2026; página sem autor nomeado, cita Goldratt como fundador). Certeza: secundária; o livro *The Goal* (Goldratt e Cox, 1984) não foi aberto.
- **O projeto já faz:** "o que trava o primeiro Pix" (`bom-dia`, Pauta da semana) é a pergunta do gargalo.
- **Como aplicar aqui:** a ordem dos prompts segue o gargalo do dia (hoje: sair em 27/11 com o que existe). Prompt que não mexe no gargalo espera, mesmo sendo bom. E o próprio dono costuma ser o gargalo (login, token, preço, sim da Vera): o que depende dele sobe primeiro na resposta, em lote, e o resto do time trabalha "subordinado" a isso, sem travar.

### 6. Portas de uma via e de duas vias (Jeff Bezos)
- **O que é:** decisões que não se desfazem ("one-way doors") pedem cuidado e consulta; a maioria se desfaz ("two-way doors") e deve ser tomada rápido por quem tem bom julgamento: "you don't have to live with the consequences for that long".
- **Fonte:** Jeffrey P. Bezos, carta aos acionistas de 2015, https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm (aberta em 26/11/2026). Certeza: confirmado no texto original (SEC).
- **O projeto já faz:** a lista do que só o dono decide (preço, título, gasto, publicação, contratação; `CLAUDE.md`) é a lista das portas de uma via; "pensar antes de fazer" (`pedidos/LEIA-ME.md`) gradua o cuidado.
- **Como aplicar aqui:** quando o dono muda de ideia no caminho, porta de duas vias (texto em rascunho, ordem da página, cor) **troca na hora e fica registrada**, sem pergunta; porta de uma via (publicar, gastar, mandar mensagem a cliente, apagar) **para e pergunta**. Isto dá a resposta à ficha `2026-11-25-2056` (prompt novo que interfere no antigo), que ainda está aberta.

### 7. Organizar pelo que se faz com a coisa: PARA (Tiago Forte)
- **O que é:** quatro gavetas pela ação, não pelo assunto: Projetos ("short-term efforts... with a certain goal in mind"), Áreas ("ongoing responsibilities"), Recursos (temas de interesse) e Arquivo ("no longer active"). O lema: "organize by actionability".
- **Fonte:** Tiago Forte, "The PARA Method", Forte Labs, 24/02/2023, atualizado 15/04/2026, https://fortelabs.com/blog/para/ (aberto em 26/11/2026). Certeza: confirmado no texto do autor.
- **O projeto já faz:** quase tudo, com outros nomes: fichas em `pedidos/` (projetos), `contexto/<papel>.md` (áreas), `ebook/referencias/` e `pesquisas/` (recursos), "arquivado, nada apagado" (arquivo). O canal de IA já é projeto separado (26/11).
- **Como aplicar aqui:** cada prompt ganha, no registro, **a etiqueta do projeto** a que pertence (e-book, página, Instagram, canal de IA, agenda/pessoal, sistema). Assim os assuntos misturados num mesmo prompt viram linhas separadas, cada uma na sua ficha, em vez de um prompt só puxar cinco frentes.

### 8. Urgente não é importante (Eisenhower)
- **O que é:** "I have two kinds of problems, the urgent and the important. The urgent are not important, and the important are never urgent." Eisenhower atribuiu a frase a um ex-reitor, sem nome.
- **Fonte:** Dwight D. Eisenhower, discurso na Segunda Assembleia do Conselho Mundial de Igrejas, Evanston, 19/08/1954, The American Presidency Project (UCSB), https://www.presidency.ucsb.edu/documents/address-the-second-assembly-the-world-council-churches-evanston-illinois (aberta em 26/11/2026). Certeza: confirmado no discurso. A "matriz" de quatro quadros é posterior (popularizada por Stephen Covey) e não foi aberta.
- **O projeto já faz:** a Pauta da semana pega só o importante (no máximo 3 decisões que destravam).
- **Como aplicar aqui:** o que chega com cara de urgente e não move o gargalo (pergunta de curiosidade, conferir uma conexão) é respondido em uma linha e não abre ficha; o importante sem prazo (identidade do 3D, guias avançados) ganha lugar marcado na revisão semanal, para não ficar sempre para depois.

## As 3 mudanças que mais ajudariam, em ordem

1. **Limite de fichas em andamento + estado "em espera"** (conceitos 4 e 1): o resto entra na fila sem abrir trabalho. Muda direto as 35 abertas. Decide o dono: o número.
2. **Próximo passo em toda ficha aberta e revisão semanal da fila** (conceitos 2 e 3): nada aberto sem um verbo e um nome; uma vez por semana, cada ficha sai com passo, fechada ou "algum dia".
3. **Duas vias troca na hora; uma via para e pergunta** (conceito 6): resolve a mudança de ideia no meio do trabalho e fecha a ficha `2026-11-25-2056`.

## O que não conferi
- O livro *Getting Things Done* (Allen, 2001/2015) e *The Goal* (Goldratt e Cox, 1984): só páginas dos autores ou do instituto; os livros não foram abertos.
- O *Kanban Method* de David J. Anderson e a Lei de Little: o guia aberto não fala da lei.
- A matriz de Eisenhower de quatro quadros (Covey): não aberta; vale só a frase de 1954.
- O número 3 para o limite de fichas é sugestão minha, sem fonte: nenhuma das fontes dá um número.
- Não contei quantas das 35 fichas abertas já estão, na prática, terminadas.
