# Plano do conjunto "Antes do primeiro tijolo" (26/11/2026, noite)

> Ficha: [`2026-11-26-1926`](../2026-11/2026-11-26-1926-conjunto-com-funil-gratis-3-casas-avancados-conversa.md), com os prompts palavra por palavra. Este arquivo junta **tudo o que o dono pediu na conversa da noite de 26/11** (computador dele, aberta na pasta `claude 1`), o que foi feito em cada pedido e o plano que sai disso. **Regra do dono (26/11): cada prompt novo entra no registro da seção 2, com o que foi rodado, na hora.** Isto é plano: frase nova para o cliente passa pelo Redator e pela Vera.

## 1. A direção, em uma tela

1. **O produto não é "um e-book".** É o conjunto do que a gente constrói (plantas, guia, checklist, calculadora, a página, a conversa), entregue a quem for o cliente. "E-book" é apelido de trabalho.
2. **O grátis é a porta e é só a ponta do iceberg** (expressão; não é para desenhar iceberg). **Decisão do dono (26/11, resposta à pergunta 2): o guia e as 3 casas juntos vêm de graça; o bônus (checklist da obra e perguntas ao engenheiro) é a venda.** Depois vêm os guias avançados pagos e a conversa marcada. (Antes, no prompt 21, a leitura era "as 3 casas são a primeira venda"; vale esta.)
3. **O que é pago tem de parecer premium, sempre.** E o trabalho tem de ser muito técnico e profissional, com resultado impressionante desde a primeira entrega, e melhor a cada uma.
4. **O que o cliente leva:** uma direção clara do que ele precisa para construir a casa que quiser, gastando o mínimo e ainda tendo o que precisa, o que quer e os luxos. Eficiência.
5. **O cliente não sabe o que está sendo oferecido.** Toda peça diz, logo de cara, o que é, para que serve e o que ele faz com ela.
6. **Peças separadas e leves**, em vez de um arquivo só.
7. **Imagem real em vez de imagem de IA**, e só se a foto der o efeito que a página quer. Nada de "imagem ilustrativa" no meio da tela do anúncio.

### A escada

| Degrau | O que é | Existe? | Papel |
|---|---|---|---|
| 0 · Porta | Página "Qual casa cabe no seu lote?" (frente x fundo) | Rascunho (`ebook/vendas/vitrine-casas.html`) | Entrada e entrega |
| 1 · Grátis (a ponta) | **O guia e as 3 casas, juntos** (dono, 26/11; troca o grátis de 24/11, que era só a Casa Compacta, a ficha e o guia inicial) | Sim, em prévia (17 págs.) | Traz o contato e faz a pessoa confiar |
| 2 · O bônus | Checklist da obra (13 fases, 64 itens) + 29 perguntas ao engenheiro, 12 págs. **Preço: o dono não disse** (os R$ 47 eram do e-book inteiro) | Sim, em prévia, **com selo de rascunho até um profissional ler** | Primeira venda |
| 3 · Guias avançados | "Onde vai o dinheiro", "Como a casa cresce", mais casas | **Não** (base pronta: Apostila 3) | Segunda venda |
| 4 · Conversa marcada | **Com o próprio dono** (26/11): ajuda a escolher a planta e a preparar o que levar ao profissional do cliente; não entrega "o projeto da casa". Se a oportunidade for boa, um amigo engenheiro e um arquiteto podem entrar | **Não** existe ainda | Topo |

## 2. Registro: cada prompt, o que foi rodado, onde ficou

| # | Prompt do dono (resumo fiel; inteiro na ficha) | O que foi feito | Estado |
|---|---|---|---|
| 1 | "finish the fucking E-book finally" | Achado o repositório; lido o estado do e-book. **Trava do PDF resolvida:** o Python da Microsoft Store não enxergava `%LOCALAPPDATA%\ms-playwright`; navegadores movidos para `C:\Users\dommy\ms-playwright` e criada a variável de usuário `PLAYWRIGHT_BROWSERS_PATH`. `livro.py --previa` rodou: 17 págs., bônus 12, grátis C01 | Feito |
| 2 | "see it page to page" | Prévias copiadas para `claude 1` (`ebook-PREVIA-26-11.pdf`, `bonus-PREVIA-26-11.pdf`) e abertas | Feito |
| 3 | "Is that all that we are offering? open all what we have ready" | Abertos os 11 arquivos prontos (PDFs, calculadora, mockups, roteiros, vídeos). Prévia regerada depois do merge `9b2a95d` | Feito |
| 4 | "put it in a tab where i just have to click" | `claude 1/TUDO-PRONTO.html`: uma página com um link por peça | Feito |
| 5 | "Did you use open art to create the video x1-plantas-principal?" | Lido o histórico: sim, em 21/11 (8 clipes Kling 3.0, cerca de 1.400 créditos), noutra conversa | Respondido |
| 6 | "These images are a bit dissapointing... token restriction or perfomance?" | Lida a retrospectiva: nem um nem outro; partiu de ilustração, sem referência de estilo, comprimido para o WhatsApp | Respondido |
| 7 | Capa: "me pergunte se não tem uma maneira diferente de mostrar" as plantas | Perguntado com 4 opções (3 casas na régua, 3D, planta + 3D, blueprint); ele respondeu com o pedido 8 | **Aberto** (seção 4, capa) |
| 8 | "Everything its also compacted together... should be separated" | Prévia separada em 6 arquivos (`claude 1/Ebook-separado-PREVIA/`), com um script à parte. O gerador ainda faz um arquivo só | Prévia feita; gerador **a fazer** |
| 9 | "a claude artifact... crazy slide show, is it possible" | Lido o artefato "A Casa que Sobe" (48 quadros ao rolar). Dá: tira de 4 quadros no PDF; a versão que anda precisa de link | **Espera o dono** (link ou QR) |
| 10 | "Adjust and rethink the plans for each page" + o Arquiteto estudar com "human fonts" + o objetivo | Lidas as 17 páginas; plano página por página (seção 4). O Nilo estudou só com fonte humana e com nome: `ebook/referencias/apostila-3-economia.md`, 9 achados no caderno de pesquisa | Feito; achados na seção 4 |
| 11 | Anúncio: "ilustrative" no meio da tela, "horrendous"; imagens de IA no PDF → procurar foto real | Selo: já era regra de 22/11; os 3 vídeos guardados são de antes. Fotos: busca no Pexels, licença conferida | Regra anotada; troca **espera o sim** |
| 12 | "Be sure that the image found gives the purpose/effect" | Cada candidata olhada contra a página: 3 páginas com foto que serve, 1 sem (trena), 1 reprovada; a fachada da F01 volta ao desenho (seção 6) | Feito; trena **a buscar** |
| 13 | "there should be a funnel aspect" | Lido o fim da planta grátis: já tem "Essa foi 1 de 3". O pago e os arquivos separados não têm | **A fazer** |
| 14–15 | "the 3 houses in something like" a calculadora (mandou cedo) | Esperei ele completar | — |
| 16 | "a page converting the Client to get in contact... work in the project of their house together" | Criada `ebook/vendas/vitrine-casas.html` (rascunho) e testada com o Playwright: 8x15 → C01; 5x25 → E03; 10x25 → as 3; 4 m → nenhuma; imagens e links do WhatsApp conferidos | Rascunho feito |
| 17 | "very technical, professional, impressive results" + reunião marcada + "more advanced ebooks for a price" | O passo 3 da vitrine virou "marcar a conversa"; escada escrita; trava do profissional registrado apontada | **Espera o dono** (quem faz a reunião) |
| 18 | "Deixe a intenção... clara... o cliente não tem muita noção" | Regra para todas as páginas (seção 3) | **A fazer** |
| 19 | "calling it an e book but really its just about giving them the things that we're building" | Produto tratado como conjunto; nada renomeado | **Espera o dono** (o nome) |
| 20 | "Organize and think about all prompts... update the plan" | Este arquivo, a ficha e o aviso no quadro | Feito |
| 21 | "The 3 houses should be an upsell from the free stuff, not the main" | Escada refeita (seção 1). A vitrine ainda mostra as 3 casas antes do grátis | Vitrine **a reordenar** |
| 22 | "finish connecting to GITkraken" | GitKraken CLI 3.1.80 já estava instalado, sem login. Rodado `gk mcp install claude-cli --readonly`: o conector entra no Claude Code só para leitura, para não passar por cima da lista de comandos proibidos. Falta `gk auth login`, que só o dono faz | **Falta o login do dono** |
| 23 | "tip of the iceberg" é expressão; "make the paid stuff look premium" | Na direção (seção 1, itens 2 e 3) e nas regras (seção 3) | Regra anotada |
| 24 | "Keep the prompts updating the commands runned" | Esta tabela; regra no topo; lembrança gravada na memória do Claude | Em vigor |
| 25 | O GitKraken só conhece o `x1-plantas`, e os prompts e comandos "não estão mais rodando lá" | Conferido: a conversa abriu em `claude 1`, que não é repositório; por isso o gancho que guarda cada prompt (`ferramentas/guardar-pedido.py`) não rodou nela (a caixa de entrada parou às 19:02, da outra conversa). O que importa foi gravado no repositório (este plano, a ficha, a vitrine, a Apostila 3); as prévias de `claude 1` são rascunho. A conversa foi mudada para a pasta do repositório | Feito (vale a partir do próximo prompt) |
| 26 | "Make me a set of questions about whats unclear or whats needed to have a more clear direction" | Escritas 9 perguntas em ordem (3 que mudam tudo, 6 seguintes) e 6 confirmações: [`perguntas-de-direcao-2026-11-26.md`](perguntas-de-direcao-2026-11-26.md). As 3 primeiras passaram pelo teste do leigo | **Espera as respostas do dono** |
| 27 | "Copy this token and paste it into GitKraken CLI" (com o código) | **Não colei:** código de login é dele; o Claude não digita senha nem código de acesso. O terminal dele está parado em "Please enter your token code:"; é só ele colar ali. O código não foi gravado em nenhum arquivo | **Falta o dono colar** |
| 28 | "But you can see and use x1-Plantas clearly right?" | Conferido: a conversa agora roda dentro de `x1-plantas` (`git status` responde: 44 commits à frente do GitHub, 1 atrás). O aviso automático que guarda cada prompt ainda não gravou nesta conversa (a caixa de entrada parou às 19:02), então o registro segue à mão nesta tabela | Respondido; aviso automático **a conferir** |
| 29 | "I finished the gitkraken connection" | Conferido com `gk whoami`: conta do dono logada, plano Free, GitHub ligado. O conector do Claude Code (só leitura) respondeu no `x1-plantas` | Feito |
| 30 | Respostas às 3 perguntas: "1. Sai amanha, and after we start to consistently get leads we'll start working on improving or making new content"; "2. O guia e as 3 casas juntas vem de graca, e o bonus é o upsell"; "3. Eu mesmo, se a oportunidade for boa tenho um amigo engenheiro e um arquiteto" | Escada e direção trocadas (seção 1). Vitrine refeita: passo 1 "De graça: as 3 casas e o guia", passo 2 "Parte paga: o checklist da obra" (cartão escuro), passo 3 a conversa; teste do lote rodado de novo, passou. Seção 5 refeita para "sai amanhã" | Feito; **falta o preço do bônus** |
| 31 | "Nao existe uma opcao de salvar o trabalho automaticamente?" | Lido o `ferramentas/salvar.py`: ele salva **e envia** à versão principal no GitHub, e enviar é o que a lista de comandos proibidos de hoje barra para o Claude neste computador. Passa a valer: o Claude salva no computador (commit) ao fim de cada pedaço de trabalho, só os arquivos dele, com a conferência verde; o envio ao GitHub continua do dono, pelo GitKraken | Em vigor |
| 32 | A vitrine "é um bom início de uma orientação inicial", mas pelo celular a pessoa consegue ir dali para o guia, para as 3 casas, ou abrir um link para uma landing page? | Respondido com o que é hoje: **não**. A página é um arquivo no computador do dono (ninguém abre de fora) e os botões só abrem o WhatsApp; não há link para o guia nem para as casas. Para funcionar no celular faltam: a página morar num link, os PDFs morarem num link, e a decisão se o grátis abre direto ou chega pelo WhatsApp | **Espera o dono** (onde mora; direto ou pelo WhatsApp) |
| 33 | "O passo 3 é mencionado sendo que não menciona nenhum outro passo... a apresentação... do passo 1 e 2 também tem como melhorar" | Página refeita como um caminho numerado do começo ao fim (4 passos), cada passo com as imagens das páginas que a pessoa recebe (`ebook/vendas/vitrine-img/`, 9 miniaturas tiradas da prévia) | Feito (rascunho) |
| 34 | "ao invés da pessoa preencher... ela seja redirecionada pro WhatsApp logo no começo" | O formulário saiu da página. O primeiro botão, no topo, já abre o WhatsApp com a mensagem pronta; todos os passos abrem o WhatsApp; o lote só entra na mensagem se a pessoa digitou o dela | Feito (rascunho) |
| 35–36 | "um agente tomar conta de receber as informações e marcar uma reunião"; "ou múltiplos agentes" | Anotado como frente nova (seção 9). Não existe ainda: pede uma ferramenta que ligue o WhatsApp do negócio a um agente, com custo; amanhã quem responde é o dono, com as respostas rápidas | **Espera o dono** (ferramenta e gasto) |
| 37 | "As imagens 3D da casa... bem feitas mas sem identidade, só é a casa" | Anotado (seção 9), com proposta: o 3D sobre o papel azul da planta, a régua amarela na frente do lote e a placa do lote fincada na calçada. Fica para depois dos primeiros contatos (decisão dele no prompt 30), a menos que ele puxe para antes | **A fazer** (Designer, motor 3D) |
| 38 | "A parte de medir o seu lote no início também é bem fraca" | Passo 1 refeito: como medir (frente e fundo, em uma linha cada), os dois números e **o lote desenhado em escala na hora**, no azul da planta, com a régua amarela na frente, os recuos tracejados e a maior casa que cabe dentro | Feito (rascunho) |
| 39 | "já que só temos 3 casas... primeiro deveríamos só oferecer elas... Antes de oferecer essa reunião tem que ter já sido apresentado e oferecido as ferramentas de 47RS" | Ordem fixada na página: 3 casas → ferramentas da obra (R$ 47) → conversa. **O preço do bônus ficou respondido: R$ 47.** A parte paga passou a se chamar "as ferramentas da obra" | Feito (rascunho) |
| — | (Vera terminou a leitura da versão anterior) | Veredito NÃO como estava; trocas aplicadas na versão nova, menos a identificação de quem vende: [`veto-vitrine-casas-2026-11-26.md`](veto-vitrine-casas-2026-11-26.md) | **Falta ela reler a versão nova** |
| 40 | "The lead would come straight from insta after saying a keyword... we dont need to go directly to whatsapp"; "somewhat of a landing page, and if the client its more interested or have questions, the option to book a meeting or talk on whatsapp" | Página virou landing page: o botão do topo leva ao passo 1; o grátis abre na própria página (4 botões: o guia e cada casa; arquivos de prévia em `ebook/vendas/vitrine-arquivos/`, fora do git); o WhatsApp ficou só na compra e no passo 4 (dúvida ou marcar conversa). Troca o pedido 34 | Feito (rascunho) |
| 41 | "The free sauce > The 47RS stuff > Even higher upsell booking a meeting for a personal project. Everything looking professional and with a lot of time wasted perfecting it" | A ordem já é essa. O capricho no acabamento vira o próximo trabalho do Designer na página (seção 9) | Ordem feita; acabamento **a fazer** |
| 42 | "The stuff its to be focused from a mobile perspective" | Página pensada primeiro para o celular: botões da largura da tela (um toque por arquivo), campos grandes com teclado de número, e uma barra fixa embaixo com os 4 passos (Lote, Grátis, R$ 47, Conversa). Testado em tela de 390 px: nada passa da largura, a barra leva a cada passo. **Os PDFs continuam em A4**, que no celular pede zoom: formato de celular para eles é trabalho novo (seção 9) | Página feita (rascunho); PDFs **a decidir** |
| 43 | "Continue trabalhando nas coisas que te falei, e simultaneamente quero trabalhar na criação do instagram agora" | Em segundo plano: a Bia (Designer) dá o acabamento da landing page no celular, sem mudar frase; o Caio (Redator) escreve os textos do funil novo (resposta à palavra-chave, bios ajustadas, respostas do WhatsApp) em `pedidos/anexos/textos-funil-novo-2026-11-26.md`. Com o dono: a criação da conta, a partir do material já pronto do personagem Lote Carente (`instagram-identidade-lote-carente-2026-11-24.md`, com o SIM SE da Vera). Salvo no computador o trabalho até aqui (`976f937`) | Em andamento |
| 44 | "First we need an email id say" | Concordo: o e-mail do negócio vem antes (a conta do Instagram nasce com ele, e ele aparece como contato de quem vende). Quem cria é o dono, com a senha e o código dele; sugeridos 3 endereços para ele conferir se estão livres | **Falta o dono criar** |
| — | (Caio terminou os textos do funil novo) | [`textos-funil-novo-2026-11-26.md`](textos-funil-novo-2026-11-26.md): resposta à palavra-chave no Instagram (2 versões), 6 bios ajustadas ("frente norte" virou "frente sul"; bio 6 nova), 4 respostas do WhatsApp, e a lista de uns 34 trechos velhos em `WHATSAPP.md` e `RESPOSTAS-RAPIDAS.md` (mais a skill `oferta-e-whatsapp`). Achado: parte das 29 perguntas fala das 3 casas, então as ferramentas não servem tal como estão para quem não cabe em nenhuma | **Falta a Vera ler; o dono escolhe a bio e se a conversa é paga** |
| — | (Bia terminou o acabamento da landing page) | Só o visual, nenhuma frase mudou: título numa placa fincada, páginas grátis em leque na primeira tela, campos do lote sobre a fita métrica, desenho do lote com grade de 1 m, cartões das casas maiores, passo 3 escuro com "R$ 47" grande, barra que acende o passo atual. Depois dela, as plantas dos cartões passaram a usar cópias leves (de quase 2 MB para 245 KB no total). Teste do lote e largura de 390 px: passou. Ela deixou 3 frases para a Vera e uma ideia para o 3D (a casa sobre o papel azul, com a régua e a placa) | Feito (rascunho); **falta a Vera reler** |
| 45 | "When were you born?" | Respondido (pergunta pessoal, sem trabalho) | — |
| 46 | "Im working on making the accounts, keep working as well"; "After i make the accounts im taking another break so be aware" | Enquanto ele cria as contas e depois descansa: a Vera relê a landing page e os textos do Caio; a outra conversa foi avisada de que os atalhos do WhatsApp estão velhos (sem eu mexer no arquivo dela); as imagens 3D da página passaram para cópias leves, para a página poder ser publicada num link privado. Na pausa dele, o que é dele não anda (publicar para todos, dados de vendedor, gasto) | Em andamento |
| — | (a outra conversa respondeu) | O `WHATSAPP.md` não tinha mudança de conteúdo (só fim de linha, conferido com `git diff --ignore-cr-at-eol`). Os atalhos do WhatsApp ficam com esta conversa: trocar pelos textos do Caio depois da leitura da Vera | **A fazer**, depois da Vera |
| 47 | "Id also be nice to connect my calendar, and create agents that would help me organize my ideas, my steps goals, calls, like a secretary" | Já existe quase tudo: a skill `bom-dia` (resumo da manhã: o que trava a venda, a meta da semana, as fichas abertas e, com o conector, a agenda do dia) e o agente `ajudante` (tarefas pessoais). Faltava só o conector do Google Calendar, que estava pendente desde 23/11: oferecido o botão de conectar (só o dono conecta). Nenhum agente novo criado: o que existe cobre o pedido; agente novo só se, usando, faltar alguma coisa | **Falta o dono conectar a agenda** |
| 48 | "Keep getting information from the tools downloaded and the internet (the sky is the limit) on how to finalize the ebooks... before i go to the gym... come back finish the ad and leave a funnel working overnight" | Pesquisa curta em segundo plano (Pesquisador): resposta automática à palavra-chave no Instagram, PDF grátis lido no celular, o anúncio que leva ao "comente PLANTA", o que quebra à noite. Escrita a lista do funil de noite: [`funil-de-noite-2026-11-26.md`](funil-de-noite-2026-11-26.md) | Em andamento |
| 49 | "When was the first time i used you?... are you having trouble looking at the complete database?" | Respondido com o que existe neste computador: o primeiro registro do projeto é de 16/11/2026, 00:48 (primeiro salvamento no repositório e primeira conversa do Claude Code guardada aqui, às 03:33); o primeiro prompt já dizia "Following the thread from the previous conversation", então houve conversa antes, no claude.ai, que daqui não se lê | Respondido |
| — | (Vera releu a página e os textos) | Página: NÃO com a parte paga à venda sem quem vende; SIM pela rota A. Aplicada a rota A (seção nova do [veto](veto-vitrine-casas-2026-11-26.md)); a rota B fica escrita para quando os dados chegarem. Mandados a ela os PNG da prévia para liberar os 4 botões dos PDFs. Teste do lote passou de novo | Rota A feita; **falta a leitura dos PDFs** |
| 50 | "Search about how to organize things, Im sure there are general concepts that could be applied to everything (or multiple things) and would be valuable for you" | Pesquisa curta em segundo plano (Pesquisador), só fonte com autor, com "como aplicar aqui" e o que o projeto já faz com outro nome: `conceitos-de-organizacao-2026-11-26.md` | Em andamento |
| 51 | "Give me email@ for the project, its a simple @gmail.com" | Sugeridos endereços, em ordem, ligados ao nome do produto e ao personagem; a disponibilidade só se vê na criação (o dono cria) | Respondido |
| — | (Ana, a Pesquisadora, terminou a pesquisa do funil de noite) | Resposta à palavra-chave: a automação grátis da Meta ("Comentar para enviar mensagem", no Business Suite, pelo computador, pede Página do Facebook); ManyChat grátis só até 25 pessoas por mês. PDF no celular: uma coluna, letra grande, arquivo leve (NN/g). Anúncio: a mensagem e o "comente PLANTA" nos primeiros segundos, dito e escrito. À noite: uma mensagem por comentário; variar o texto e dar um jeito de parar de receber. Entrou na [lista do funil de noite](funil-de-noite-2026-11-26.md) | Feito; **falta a linha de parar de receber (Caio)** |
| 52 | Respostas às perguntas da Vera: "1. A conversa é marcada gratuita e nela será explorada a possibilidade de fazer um projeto mais a fundo / 2. CPF / 3. Na mesma hora / 4. Eu ainda tenho o WhatsApp no meu cel mas talvez não tenha mais acesso ao chip do número" | 1) Passo 4 voltou com a conversa **de graça**, na frase que a Vera aprovou ("mudar alguma coisa"), e o botão "Marcar uma conversa". O "projeto mais a fundo" não entra na página: só pode ser oferecido com arquiteto ou engenheiro registrado assinando. 2) Vendedor com CPF: os dados (nome completo, CPF, endereço, e-mail) ficam em `pessoal/vendedor.local.md`, fora do git, e só entram na cópia publicada. 3) "Na mesma hora" depois do Pix: à noite ninguém confirma o Pix, então a frase precisa dizer o horário (vai à Vera). 4) Número do WhatsApp sem acesso ao chip: risco de perder o número se o WhatsApp pedir o código de novo; o número está num lugar só da página (`ZAP`) e se troca fácil | 1 feito; 2 **falta o dono escrever os dados**; 3 **frase à Vera**; 4 **espera o dono** |
| — | (Ana terminou os conceitos de organização) | [`conceitos-de-organizacao-2026-11-26.md`](conceitos-de-organizacao-2026-11-26.md): 8 conceitos com fonte. As 3 que mais mudam: limite de fichas em andamento (Kanban), próximo passo em toda ficha com revisão semanal (GTD), portas de uma e de duas vias (Bezos, 2015). Achado: 35 fichas abertas e 29 fechadas. Nenhuma vira regra sem o sim do dono | **Espera o dono** |
| — | (Vera leu as 17 páginas dos PDFs grátis) | Guia NÃO como estava (a pág. 17 prometia o bônus "junto"; a pág. 4 citava cota de janela que não existe): os dois cortes aplicados no gerador, prévia regerada e PDFs separados de novo. As 3 casas: SIM SE com a linha das páginas na landing, aplicada | Feito |
| 53 | "antesdotijolo its taken" | Dada a lista seguinte de e-mails | Respondido |
| 54 | "Quando necessário o número de telefone, coloque algo para substituir no lugar enquanto não temos (there's a term for it...)" | É um **espaço reservado** (em inglês, *placeholder*). Aplicado: "[WhatsApp do negócio]" no `config.json` (sai marcado na pág. 17 e na planta grátis) e `NUMERO-DO-WHATSAPP` na landing. Fica velho o número no `RESPOSTAS-RAPIDAS.md`, que vai ser trocado pelos textos do Caio | Feito |
| 55–56 | "Make your questions popup in a clearer place"; "You can tag me to the tab when you send questions" | Perguntas passam a sair na janela de pergunta, com um aviso no celular dele quando estiver fora (lembrança gravada na memória do Claude) | Em vigor |
| 57 | "Make a password for the gmail" | **Não criei:** senha de conta dele é dele; o Claude não cria nem guarda senha. Indicado usar a senha forte que o próprio Google sugere na criação e salvar no gerenciador de senhas do celular | Respondido |

## 3. Regras novas para toda peça

- **Intenção clara:** a primeira linha diz o que é e para que serve; a última diz o que a pessoa faz com isso. Sem sigla solta ("C01", "taxa de ocupação", "prumada", "RRT"): ou sai, ou vem explicada ao lado.
- **Grátis = ponta do iceberg:** toda peça grátis mostra, no fim, o que existe além dela e por que vale (sem desenhar iceberg; o PDF continua sem falar de preço).
- **Pago = premium:** capa própria por arquivo, a casa em 3D grande, acabamento e ordem de leitura melhores que os do grátis. O grátis é bom e curto; o pago é completo e bonito.
- **Foto real com o efeito certo;** vídeo sem selo no meio da tela (aviso legal pequeno, no canto).
- **Custo só como fatia (%) e ordem de grandeza, com fonte e data**, nunca "sua casa sai por R$ X". Não dispensa engenheiro nem arquiteto; não promete aprovação, prazo ou custo.

## 4. As peças, página por página

Arquivos: `Grátis` (planta da Casa Compacta + ficha do lote + guia inicial), `Guia`, um por casa, `Bônus`. Nada de "pág. N" entre arquivos: a seta vira o nome da peça.

| Hoje | Página | O que muda | De onde vem | Prioridade |
|---|---|---|---|---|
| 1 | Capa | As 3 casas lado a lado sobre a régua (5, 8, 10 m) no Guia; no arquivo de cada casa, a casa dela grande, em 3D | Pedido 7 | Alta |
| 2 | Como usar | Começa por **"O que é isto que você recebeu"**: as peças, para que serve cada uma, o que não é. Passo novo: "separe o que precisa, o que quer e o luxo" | Pedidos 18 e 19 | **Alta** |
| 3 | Qual casa cabe | Fica (é a melhor página). Troca "pág. 10" pelo nome do arquivo | Pedido 8 | Média |
| 4 | Como ler uma planta | Círculos numerados na planta; menos texto | Passada de 26/11 | Baixa |
| 5 | As palavras da obra | Entram **CUB** e "orçamento por etapa" | Apostila 3, achado 4 | Baixa |
| 6–7 | Os 7 erros que saem caro | O erro 6 aponta para "como ela cresce". Valor em reais de reforma: **o Nilo não achou fonte com nome**, então não entra | Apostila 3 | Média |
| nova | **Onde vai o dinheiro da casa** | Fatias de uma casa térrea real (paredes 18%, fundação 13,7%, piso 11,5%, esquadrias 10,9%, esgoto 10,5%, telhado 9,3%; Duarte, IFPB 2021, uma casa só). "Área x o CUB do seu estado, mais o que ele deixa de fora". As decisões que economizam: **menos parede por m² (até 23% de diferença; UEM, 2007)**, forma compacta, azulejo até 1,50 a 1,80 m nas áreas molhadas | Apostila 3, achados 1 a 5 | **Alta** (no Guia ou num guia avançado) |
| nova | **Precisa, quer, luxo** | Ficha da família em 3 colunas. Luxo barato com fonte: pé-direito maior (1 a 3% do custo; dado de hospital, com esse aviso). Varanda e área gourmet: **sem fonte, não se afirma** | Apostila 3, achado 5 | **Alta** |
| 8 | Casa: a planta | "Erros que esta casa evita", sem número de página | Pedido 8 | Baixa |
| 9 | Casa: no lote + ficha | Cheia demais (402 palavras na C01): os avisos ao engenheiro vão para a página nova. Cada linha da ficha diz por que importa para o bolso | Pedido 18 | Alta |
| nova por casa | **Onde esta casa economiza e que luxo cabe** | Corredor (C01 4%, E03 6%, F01 10%), canos juntos ou não, forma. Ideia do Nilo: o validador calcular **parede por m²** e a medida de janela de catálogo (60x60, 120x120, 120x180, 210x200 cm) | Apostila 3, achados 1 e 6 | Alta |
| nova por casa | **Como ela cresce** | O lado que cresce, banheiro do outro lado, parede hidráulica fixa, cumeeira pensada, janela onde vai ser porta (Brandão, UFMT, 2011). A garagem é a primeira ampliação das famílias (IMED, 2013). Com a tira "A Casa que Sobe" | Apostila 3, achado 7; pedido 9 | Média |
| 14 | Terreno e recuos | Fica | — | Baixa |
| 15 | Ficha do meu terreno | Vira par com "Precisa, quer, luxo": o terreno e a família | Pedido 10 | Média |
| 16 | Do e-book à chave | Roteiro da conversa com o profissional: o que quer, o orçamento, o prazo; 4 projetos com ART; alvará; habite-se e averbação; comparar orçamento etapa por etapa (cartilha do CREA-RN) | Apostila 3, achado 8 | Alta |
| 17 | Fim | Diz o próximo degrau da escada e por que vale; pergunta nova: "onde esta planta economiza no meu terreno?" | Pedidos 13 e 23 | Média |

## 5. A ordem (uma tarefa por vez)

**Decidido pelo dono (26/11): sai amanhã com o que existe; conteúdo novo e melhorias (PDFs e Instagram) só depois que os contatos chegarem com constância.** Por isso, dos 7 passos abaixo, ficam para amanhã o 1 (feito em rascunho), o 2 (só a página 2), o 5, o 6 e o 7; o 3 e o 4 esperam.

**Antes da primeira venda** (meta do dono: primeiro cliente em 27/11):

1. **Vitrine: o grátis na frente, as 3 casas como passo seguinte.** Pronto quando: a primeira tela oferece o grátis; as 3 casas aparecem depois, como o resto do iceberg; o teste do lote passa.
2. **Página "O que é isto que você recebeu"** no grátis e no pago, e a primeira e a última linha de cada página (regra da intenção).
3. **O gerador faz os arquivos separados**, com capa por arquivo e sem "pág. N" entre eles.
4. **Fotos reais** nas 3 páginas com foto aprovada; a fachada da F01 volta ao desenho. Espera o sim do dono.
5. **A Vera lê tudo em tamanho cheio;** o dono diz "gera"; sai a versão oficial.
6. **Onde a vitrine mora** (link) e a entrega dos arquivos.
7. **Anúncio novo**, sem selo no meio da tela, com valor e sim do dono.

Com honestidade: os 7 não cabem até amanhã. O mínimo para vender amanhã é 1, 2 (só a página 2), 5, 6 e 7; o 3 e o 4 podem sair no dia seguinte sem enganar ninguém.

**Depois da primeira venda:** as 2 páginas novas (dinheiro; precisa, quer, luxo) → a página "onde economiza" de cada casa → capa nova → "como ela cresce" com A Casa que Sobe → guias avançados pagos → a conversa marcada.

## 6. Fotos reais (Pexels; nada foi baixado)

Licença conferida em pexels.com/license: uso comercial, sem crédito obrigatório; gente reconhecível não pode parecer endossar o produto.

| Página | Foto | Veredito |
|---|---|---|
| 14 · lote | `25310909` (lote de terra com blocos empilhados) | Serve |
| 16 · da planta à obra | `24525165` (dois homens lendo a planta no capô, obra atrás) ou `39576102` (pedreiro subindo parede) | Servem |
| 17 · família | `8730072` (família na grama, muro branco) | Serve, com a leitura da Vera |
| 2 · trena | — | Nada serviu (`6636372` é fita de costura). Buscar de novo, ou o dono fotografa a trena dele |
| 13 · fachada da F01 | — | Foto de outra casa enganaria: volta à vista da rua desenhada |
| reprovada | `22863904` | Passa pobreza, não "a casa que vem" |

## 7. Esperando o dono

1. **O preço do bônus**, agora que ele é a venda (os R$ 47 eram do e-book inteiro).
2. **O selo de rascunho do bônus:** ele sai só depois que um profissional registrado ler o checklist. O amigo engenheiro do dono pode ser essa pessoa.
3. **O nome para o cliente:** e-book, kit ou outro. (Respondidas em 26/11: sai amanhã; grátis = guia + 3 casas; a conversa é com o dono.)
4. **Fotos:** sim para baixar e trocar as 3; a trena; a fachada da F01 no desenho.
5. **"Gera"** da versão oficial.
6. **Onde a vitrine mora** (o link também serve para A Casa que Sobe no celular).
7. **Custo em % e ordem de grandeza** nas páginas: pode?
8. **Anúncio:** qual peça e quanto gastar.
9. **GitKraken:** rodar `gk auth login` e entrar na conta.
10. Antigas, ainda abertas: endereço de quem vende, a pasta de entrega, o profissional do checklist.

## 8. Para conferir antes de citar (Nilo)

- "RRT Mínimo" gratuito do CAU para casa até 70 m²: só apareceu num resumo de busca; ninguém abriu a fonte.
- Os números de pé-direito e de área são de hospital (Mascaró, 1995): em frase pública, levam esse aviso.
- O CUB de SP e o da BA não foram conferidos; não se sabe se as 3 casas usam janela de medida de catálogo.

## 9. Frentes novas que o dono abriu (depois dos primeiros contatos)

- **Agentes no WhatsApp (prompts 35 e 36):** um ou mais agentes recebem as informações da pessoa e marcam a reunião. Divisão possível: um recebe (pergunta o lote e manda o grátis), um oferece o checklist, um marca a conversa. O que falta saber antes de montar: com que ferramenta ligar o WhatsApp do negócio a um agente (a conta comum do WhatsApp não deixa; a oficial para empresas tem custo por conversa) e onde fica a agenda. A pessoa tem de saber que fala com um assistente automático (Vera confirma). Ferramenta paga e gasto: só com o sim do dono.
- **Identidade nas imagens 3D (prompt 37):** hoje é "só a casa". Proposta para o Designer: usar o que já é da identidade A Placa dentro da cena: o papel azul da planta como chão, a régua amarela na frente do lote com a medida, a porta amarela (já é regra) e a placa do lote ("procura-se casa") fincada na calçada. Uma casa de teste primeiro, o dono olha, depois as 3.
- **O funil como o dono fechou (prompts 39 a 41):** Instagram (a pessoa comenta ou manda a palavra-chave e recebe o link) → landing page → **o grátis** (3 casas e o guia, abertos na página) → **as ferramentas da obra, R$ 47** → **a conversa marcada**, para quem quer algo só seu ou tem dúvida (WhatsApp). O que isso pede e ainda não existe: a conta do Instagram do negócio, a ferramenta que responde à palavra-chave (paga ou com plano grátis: escolha e sim do dono), a página num link, a versão oficial dos arquivos ("gera") e a identificação de quem vende na página (dados do dono).
- **Acabamento da página (prompt 41):** passar o Designer com o método `design-editorial`: capa de cada arquivo como miniatura de verdade, a parte paga com cara de premium, o passo 1 animado, a identidade A Placa mais presente. Depois a Vera relê a página inteira, uma vez.
- **Tudo pensado para o celular (prompt 42):** a página já é. Os PDFs são A4 (17 págs. do guia e das casas, 12 das ferramentas): no celular a letra fica pequena e a pessoa precisa dar zoom. Caminhos: (a) lançar com o A4 e refazer em formato de celular depois dos primeiros contatos; (b) refazer antes de lançar, o que mexe no gerador, em todas as páginas e na leitura da Vera. Regra de agora em diante: toda peça nova é conferida primeiro numa tela de celular.

