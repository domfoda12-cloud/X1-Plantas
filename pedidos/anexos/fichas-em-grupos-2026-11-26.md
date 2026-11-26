# As 35 fichas abertas, em grupos (26/11/2026, 20:32)

> Tito (Planejador), a pedido do dono (ficha [`2026-11-26-1926`](../2026-11/2026-11-26-1926-conjunto-com-funil-gratis-3-casas-avancados-conversa.md), prompt 59; registro em [`replanejamento-das-paginas-2026-11-26.md`](replanejamento-das-paginas-2026-11-26.md), seção 2, linha 92). Fala dele, palavra por palavra: "A primeira é aplicavel mas depende, acho que o mais interessante seria transformar essas 35 em uma forma mais compactada fx (7x5 ou 5x5+10...etc) Porque tenho medo do processo ficar muito lento com essa limitacao, nao sei se na verdade a maneira atual é mais lenta porque a atencao esta divida, fica a seu criterio descobrir".
> **É proposta.** Nenhuma ficha foi mudada, fechada ou movida. Quem conduz executa a seção 5 com `python3 ferramentas/checar.py` verde.
> **Fontes e hora:** `python3 ferramentas/pedido.py listar` às 20:32 (35 abertas; 29 fechadas, como a Ana contou); último commit `8895c3b` (26/11, 20:19). Contas feitas com um script que lê os campos das fichas pelo mesmo `pedido.campo` do `pedido.py`.

## 1. Resposta à dúvida: limite por grupo, não por ficha

**Por grupo é mais rápido aqui.** As fichas têm tamanhos muito diferentes: a `1926` é o lançamento inteiro (59 prompts registrados), a `1632` é uma resposta só. Um limite de 3 fichas deixaria a vaga presa numa ficha enorme ou gasta com coisa pequena. O que conta é o assunto aberto.

**O que os dados mostram** (contado no repositório; não existe registro de tempo por ficha, então a velocidade em si não dá para medir):
- **17 das 35 abertas já estão feitas na prática** (seção 2). O que pesa não é a atenção dividida. É o trabalho que termina e ninguém fecha.
- **9 abertas já têm o campo "Resultado" escrito** (trabalho começado e não fechado): `1946` (3 fichas), `0840`, `1119` de 24/11, `1613`, `0058`, `0712` e `1701`.
- **23 das 35 citam o dono no "Pronto quando".** Ficha esperando o dono não pode ocupar vaga: ela fica **em espera**, fora da conta.
- **Abrir sem fechar:** em 23/11 nasceram 13 fichas e em 25/11 nasceram 9, e nenhuma fechou nesses dois dias. Os fechamentos foram 15 em 22/11, 7 em 24/11 e 7 em 26/11.

**Proposta de regra (o número quem decide é o dono):** no máximo 3 **grupos** em andamento. Dentro de cada grupo, as fichas e os passos andam juntos. O que espera o dono sai da conta e vai para "em espera". Um grupo fecha quando os itens dele que não dependem do dono acabam.

## 2. As 35 fichas, uma por linha

**Conta: 17 feitas na prática + 8 vivas + 10 de algum dia = 35.**

| # | Ficha | Título curto | Marca | Por quê (o que conferi) |
|---|---|---|---|---|
| 1 | 2026-11-22-1616 | E07 redesenhada | algum dia | A E07 não está entre as 3 casas do lançamento (decisão de 23/11) |
| 2 | 2026-11-22-1944 | Plano mestre | **feita** (superada) | `pedidos/PLANO.md` e o Planejador fazem isso; a parte "o dono conferiu" nunca aconteceu |
| 3 | 2026-11-22-2055 | Vídeo do caramelo | algum dia | O vídeo vem depois do e-book ("uma coisa por vez") |
| 4 | 2026-11-22-2241 | Vídeos virais antigos | algum dia | Pesquisa para o vídeo |
| 5 | 2026-11-23-0144 | Trabalho autônomo à noite | **feita** (superada) | A tarefa agendada existiu (ver o corpo da ficha); foi trocada pelo ciclo de 1h e pelas filas da noite |
| 6 | 2026-11-23-0202 | Skill last30days | algum dia | Não serve à venda agora |
| 7 | 2026-11-23-0203 | Skill find-skills | algum dia | Idem |
| 8 | 2026-11-23-0209 | everything-claude-code | algum dia | Idem; testado só numa cópia separada |
| 9 | 2026-11-23-0947 | Testar ferramentas, lacunas | **feita** | Os 3 testes e as lacunas estão na "Conferência"; falta copiar para o "Resultado" |
| 10 | 2026-11-23-1119 | Plantas mais bonitas | **feita** (superada) | Trocada pela identidade "A Placa" (ficha `1613`) e pelo estilo novo do gerador |
| 11 | 2026-11-23-1946 | Design dos concorrentes | algum dia | `DESIGN-CONCORRENTES.md` existe; a identidade já foi escolhida; o resto são skills |
| 12 | 2026-11-23-1946 | Quadro de tarefas | **feita** (superada) | O Canteiro foi refeito do zero (`18e2dd1`, ficha `0112`) |
| 13 | 2026-11-23-1946 | E-book com 3 casas, Drive, PDF de emergência | **viva** | Falta o "gera", a pasta de entrega e o PDF de emergência |
| 14 | 2026-11-24-0840 | Revoada | **feita** | O artifact e `pedidos/anexos/vitrines/revoada.html` existem; é fora do projeto |
| 15 | 2026-11-24-1103 | Melhorar o planejador | **feita** | O `plano.py` tem `agora`, `destrava` e `caminho`; o `checar.py` roda o `conferir`; já rodei várias vezes com o método |
| 16 | 2026-11-24-1119 | Cômodo a cômodo, visita 3D, Canteiro | **feita** | A parte que faltava (o Revisor) existe: `veto-comodo-a-comodo-2026-11-24.md`; as skills vão para algum dia |
| 17 | 2026-11-24-1144 | Visita personalizável; "Agora" nunca vazio | **feita** (na parte da regra) | Regra no item 16 de `CONVIVENCIA.md`, em `planejador.md` e no `plano.py`; a visita decorada vai para algum dia (como a `2046`, já fechada) |
| 18 | 2026-11-24-2050 | O que vai ao cliente | **feita** | `o-que-vai-ao-cliente-2026-11-24.md` existe; depois a direção mudou para a `1926` |
| 19 | 2026-11-24-2130 | Dor e solução no e-book | **viva** | O mapa existe; as 5 frases em amarelo esperam o "sim" do dono |
| 20 | 2026-11-25-1549 | Reel do /ship e /steward | algum dia | Sistema; não achei resposta escrita no repositório |
| 21 | 2026-11-25-1612 | Pronto para o reset | **feita** | Os 3 anexos do "pronto quando" existem; o "Agora" do plano é só e-book (D50) |
| 22 | 2026-11-25-1613 | Identidade visual | **viva** | Escolhida "A Placa" (26/11, 06:44); falta aplicar (D50) |
| 23 | 2026-11-25-1623 | Teste "segunda olhada" | **viva** | O dono disse "sim" (25/11, 16:25); só 1 ficha além dela tem a seção (`0114`), e o teste pede 3 |
| 24 | 2026-11-25-1625 | Júri mais estrito | **feita** | O dono disse "sim" (25/11, 16:29); a seção 5b do `CONSELHO.md` tem o "defeito obrigatório" e o "piso por jurado", citando esta ficha; a calibração rodou na `0721` |
| 25 | 2026-11-25-1632 | Maiores erros do projeto | **viva** | Não achei a resposta no repositório; a `AUDITORIAS.md` só diz que ela não foi avisada no quadro |
| 26 | 2026-11-25-1635 | Sistema no Instagram de IA | **feita** | `kit-instagram-ia-2026-11-25.md` existe; o "Vai ter" do dono está no `CONTEXTO.md` |
| 27 | 2026-11-25-2056 | Prompt novo que interfere no antigo | **viva** | O conceito 6 da Ana responde, mas o dono não o entendeu (prompt 59) |
| 28 | 2026-11-26-0012 | Noite livre | **feita** | O veto das 5 frases e a pesquisa de nicho existem; **o "protótipo 2 com áudio" não conferi** |
| 29 | 2026-11-26-0058 | Sócio entra | **feita** (superada) | O sócio saiu (`0926`); a seção 5 do rascunho do funil passa para o grupo B |
| 30 | 2026-11-26-0112 | Canteiro do zero | **feita** | Commit `18e2dd1`; **não conferi** o "três revisores sem achado aberto" |
| 31 | 2026-11-26-0114 | Noite de 26/11 | **feita** | `resumo-da-manha-2026-11-26.md` existe, com o "como desfazer" |
| 32 | 2026-11-26-0712 | Canal de IA em 3 línguas | algum dia | É outro projeto, depois do e-book; espera o "sim" dele |
| 33 | 2026-11-26-0926 | Sócio sai | **viva** | Ainda aparece "sócio" 2 vezes no `PLANO.md` (passo F22 e a lista do que só ele faz) e 2 vezes em `decisoes-pendentes-em-grupos.md` |
| 34 | 2026-11-26-1701 | Cena 3D da torre | algum dia | O esboço espera o dono; "como ela cresce" vem depois da primeira venda (seção 5 do replanejamento) |
| 35 | 2026-11-26-1926 | O conjunto com funil | **viva** | É o lançamento (seção 3) |

## 3. Os 6 grupos do que está vivo

**Critério:** pela **etapa do caminho do comprador até o Pix** (porta, pagamento, quem chega, acabamento, depois), mais um grupo do jeito de trabalhar. A ordem segue o `CLAUDE.md` e a seção 5 do replanejamento: sai em 27/11 com o que existe; conteúdo novo só depois que os contatos chegarem com constância. O outro critério possível era agrupar por **quem decide**. Ele juntaria tudo o que é do dono num grupo só, de 20 itens, e deixaria grupos da equipe sem nada para andar. Por isso ficou o da etapa.

**O item é a tarefa ou a pergunta, não a ficha.** As 8 fichas vivas viram **35 itens**: 6 + 6 + 5 + 5 + 7 + 6. A `1926` aparece em 5 grupos porque é o lançamento inteiro. Repetido: o "gera" e a pasta de entrega estão na `1946` e na seção 7 da `1926`, e contam uma vez só (grupo A).

### A · Pôr a porta no ar (fichas `1926`, `1946`) · 6 itens · **em andamento**
1. Página "O que é isto que você recebeu" (só a página 2), com a primeira e a última linha da regra da intenção. **Equipe.**
2. O PDF de emergência conferido página por página (`1946`). **Equipe.**
3. Onde a landing mora (o link público). **Dono.**
4. O número do WhatsApp no lugar de `NUMERO-DO-WHATSAPP` e `[WhatsApp do negócio]` (ele disse "decido depois" e talvez não tenha mais o chip). **Dono.**
5. O "gera" da versão oficial. O `ebook/saida/` ainda guarda o PDF velho, de 24 casas, que não pode ir. **Dono.**
6. A pasta de entrega (Drive), com o "sim" dele. **Dono.**
- **Próximo passo:** o Caio escreve a página 2 pelo fluxo `pagina-ebook`, e a Bia monta. Pronto quando: linha da rodada em `pedidos/fluxos/RODADAS.md`.
- **Espera o dono:** os itens 3 a 6.

### B · Receber o Pix das ferramentas de R$ 47 (fichas `1926`, `0926`, resto da `0058`) · 6 itens · **em andamento**
1. Como ele recebe: Pix à mão no WhatsApp ou plataforma com entrega automática (pesquisa da Ana: a Kiwify leva até 5 dias para liberar o produto). **Dono.**
2. Os dados de quem vende na landing. É a rota B da Vera; sem eles, a parte paga não vende. **Dono.**
3. O selo de rascunho do bônus: um profissional registrado lê o checklist (o amigo engenheiro?). **Dono.**
4. Os atalhos do `WHATSAPP.md` e do `RESPOSTAS-RAPIDAS.md` trocados pelos textos do Caio (uns 34 trechos velhos), pelo fluxo `texto-publico`. **Equipe** (Caio e Vera).
5. A resposta à seção 5 do rascunho do funil (o resto da `0058`). **Dono.**
6. Tirar "sócio" do `PLANO.md` e de `decisoes-pendentes-em-grupos.md` (4 menções, ficha `0926`). **Equipe** (Tito, que escreve os dois arquivos).
- **Próximo passo:** o Caio troca os atalhos do item 4, pelo fluxo `texto-publico`. Primeiro gesto: abrir `pedidos/anexos/textos-funil-novo-2026-11-26.md`, na lista dos trechos velhos. O `WHATSAPP.md` aparece mudado no `git status`, mas só nos fins de linha (`git diff --ignore-cr-at-eol` vazio): ninguém está mexendo nele.
- **Espera o dono:** os itens 1, 2, 3 e 5.

### C · Trazer gente (Instagram e anúncio; ficha `1926`) · 5 itens · **em andamento, quase só nas mãos dele**
1. Criar o e-mail e a conta do Instagram (ele está fazendo, prompt 46). **Dono.**
2. Escolher o nome e a bio (o Caio deixou 6 bios ajustadas). **Dono.**
3. Montar a resposta automática ao "comente PLANTA" (a ferramenta grátis da Meta pede uma Página do Facebook). **Dono**, com o texto do Caio.
4. O anúncio novo, sem selo no meio da tela (passo 7). **Equipe** (Zeca), pelo fluxo `texto-publico`.
5. Qual peça vai ao ar e quanto gastar. **Dono.**
- **Próximo passo:** o Zeca faz o roteiro do anúncio em rascunho, com o "comente PLANTA" nos primeiros segundos, pelo fluxo `texto-publico`.
- **Espera o dono:** os itens 1, 2, 3 e 5.

### D · Cara de premium no que já existe (fichas `1613`, `2130`, `1926`) · 5 itens · em espera (vaga quando A, B ou C fechar)
1. Aplicar "A Placa" na prévia (D50, o "Agora" do `plano.py`). **Equipe** (Bia).
2. Dizer se "tudo o que criamos" inclui o WhatsApp e o Instagram de IA (`1613`). **Dono.**
3. As 5 frases da dor, em amarelo, esperando o "sim" (`2130`). **Dono.**
4. O gerador fazer os arquivos separados, com capa em cada um (passo 3). **Equipe** (código), pelo fluxo `pagina-ebook`.
5. Fotos reais em 3 páginas, a trena e a fachada da F01 no desenho (passo 4). **Dono.**
- **Próximo passo:** a Bia termina a D50 na prévia.
- **Espera o dono:** os itens 2, 3 e 5.
- **Conflito:** o `plano.py agora` põe a D50 aberta hoje. Pela ordem do dono ("sai amanhã com o que existe"), ela é acabamento e vem depois de A, B e C. Eu proponho segurar a D50; o replanejamento da próxima rodada troca o "Agora".

### E · Depois que os contatos chegarem (ficha `1926`, seções 5 e 9) · 7 itens · em espera, por decisão do dono
1. As páginas "dinheiro" e "precisa, quer, luxo".
2. A página "onde economiza", de cada casa.
3. A capa nova (prompt 7, ainda aberto).
4. "Como a casa cresce", com A Casa que Sobe (liga à `1701`).
5. Os guias avançados pagos.
6. Um agente que recebe o contato e marca a conversa (prompts 35 e 36: ferramenta e gasto, decisão dele).
7. O 3D com identidade (prompt 37).
- **Próximo passo:** nenhum antes dos contatos (o dono, 26/11, prompt 30).
- **Espera o dono:** o item 6 e o sinal de "os contatos estão vindo".

### F · O jeito de trabalhar (fichas `1926` na parte da organização, `2056`, `1623`, `1632`) · 6 itens
1. Fechar as 17 fichas feitas e marcar as 10 de algum dia (seção 5 deste arquivo). **Paydon**, em 10 minutos, antes de valer o limite. Não conta como grupo.
2. Pôr no `pedido.py` o estado "em espera" e o limite de 3 grupos, cobrado pelo `checar.py` (o dono aprovou o limite). **Paydon** (código).
3. Uma linha "Próximo passo" em toda ficha aberta, e a revisão da fila uma vez por semana (aprovado). **Paydon.**
4. `2056`: explicar de novo, com um exemplo, a porta de uma via e a de duas vias. **Dono**, uma pergunta.
5. `1623`: o teste da segunda olhada, que está em 1 de 3 fichas; entra nas próximas 2. **Equipe.**
6. `1632`: ver se a resposta dos maiores erros existe numa conversa; se não, escrever. **Paydon.**
- **Próximo passo:** o item 1 já. Os itens 2 e 3 entram quando abrir vaga. Até lá, este arquivo faz o papel do limite, à mão.
- **Espera o dono:** o item 4.

## 4. Quantos ficam abertos

Agora: **A, B e C** em andamento (todos servem ao Pix de 27/11), e **D, E e F** em espera. Dentro de A, B e C, a equipe tem 4 itens para andar sem o dono (A1, A2, B4, C4), além do B6, que é limpeza. Os outros 11 são dele. Isto é conta à mão: o `plano.py` não conhece grupos.

## 5. Proposta para quem conduz (de → para)

- **Fechar (17), com uma linha no "Resultado" apontando a prova da tabela da seção 2:** `1944`, `0144`, `0947`, `1119` (23/11), `1946` (quadro), `0840`, `1103`, `1119` (24/11), `1144`, `2050`, `1612`, `1625`, `1635`, `0012`, `0058`, `0112`, `0114`. Antes de fechar, conferir o protótipo 2 da `0012` e os três revisores da `0112`.
- **Marcar como algum dia (10):** `1616`, `2055`, `2241`, `0202`, `0203`, `0209`, `1946` (concorrentes), `1549`, `0712`, `1701`. Hoje o `pedido.py` só conhece "aberta" e "fechada": ou isso espera o item F2, ou elas ficam abertas com "algum dia" escrito no começo do "Estado".
- **Ficam vivas (8):** `1926`, `1946` (e-book), `1613`, `2130`, `0926`, `1623`, `1632`, `2056`.

## 6. O que não conferi

- O protótipo 2 com áudio (`0012`) e os três revisores sem achado aberto (`0112`).
- Se a resposta da `1632` (maiores erros) ou a da `1549` foi dada numa conversa e não foi gravada.
- A página publicada do Canteiro e os artifacts: não abri nenhum.
- O `checar.py` deu ERRO no gerador do PDF neste terminal (o `pdf.cjs` falha). A causa provável é a variável `PLAYWRIGHT_BROWSERS_PATH`, que fica no ambiente do usuário e não neste terminal. Não confirmei.
