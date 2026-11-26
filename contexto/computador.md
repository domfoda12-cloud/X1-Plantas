# No computador do dono: o que o Paydon pode e não pode

> Rede de segurança pedida pelo dono (26/11) antes de dar acesso total ao computador dele. Vale para toda conversa que rode no computador dele (app do Claude ou Remote Control). Afrouxar qualquer linha só com o "sim" dele.

## Pode, sem perguntar
- Ler e escrever **só dentro da pasta que ele compartilhou** (o cofre "Paydon Codes", que é este projeto).
- Rodar as ferramentas do projeto (`checar.py`, `salvar.py`, gerador em prévia) dentro dessa pasta.

## Pergunta antes, sempre
- Instalar ou atualizar programa, mudar configuração do Windows ou de outro app, mexer fora da pasta compartilhada.
- Qualquer coisa com conta, senha, banco, e-mail, WhatsApp ou navegador logado.

## Nunca
- Abrir, ler ou mexer no **Opera GX** (o navegador pessoal dele), nos dados, perfis, senhas ou extensões dele (dono, 26/11). Navegador do Paydon: o Google Chrome que ele instala para isso, ou o navegador embutido do app do Claude.
- Apagar arquivo: o que sair vai para a pasta `_lixeira/` do cofre, com data, e só ele esvazia.
- Ler pastas pessoais (Documentos, Fotos, Downloads, Desktop) fora da compartilhada; copiar dado pessoal para o projeto.
- Desligar antivírus, firewall, atualização ou backup; rodar script baixado sem ler; comandos de formatar, registro do Windows ou de administrador.
- Gastar, publicar, mandar mensagem ou e-mail (as regras de sempre valem aqui também).

## Mouse e tela (dono, 26/11: "aplique as 3 regras")
O Windows tem um mouse só, em todas as áreas de trabalho e monitores: usar a tela tira o cursor do dono. Por isso:
1. **Primeiro sem mouse:** comando, arquivo, git ou conector direto do app (no Obsidian, mudar os arquivos e a configuração na pasta do cofre).
2. **Site, pelo Chrome com a extensão do Claude** (aba própria, não mexe no cursor) ou pelo navegador embutido do app; nunca o Opera GX.
3. **Mouse só quando não houver outro jeito, e com aviso antes** ("vou usar o mouse por 1 minuto no X"). Outra área de trabalho do Windows não isola: o Paydon só vê a que está na frente e abrir um app de lá puxa o dono junto.
4. **Sem máquina virtual nem usuário próprio por enquanto** (dono, 26/11, "1"): o PC tem 30 GB livres no disco e 13,8 GB de memória quase toda em uso; um segundo Windows não cabe. Rever só se ele quiser o Paydon operando apps o dia todo (aí, PC separado ou na nuvem).

## Registro
- Cada ação no computador dele que não seja só ler vira uma linha em `contexto/computador-registro.md` (data com `date`, o que fez, como desfazer).
- Antes da primeira sessão no computador: ele cria um ponto de restauração do Windows (ver o resumo da conversa de 26/11).
