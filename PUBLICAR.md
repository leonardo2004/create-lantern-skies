# Como publicar o Create: Lantern Skies no CurseForge

## Antes de enviar qualquer coisa

**Teste o jogo primeiro.** Os arquivos compilam e passam nas verificações automáticas, mas o pack montado ainda
não foi testado em jogo. A lista do que conferir está no fim deste arquivo.

## Por que são três projetos

O CurseForge não aceita modpack com mod que não esteja hospedado nele (nem na lista de externos aprovados).
Nossos dois jars precisam virar projetos de **mod** antes do modpack. Os outros 174 mods entram pelo manifest.

## 1. Fork do Tinkers (projeto de mod)

- Em https://authors.curseforge.com crie um projeto de Minecraft, tipo Mod.
- Nome sugerido: `Modern Foundry - Lantern Skies Fork` (deixa claro que não é o oficial).
- Licença: **MIT**. Descrição: `publish/tinkers-fork-description.md`.
- Arquivo: `dist/mods/TinkersConstruct-Unofficial-Port-1.21.1-1.6.3-NeoForge.jar`
  (1.21.1, NeoForge, Java 21, cliente e servidor).

**Risco:** a regra para forks é creditar e linkar o original e a licença permitir o fork. A descrição faz isso,
mas quem decide é a moderação, e não há como garantir a aprovação. Se pedirem esclarecimento, explique que é um
fork MIT com três correções. A licença e os créditos estão dentro do jar.

## 2. Lantern Skies Core (projeto de mod)

- Descrição: `publish/core-description.md`. Arquivo: `dist/mods/lantern-skies-core-2.1.0.jar`.
- Dependências obrigatórias: **Create: Lanterns** e o **seu fork do Tinkers**.
- Licença: o jar declara "All Rights Reserved", com o addon de leveling embutido em MIT. Se quiser outra licença
  para a sua parte, troque a linha `license=` em `core/src/main/resources/META-INF/neoforge.mods.toml` e
  compile de novo (`python3 core/build.py`) **antes** de enviar.

## 3. Anote os IDs

Espere os dois arquivos serem **aprovados**. Para cada um:

- **Project ID:** na página do projeto, no quadro "About Project".
- **File ID:** o número no fim do endereço da página do arquivo (`.../files/1234567`).
- **sha1:** `sha1sum dist/mods/*.jar`, sobre o mesmo jar que você enviou.

Preencha `pack/own-projects.json` (`tinkers` e `core`) e rode:

    python3 tools/export_cf.py

O zip certo é `dist/Create-Lantern-Skies-1.0.0-CurseForge.zip`, **sem** `-TESTE` no nome. O `-TESTE` leva os
dois jars dentro de `overrides/mods` e serve só para importar e testar.

Se recompilar um dos jars depois de enviar, envie o novo e atualize `fileID` e `sha1`. O script avisa quando o
jar mudou.

## 4. Passe pelo CurseForge App

A política de moderação pede que o modpack seja **criado pelo CurseForge App**, sem editar o manifest que ele
gera. Então:

1. Instale o app (há versão Linux em https://www.curseforge.com/download/app; o suporte oficial é para Ubuntu, e
   no Arch/CachyOS existe o pacote `curseforge-appimage` no AUR, que é mantido pela comunidade).
2. Importe o zip do passo 3 como um perfil.
3. Abra o perfil uma vez para ver se ele inicia.
4. Exporte o perfil ("Export Profile"; o suporte também chama de "Share Profile"). Marque só `config`,
   `defaultconfigs` e `options.txt`. **Não** marque `saves`, `logs`, `screenshots` nem outras pastas pessoais.
   Se tiver aberto o jogo no app, confira o que há dentro de `config` antes de enviar.
5. No zip exportado, confira: o `manifest.json` lista **176** arquivos (174 + os dois seus) e não existe `overrides/mods`.
6. Não edite o `manifest.json`.

## 5. Projeto do modpack

- Tipo Modpack. Ícone: `art/out/icon-512.png`. Descrição: `publish/modpack-description.md`.
- Envie o zip **exportado pelo app**.

## Se for atualizar o seu servidor

O client novo não deve entrar num servidor antigo. Faça backup do mundo e, no servidor:

- troque o `caminhos-integracao` e o jar atual do Tinkers (e o `Hilt` separado, se houver) pelos **dois** jars de
  `dist/mods`;
- adicione o Torchmaster e os mods sociais (todos em `thirdparty/`; o Chat Heads e o Ping Wheel são opcionais no
  servidor, o resto precisa estar nos dois lados) e remova o Noisium;
- para o Simple Voice Chat, abra a porta **UDP 24454** no servidor (e no roteador/firewall);
- copie `pack/overrides/config/ftbquests` para `config/ftbquests`. O livro de quests vem do servidor, e o
  progresso se mantém porque as quests antigas têm os mesmos IDs, tarefas, recompensas e requisitos.

## Conferir em jogo

- [ ] O menu abre; o título, o céu e a troca de anéis funcionam.
- [ ] Livro de quests: faixas dos capítulos, forma de lanterna, cores, links e a Crossroads. Os capítulos novos
      (Planetary Expansion, Create: Nuclear, Create: Deep Seas) e o tutorial do foguete no capítulo Cosmos foram
      conferidos só no desenho do livro e nos itens/dimensões do jar; nenhum foi percorrido em jogo.
- [ ] Foguete: **ninguém montou e voou um foguete em jogo ainda**. Os passos do tutorial (receitas, combustível de lava,
      bomba, controlador de velocidade) vêm das receitas e dos textos dos mods. Monte um e corrija a quest se algo divergir.
- [ ] As 3 correções **neste** jar: mesas dropando os itens, Polymorph na Crafting Station e clique de mão vazia
      com peitoral do Tinkers. Você validou as três no fork 4.1.8; neste port elas ainda não foram testadas.
- [ ] Leveling: ferramentas novas e antigas já vêm com Improvable sem gastar slot; ganhar XP, subir de nível
      (slot + atributo), ver o progresso ao segurar Alt.
- [ ] Mega Torch: receita e funcionamento.
- [ ] Memória: com os mundos novos o pack **passa da meta de 4 GB**. Medido em 01/12/2026 com 3072 MB alocados:
      heap de 2,3 GB no menu e até 2,8 GB nos mundos de Amber; processo com ~3,2 GB de RAM mais ~1,5 GB em swap
      (~4,7 GB, com a máquina apertada). A descrição diz "pelo menos 4 GB": **meça com 4096 e 5120 MB** e ajuste.
- [ ] Planetary Expansion (beta, escrito com ajuda de IA, GPL-3.0): ID 1801706, arquivo 9825037. Create: Nuclear 2.0.2
      (ID 989797, arquivo 9750470) e Create: Deep Seas 3.4.8 (ID 1533137, arquivo 9601142) são dependências obrigatórias dele.
      O `mods.toml` do Nuclear e do Deep Seas diz "All Rights Reserved" (o Modrinth mostra LGPL para o Nuclear): se um autor
      desligar a distribuição por terceiros, o pack deixa de poder listá-lo.
- [ ] Mods adicionados em 02/12/2026 (todos testados só até o menu e um mundo novo): TFMG 1.2.0 (693815/7430073), Steam 'n' Rails Neoforge 0.3.0-beta.2 (1414670/8522154, porte não oficial), Railways Navigator 0.10.1-beta (935929/9870420) + DragonLib, Create: Radars 5.1.3 (1152836/9785701) + Create Big Cannons 5.11.7 (646668/8303106) + Ritchie's Projectile Library, Propulsion: Simulated 2.1 (1522736/9949658), Aeroworks 1.5.0 (1522473/8743051; código MIT, assets All Rights Reserved), Aeronautics Camera Sync 1.4.0, Create: New Age 1.2.0 (905861/8215216, ESL embutido), Create: Estrogen + Estrogen + Cynosure, Create: Food 3.1.0. Já estavam no pack: Crafts & Additions, Enchantment Industry, Copycats+, Design n' Decor.
- [ ] Materiais do Tinkers (`core/dados.py`): titânio, liga de titânio, ferro fundido, níquel, thaumium, biosteel, energite, prometheum, mithril, duratium, nethersteel, pyrium, metal do vazio e adamant, só no Part Builder (sem forma fundida). No jogo o log mostra stats e traits carregados para todos; **nenhuma peça foi forjada em jogo** (não achei o componente de item para dar a peça por comando). Teste uma de cada nível (ferro fundido, mithril, adamant) e ajuste os números em `dados.py` se algo estiver forte ou fraco.
- [ ] NÃO entraram: **Create Avionics** (exige CC: Tweaked 1.115, e o CurseForge só tem a 1.113.1) e **um mod de MCP** (o único que achei, MCPFabric, é Fabric). O `testdriver` do repositório faz esse papel e não vai no pack.
- [ ] O Estrogen registra uma categoria de receitas no JEI que falha (erro dele, o JEI segue funcionando). Os trilhos do Steam 'n' Rails para mods ausentes geram erros de loot table inofensivos no log.
- [ ] Combustível do foguete: o sangue de blaze vale 1,5 (querosene 1,4; lava 1,0) por um mixin do core (`CosmosFuelMixin`, em arquivo de mixins não obrigatório). A tag `rocket_fuel` também aceita c:fuel, biodiesel, etanol e petróleo bruto. No Propulsion, o sangue de blaze está em `thruster_fuels` (1,15 de empuxo, 0,8 de consumo; ainda não testado em jogo).
- [ ] Deep Seas mostra aviso de fotossensibilidade e a escolha do modelo de pressão na primeira vez (padrão: HYBRID).
      O pack não pré-marca essas telas de propósito.

## Mexer no pack depois

- Arte: `art/build.py` (usa Pillow e `photocraft-cli`; os arquivos editáveis ficam em `art/pcraft/`). O script
  **regera** os `.pcraft`: se editar um à mão no PhotoCraft, salve com outro nome.
- Quests: textos em `quests/en/`, estrutura em `quests/conteudo_*.py`. Depois rode `python3 quests/gerar.py`,
  `python3 tools/check_en.py` e `python3 tools/check_progress.py`.
- Mods: `tools/pack.py` e `pack/extra-mods.json`.


## Título do menu (aviso de direitos)

O título do menu é um render do **Minecraft Title Generator** (mctitlegenerator.com, de Ewan Howell), guardado em
`art/source/title-generator.png`. A licença do gerador diz que os títulos feitos nele são de quem os faz, sem precisar
de crédito (o pack credita mesmo assim), mas que as fontes são recriações de fontes da Mojang e que o uso em projetos
**não comerciais** de Minecraft é "geralmente ok, sem garantia". Não use o título em algo pago ou com fins comerciais
sem checar as Diretrizes de Uso da Mojang. O código do site é "all rights reserved": não foi copiado nem hospedado.



## Correções pós-log do servidor (2026-12-02)
- `config/spark/config.json`: `backgroundProfiler=false`. Com ele ligado, a thread não-daemon do spark segurava o JVM depois do desligamento; o watchdog matava o processo após 60 s e gerava o crash "single server tick took 60 s".
- `config/sable-common.toml`: `disable_udp_pipeline=true`. Em Docker/NAT os pacotes UDP do Sable chegavam truncados (~4000 erros por sessão). Sub-levels passam a trafegar por TCP. Com 24454/UDP aberto para o voice chat, isso não muda nada para o voice chat.
- `NoSuchFieldError soulElytraCooldown` (4105x): servidor com Deeper and Darker antigo; o 1.4.1 do pack tem o campo.

- **PatPat removido (2026-12-02):** o `KeybindingMixin` do PatPat cancelava o clique de usar (Shift + botão direito, mão vazia, olhando um ser vivo) antes do evento `EntityInteract` do Carry On, que usa o mesmo gesto (tecla do Carry On sem atalho = Shift). Sem PatPat o Carry On pega mobs normalmente. Manifesto: 172 mods.

- **Nome do projeto no CurseForge (2026-12-02):** o formulário recusa dois-pontos ("must be a valid supported folder name"). O modpack usa `Create Lantern Skies` (sem `:`) no projeto e no `manifest.json`; o título com `:` fica só no jogo e na descrição. Licença do modpack: MIT (escolha do usuário).
- **`pack/overrides` é recriado do zero** por `tools/overrides.py` (rodado pelo `export_cf.py`): edições manuais ali se perdem. Ajustes do pack ficam em `tweaks()` desse arquivo (spark sem profiler em segundo plano, Sable sem UDP) e em `pack/extra-config/` (configs escritas à mão, como a do CraftPresence).

## Discord Rich Presence (CraftPresence 2.7.1 + UniLib, 2026-12-02)

- Testado em jogo contra um Discord falso (soquete IPC local): a presença muda no menu, Overworld, Nether, Lua, Oa e Marte, com texto próprio ("Walking on the Moon", "Visiting Oa"...). **Não** testado com o app Discord real.
- A config fica em `pack/extra-config/craftpresence.json` e usa o aplicativo padrão do mod (clientId `450485984333660181`, ícones públicos `create`, `overworld`, `the_nether`, `the_end`). Planetas e mundos de Lanterna usam o ícone `create`. Ícones de terceiros (`allowEndpointIcons`) ficam desligados.
- As chaves de dimensão aparecem em 3 formas (`rocketnautics:moon`, `moon`, `Moon`) porque a versão 2.7.1 procura o nome formatado.
- **Para ter marca própria** (opcional): crie um aplicativo em discord.com/developers, nome "Create: Lantern Skies", suba `publish/curseforge/logo-1024.png` em Rich Presence > Art Assets com o nome `lantern_skies`, copie o Application ID para `generalSettings.clientId` e troque `create` por `lantern_skies` na config. Depois rode `python3 tools/export_cf.py`.
