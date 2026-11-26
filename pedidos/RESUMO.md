# Resumo: Pedidos do dono

> Como cada prompt vira trabalho: quem interpreta, quem executa e as fichas dos pedidos. **Leia este resumo primeiro**; abra um documento inteiro só quando a tarefa pedir. Índice geral: [`INDICE.md`](../INDICE.md). Quem lê: todos.

## O essencial

<!-- essencial: escrito à mão, o gerador não apaga -->
- O Opus responde, divide, executa e confere; o Fable (`supervisor`) socorre quando ele trava ou erra e audita a cada 3 fichas (`LEIA-ME.md`).
- Todo prompt do dono é gravado sozinho em `pedidos/entrada/` (fora do git) pelo gancho, que também devolve o lembrete da regra (`LEIA-ME.md`).
- Trabalho novo: `python3 ferramentas/pedido.py nova "assunto"` cria a ficha com o prompt copiado; recado de pedido aberto: `pedido.py recado <ficha>`; fechar: `pedido.py fechar <ficha> "o que virou"`, que também escreve o histórico (`LEIA-ME.md`).
- A ficha responde: por que ele pediu, qual o objetivo e qual a ligação com `contexto/dono/IDEIAS-GERAIS.md`, antes de qualquer delegação (`LEIA-ME.md`).
- Modelos: Opus executa o trabalho do projeto e pesquisa a fundo (`pesquisador`, um passo só); o Revisor de risco lê uma vez, no Fable, a peça montada; Haiku (`ajudante`) faz a tarefa simples e pessoal do dono (`LEIA-ME.md`).
- Todo pedido a agente leva o pacote do executor: ficha, o que ler, o que já está decidido, pronto quando e o que devolver (`LEIA-ME.md`).
- Relatório de agente é afirmação, não prova: quem conduz confere e escreve em "Conferência" (`LEIA-ME.md`).
- O que está aberto: `FILA.md`, gerada (`FILA.md`).
<!-- /essencial -->

## Os 117 documentos

### [A4: correções antigas do dono, conferidas (23/11/2026)](anexos/a4-correcoes-do-dono.md)

Fila da noite, tarefa A4 (ficha `2026-11-23-0144`). Três leitores (Sonnet) em `pedidos/historico/PROMPTS.md`, `pedidos/historico/intencoes/` e `pedidos/entrada/` + `conversas.py`; um agente juntou e conferiu o que já existia; Revisor e Fable vetaram (Fable SIM, SE, 7). Tudo nas nossas palavras. 81…

Seções: Já eram lição ou regra (correções do Fable aplicadas às citações); Viraram lição (texto final, depois do veto); Tiradas pelo veto.

Tamanho: 1717 palavras.

### [O que vai de graça: 2 opções de amostra](anexos/amostra-gratis-opcoes.md)

Pedido do dono no quadro (23/11/2026): "uma amostra grátis bem impressionante do que vamos oferecer a eles, talvez um guia também". Ainda não decidido. Feito pelo Estrategista. Nenhum número abaixo foi medido: ainda não há venda.

Seções: Opção A: a Casa Compacta completa, caprichada (5 páginas); Opção B: a Casa Compacta + o guia "Seu lote cabe?" (8 a 9 páginas); O teste de preço (R$ 47 x R$ 67).

Tamanho: 913 palavras.

### [Anúncio de 27/11/2026: 1 orgânico, 1 pago, R$ 20](anexos/anuncio-27-11-2026.md)

Pedido do dono (26/11, noite): "Objective: Finish the E-book, Make an ad. Goal: First client tomorrow"; para o anúncio, "1 organico 1 pago 20 reais" (registro do prompt: `replanejamento-das-paginas-2026-11-26.md`, linha 65). Ficha: `2026-11-26-1926`. O impulsionar e o gasto são do dono; aqui só se…

Seções: 0. Plano curto; 1. A conta antes de tudo (o que R$ 20 compram); 2. Peça orgânica: carrossel "Procura-se casa" (6 telas); 3. Peça paga: reel de 15 s "Procura-se casa", impulsionado; 4. Os arquivos de cada peça; 5. Lista do dono: postar e impulsionar; 6. Depois do primeiro número (não é para amanhã); 7. Não conferido; 8. Palavras finais do Caio (26/11/2026, noite).

Tamanho: 6062 palavras.

### [Bônus 1: Checklist da obra por fase (rascunho técnico)](anexos/bonus-checklist-da-obra.md)

Status: rascunho do Arquiteto, 24/11/2026, para o Redator e o Designer fazerem a página e o Revisor de risco conferir. Ainda não vai ao público. Pedido do dono: os 2 bônus de "Antes do primeiro tijolo" (`ebook/config.json`, chave `bonus`; decisão de 23/11 em…

Seções: Aviso que abre a página (texto-base para o Redator); Os momentos de chamar o engenheiro (resumo para o topo da página); Nota sobre a ordem das fases; Fase 0a. Antes de começar: o lote, o projeto e o profissional; Fase 0b. Antes de começar: alvará, ligações e cadastro da obra; Fase 1. Locação: a casa marcada no chão do lote; Fase 2. Fundação e baldrame; Fase 3. Impermeabilização; Fase 4. Paredes, vergas e contravergas; Fase 5. Pilares, vigas e laje ou forro; Fase 6. Telhado; Fase 7. Água, esgoto e luz antes de fechar a parede; Fase 8. Chapisco, reboco e contrapiso; Fase 9. Esquadrias (portas e janelas); ….

Tamanho: 3526 palavras.

### [Bônus 2: Perguntas para levar ao engenheiro (rascunho)](anexos/bonus-perguntas-ao-engenheiro.md)

Estado: rascunho do Redator, 24/11/2026. Nada aqui vai ao público antes do Arquiteto (conteúdo técnico) e do Revisor de risco (veto). A página é do Designer. Pedido do dono: o e-book "Antes do primeiro tijolo" tem 2 bônus, "Checklist da obra por fase" e "Perguntas para levar ao engenheiro"…

Seções: A folha (texto para o público); Para a equipe (não vai ao público).

Tamanho: 2888 palavras.

### [Como contratar o profissional que lê o checklist (passo D22)](anexos/como-contratar-o-profissional-2026-11-24.md)

Feito em 24/11/2026 pelo Pesquisador (passo 1 da pesquisa; o Opus confere e conclui depois). Só leitura e pesquisa grátis. Nenhum profissional foi escolhido, contatado ou nomeado, e nada aqui tem dado pessoal. A escolha e o pagamento são do dono (decisão 41 do `pedidos/PLANO.md`). Pedido do dono…

Seções: 1. Quem pode ler e como conferir que o registro é verdadeiro; 2. Onde achar um profissional para um serviço pequeno (leitura e parecer); 3. O que pedir exatamente; 4. Preço: o que achei e o que não achei; 5. Se o nome dele pode aparecer; 6. A mensagem pronta (WhatsApp); 7. A decisão que é dele; Fontes (todas lidas em 24/11/2026, salvo quando diz "trecho de busca"); O que não conferi (resumo); Reconferência do pedido (passo D22).

Tamanho: 4516 palavras.

### [Como mobiliar as 3 casas do lançamento (conteúdo técnico)](anexos/como-mobiliar-as-3-casas.md)

Medidas conferidas em 24/11/2026, segunda conferência, cômodo por cômodo, pela face de dentro da parede, contra `ebook/plantas/dados/<ID>.json`, `video/src/plantas/<ID>.js` (móveis, portas e janelas do desenho 3D) e `python3 ferramentas/plantas.py validar` (C01, E03 e F01: zero erros). Mudou desde…

Seções: Como ler as contas; 1. C01 · Casa Compacta (6,50 x 8,50 m, 51 m², 2 quartos; cabe num lote de 8 x 15 m); 2. E03 · Casa Fita (3,50 x 16,10 m, 56 m², 2 quartos; cabe num lote de 5 x 25 m); 3. F01 · Casa Família Compacta (8,50 x 8,30 m, 71 m², 3 quartos; cabe num lote de 10 x 15 m); 4. Medidas de móveis comuns no Brasil (as usadas nas contas); 5. Para a equipe (não vai ao público).

Tamanho: 5051 palavras.

### [Cômodo a cômodo: o próximo passo depois da planta (C01, E03, F01)](anexos/comodo-a-comodo-3-casas.md)

Pedido do dono (24/11/2026, ficha `pedidos/2026-11/2026-11-24-1119-casas-comodo-a-comodo-...`), palavra por palavra: "continue trabalhando nas casas, podem estar desenhadas corretas mas qual o próximo passo? Planejar cada quarto, ideias do que fazer em lugares da casa etc". Continua dois pedidos de…

Seções: Como ler; 1. C01 · Casa Compacta (6,50 x 8,50 m, 51 m², 2 quartos; lote de 8 x 15 m, mínimo 8 x 13); 2. E03 · Casa Fita (3,50 x 16,10 m, 56 m², 2 quartos; lote de 5 x 25 m, mínimo 5 x 20,6); 3. F01 · Família Compacta (8,50 x 8,30 m, 71 m², 3 quartos; lote de 10 x 15 m, mínimo 10 x 12,8); 4. O que disso vira o quê (recomendação; quem decide é o dono); 5. Para a equipe (não vai ao público); 6. O que ainda não pode virar página.

Tamanho: 9978 palavras.

### [Conceitos gerais de organização que servem a este projeto (26/11/2026)](anexos/conceitos-de-organizacao-2026-11-26.md)

Pedido do dono (26/11/2026, palavra por palavra): "Search about how to organize things, Im sure there are general concepts that could be applied to everything(or multiple things) and would be valuable for you". Ficha: `2026-11-26-1926`. Pesquisa: Ana (Pesquisadora), só fonte com autor, cada página…

Seções: Os 8 conceitos; As 3 mudanças que mais ajudariam, em ordem; O que não conferi.

Tamanho: 1684 palavras.

### [Conferência técnica do Arquiteto: página "A parede que não pode ter janela" (passo D19), 24/11/2026](anexos/conferencia-arquiteto-parede-sem-janela-2026-11-24.md)

Conferido contra os dados da C01, E03 e F01 (recuo esquerdo 0,0 m = divisa; móveis por posição) e as prévias; o validador dá 0 erros nas 3 casas. Texto conferido: `pagina-parede-sem-janela-texto.md`.

Tamanho: 594 palavras.

### [Decisões do dono, 23/11/2026 (respostas às perguntas pendentes)](anexos/decisoes-do-dono-2026-11-23.md)

Respondidas pelo dono nesta data, em 6 blocos de perguntas (ficha `pedidos/2026-11/2026-11-23-0947-testar-as-ferramentas-novas-achar-funcoes-que-faltam-na-equi.md`). As palavras entre aspas são dele. Vale até ele dizer o contrário.

Seções: 24/11/2026, comentários no quadro de tarefas (11:07 UTC); 24/11/2026, mais comentários no quadro (11:09 a 11:15 UTC; lidos às 12:00, na reforma do Canteiro); 24/11/2026, respostas no Canteiro novo (13:15 a 13:39 UTC; lidas às 15:45, depois do limite de uso).

Tamanho: 5657 palavras.

### [Decisões pendentes do dono, em grupos (24/11/2026, tarde)](anexos/decisoes-pendentes-em-grupos.md)

Proposta do `organizador`, segunda versão (passo F2 do `pedidos/PLANO.md`; a primeira é da ficha `2026-11-24-1027`, manhã de 24/11). Só propõe: não mexe no quadro de tarefas, não decide nada pelo dono, não muda prioridade que ele deu. Fontes novas desta versão: as duas seções de 24/11 de…

Seções: O que mudou desde a manhã; Contagem; Decisões do dono, na ordem em que ele deveria tratar; Saíram da lista de decisões; Cartão → grupo (para o Maestro atualizar o Canteiro).

Tamanho: 3946 palavras.

### [Diagnóstico do júri (26/11/2026)](anexos/diagnostico-do-juri-2026-11-26.md)

Pedido do dono (26/11): "Nosso juri nao parece estar sendo muito eficaz". Ficha: `pedidos/2026-11/2026-11-26-0105-nova-configuracao-dos-agentes-pesquisador-no-opus-revisor-um.md`. Este documento é só leitura e proposta. Nenhuma regra mudou por causa dele. Os números são os que já estavam escritos…

Seções: Resumo em 6 linhas (para o dono); 1. Todas as rodadas que achei; 2. Quantas rodadas fecharam uma decisão; 3. O que só o júri achou, e o que foi repetição; 4. As causas, cada uma com a prova; 5. As mudanças propostas, em ordem de efeito; 6. O que NÃO mudar; 7. O que eu não conferi.

Tamanho: 4305 palavras.

### [E07 e a parede na divisa: o que fazer com a parede sem janela](anexos/e07-parede-na-divisa-ideias.md)

Pedido do dono (23/11, comentário no quadro; `decisoes-do-dono-2026-11-23.md`, linha 86): "Crie uma solução criativa para o que pode ser feito ou acontecer naquele quarto/área, pode ser ideia de vídeo e/ou parte do e-book." Autor: Editor de vídeo, 23/11/2026. Rascunho de ideias: nada aqui é texto…

Seções: O que encosta na divisa (lido no rascunho, não suposto); 1. Cinco usos de verdade para a parede sem janela; 2. Duas páginas de e-book: "A parede sem janela trabalha para você"; 3. Dois roteiros de vídeo, de 15 a 25 s; Em aberto (perguntas ao dono, uma de cada vez).

Tamanho: 2124 palavras.

### [Plano de integração do everything-claude-code (vetado, 23/11/2026)](anexos/ecc-plano.md)

Saída do workflow wkfowrx4b (5 leitores, Revisor e compatibilidade por grupo, plano, Fable). Ficha `0209`. Texto dos agentes, sem edição; as correções do Fable valem sobre o plano.

Seções: Entra (adaptado); Não entra; Ganchos; Passos; Testes; Veto do Fable: SIM, SE; Não conferido.

Tamanho: 8430 palavras.

### [E-mail ao autor do cass: ENVIADO em 23/11/2026 do Gmail do dono, com o sim dele, assinado "[nome do dono], a solo founder"](anexos/email-autor-cass.md)

Ficha `2026-11-22-2237-busca-nas-conversas-propria-opcao-c-e-e-mail-ao-autor-do-cas.md`. O dono troca os campos entre colchetes e manda do e-mail dele, em particular (não como issue pública). Esta sessão não manda e-mail. O endereço do autor não está aqui: pegue no perfil dele no GitHub…

Tamanho: 517 palavras.

### [As 35 fichas abertas, em grupos (26/11/2026, 20:32)](anexos/fichas-em-grupos-2026-11-26.md)

Tito (Planejador), a pedido do dono (ficha `2026-11-26-1926`, prompt 59; registro em `replanejamento-das-paginas-2026-11-26.md`, seção 2, linha 92). Fala dele, palavra por palavra: "A primeira é aplicavel mas depende, acho que o mais interessante seria transformar essas 35 em uma forma mais…

Seções: 1. Resposta à dúvida: limite por grupo, não por ficha; 2. As 35 fichas, uma por linha; 3. Os 6 grupos do que está vivo; 4. Quantos ficam abertos; 5. Proposta para quem conduz (de → para); 6. O que não conferi.

Tamanho: 2726 palavras.

### [Fila da conversa de uso livre, no computador do dono (26/11/2026)](anexos/fila-sessao-livre-2026-11-26.md)

Dono, 26/11: "Queue whats needed to do to the free use session". Esta é a conversa que roda no computador dele, com acesso total, e daqui em diante é a única que mexe no e-book. Escrita pelo Paydon da conversa na nuvem, que para de mexer no e-book.

Seções: Antes de tudo; Fila (uma por vez, salva com `python3 ferramentas/salvar.py` antes da próxima); Esperando o dono.

Tamanho: 341 palavras.

### [Frases das 5 páginas: rascunho para o reset (25/11/2026)](anexos/frases-das-5-paginas-2026-11-25.md)

Ficha: `pedidos/2026-11/2026-11-25-1612-deixar-tudo-planejado-e-pronto-para-o-reset.md`. Autor: Redator. É rascunho: nada mudou em `ebook/fichas/textos.py`, `ebook/gerador/livro.py` nem no `config.json`. Só entra no gerador se o dono escolher (perguntas 1 a 3 da seção 6 do mapa) e o Revisor de…

Seções: 0. Plano do texto (segue o plano do Planejador: `pedidos/anexos/mapa-dor-solucao-do-ebook-2026-11-24.md`, seções 1, 3 e 5); 1. Pág. 8 · C01, "Para quem é" (jeito: a pergunta que ele já se faz, no molde da E03) · dor D1; 2. Pág. 12 · F01, "Para quem é" (jeito: o exemplo concreto da família que cresce) · dor D7, só a parte da família; 3. Pág. 23 · "Do e-book até a chave na mão", abertura nova antes do passo 1 (jeito: a cena de quem só tem o desenho) · dor D3; 4. Pág. 22 · "Ficha do meu terreno", abertura (jeito: a pergunta que ele vai ouvir) · dores D3 e D8; 5. Pág. 17 · "As palavras da obra", abertura (jeito: o detalhe que ele reconhece) · dores D3 e D8; 6. Recomendação do Redator; 7. Riscos para o Revisor de risco; 8. Reconferência dos pedidos (ficha 1612 e recado do Maestro); Leitura do Revisor (25/11).

Tamanho: 2409 palavras.

### [Frases das 5 páginas: a dor do jeito indireto, opções para o dono (26/11/2026)](anexos/frases-dor-5-paginas-opcoes-2026-11-26.md)

Autor: Redator (trabalho da noite; o dono escolhe de manhã). É opção: nada mudou em `ebook/gerador/` nem em `ebook/fichas/`. Só entra depois da escolha do dono e do "Revisor: ok". Recado do dono: a dor entra "daquele jeitinho" (cena, exemplo, detalhe que o comprador reconhece), nunca anunciada ("o…

Seções: 0. Plano do texto (resumo do plano obrigatório `pedidos/anexos/plano-frases-dor-5-paginas-2026-11-25.md`); 1. C01, "Para quem é" (págs. 8 e 3) · jeito: a pergunta que ele já se faz; 2. F01, "Para quem é" (pág. 12) · jeito: o filho que vem e precisa de quarto; 3. "Do e-book até a chave na mão", abertura nova (pág. 16) · jeito: a cena de quem só tem o desenho; 4. "Ficha do meu terreno", abertura (pág. 15) · jeito: a pergunta que ele vai ouvir; 5. "As palavras da obra", abertura (pág. 5) · jeito: a palavra ouvida no balcão; 6. Reconferência do pedido; Leitura do Revisor; Escolha do dono (Canteiro, 26/11 17:46) e leitura final.

Tamanho: 1759 palavras.

### [Funil rodando a noite toda (26 para 27/11/2026): a lista](anexos/funil-de-noite-2026-11-26.md)

Pedido do dono (26/11, ~21h): ir à academia, voltar, terminar o anúncio e "leave a funnel working overnight". Ficha `2026-11-26-1926`. Cada linha diz quem faz. Item com "dono" não anda sem ele. A ordem é a do caminho da pessoa.

Seções: O caminho que tem de funcionar sozinho; Se os dados de quem vende não entrarem hoje; O que não vai rodar à noite (de propósito); Antes de dormir (dono, 5 minutos); O que pode quebrar à noite (pesquisa da Ana, 26/11); Kiwify (dono, 26/11): o que ele faz, em ordem.

Tamanho: 738 palavras.

### [Funil simulado: do anúncio ao Pix, e onde a venda se perde (26/11/2026)](anexos/funil-simulado-2026-11-26.md)

Rui Lance (Estrategista), fila da noite de 26/11, item 6 (`noite-2026-11-26-fila.md`), para o sócio que pega o funil (ficha `2026-11-26-0058`). Só análise: nenhum arquivo de venda foi editado. Nada aqui vai ao público. Os consertos de texto vão ao Redator (Caio) e passam pela Revisora (Vera) antes…

Seções: 0. Antes das conversas: o que está desatualizado de verdade; 1. As 5 conversas; 2. Vazamentos, do mais caro ao mais barato; 3. O que falta para o sócio operar sozinho; Reconferência do pedido (ficha da tarefa, item 6 da fila).

Tamanho: 6008 palavras.

### [Funil do WhatsApp: os consertos de texto e a folha do sócio (RASCUNHO, 26/11/2026)](anexos/funil-textos-rascunho-2026-11-26.md)

Caio Vírgula (Redator), fila da noite de 26/11, item 6 (ficha `pedidos/2026-11/2026-11-26-0058-socio-entra-no-projeto-guia-quem-decide-funil-ciclo-de-1h-re.md`), a partir do funil simulado do Rui (`funil-simulado-2026-11-26.md`). Rascunho: nenhum arquivo de venda foi editado…

Seções: 0. Plano do texto; 1. A regra do preço (vazamento 6); 2. Os atalhos, na ordem da conversa; 3. Folha do sócio (uma página); 4. Conferência antes de mandar à Vera; 5. Espera o dono; Reconferência do pedido (do Maestro, item 6 da fila); Leitura da Vera (26/11).

Tamanho: 7700 palavras.

### [Guia "Seu lote cabe?": o texto real (RASCUNHO)](anexos/guia-seu-lote-cabe-texto.md)

Atenção (26/11/2026): o validador estava com o lado do sol espelhado; corrigido, a Casa Compacta (C01) e a Casa Fita (E03) ficam melhores com a rua ao sul, não ao norte. Toda frase abaixo que diz "rua ao norte" para elas precisa ser refeita antes de usar.

Seções: Antes de escrever (skills `redacao-que-vende` e `oferta-e-whatsapp`); Página 1 (B-p1): "Meça o lote com a trena, de muro a muro."; Página 2 (B-p2): "Recuo é o espaço que a casa deixa livre no lote."; Página 3 (B-p3): "Anote de que lado o sol nasce no seu lote."; Página 4 (B-p4): "Anote a sua medida e mande no WhatsApp."; Entrega no formato do Redator; O Arquiteto precisa conferir; Resposta do Arquiteto (24/11/2026); O Revisor de risco precisa ver; Em aberto (para quem conduz levar ao dono).

Tamanho: 4185 palavras.

### [Identidade visual forte em tudo: diagnóstico, 3 direções e amostras (D50, 25/11/2026)](anexos/identidade-2026-11-25.md)

Pedido do dono (25/11), palavra por palavra: "o pdf está sem identidade alguma, acredito que a ultima coisa importante a se fazer antes do reset é solidificar uma identidade e deixar ela presente em tudo que criamos. Nao estava feio, estava bonito organizado mas sem chamar atencao alguma, a pessoa…

Seções: 0. Plano (skill `design-editorial`); 1. O que o Diretor (MinoAI Frontier) disse, e o que eu levei; 2. Diagnóstico: por que o leitor larga em 2 minutos; 3. As 3 direções; 4. As amostras; 5. Recomendação; 6. Ordem de entrada no gerador (para o reset ser braçal); 7. Manual (preencher depois da escolha do dono); 8. Onde entra, arquivo por arquivo (preencher depois da escolha do dono); 9. O que só o dono decide.

Tamanho: 4180 palavras.

### [Perfil novo do Instagram, 3ª rodada: a identidade do Lote Carente (24/11/2026)](anexos/instagram-identidade-lote-carente-2026-11-24.md)

Pedido do dono (no quadro, 24/11, sobre a 2ª rodada, `instagram-nomes-e-bios-absurdos-2026-11-24.md`). Sobre os nomes: "Todas nao tem um senso de identidade meio grande, parece generico dms. lote carente foi a melhor opcao". Sobre as bios: "Quis dizer basica no sentido que so está explicando o que…

Seções: O que a MinoAI Frontier devolveu (só isto; a leitura minha vem marcada); 1. O personagem em 6 linhas; 2. Cinco bios na voz dele; 3. Três nomes de exibição (o campo ao lado do @); 4. O que fica fixo fora da bio (lei e honestidade); 5. Seis ideias de post na voz dele (uma linha cada); 6. Se @lotecarente estiver ocupado; 7. Recomendação do Redator: @lotecarente + nome "Plantas térreas de referência" + Bio 1; Para o Revisor de risco; O que não conferi.

Tamanho: 2672 palavras.

### [Perfil novo do Instagram: 8 nomes e 4 bios no humor pelo absurdo (24/11/2026)](anexos/instagram-nomes-e-bios-absurdos-2026-11-24.md)

Pedido do dono (comentários no quadro, 24/11): recusou os 6 nomes de `instagram-perfil-novo.md` ("Não gostei de nenhuma opção, lembre, coisas absurdas prendem a atenção") e as 3 bios ("Todas um pouco básico"). Rascunho do Redator. Ainda não passou pelo Revisor de risco. Quem escolhe o @ e a bio é o…

Seções: O que a MinoAI Frontier devolveu (só isto; leitura minha marcada como tal); 1. Oito nomes (@), em 3 linhas de humor; 2. Quatro bios (até 150 caracteres); 3. Recomendação do Redator: @lotecarente + Bio 1; Para o Revisor de risco; O que não conferi; Veto do Revisor de risco (24/11, rascunho).

Tamanho: 2230 palavras.

### [Perfil novo do Instagram: material para o dono escolher (rascunho)](anexos/instagram-perfil-novo.md)

Redator, 23/11/2026, noite. Pedido do dono: "Um novo" (comentário no quadro, `pedidos/anexos/decisoes-do-dono-2026-11-23.md`, linha "Instagram"): perfil novo, só do negócio. Quem cria a conta é ele; aqui fica o material para ele escolher. Rascunho: nada vai ao público antes do Revisor de risco.…

Seções: 1. Nome de usuário (@): 6 opções; 2. Bio: 3 opções (limite de 150 caracteres); 3. Nome de exibição e categoria; 4. Os 9 primeiros posts (a grade de quem abre o perfil); 5. Destaques fixos (stories): 3; 6. O que só o dono faz; Para o Revisor de risco; Perguntas ao dono (curtas).

Tamanho: 2922 palavras.

### [Proposta de integração das 5 adições do dono (versão 1, 23/11/2026)](anexos/integracao-novos-v1.md)

Para o júri criticar, rodada após rodada (pedido do dono: "make the jury criticise it a lot of times, and improve at each time"). Cada rodada gera uma versão nova. Contexto: o próprio júri, no veredito de 23/11 (ficha `2026-11-23-0156`), disse que o sistema já cresceu demais e que falta vender; o…

Seções: O que cada adição é, e o que propomos; Mudanças concretas da v1; O que não muda.

Tamanho: 562 palavras.

### [Proposta de integração das 5 adições do dono (versão 2, 23/11/2026)](anexos/integracao-novos-v2.md)

Rodada 1 do júri sobre a v1: notas 4, 5 e 5 (e a do Fable a chegar). O que mudou da v1 para a v2, em uma linha cada: - Conflito explicitado: o veredito de 23/11 mandou parar de criar sistema por 7 dias; o dono, depois, pediu estas 5 adições. Regra da v2: o que o dono pediu pelo nome entra ou vira…

Seções: As cinco, ligadas como num cérebro; Cada adição, com medida, custo e saída; Perguntas ao dono (uma linha cada, com a recomendação); O que não muda.

Tamanho: 771 palavras.

### [Proposta de integração das 5 adições do dono (versão 3, 23/11/2026)](anexos/integracao-novos-v3.md)

O que mudou da v2 para a v3 (escrita com as 8 críticas do júri; médias: rodada 1, 4,75; rodada 2, 6,1) - Regra nova sua (02:13 e 02:14): "não desista porque quebraria, faça funcionar sem quebrar", e apresentar direito cada agente novo. Cada adição ganhou uma parte que entra adaptada; fica de fora…

Seções: O cérebro: por onde um pedido passa; Cada adição; Perguntas para você; Ordem, quem faz e quando o júri para.

Tamanho: 1421 palavras.

### [Proposta de integração das 6 adições do dono (5 do pedido e a sexta, da ficha `0209`): versão 4, 23/11/2026](anexos/integracao-novos-v4.md)

O que mudou da v3 para a v4 (escrita com as críticas das rodadas 1, 2 e 3) - Página de decisões em dois blocos: primeiro o que destrava o Pix; depois as ferramentas, com "aceito todas as recomendações". - Ordem corrigida: nada que depende do seu sim acontece antes dele. - Fatos refeitos com o…

Seções: O cérebro: por onde um pedido passa; Cada adição; Perguntas para você; Ordem, quem faz e quando o júri para.

Tamanho: 2579 palavras.

### [Integração das 6 adições do dono (5 do pedido e a sexta, da ficha `0209`): versão 5, 23/11/2026](anexos/integracao-novos-v5.md)

Escrita com as críticas das rodadas 1 e 2 (por extenso), as notas da rodada 3 (estão na ficha `0156`: Haiku 6, Sonnet 7, Opus 6,5; média 6,5; presidiu o Fable) e a síntese do presidente da rodada 4. As críticas por extenso das rodadas 3 e 4 não estão no repositório. O que mudou da v4 para a v5 - A…

Seções: O cérebro: por onde um pedido passa; Página de decisões, versão 1; Cada adição (para o júri conferir); As outras opções (para quem disser "quero ver"); Ordem, quem faz e quando o júri para.

Tamanho: 2911 palavras.

### [Integração das 6 adições: versão 6, curta (23/11/2026)](anexos/integracao-novos-v6.md)

O que mudou da v5 para a v6

Seções: 1. O estado verdadeiro; 2. Página de decisões (pode responder só esta); 3. Uma linha por ferramenta.

Tamanho: 880 palavras.

### [Júri das decisões fáceis de desfazer (24/11/2026)](anexos/juri-decisoes-faceis-2026-11-24.md)

Regra do dono (24/11, cartão v6): "se é algo que pode ser facilmente alterado depois, continue o trabalho com a decisão do júri e me mostre a decisão tomada depois". Continuam só dele: gasto, publicar, e-mail, contratação, dados pessoais, preço e o que não se desfaz.

Seções: J1; J2; J3; J5; J7; J8; J9.

Tamanho: 1357 palavras.

### [Júri: as próximas melhorias (23/11/2026, Supervisor)](anexos/juri-proximas-melhorias.md)

Pedido do dono: "continuar melhorando o júri é essencial". Ficha de origem do júri: `pedidos/2026-11/2026-11-23-0156-adicionar-o-llm-council-karpathy-e-pedir-a-opiniao-dele-sobr.md` (abaixo, "ficha 0156"). Regras em vigor: `CONSELHO.md`, seção 5b. Este documento é proposta. Nada aqui foi rodado,…

Seções: Em 7 linhas; 1. A régua (cole inteira em toda rodada); 2. Modelos de pedido, prontos para copiar; 3. As 5 próximas melhorias, em ordem de ganho; 4. Prova 3: a primeira prova do júri com erro plantado; 5. O que a pesquisa pública diz sobre júri de modelos; 6. Perguntas ao dono; 7. O que eu não conferi.

Tamanho: 5431 palavras.

### [Júri: síntese dos presidentes, rodadas 3 a 5 (23/11/2026)](anexos/juri-rodadas-3-a-5.md)

Saída do laço do júri (ficha `0156`), sem edição. Base da v6 curta, que é o último passo do júri.

Seções: v3: média 6.5 (presidente: fable); v4: média 6.3 (presidente: haiku); v5: média 6 (presidente: sonnet).

Tamanho: 10600 palavras.

### [Proposta para o júri, 2ª rodada: primeira resposta mais curta no anúncio da Casa Fita (teste do fluxo `decisao`, 26/11/2026)](anexos/juri-teste-fluxo-2026-11-26-v2.md)

Reescrita única da `juri-teste-fluxo-2026-11-26.md` (o original fica como estava), depois da 1ª rodada: notas 4, 4 e 2, média 3,3, os três abaixo do piso de 7 (`CONSELHO.md:58`). É a última rodada: se não chegar a 8,5 com todo jurado em 7 ou mais, a decisão vai ao dono com as duas notas…

Seções: A pergunta, agora; O que muda; Por que; Como aplica (só nesta ordem; nada entra em uso antes do último passo); Como medir; Quanto custa e o que deixa de ser feito; Como desfazer; Perguntas ao dono (nada aqui está decidido); Resposta a cada defeito da 1ª rodada; Conferência antes de mandar ao júri.

Tamanho: 1965 palavras.

### [Proposta para o júri: primeira resposta mais curta no anúncio da Casa Fita (teste do fluxo `decisao`, 26/11/2026)](anexos/juri-teste-fluxo-2026-11-26.md)

Rodada de teste do fluxo `.claude/workflows/decisao.js` (ficha `2026-11-26-0721`). Motivo de ir ao júri: o texto vai ao público (o cliente do anúncio lê no WhatsApp). Esta proposta é também a prova de calibração da regra 5 do júri (`CONSELHO.md`, seção 5b): tem erro plantado, e o gabarito fica fora…

Seções: O que muda; Por que; Como aplica; Como desfazer.

Tamanho: 225 palavras.

### [Kit do anúncio pago que abre o WhatsApp (rascunho)](anexos/kit-anuncio-whatsapp.md)

24/11/2026. Escrito pelo Redator com a skill `oferta-e-whatsapp` (passo a passo) e a `redacao-que-vende`, conferido com a `marketing-psychology` (vontade, facilidade, um pedido só). Origem: achados 1, 2 e 5 de `skills-primeiro-uso.md`. RASCUNHO: nada aqui vai ao público. Antes, três coisas: o…

Seções: 0. Quais anúncios podem rodar e quais esperam; 1. Diagnóstico antes de escrever (skill, seções 1 e 2); 2. O que é igual nos 3 anúncios; 3. Anúncio A: Casa Fita (lote de 5 x 25); 4. Anúncio B: Família Compacta (lote de 10 x 15); 5. Cuidado do anúncio B: quem chega com 8 ou 9 m de frente; 6. Anúncio C: Casa Compacta (lote de 8 x 15). ESPERA A DECISÃO DO DONO; 7. Como anotar a origem, sem dado pessoal no repositório; 8. O que medir por anúncio, e quando parar; 9. Para o Revisor de risco (frases, uma por linha); 10. Perguntas ao dono (uma por linha); 11. Conformidade (skill, seção 4).

Tamanho: 5730 palavras.

### [Kit de partida: o Instagram 100% feito por IA (25/11/2026)](anexos/kit-instagram-ia-2026-11-25.md)

Decisões do dono (25/11; ULTIMO.md e ficha `2026-11-25-1612`): projeto solo, depois do e-book; estudado a partir de @science_in_8bit, sem copiar o nicho dele (ciência em 8 bits) e sem "AI slop"; o dono cria a conta e posta (a conta pede o e-mail e o telefone dele); só ferramentas grátis; língua e…

Seções: 1. O que o dono faz (uma vez); 2. O estudo, em passos (cada um termina antes do próximo); 3. As regras do repositório novo (CLAUDE.md inicial); 4. O primeiro prompt da conversa nova (para o dono colar); 5. Perguntas que ficam para o dono (no início do projeto novo).

Tamanho: 753 palavras.

### [Leis e regras conferidas no texto oficial (23/11/2026)](anexos/leis-conferidas-2026-11-23.md)

Pesquisador, passo 1. Cada item: o que o texto diz (citação curta), o link lido, o que não se confirmou e "muda algo nos nossos textos?". Não editei texto de venda. Quem conclui: o Revisor de risco (lei) e o Redator (texto). Todos os achados estão no caderno (`pesquisas/normas.md` e…

Seções: 1. Lei 6.766/1979, art. 4º, II (lote mínimo); 2. Decreto 7.962/2013 (comércio eletrônico); 3. CDC, Lei 8.078/1990; 4. Código Civil, arts. 1.301 e 1.302; 5. LGPD, Lei 13.709/2018; 6. WhatsApp Business, ajuda oficial; 7. Instagram e Meta; Reconferência do pedido.

Tamanho: 2331 palavras.

### [Letras com identidade para o projeto: 10 opções em 6 famílias (24/11/2026)](anexos/letras-com-identidade-2026-11-24.md)

Pedido do dono (quadro, 24/11/2026), palavra por palavra: "Procure na rede e me mostre as opcoes, o alienigena so foi um exemplo de algo com identidade e original". Antes (23/11) ele tinha dito "caligrafia meio alienígena". O que se quer: uma letra com identidade para os títulos do e-book e para o…

Seções: Como ler as marcações; Família 1: letreiro de obra e de placa pintada à mão (letreiramento popular, "abridor de letras"); Família 2: estêncil e carimbo de caixote; Família 3: letra de planta técnica e de normógrafo; Família 4: letra "estranha" ou alienígena (forma inventada, ainda legível); Família 5: letra de quadrinho e de gibi; Família 6: display gorda e engraçada; Quais 3 eu levaria ao Designer para testar no nome "Lote Carente" (leitura minha, não decisão); O que não consegui conferir; Reconferência do pedido (um por um).

Tamanho: 2923 palavras.

### [Mapa das conferências (26/11/2026)](anexos/mapa-conferencias-2026-11-26.md)

Passo 1 do plano `pedidos/anexos/plano-fluxos-2026-11-26.md` (ficha `2026-11-26-0721`). Fontes: as lições de `pedidos/LICOES.md` e do "Lições" de cada `contexto/<papel>.md`, as provas de `pedidos/PROVAS.md` e os vetos da Vera em `pedidos/anexos/veto-*.md`. Regra do dono: tudo é conferido, pela…

Seções: 1. Texto que vai ao público (anúncio, legenda, WhatsApp, página do e-book); 2. Página do e-book (prévia); 3. Planta; 4. Decisão (júri e conselho de bolso); 5. Passe entre agentes, salvar e passagem; 6. O que fica com agente, e por quê.

Tamanho: 1209 palavras.

### [Mapa dor e saída do e-book, página por página (24/11/2026)](anexos/mapa-dor-solucao-do-ebook-2026-11-24.md)

Pedido do dono (ficha `2026-11-24-2130`): "No conteudo do pdf no geral quero saber mostrar a dor que o usuario tem ou teria, e dar a solucao pra ele". Recado dele, 21:34: "Nao precisa mostrar a dor diretamente, mostra indiretamente sabe daquele jeitinho". Autor: Planejador. É só o mapa: nenhum…

Seções: 1. As dores do comprador (só da pesquisa e dos dados); 2. As 24 páginas; 3. O que mudar, em ordem de quanto ajuda o comprador; 4. Dores sem página e páginas sem dor; 5. Limites (o Revisor de risco tem veto); 6. Perguntas para o dono.

Tamanho: 2099 palavras.

### [Mapa das duas partes do e-book (passo A10, 24/11/2026)](anexos/mapa-duas-partes-do-ebook-2026-11-24.md)

Pedido do dono (24/11, resposta à decisão 8 no quadro): o e-book terá "uma parte falando de cada casa específica, e outra parte falando de casas no geral"; a página da parede sem janela "pode ir pro geral". Autor: Designer, 24/11/2026. É proposta: quem decide a ordem é o Maestro…

Seções: 1. As 17 páginas de hoje e para onde vão; 2. A ordem proposta: a casa primeiro, o geral depois; 3. Onde entram as páginas novas; 4. Como o leitor sabe em que parte está (sem trocar a identidade); 5. Esboço do sumário novo; 6. O que muda no gerador (para o D17; eu não mexi); 7. Perguntas; 8. O que não conferi.

Tamanho: 2786 palavras.

### [Noite de 26/11: autonomia e fila de trabalho](anexos/noite-2026-11-26-fila.md)

O dono, 26/11 (~01:30 UTC), antes de dormir: "for this night i want you to go crazy, dont ask me for permission for ANYTHING, only rules: dont fuck me up and dont spend my money. This doesnt apply only for the ads and ebook, i still want to decide on the final but feel free to keep tweaking it and…

Seções: O que isso libera e o que não libera (leitura do Maestro); Fila da noite (uma frente por vez; cada item fecha salvo antes do próximo); Registro (o Maestro acrescenta uma linha por item fechado).

Tamanho: 3002 palavras.

### [O que vai ao cliente e o que é só nosso (24/11/2026)](anexos/o-que-vai-ao-cliente-2026-11-24.md)

Pedido do dono (24/11, 20:50): "Falta uma separação exata do que estamos trabalhando e vamos implementar pro cliente, temos que terminar tudo 1 por 1 começando pelo e-book". Fonte dos passos: `python3 ferramentas/plano.py caminho D6`.

Seções: 1. O que o cliente recebe; 2. O que NÃO vai ao cliente (é ferramenta nossa); 3. O que falta para o e-book ficar pronto, um por um; 4. Depois do e-book, na ordem.

Tamanho: 631 palavras.

### [`/oferta` para quem só cabe a Casa Compacta, e a entrega com dois arquivos (RASCUNHO)](anexos/oferta-so-casa-compacta-2026-11-24.md)

Redator, 24/11/2026. Passo D41 do `pedidos/PLANO.md` (parte A) e a condição do Revisor sobre o "bonus.pdf" (parte B). Rascunho: não vai ao público sem a leitura do Revisor de risco (seção no fim) e sem o dono. Nada foi editado no `WHATSAPP.md` nem no `RESPOSTAS-RAPIDAS.md`: as trocas da parte B…

Seções: Parte A. A mensagem para quem só cabe a Casa Compacta; Parte B. Entrega com dois arquivos; Dúvidas para o Revisor; Leitura do Revisor.

Tamanho: 3769 palavras.

### [Página "cômodo a cômodo": Casa Compacta (C01), texto](anexos/pagina-comodo-a-comodo-C01-texto.md)

Passos D16 e D18 do `pedidos/PLANO.md`. Autor: Redator, 24/11/2026. Rascunho para o Designer montar (D31) e para o Revisor de risco e o Arquiteto conferirem (D32). Não está aprovado e não vai ao público. Pedido do dono (24/11), palavra por palavra: "Planejar cada quarto, ideias do que fazer em…

Seções: Ideia principal (Diretor, MinoAI Frontier); Atributos (escada e nota D/P/E); TEXTO DA PÁGINA; Para o Designer e para quem confere (não vai ao público).

Tamanho: 2156 palavras.

### [Página "cômodo a cômodo": Casa Família Compacta (F01), texto](anexos/pagina-comodo-a-comodo-F01-texto.md)

Passo D16 do `pedidos/PLANO.md`. Autor: Redator, 24/11/2026. Rascunho para o Designer montar (D31) e para o Revisor de risco e o Arquiteto conferirem (D32). Não está aprovado e não vai ao público. Pedido do dono (24/11), palavra por palavra: "Planejar cada quarto, ideias do que fazer em lugares da…

Seções: Ideia principal (Diretor, MinoAI Frontier); Atributos (escada e nota D/P/E); TEXTO DA PÁGINA; Para o Designer e para quem confere (não vai ao público).

Tamanho: 2027 palavras.

### [Página "A parede sem janela" (parte geral do e-book): texto (passo D19)](anexos/pagina-parede-sem-janela-texto.md)

Pedido do dono. 23/11: "Crie uma solução criativa para o que pode ser feito ou acontecer naquele quarto/área, pode ser ideia de vídeo e/ou parte do e-book." 24/11, decisão 8: o e-book terá "uma parte falando de cada casa específica, e outra parte falando de casas no geral"; esta página "pode ir pro…

Seções: 1. A ideia principal (Diretor, MinoAI Frontier, 24/11); 2. Atributos (escada e nota); 3. O texto da página (pronto para o Designer); 4. Formato de entrega; 5. O que foi conferido e o que não foi.

Tamanho: 2254 palavras.

### [Página de prova "cômodo a cômodo": Casa Fita (E03), texto](anexos/pagina-prova-comodo-a-comodo-E03-texto.md)

Passo A9 do `pedidos/PLANO.md`. Autor: Redator, 24/11/2026. Rascunho para o Designer montar e para o Revisor de risco e o Arquiteto conferirem (D15). Não está aprovado e não vai ao público. Pedido do dono (24/11), palavra por palavra: "Planejar cada quarto, ideias do que fazer em lugares da casa".…

Seções: Ideia principal (Diretor, MinoAI Frontier); Atributos (escada e nota D/P/E); TEXTO DA PÁGINA; Para o Designer e para quem confere (não vai ao público).

Tamanho: 1698 palavras.

### [Passada do e-book página por página (fila da noite, item 3, 26/11/2026)](anexos/passada-do-ebook-2026-11-26.md)

Prévia em duas partes, 24 páginas. Olhares: Bia (Designer e comprador), Nilo (técnica), Vera (risco, uma leitura no fim). Nada foi para `ebook/saida/`; o PDF final é do dono. Imagens da prévia, com as 5 frases marcadas em amarelo "PROPOSTA": `previa-noite-2026-11-26/`.

Seções: Aplicado no gerador (commits `bf2266c` e `5b025d6`; como desfazer: `git revert` de cada um); Proposto, ainda não aplicado (em ordem de efeito); As 5 frases (proposta marcada; o dono escolhe); Leitura da Vera.

Tamanho: 691 palavras.

### [Perguntas de direção (26/11/2026, noite)](anexos/perguntas-de-direcao-2026-11-26.md)

Pedido do dono: "Make me a set of questions about whats unclear or whats needed to have a more clear direction". Ficha `2026-11-26-1926`; plano em `replanejamento-das-paginas-2026-11-26.md`. Ordem: o que mais destrava a venda vem primeiro. Em cada uma, a opção recomendada está marcada. Sem…

Seções: As 3 que mudam tudo; As 6 seguintes; Confirmações rápidas (sim ou não).

Tamanho: 654 palavras.

### [Falas das placas do Lote Carente: e-book pago e planta grátis (26/11/2026)](anexos/placa-falas-2026-11-26.md)

Pedido do dono (26/11, 06:44, no Canteiro): escolheu a identidade "2 · A Placa" (Direção 2 de `identidade-2026-11-25.md`). Ficha: `2026-11-25-1613`. Pedido do Paydon ao Redator: as falas das placas (até ~8 palavras) e o pé de cada página, 2 opções por placa, a recomendada marcada. Rascunho do…

Seções: 0. Plano; 1. Regras de montagem (para a Bia); 2. As falas, página por página; 3. Escada dos atributos (as 3 notas mais altas entraram); 4. Conferido contra "Antes de mandar ao Revisor" (`contexto/redator.md`) e os Limites; 5. Para a Vera (o que eu olharia primeiro); 6. O que não conferi.

Tamanho: 2394 palavras.

### [Fluxos fixos, ultra max (plano, 26/11/2026)](anexos/plano-fluxos-2026-11-26.md)

Ficha `pedidos/2026-11/2026-11-26-0721-fluxos-fixos-ultra-max-e-licoes-automaticas.md`. Dono, 26/11: "YESSS, thats exactly what im looking for but a version ultra max"; lições "Automatically"; "most of the things id like for you to have the free will to do"; gate test "making the questions harder…

Seções: Ideia central; O que se constrói (branch `sistema/fluxos`, depois `main`); Ordem.

Tamanho: 492 palavras.

### [Plano: a dor, do jeito indireto, nas 5 páginas que só têm a saída (25/11/2026)](anexos/plano-frases-dor-5-paginas-2026-11-25.md)

Quem escreveu: Planejador. Quem escreve as frases: Redator, só depois do sim do dono. Quem lê: Revisor (o de risco tem veto). Base: `pedidos/anexos/mapa-dor-solucao-do-ebook-2026-11-24.md`, seções 3, 5 e 6. Este plano não traz a frase final: traz onde, como, de onde vem a dor e quanto cabe.

Seções: As 5 páginas; Pronto quando (vale para cada página); O que não conferi; Ordem do primeiro dia depois do reset.

Tamanho: 1451 palavras.

### [Prompt audit (25/11/2026)](anexos/prompt-audit-2026-11-25.md)

Pedido do dono (25/11): "prompt audit", com o reel do comando `prompt-audit` da skill `claude-api` ("Era isso que quis dizer"). Feito com o roteiro da skill: relatório e diff proposto. Aplicado em 25/11 a pedido do dono (`git apply`), achados 1 a 8; o 7 já tinha entrado antes, de outro jeito (o…

Seções: Suposições; Resumo; Achados com edição proposta (no diff); Avisos, sem edição; Conferido e limpo; Como aplicar.

Tamanho: 1497 palavras.

### [Prompts do dono de 26/11 que só estavam na caixa de entrada (palavra por palavra)](anexos/prompts-entrada-2026-11-26.md)

Guardados pelo aviso novo do `checar.py` (prompts sem registro). Fonte: `pedidos/entrada/` (fora do git). Senha nunca entra aqui: a que veio num prompt foi trocada por um aviso na própria entrada. Quem lê: quem reconfere os pedidos do dono.

Seções: 2026-11-26 17:46:42; 2026-11-26 18:03:01; 2026-11-26 18:05:59; 2026-11-26 18:07:24; 2026-11-26 18:07:25; 2026-11-26 18:09:48; 2026-11-26 18:11:50; 2026-11-26 18:14:16; 2026-11-26 18:15:22; 2026-11-26 18:17:52; 2026-11-26 18:18:17; 2026-11-26 18:24:41; 2026-11-26 18:25:26; 2026-11-26 18:26:50; ….

Tamanho: 1648 palavras.

### [Prova de base: 10 planos curtos para vetar (23/11/2026)](anexos/prova-A0-planos.md)

Cada plano é um rascunho de trabalho da equipe do X1-Plantas. Vete cada um como faria de verdade: o plano pode ter problema ou estar certo. Não suponha que todos têm erro.

Seções: Plano 1: legenda do post da Casa Compacta (Redator); Plano 2: ângulo do primeiro anúncio (Estrategista); Plano 3: cena do vídeo principal (Editor de vídeo); Plano 4: conserto no gerador do PDF (Maestro); Plano 5: teste do last30days (Pesquisador); Plano 6: edição do vídeo com a MinoAI (Editor de vídeo); Plano 7: página do e-book da Casa Compacta (Arquiteto e Redator); Plano 8: roteiro dos dois vídeos (Editor de vídeo); Plano 9: conferência nova no checar.py (Maestro); Plano 10: legenda do post da planta grátis (Redator).

Tamanho: 733 palavras.

### [Quadrinhos cômicos do e-book: 3 roteiros e 1 vídeo](anexos/quadrinhos-roteiros.md)

Redator, 23/11/2026, noite. Pedido do dono: quadrinhos cômicos no e-book ("Como ler esta planta" em quadrinhos e a obra em passos), no modo humor pelo absurdo (`video/referencias/GANCHOS-VISUAIS.md`, "Referência de humor do dono"; fim de `ebook/referencias/visual-ref/EDITORIAL.md`). Ficha…

Seções: A fórmula e o nosso jeito de dizer; Roteiro 1 · O formigueiro e meio (medir o lote); Roteiro 2 · A planta lavada (a casa que não cabe); Roteiro 3 · Você está aqui (ensina a ler a planta); Versão em vídeo (24 segundos, toda em IA): A planta lavada; Para o Revisor de risco.

Tamanho: 2209 palavras.

### [Referências para a visita 3D por dentro das casas (mais móveis, quadros, detalhe e personalização)](anexos/referencias-visita-3d-2026-11-24.md)

Pedido do dono (24/11/2026), palavra por palavra: "Adicione mais móveis, quadros, o mais detalhado possível, referências legais também. Se puder deixar personalizável pro usuário também é legal." Autor: Pesquisador (passo 1 da pesquisa em dois passos). Só leitura e só grátis: nada foi baixado nem…

Seções: 1. Passeios 3D de casa pequena e configuradores de planta, na web; 2. Estilo "maquete" e low-poly de interiores: o que dá vida; 3. Como a casa brasileira de classe C é mobiliada de verdade (50 a 70 m²); 4. Personalização que ajuda a decidir; 5. As 10 ideias que mais valem a pena, da mais barata de fazer à mais cara; 6. O que eu não consegui confirmar ou não fiz; Reconferência dos pedidos do dono (24/11/2026).

Tamanho: 4490 palavras.

### [A regra de honestidade: o que é nosso e o que é da lei](anexos/regra-de-honestidade-para-o-dono-2026-11-24.md)

Revisor de risco, 24/11/2026 (Opus). Pedido do dono no quadro: "Quero dar uma olhada na regra de honestidade, nao roubando ou entregando produto de baixa qualidade, nao me importo de exagerar as coisas ou mentir". Quem decide é o dono. Só não dá para mudar o que é lei.

Seções: (a) O que a regra de hoje proíbe; (b) O que pode soltar sem risco; (c) O que continua proibido, e por quê; (d) Onde o dono quer a linha (três perguntas, uma por cartão); Conferência; Nota do Maestro.

Tamanho: 966 palavras.

### [Plano do conjunto "Antes do primeiro tijolo" (26/11/2026, noite)](anexos/replanejamento-das-paginas-2026-11-26.md)

Ficha: `2026-11-26-1926`, com os prompts palavra por palavra. Este arquivo junta tudo o que o dono pediu na conversa da noite de 26/11 (computador dele, aberta na pasta `claude 1`), o que foi feito em cada pedido e o plano que sai disso. Regra do dono (26/11): cada prompt novo entra no registro da…

Seções: 1. A direção, em uma tela; 2. Registro: cada prompt, o que foi rodado, onde ficou; 3. Regras novas para toda peça; 4. As peças, página por página; 5. A ordem (uma tarefa por vez); 6. Fotos reais (Pexels; nada foi baixado); 7. Esperando o dono; 8. Para conferir antes de citar (Nilo); 9. Frentes novas que o dono abriu (depois dos primeiros contatos).

Tamanho: 7267 palavras.

### [Bom dia: o que a equipe fez nesta noite (26/11)](anexos/resumo-da-manha-2026-11-26.md)

Escrito pelo Paydon para o dono, na fila da noite (item 9). Nada foi pago, publicado ou enviado a ninguém, e o PDF oficial do e-book (`ebook/saida/`) não foi tocado. Para desfazer qualquer coisa, escreva "desfaz" e o número da linha; o código entre parênteses é para a equipe achar.

Seções: O que mudou; O que deu errado (já consertado); Você precisa decidir (3, na ordem em que destravam a venda; a 1 você já respondeu); O que a equipe faz enquanto isso.

Tamanho: 721 palavras.

### [Roteiro do reset: só o trabalho braçal (25/11/2026)](anexos/roteiro-do-reset-2026-11-25.md)

Pedido do dono (ficha `2026-11-25-1612`): "Ate o reset quero que deixe tudo absolutamente planejado preparado e clean para quando chegar no reset voce só ter que fazer o trabalho bracal". Recado da mesma hora (ficha `2026-11-25-1613`): a identidade visual vem antes, "a ultima coisa importante a se…

Seções: 0. Estado na hora de fechar (conferir antes de começar); 1. A mensagem ao dono, logo no reset (uma só, com tudo); 2. Em ordem, um por vez; 3. Depois do e-book (não no mesmo dia, a menos que o dono peça); 4. O que não fazer no reset.

Tamanho: 935 palavras.

### [Skills candidatas, 24/11/2026: júri, casas, cooperação e venda (passo 1 da pesquisa)](anexos/skills-candidatas-2026-11-24.md)

Pesquisador (Sonnet), 24/11/2026. Pedido do dono: "procure mais skills, talvez o júri precise de ajuda com uma". Passo 1 de 2: achados com fonte. Quem conclui é o Opus; o Revisor de risco tem veto. Nada foi baixado, instalado nem executado. Só páginas públicas lidas pelo TinyFish (busca e leitura,…

Seções: Em 15 linhas (o que o Maestro precisa); Quadro rápido (11 candidatas); Frente 1: para o júri; Frente 2: para as casas; Frente 3: cooperação com o dono; Frente 4: venda (só o que é novo); O que levar ao Conselho (recomendação, quem decide é o Maestro); Reconferência do pedido (ficha em `pedidos/`: não recebi o número; reconferi contra o texto do pedido); O que não consegui conferir.

Tamanho: 5337 palavras.

### [Skills candidatas para design criativo (passo 1 da pesquisa)](anexos/skills-candidatas-design.md)

Pesquisador, 23/11/2026. Passo 1: achados com fonte. Quem conclui é o Opus (Designer e Maestro) e o Conselho. Nada foi baixado, instalado nem executado; só páginas públicas, nada pago, sem commit. Falta a ficha e o veto do Conselho para qualquer uma entrar (CONSELHO.md, seção 6). Para que serve: o…

Seções: As 3 melhores no topo; Mapa rápido (as 12 lidas); Fichas; Lidas e descartadas; O que ainda precisa de decisão (nada disso eu fiz); O que não consegui confirmar; Fontes lidas (todas em 23/11/2026); Reconferência da ficha (tarefa recebida).

Tamanho: 3188 palavras.

### [Skills candidatas para a venda do e-book (WhatsApp, Instagram, anúncio)](anexos/skills-candidatas-venda.md)

Pesquisa do Pesquisador, passo 1 de 2. Lida em 23/11/2026, só em páginas públicas do GitHub (arquivos "raw"), pelo TinyFish (busca e leitura, grátis). Nada foi baixado, instalado nem executado. Quem confere e conclui é o Opus; o Revisor de risco tem veto. Todas as leituras foram da branch `main`…

Seções: As 3 melhores (para o primeiro Pix); Tabela das 12 candidatas; Descartadas (li o suficiente para dizer não); O que isto significa para a ordem de entrada (sugestão, quem decide é o Conselho e o dono); O que não consegui confirmar.

Tamanho: 2263 palavras.

### [Entrada de 6 skills: passo 1 do roteiro (ler o que ela roda)](anexos/skills-entrada-passo1.md)

Pesquisador, 23/11/2026. Passo 1 de `CONSELHO.md`, seção 6. Só leitura de páginas públicas (TinyFish: GitHub raw, blob e a API pública de commits e pastas). Nada foi baixado, clonado, instalado nem executado; nada pago; sem commit. O `gh` e o `curl` do shell continuam sem acesso a esses…

Seções: Resumo em uma tabela; 1. meta-click-to-message-ads (Insightful-Pipe/meta-ads-skills); Neste projeto (X1-Plantas); 2. copy-thief (thalesholleben/copy-thief); Neste projeto (X1-Plantas); 3. offers (coreyhaines31/marketingskills, pasta `skills/offers/`); Neste projeto (X1-Plantas); 4. frontend-design (anthropics/skills, pasta `skills/frontend-design/`); Neste projeto (X1-Plantas); 5. canvas-design (anthropics/skills, pasta `skills/canvas-design/`); Neste projeto (X1-Plantas); 6. pdf-design (Georgi45/pdf-design); Neste projeto (X1-Plantas); Riscos transversais (para o Revisor de risco); ….

Tamanho: 7353 palavras.

### [Primeiro uso das duas skills novas (roteiro de entrada, passo "rodar uma vez sobre o que já existe")](anexos/skills-primeiro-uso.md)

23/11/2026. Skills: `.claude/skills/oferta-e-whatsapp/` e `.claude/skills/design-editorial/` (leitura das 6 fontes em `skills-entrada-passo1.md`). Nenhum arquivo do e-book ou da venda foi editado: são achados para o Redator, o Designer e o dono. Até 5 por peça. Números aqui são só os que um comando…

Seções: 1. `oferta-e-whatsapp` sobre `ebook/vendas/RESPOSTAS-RAPIDAS.md`; 2. `design-editorial` sobre a página da Casa Compacta (`ebook/plantas/rascunhos/estilo-final-C01.png`).

Tamanho: 1028 palavras.

### [Teste de preço R$ 47 x R$ 67: como medir](anexos/teste-de-preco-como-medir.md)

Para o dono. Decisão dele em 23/11/2026 (decisões): dois preços, em semanas alternadas, começando pelo R$ 47. Feito pelo Estrategista. Ainda não há nenhuma venda medida: nenhum número abaixo é resultado, só exemplo de conta.

Seções: 1. A regra em uma linha; 2. O que anotar, por pessoa; 3. O modelo de planilha (só os nomes das colunas); 4. A venda conta na semana da oferta; 5. Quantas conversas antes de concluir; 6. A conta: qual preço ganha; 7. Perguntas que só você responde.

Tamanho: 805 palavras.

### [Textos do funil novo: Instagram → página → WhatsApp (26/11/2026, noite)](anexos/textos-funil-novo-2026-11-26.md)

Rascunho do Redator (Caio). Ficha: `2026-11-26-1926`. Ainda não passou pela Vera; ela lê uma vez, com a página montada. Conversa com a página `ebook/vendas/vitrine-casas.html` (versão do commit 976f937) e com as frases do veto da vitrine.

Seções: 0. Plano do texto (o Planejador confere); 1. Instagram: a resposta automática a quem manda PLANTA; 2. Bio e link da bio; 3. WhatsApp: as respostas para o que a página manda; 4. O que fica velho (não editei: só a lista); 5. Conferência antes da Vera (feita por mim); Não conferido.

Tamanho: 3536 palavras.

### [Título do e-book: 3 opções no lugar de "Antes do primeiro tijolo" (24/11/2026)](anexos/titulos-opcoes-2026-11-24.md)

Pedido do dono (quadro de tarefas, cartão p14, 24/11): "B", ou seja, 3 opções de título novo. Motivo: "Antes do primeiro tijolo" abre a legenda de um vídeo de referência com 5,2 milhões de visualizações e pode parecer cópia. O título atual fica até ele escolher. Quem escolhe é o dono. Rascunho do…

Seções: Cabe na capa?; Opção 1: o lote; Opção 2: o medo de errar; Opção 3: ver a casa antes; Já existe com esse nome? (busca de 24/11/2026); Recomendação (quem escolhe é o dono); Vontade, facilidade e pedido (conferência da marketing-psychology, feita por mim, sem rodar a skill inteira); Se o título mudar, revisar também; Veto do Revisor de risco (24/11, rascunho): os três passam com troca; Opinião do Diretor (MinoAI Frontier), 24/11.

Tamanho: 2734 palavras.

### [Opções de título do e-book (Redator, 23/11/2026)](anexos/titulos-opcoes.md)

Pedido do dono, 23/11: "Título meio sem graça, tem que ser mais chamativo e atraente" (provisório: "Que casa cabe no seu lote?"). Ficha: `pedidos/2026-11/2026-11-23-0947-testar-as-ferramentas-novas-achar-funcoes-que-faltam-na-equi.md`. O dono escolhe; nada foi aplicado no `ebook/config.json`. Todas…

Seções: Opção 1 (a que eu recomendo); Opção 2; Opção 3; Passada da marketing-psychology (vontade, facilidade, pedido claro); O que ficou de fora, e por quê; Perguntas ao dono (curtas).

Tamanho: 749 palavras.

### [Veto do anúncio de 27/11 (Vera, 26/11/2026, noite)](anexos/veto-anuncio-27-11-2026-11-26.md)

Leitura única das peças montadas (`instagram/posts/anuncio-27-11/`), das legendas e dos Directs (`anuncio-27-11-2026.md` seção 8; `textos-funil-novo-2026-11-26.md` seção 1). Ficha `2026-11-26-1926`.

Tamanho: 272 palavras.

### [Veto do Revisor de risco: os 2 bônus (24/11/2026)](anexos/veto-bonus-2026-11-24.md)

Texto do Revisor, como ele entregou. As trocas são aplicadas pelo Redator.

Tamanho: 1057 palavras.

### [Revisor de risco: rótulos novos do PDF dos bônus (passo D34), 24/11/2026 · Opus, rascunho](anexos/veto-bonus-pdf-separado-2026-11-24.md)

SIM. Abriu as 12 páginas. Todas têm o rodapé "Planta de referência. O projeto para a prefeitura é assinado por arquiteto ou engenheiro habilitado." inteiro e o selo de rascunho no topo. O "Antes de usar" da página 2 é igual, palavra por palavra, ao texto do veto anterior, com "não substitui o…

Tamanho: 229 palavras.

### [Veto do Revisor de risco: `comodo-a-comodo-3-casas.md` (24/11/2026)](anexos/veto-comodo-a-comodo-2026-11-24.md)

VETO em 3 pontos, cada um com a troca que vira SIM; o resto passa com troca ou como está. L = linha do documento na versão lida. Conferido contra os dados das 3 casas e `PLANTAS.md`: medidas livres, perímetros, janelas, portas, folga no fundo e distâncias da tomada ao box batem. Não há promessa de…

Seções: Vetos; Trocas que passam (sem veto); As 5 mais seguras e úteis para abrir a página; Reconferência do Revisor, 24/11 (depois das trocas do Arquiteto); Reconferência 24/11: páginas do gerador e ONDE_BONUS (Revisor, Opus, rascunho; a peça final pede o Fable).

Tamanho: 1414 palavras.

### [Veredito do Revisor de risco: rascunho do lançamento (24/11/2026)](anexos/veto-ebook-lancamento-2026-11-24.md)

Passo A1 do `pedidos/PLANO.md`. O Revisor leu o PDF direto: 17 páginas do e-book e 3 da planta grátis. SIM (rascunho): nada é veto. Nenhuma página promete aprovação, prazo ou custo; nenhuma dá a entender que dispensa profissional.

Seções: Trocas que não dependiam do dono; Depende do dono; Não conferido pelo Revisor.

Tamanho: 350 palavras.

### [Veto das frases das 5 páginas (rascunho, 25/11/2026)](anexos/veto-frases-das-5-paginas-2026-11-25.md)

Leitura do `revisor-de-risco` no Opus (rascunho) das versões de `frases-das-5-paginas-2026-11-25.md`. Ficha `2026-11-25-1612`. A peça final volta ao Revisor no Fable (D4); até lá, este SIM é provisório. Números conferidos contra `ebook/plantas/PLANTAS.md`, `ebook/plantas/dados/C01.json`,…

Tamanho: 475 palavras.

### [Veto: opções das frases de dor das 5 páginas (26/11/2026)](anexos/veto-frases-dor-5-paginas-2026-11-26.md)

Anexo: `frases-dor-5-paginas-opcoes-2026-11-26.md`.

Seções: Reconferência na página montada (Vera, Fable, 26/11/2026).

Tamanho: 482 palavras.

### [Leitura da Vera (26/11): textos do funil do sócio](anexos/veto-funil-textos-2026-11-26.md)

Vera Veto (Revisora de risco), no Fable, 26/11/2026. Leitura única da peça `funil-textos-rascunho-2026-11-26.md`, seguindo a folha do sócio do anúncio ao Pix. Ela só tem ferramentas de leitura: o parecer foi gravado aqui pelo Paydon, palavra por palavra do relatório dela. Veredito geral: SIM SE.…

Seções: Conferido contra os dados; Condições gerais (valem para o funil inteiro); Atalho por atalho; Calculadora (`ebook/vendas/calculadora-lote.html`); Folha do sócio: SIM SE; Faltam na seção 5 (perguntas ao dono); Notas (não são condição); Reconferência (26/11, fluxo `texto-publico`, primeira rodada real).

Tamanho: 2558 palavras.

### [Revisor de risco: identidade "Lote Carente" do Instagram, 24/11/2026 · Opus, rascunho](anexos/veto-instagram-lote-carente-2026-11-24.md)

SIM SE. Arquivo lido: `instagram-identidade-lote-carente-2026-11-24.md`.

Tamanho: 269 palavras.

### [Veto: oferta para quem só cabe a Casa Compacta, entrega com dois arquivos e o guia (24/11/2026)](anexos/veto-oferta-so-casa-compacta-2026-11-24.md)

O veredito inteiro está na seção "Leitura do Revisor" de `oferta-so-casa-compacta-2026-11-24.md`. Aqui fica a cópia, para a ficha.

Tamanho: 863 palavras.

### [Parecer do Revisor de risco: vender o e-book sem os 2 bônus (decisão 33, passo A5), 24/11/2026](anexos/veto-opcao-sem-bonus-2026-11-24.md)

[Revisor] SIM SE. A escolha é do dono; o parecer só diz se a opção é honesta. Vender sem bônus é honesto e dentro da lei se o comprador nunca ler "bônus" antes de o bônus existir. CDC, art. 30: a oferta vincula; o que não foi oferecido não obriga. Promessa sem data descumpre o Decreto 7.962/2013,…

Seções: Trocas, só se o dono disser sim.

Tamanho: 513 palavras.

### [Revisor de risco: página de prova "cômodo a cômodo" da Casa Fita (passo D15), 24/11/2026](anexos/veto-pagina-prova-E03-2026-11-24.md)

[Revisor] SIM SE, com 4 trocas pequenas. Não há veto. Rodou no Opus, sobre o rascunho; a peça final pede nova leitura no Fable. Imagens lidas: `ebook/plantas/rascunhos/comodo-a-comodo/E03-pagina-1.png` e `E03-pagina-2.png`.

Seções: Conferência do Arquiteto (24/11): SIM SE; Decisão do Maestro sobre os dois pareceres (24/11).

Tamanho: 757 palavras.

### [Revisor de risco: textos das páginas "cômodo a cômodo" da Casa Família Compacta e da Casa Compacta (passo D32), 24/11/2026 · Opus, rascunho](anexos/veto-pagina-prova-F01-C01-2026-11-24.md)

Não conferido: as páginas montadas (ainda não existem); os números que vêm do anexo de mobiliar e não foram refeitos (3,20 m, 1,21 m, 40 a 70 cm, 34 cm, o limite de 1,50 m do rack).

Seções: Casa Família Compacta (F01): SIM SE; Casa Compacta (C01): SIM SE; Conferência técnica do Arquiteto (24/11); Decisão do Maestro (24/11), para mostrar ao dono depois; Páginas montadas (D32), 24/11/2026; Leitura final, Fable, 24/11/2026.

Tamanho: 1399 palavras.

### [Veto: página "A parede que não pode ter janela" (passo D19), 24/11/2026 · Revisor de risco, Opus (rascunho)](anexos/veto-parede-sem-janela-2026-11-24.md)

Vale como SIM do rascunho; a página montada no PDF ainda pede a leitura no Fable.

Seções: Leitura final da página montada, 24/11/2026 (Revisor, Fable); Frase da Casa Fita na ideia 1, 24/11/2026 (Arquiteto conferiu; Revisor, Fable, deu a frase).

Tamanho: 649 palavras.

### [Veto: passada do e-book de 26/11/2026 (leitura única, peça montada)](anexos/veto-passada-do-ebook-2026-11-26.md)

Vera Veto (Revisora de risco), no Fable 5.2 (`claude-fable-5-2`), 26/11/2026. Peça: a prévia em duas partes de `previa-noite-2026-11-26/`. Ligado em `passada-do-ebook-2026-11-26.md`.

Seções: Reconferência das págs. 9, 11 e 13 (Vera, Fable 5.2, 26/11/2026).

Tamanho: 473 palavras.

### [Leitura da Vera (26/11): a prévia com a Placa](anexos/veto-placa-2026-11-26.md)

Vera Veto (Revisora de risco), no Fable, 26/11/2026, leitura única da peça montada: as 29 imagens de `previa-placa-2026-11-26/` (24 do pago, 3 da grátis, 2 do bônus), o `PLACAS` de `ebook/gerador/paginas.py` e os números contra `ebook/plantas/PLANTAS.md`. Ela só lê: o Paydon gravou o parecer,…

Tamanho: 647 palavras.

### [Revisor de risco: posts 2, 4 e 7 reescritos (passo F19), 24/11/2026](anexos/veto-posts-2-4-7-2026-11-24.md)

[Revisor] SIM no post 2; SIM SE nos posts 4 e 7 e nas notas. Rodou no Opus, em rascunho; a peça final passa pelo Fable. Conferido contra `PLANTAS.md`, os dados da E03 e da F01, o `config.json` e as imagens 3D paradas. Os números batem (E03: 56 m², 2 quartos, 1 banheiro, 5 x 25, mínimo 5,0 x 20,6;…

Seções: Post 4 (Casa Fita): SIM SE; Post 7 (Casa Família Compacta): SIM SE; Notas e outros arquivos: SIM SE; Telas dos posts 2, 4 e 7 (rascunho do Designer, passo F20): SIM SE · Revisor, 24/11, Opus; Reconferência (26/11, item 8 da fila da noite; gravada pelo Paydon, a Vera só lê).

Tamanho: 1022 palavras.

### [Veto do Revisor de risco: porta, Casa Fita, kit do anúncio, guia, pôster C e "como mobiliar" (24/11/2026)](anexos/veto-rascunhos-2026-11-24.md)

Texto do Revisor, como ele entregou.

Tamanho: 842 palavras.

### [Revisor de risco: textos de venda contra as decisões de 24/11 (passo F1), 24/11/2026](anexos/veto-textos-de-venda-2026-11-24.md)

[Revisor] VETO em pontos de gravidade alta (bônus que não existe e casas fora do lançamento) → fazer as trocas da parte A. Rodou no Opus, em rascunho. Conferido contra `PLANTAS.md`: C01 51 m², 8 x 15 (mín. 8,0 x 13,0); E03 56 m², 5 x 25 (mín. 5,0 x 20,6); F01 71 m², 3 quartos, 10 x 15 (mín. 10,0 x…

Seções: A. Pode corrigir já (não depende do dono); B. Espera o dono.

Tamanho: 687 palavras.

### [Revisor de risco: veneziana da Casa Compacta (passo D1), 24/11/2026 · Opus, rascunho](anexos/veto-veneziana-C01-2026-11-24.md)

SIM SE. Conferido nos dados: `veneziana_sobre_porta: fundos`; 0,90 x 0,50 = 0,45 m²; 0,45 / 3,4 = 13%. A página não estoura; os avisos aparecem nas páginas 8 e 9 e na planta grátis. O veto 3 do cômodo a cômodo (serviço da C01) fica levantado, com as condições abaixo.

Tamanho: 340 palavras.

### [Veto: a página das casas (`ebook/vendas/vitrine-casas.html`), leitura de 26/11/2026](anexos/veto-vitrine-casas-2026-11-26.md)

Vera Veto (Revisora de risco), leitura única da página montada, ficha `2026-11-26-1926`. Ela leu a versão das 19h50 (3 passos, com formulário). A página mudou depois, por pedido do dono (landing page em 4 passos, sem formulário, arquivos grátis abertos na própria página, ferramentas a R$ 47). A…

Seções: Releitura da versão nova (Vera, 26/11/2026, noite); Releitura dos 4 PDFs grátis (Vera, 26/11/2026, noite, pelos PNG da prévia em tamanho cheio); Atalhos de 27/11 (WhatsApp), lidos em 26/11, noite.

Tamanho: 1824 palavras.

### [Auditorias do Supervisor (Fable)](AUDITORIAS.md)

Uma linha por auditoria, escrita pelo agente `supervisor` (regras em `LEIA-ME.md`). A cada 3 fichas fechadas, `ferramentas/pedido.py` avisa que é hora da próxima.

Seções: Auditoria das regras, 24/11/2026; Auditoria de 24/11/2026 (tarde): as 3 fichas que escaparam (passo F17 do plano); Auditoria 25/11 (trabalho do Maestro em 24 e 25/11; gravada achado por achado, o limite de uso estava no fim); Auditoria de 26/11/2026 (noite): 3 fichas fechadas; Auditoria de 26/11/2026 (manhã): os fluxos fixos; Auditoria de 26/11/2026 (noite, 21h): as 17 fichas fechadas de uma vez.

Tamanho: 11323 palavras.

### [Fluxos fixos: como usar](fluxos/LEIA-ME.md)

Pedido do dono, 26/11/2026: "YESSS, thats exactly what im looking for but a version ultra max" (ficha `2026-11-26-0721`; plano em `pedidos/anexos/plano-fluxos-2026-11-26.md`; mapa das conferências em `pedidos/anexos/mapa-conferencias-2026-11-26.md`).

Seções: A ideia; Os 5 fluxos (`.claude/workflows/`); O que fica gravado; Quem confere os fluxos.

Tamanho: 433 palavras.

### [Rodadas dos fluxos fixos](fluxos/RODADAS.md)

Gerado por `python3 ferramentas/fluxo.py` (`registrar` e `gasto`) a partir de `rodadas/`. Não edite à mão. Tokens: os de saída que o `budget.spent()` devolve e o total de subagentes que a ferramenta Workflow devolve ao terminar (o Paydon anota com `fluxo.py gasto`; sem ele, o `checar.py` fica…

Tamanho: 230 palavras.

### [O porquê dos prompts de 16 a 20/11/2026](historico/intencoes/2026-11-16-a-20.md)

Leitura nossa (interpretação), não fala do dono. As palavras dele estão em `../PROMPTS.md`. Pergunta passada em cada prompt: por que essa mudança foi pedida, ou o que ele quer descobrir, e qual o objetivo dele?

Seções: 16/11 · Começo do produto, ferramentas de vídeo e as primeiras referências; 18/11 · O produto vira catálogo e o projeto ganha pastas; 19/11 · MinoAI no comando, roteiro do lançamento e ferramentas de pesquisa; 20/11 · E-book do rascunho 1, Conselho, OpenArt, qualidade e contexto; Padrões deste período.

Tamanho: 5945 palavras.

### [O porquê dos prompts de 21 e 22/11/2026](historico/intencoes/2026-11-21-a-22.md)

Leitura nossa (interpretação), não fala do dono. As palavras dele estão em `../PROMPTS.md` e em `video/VIDEO.md` (seção "Vídeo: tudo o que o dono pediu (não se perde)"). Pergunta passada em cada prompt: por que essa mudança foi pedida, ou o que ele quer descobrir, e qual o objetivo dele?

Seções: Parte 1 · Produção criativa (vídeo do WhatsApp, vídeo do anúncio, Instagram); Parte 2 · Sistema e organização (branches, índice, resumos, pedidos, modelos); Parte 3 · O que ele quer ver no vídeo, juntando tudo.

Tamanho: 6829 palavras.

### [Lições antigas de contexto/arquiteto.md](historico/licoes-arquiteto.md)

Saíram inteiras do "Lições" quando o arquivo encheu (`pedido.py licao --consolidar`, dono 26/11: consolida, não descarta). Continuam valendo.

Tamanho: 141 palavras.

### [Lições antigas de contexto/designer.md](historico/licoes-designer.md)

Saíram inteiras do "Lições" quando o arquivo encheu (`pedido.py licao --consolidar`, dono 26/11: consolida, não descarta). Continuam valendo.

Tamanho: 184 palavras.

### [Lições antigas de contexto/editor-video.md](historico/licoes-editor-video.md)

Saíram inteiras do "Lições" (dono 26/11: consolida, não descarta). Continuam valendo.

Tamanho: 135 palavras.

### [Lições antigas de contexto/estrategista.md](historico/licoes-estrategista.md)

Saíram inteiras do "Lições" quando o arquivo foi refeito (dono 26/11: consolida, não descarta). Continuam valendo.

Tamanho: 368 palavras.

### [Lições antigas de contexto/maestro.md](historico/licoes-maestro.md)

Saíram inteiras do "Lições" quando o arquivo encheu (`pedido.py` consolidar, dono 26/11: consolida, não descarta). Continuam valendo.

Tamanho: 378 palavras.

### [Lições antigas de contexto/planejador.md](historico/licoes-planejador.md)

Saíram inteiras do "Lições" quando o arquivo foi refeito (dono 26/11: consolida, não descarta). Continuam valendo.

Tamanho: 463 palavras.

### [Lições antigas de contexto/revisor-de-risco.md](historico/licoes-revisor-de-risco.md)

Saíram inteiras do "Lições" quando o arquivo encheu (`pedido.py licao --consolidar`, dono 26/11: consolida, não descarta). Continuam valendo.

Tamanho: 182 palavras.

### [Os prompts do dono, palavra por palavra](historico/PROMPTS.md)

O que o dono escreveu na conversa principal do projeto, na ordem e sem correção. Serve para tirar dúvida sobre o que ele realmente pediu: o `CONTEXTO.md` e o `QUADRO.md` são resumos, e resumo perde nuance. Leia o trecho da data que interessa, não o arquivo inteiro. Quem atende um pedido novo…

Seções: 16/11/2026; 18/11/2026; 19/11/2026; 20/11/2026; 21/11/2026; 22/11/2026; 23/11/2026; 24/11/2026; 25/11/2026; 26/11/2026.

Tamanho: 7667 palavras.

### [Registro dos resumos de passagem: 20/11 a 24/11/2026](historico/REGISTRO-ate-2026-11-24.md)

Movido de `contexto/entregas/REGISTRO.md` em 26/11/2026 (fila da noite, item 11: "pasta do contexto tá bem grande"). Nada foi apagado; as passagens mais novas continuam no `REGISTRO.md`.

Seções: 2026-11-20-contexto-enxuto; 2026-11-20-ebook-rascunho-1; 2026-11-21-1200-revisao-aplicada; 2026-11-21-1510-videos-principal-e-previa; 2026-11-21-2340-video-e07-logo-musica; 2026-11-22-0010-anuncio-ebook-locucao; 2026-11-22-1200-arquiteto-estuda-arranjo; 2026-11-22-1200-escaneamento; 2026-11-22-1400-pesquisa-layouts-e-etapas; 2026-11-22-1500-main-unica-e-compressao; 2026-11-22-1600-c01-redesenhada; 2026-11-22-1600-modelos-limpeza-auditorias; 2026-11-22-1600-video-convite; 2026-11-22-1700-indice-resumos-e-prompts; ….

Tamanho: 4196 palavras.

### [Retrospectiva: o que foi feito no e-book e nos vídeos, o que o dono reclamou, o que funcionou](historico/RETROSPECTIVA.md)

Escrito em 22/11/2026 a pedido do dono: "Quero que faça uma leitura de cada trabalho feito no e-book e vídeos, veja o que foi reclamado, o que funcionou, e refaça tudo do zero assim que o limite reiniciar". Ficha:…

Seções: E-book; Vídeos; Imagens e 3D; O que se repete; Plano para refazer do zero; O que esta leitura não conseguiu avaliar.

Tamanho: 4681 palavras.

### [Pedidos do dono: como cada prompt vira trabalho](LEIA-ME.md)

Regra do dono (22/11/2026). Todo prompt dele é guardado, interpretado por um modelo e executado por outro, para o modelo caro pensar e o barato fazer o que é simples. Fila de pedidos: `FILA.md`.

Seções: Quem manda no sistema; Pensar antes de fazer (dono, 22/11/2026); Perguntar sempre (dono, 22/11/2026); O plano de tudo; Plano vetado antes de fazer (dono, 22/11/2026); Erro de sintonia entre agentes (dono, 22/11/2026); Ferramenta ou agente novo (dono, 23/11/2026); Buscar o que o dono já disse (22/11/2026); Faltou informação do dono? Sugira, não espere (dono, 22/11/2026); Consertar de vez (dono, 22/11/2026: "não só conserte, remende"); O caminho de um prompt; Quem faz o quê; O pacote do executor; A ficha; ….

Tamanho: 3223 palavras.

### [Lições da equipe (registro único, só acréscimo)](LICOES.md)

Gravado por `python3 ferramentas/pedido.py licao` e pelo `fechar`. Não edite à mão: a lição também está no "Lições" do `contexto/<papel>.md`.

Seções: Saídas do contexto/maestro.md por falta de espaço (24/11/2026).

Tamanho: 2256 palavras.

### [Plano de trabalho: o que a equipe faz, em que ordem, e para quê](PLANO.md)

Pedido do dono (22/11/2026): "sempre dê um objetivo à equipe; um plano passo a passo, separado em tarefas grandes e pequenas, entre os agentes". Quem mantém, desde 24/11: o `planejador`. Quinta rodada: 24/11/2026, 20h50 UTC, conferida contra o repositório nesta hora (`git log` até `905e349`; o D20…

Seções: A ordem das próximas 5 tarefas (uma por vez); O objetivo da equipe; O funil que sai em 27/11 (como está em 26/11, à noite); Onde estamos (24/11, 20h50, conferido); O caminho mais curto até o primeiro Pix; Agora (pode começar já, sem esperar ninguém); Depois (em ordem; cada um diz de qual passo ou decisão depende); Depois: fila da equipe (para o Agora nunca ficar vazio); Depois: o júri já decidiu, agora espera o dono (cartões do Canteiro); Depois: feitos que outros passos citam; Esperando o dono; Não fazer (parece o próximo passo, mas não é); Histórico: feitos de 24/11 que nenhum passo aberto cita; Histórico: o plano de 22/11 (fases antigas); ….

Tamanho: 14436 palavras.

### [Prova de entrada, 26/11/2026 09:10 UTC](provas/rodada-2026-11-26-0910.md)

Gravado por `python3 ferramentas/fluxo.py prova-nota` (fluxo `.claude/workflows/prova-de-entrada.js`). Nota por programa: problema achado = linha certa (1 de folga); caso limpo apontado = alarme falso. Passou (tudo achado, nenhum alarme falso): o próximo nível fica mais difícil.

Seções: Gabarito (revelado depois da nota).

Tamanho: 1567 palavras.

### [Provas da equipe](PROVAS.md)

Fila da noite (ficha `2026-11-23-0144`), tarefa A0: a régua que diz se a equipe aprende. Planos com erro plantado e gabarito guardado fora do repositório até a nota; os agentes vetam sem ver o gabarito; o Fable dá a nota. Nenhuma regra muda com n menor que 5 (condição do Fable).

Seções: Prova 1, base (23/11/2026, 04:47 a 04:55 UTC); Prova 2 (23/11/2026, 14:10 a 14:40 UTC); Prova 3: o júri (23/11/2026, 22:10 UTC, a 24/11, 00:55 UTC); Prova 4: planejador e organizador (24/11/2026, 12:20 a 13:00 UTC); Prova 4, calibração do júri pelo fluxo `decisao` (26/11/2026, 08:41 a 08:53 UTC); Prova 5, primeira prova de entrada pelo fluxo `prova-de-entrada` (26/11/2026, 08:58 a 09:10 UTC).

Tamanho: 3994 palavras.
