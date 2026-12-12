# Kit do CurseForge: Create: Lantern Skies

Tudo que o formulário do projeto pede, pronto para copiar. O passo a passo de envio (projetos de mod primeiro,
IDs, CurseForge App) está em `PUBLICAR.md`; este arquivo é só o conteúdo.

## Arquivos deste kit

| Arquivo | Para que serve |
|---|---|
| `logo-1024.png` | Logo do projeto (quadrada, 1024×1024). Use esta no campo "Logo". |
| `logo-512.png` | Mesma logo em 512×512, se o formulário recusar o tamanho maior. |
| `logo-1024.pcraft`, `logo-512.pcraft` | Documentos do PhotoCraft com as 8 camadas da logo (céu, estrelas, engrenagem, halo, lanterna, vidro, barras, mar). |
| `summary.txt` | Resumo curto (160 de 200 caracteres). |
| `description.html` | Descrição pronta para colar no editor, no modo código-fonte (HTML). |
| `description.md` | A mesma descrição em Markdown, se preferir colar no editor visual. |
| `changelog-1.0.0.md` | Texto do changelog do arquivo 1.0.0. |
| `screenshots/01-main-menu.png` | Imagem da galeria (1600×900): captura real do menu do pack, tirada no jogo. |

## Campos do projeto

- **Tipo:** Modpacks. **Jogo:** Minecraft.
- **Nome:** `Create Lantern Skies` (**sem os dois-pontos**: o CurseForge exige nome válido como nome de pasta, sem símbolos especiais; o título com `:` continua no jogo e na descrição). **Slug:** `create-lantern-skies`.
- **Resumo (Summary):** o conteúdo de `summary.txt`.
- **Descrição:** `description.html`. O editor do CurseForge só aceita imagens hospedadas por ele, então a
  descrição não leva imagens; as telas vão na galeria.
- **Categorias** (confira os nomes exatos na lista do formulário e use as que o limite permitir, nesta ordem):
  Tech, Magic, Quests, Sci-Fi, Adventure and RPG, Exploration, Extra Large.
- **Licença:** **MIT** (escolhida por você). Vale para o que é do pack: manifest, configs e livro de quests. Os mods
  continuam com as licenças dos autores. O projeto do Core é à parte: o jar dele declara "All Rights Reserved" (veja
  `PUBLICAR.md`); se quiser MIT nele também, troque a linha `license=` antes de enviar.
- **Links** (Issues, Source, Website, Discord): só você tem esses endereços; deixe em branco se não houver.
- **Galeria:** `screenshots/01-main-menu.png` como capa. **Só há esta captura**; vale adicionar 3 ou 4 capturas
  de jogo (livro de quests, um foguete, uma estação de trens, o seletor de anéis). Posso tirar essas capturas
  na instância de teste se você quiser.

## Arquivo do modpack (aba "Files")

- **Arquivo:** o zip exportado pelo CurseForge App (veja `PUBLICAR.md`, passo 4).
- **Nome de exibição:** `Create Lantern Skies 1.0.0`.
- **Tipo de lançamento:** sugiro **Beta** nesta primeira versão: três mods grandes são beta (Steam 'n' Rails,
  Railways Navigator, Planetary Expansion) e a cadeia bomba → propulsor do foguete e as ferramentas dos metais
  novos ainda não foram testadas em jogo. Dá para subir para Release depois de jogar.
- **Versão do jogo e loader:** Minecraft 1.21.1 e NeoForge (o app preenche pelo manifest).
- **Changelog:** `changelog-1.0.0.md`.

## O que ainda depende de você

1. Publicar os dois projetos de mod (fork do Tinkers e Lantern Skies Core) e preencher `pack/own-projects.json`;
   sem isso o zip final (sem `-TESTE`) não é gerado.
2. Passar o zip pelo CurseForge App e exportar de novo.
3. Escolher a licença e preencher os links do projeto.
4. Revisar a descrição do Core (`publish/core-description.md`) e a do fork, que também precisam de logo própria no
   CurseForge. Posso gerar essas duas logos no PhotoCraft, no mesmo estilo.
