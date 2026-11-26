# Mapa do sistema: como uma parte alimenta a outra

> Em 22/11/2026 os vídeos, clipes e renders antigos foram apagados para refazer do zero (ficam no histórico do git); as pastas de saída abaixo voltam a encher quando os programas rodarem.
>
> Uma página para ver o projeto como um sistema: a planta entra, vira dados, e dos dados saem o PDF, o 3D, as imagens e o vídeo. Cada nome é um link para o arquivo, de propósito: é assim que o Graphify (e quem lê) enxerga as ligações que o código faz rodando um programa dentro do outro, e que não aparecem como `import`. **Programa novo entra aqui** (o `checar.py` confere). Onde ficam os documentos: [`INDICE.md`](INDICE.md).

## 1. A planta: de onde tudo sai

| Ordem | Arquivo | O que faz | Alimenta |
|---|---|---|---|
| 1 | [`ebook/plantas/projetos.py`](ebook/plantas/projetos.py) | as 24 plantas, em dados | 2 |
| 2 | [`ferramentas/plantas.py`](ferramentas/plantas.py) | valida as regras (medidas, janelas, lote, sol) e calcula as áreas | 3, 4, 5, 9 |
| 3 | [`ebook/plantas/dados/`](ebook/plantas/dados) e [`ebook/plantas/PLANTAS.md`](ebook/plantas/PLANTAS.md) | os números de cada casa (gerados: `plantas.py exportar` e `fichas`) | 5, 10, 13 |
| 3b | [`ferramentas/conferir-rascunho.py`](ferramentas/conferir-rascunho.py) | antes de dizer "pronto para aplicar": roda num rascunho de `ebook/plantas/rascunhos/` (ou numa planta oficial, por ID) o validador de [`ferramentas/plantas.py`](ferramentas/plantas.py) e as conferências do 3D de [`ferramentas/planta3d.py`](ferramentas/planta3d.py) que o `checar.py` usa (porta em móvel fixo, móvel na parede, móvel sobre móvel, móvel alto na janela, janela sobre porta, cadeiras, guarda-roupa sem frente, quarto aberto) | só lê: imprime cada lista e sai com 1 se houver erro |
| 3c | [`pedidos/anexos/rascunhos-prontos/`](pedidos/anexos/rascunhos-prontos) | cópia salva do rascunho que o fluxo `planta` deu como "pronto para aplicar" (a pasta de rascunhos o git ignora); hoje: [`pedidos/anexos/rascunhos-prontos/C01V.py`](pedidos/anexos/rascunhos-prontos/C01V.py), a parede cheia da varanda da C01 na divisa | aplicar em 1 (outro passo) |

## 2. O e-book

| Ordem | Arquivo | O que faz | Alimenta |
|---|---|---|---|
| 4 | [`ebook/fichas/textos.py`](ebook/fichas/textos.py) | o texto de cada casa | 5 |
| 5 | [`ebook/gerador/livro.py`](ebook/gerador/livro.py) | monta o e-book em HTML, com [`ebook/gerador/paginas.py`](ebook/gerador/paginas.py) (textos fixos) e [`ebook/config.json`](ebook/config.json); no mesmo comando, [`ebook/gerador/bonus.py`](ebook/gerador/bonus.py) monta o PDF dos bônus (`bonus.pdf`) a partir de `pedidos/anexos/bonus-*.md`; com `--previa <pasta> --duas-partes`, a prévia do e-book em duas partes (cada casa, depois casas em geral; só prévia); com `--placa` (só prévia), a identidade da Placa: [`ebook/gerador/placa.css`](ebook/gerador/placa.css) por cima do `livro.css` e as falas do Lote em `PLACAS` do `paginas.py` | 6, 7 |
| 6 | [`ebook/gerador/pdf.cjs`](ebook/gerador/pdf.cjs) | transforma o HTML em PDF e confere página estourada | [`ebook/saida/`](ebook/saida) (e-book e 5 plantas grátis) |
| 7 | [`ebook/vendas/calculadora-lote.html`](ebook/vendas/calculadora-lote.html) | a calculadora do lote (do dono, que atende o WhatsApp); a lista de casas é reescrita pelo `livro.py` | funil no WhatsApp |

## 3. O 3D e as imagens

| Ordem | Arquivo | O que faz | Alimenta |
|---|---|---|---|
| 9 | [`ferramentas/planta3d.py`](ferramentas/planta3d.py) | converte cada planta num módulo do motor 3D | [`video/src/plantas/`](video/src/plantas) |
| 10 | [`video/src/casa3d.js`](video/src/casa3d.js) | o motor: blueprint, paredes subindo, casa mobiliada | 11, 12 |
| 11 | [`video/render-planta.cjs`](video/render-planta.cjs) (página [`video/src/casa.html`](video/src/casa.html)) | imagens e animação de cada casa | 12, `video/broll/clipes/` |
| 12 | [`ferramentas/imagens3d.py`](ferramentas/imagens3d.py) | recorta a imagem 3D de cada casa para o e-book | [`ebook/visual/3d/`](ebook/visual/3d) → 5 |
| 13 | [`ferramentas/imagens2d.py`](ferramentas/imagens2d.py) | planta, blueprint, vista da rua e lote em 2D, para posts | `animacoes-3d/plantas-2d/` → 15 |
| 13b | [`ferramentas/antes-depois.py`](ferramentas/antes-depois.py) | antes e depois de uma planta (oficial ou rascunho) no desenho do e-book, com círculo no que mudou, legenda e "o que NÃO muda", para o dono ver o conserto | `ebook/plantas/rascunhos/demo-*.png` Com `--dividir`, sai em duas imagens (plantas; pontos de perto) que cabem no WhatsApp. |
| 13c | [`ferramentas/pdf-leve.py`](ferramentas/pdf-leve.py) | PDF leve de emergência: copia um PDF reduzindo só as fotos e as imagens 3D (texto e plantas ficam iguais); nunca grava em cima do original | o arquivo de destino que você indicar (teste de 24/11: 4,9 MB → 3,0 MB, 17 páginas) |
| 13d | [`ebook/visual/identidade/fonte/amostras.py`](ebook/visual/identidade/fonte/amostras.py) e [`render.cjs`](ebook/visual/identidade/fonte/render.cjs) | amostras das 3 direções de identidade (D50): monta `direcao-N.html` e renderiza capa e página da C01 em PNG (`node render.cjs <pasta-html> <pasta-png> 2`) | [`ebook/visual/identidade/`](ebook/visual/identidade) → o dono escolhe; o reset aplica no `livro.css` |
| 13d | [`ferramentas/plano.py`](ferramentas/plano.py) | lê o `pedidos/PLANO.md` do `planejador`: `agora` (o que pode começar já), `destrava` (decisões do dono pela quantidade de passos que travam), `caminho <passo>`, `feito`, `respondido`, `subir` (sobe o próximo passo livre para "Agora"), `conferir` (o `checar.py` roda) | muda só o `pedidos/PLANO.md` (marca feito ou respondido) |
| 14 | [`ferramentas/recortes.py`](ferramentas/recortes.py) e [`ferramentas/mockups.py`](ferramentas/mockups.py) | recortes 9:16 e 1:1 das fotos; e-book no celular e folheando | [`ebook/visual/`](ebook/visual) |
| 15 | [`instagram/posts/gerar-imagens.cjs`](instagram/posts/gerar-imagens.cjs) | as telas dos carrosséis | `instagram/posts/imagens/` |

## 4. O vídeo

| Ordem | Arquivo | O que faz | Alimenta |
|---|---|---|---|
| 16 | [`video/render-passeio.cjs`](video/render-passeio.cjs) ([`video/src/passeio.html`](video/src/passeio.html)), [`video/render-rua.cjs`](video/render-rua.cjs) ([`video/src/rua.html`](video/src/rua.html)) e [`video/scan.py`](video/scan.py) | passeio por dentro, vista da rua e o "escaneamento" | `video/broll/clipes/` |
| 17 | [`video/montar.py`](video/montar.py) | monta o vídeo a partir de um roteiro em [`video/roteiros/`](video/roteiros): cenas, texto, aviso, compressão | [`video/saida/`](video/saida) |
| 18 | [`video/musica/gerar_trilha.py`](video/musica/gerar_trilha.py) | a trilha nossa de 128 BPM | 17, 19 |
| 19 | [`video/principal-e07/montar_locucao.py`](video/principal-e07/montar_locucao.py), [`video/principal-e07/montar_e07.cjs`](video/principal-e07/montar_e07.cjs) e [`video/principal-e07/render_blueprint.cjs`](video/principal-e07/render_blueprint.cjs) | o anúncio da E07 com a voz do dono e o pacote da MinoAI Frontier | `video/saida/principal-e07/`, [`video/principal-e07/kit-minoai/`](video/principal-e07/kit-minoai) |

## 5. A conferência e a organização

| Arquivo | O que faz | Liga |
|---|---|---|
| [`ferramentas/checar.py`](ferramentas/checar.py) | roda tudo de uma vez e falha se algo quebrar | 2, 3, 5, 9, 21, 22, 23 |
| [`ferramentas/atualizar-painel.py`](ferramentas/atualizar-painel.py) (21) | conta casas, 3D, fotos, PDF e vídeos e escreve o [`PAINEL.md`](PAINEL.md) | dados, saídas |
| [`ferramentas/resumos.py`](ferramentas/resumos.py) (22) | gera o [`INDICE.md`](INDICE.md) e o `RESUMO.md` de cada pasta | todos os documentos |
| [`instagram/posts/anuncio-27-11/fonte/render.cjs`](instagram/posts/anuncio-27-11/fonte/render.cjs) (26/11) | gera as 6 telas e o reel do anúncio de 27/11 (Playwright e ffmpeg) e confere bordas e encostos | `carrossel.html`, `reel.html`, imagens 3D de `ebook/visual/3d/` |
| [`ferramentas/pacote-site.py`](ferramentas/pacote-site.py) (26/11) | monta na área de trabalho a pasta da página das casas para o Netlify Drop e avisa de espaço reservado | `ebook/vendas/vitrine-casas.html`, `vitrine-img/`, `vitrine-arquivos/` |
| [`ferramentas/juntar-tudo.py`](ferramentas/juntar-tudo.py) (26/11) | junta todo `.md` do projeto e as memórias e skills do Claude no `TUDO.md` (só no computador, fora do git), para o dono ler no Obsidian | todos os documentos |
| [`ferramentas/conversas.py`](ferramentas/conversas.py) | busca, só leitura, nas falas do dono nas conversas do Claude Code deste projeto, com máscara de dados (`buscar`, `testar`; o teste roda no `checar.py`) | `~/.claude/projects/<este projeto>/` (fora do repositório) |
| [`pedidos/anexos/conversas-para-o-autor.py`](pedidos/anexos/conversas-para-o-autor.py) | anexo, não roda no sistema: cópia limpa da busca nas conversas, para o e-mail ao autor do cass (ficha `2237`) | nada |
| [`ferramentas/salvar.py`](ferramentas/salvar.py) | salva e envia só com o `checar.py` verde (commit com atribuição, push na main e na branch) | git |
| [`ferramentas/fluxo.py`](ferramentas/fluxo.py) | fluxos fixos (26/11): conferências por programa de texto e página (`texto`, `pagina`: frases vetadas, promessas, números contra o `PLANTAS.md`), passe com forma fixa (`passe`), júri que recusa rodada incompleta (`juri`), registro do gasto e colheita de lições sozinha (`registrar`, via [`ferramentas/pedido.py`](ferramentas/pedido.py)), prova de entrada que endurece (`prova-estado`, `prova-nota`); `testar` roda no `checar.py`, junto com [`ferramentas/fluxos-ensaio.cjs`](ferramentas/fluxos-ensaio.cjs) (cada fluxo do começo ao fim com agentes de mentira, sem gasto) | [`.claude/workflows/`](.claude/workflows) ([`texto-publico`](.claude/workflows/texto-publico.js), [`pagina-ebook`](.claude/workflows/pagina-ebook.js), [`planta`](.claude/workflows/planta.js), [`decisao`](.claude/workflows/decisao.js), [`prova-de-entrada`](.claude/workflows/prova-de-entrada.js)) → [`pedidos/fluxos/RODADAS.md`](pedidos/fluxos/RODADAS.md), `contexto/<papel>.md`, `pedidos/provas/` |
| [`ferramentas/placar.py`](ferramentas/placar.py) | placar do veto: soma as tabelas de veto das fichas de 23/11 em diante, as provas e as lições; `--conferir` no `checar.py` | [`contexto/PLACAR.md`](contexto/PLACAR.md) |
| [`ferramentas/pesquisa.py`](ferramentas/pesquisa.py) | caderno de pesquisa compartilhado: `buscar` antes da web, `nova` para registrar com fonte, `conferir` no `checar.py` | [`pesquisas/`](pesquisas) |
| [`ferramentas/pedido.py`](ferramentas/pedido.py) (23) e [`ferramentas/guardar-pedido.py`](ferramentas/guardar-pedido.py) | guardam cada prompt do dono e cuidam das fichas e da [`pedidos/FILA.md`](pedidos/FILA.md); o `licao` e o `fechar` gravam a lição no "Lições" do `contexto/<papel>.md` e no registro `pedidos/LICOES.md`; o `auditar` lista as fichas fechadas que nenhuma auditoria leu (conta ficha por ficha em [`pedidos/AUDITORIAS.md`](pedidos/AUDITORIAS.md)) e o `fechar` e o `conferir` avisam "HORA DA AUDITORIA" com 3 ou mais | [`pedidos/`](pedidos), [`CONTEXTO-HISTORICO.md`](CONTEXTO-HISTORICO.md) |
| [`ferramentas/prompts.py`](ferramentas/prompts.py) | junta os prompts do dono das fichas em [`pedidos/historico/PROMPTS.md`](pedidos/historico/PROMPTS.md), palavra por palavra e com o assunto entre colchetes (`juntar`, `testar`); só acrescenta (dono, 26/11: "Every prompt of mine is to be analyzed and the information stored categorically") |
| [`pesquisas/instagram-ia/prototipo/reel_pixel.py`](pesquisas/instagram-ia/prototipo/reel_pixel.py) | protótipo do projeto do Instagram de IA (25/11): desenha um reel vertical de 3 s em pixel art com Pillow e junta com ffmpeg, grátis e offline | só prova de viabilidade; não alimenta o e-book |
| [`pesquisas/instagram-ia/prototipo/teste2/reel2.py`](pesquisas/instagram-ia/prototipo/teste2/reel2.py) | protótipo 2 do Instagram de IA (26/11): duelo da pizza em lousa e giz, conta conferida no código e som gerado pela própria conta (numpy + ffmpeg) | só teste; não alimenta o e-book |

## 6. As pessoas e as regras em volta

- **Regras de toda conversa:** [`CLAUDE.md`](CLAUDE.md) → [`CONTEXTO.md`](CONTEXTO.md), [`contexto/QUADRO.md`](contexto/QUADRO.md) e [`INDICE.md`](INDICE.md).
- **Pedidos do dono:** [`pedidos/LEIA-ME.md`](pedidos/LEIA-ME.md); o que liga um pedido ao outro: [`contexto/dono/IDEIAS-GERAIS.md`](contexto/dono/IDEIAS-GERAIS.md).
- **Quem decide e quem faz:** [`CONSELHO.md`](CONSELHO.md) e os agentes em [`.claude/agents/`](.claude/agents), cada um com o seu [`contexto/`](contexto/RESUMO.md). O que cada agente usa: [`ECOSSISTEMA.md`](ECOSSISTEMA.md).
- **Quem usa cada programa:** o Arquiteto (1 a 3, 9), o Redator (4, 7), o Designer (12 a 15), o Editor de vídeo e a MinoAI Frontier (16 a 19).
