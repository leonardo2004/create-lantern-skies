"""Builds the dedicated-server pack: mods (client-only ones left out), config, defaultconfigs and a short README.
Run after tools/export_cf.py (it needs pack/overrides). Output: dist/Create-Lantern-Skies-1.0.0-Server.zip"""
import sys, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pack

VERSION = "1.0.7"
OUT = pack.ROOT / f"dist/Create-Lantern-Skies-{VERSION}-Server.zip"

# jar name prefixes of mods that only do something on the client (checked against a real dedicated server start)
CLIENT_ONLY = (
    "sodium-", "sodium-extra", "reeses-sodium", "iris-", "ImmediatelyFast", "BadOptimizations", "entityculling",
    "moreculling", "dynamic-fps", "zume-", "xaerominimap", "xaeroworldmap", "MouseTweaks", "Controlling",
    "ToastControl", "Searchables", "showthelyrics", "CraftPresence", "UniLib", "athena-", "fusion-",
    "BetterAdvancements", "particle_core", "cloth-config", "bbe-", "gpumemleakfix-", "soundsbegone-",
    # Cupboard only serves GPU Memory Leak Fix and Memory Settings (client RAM warning); neither has networking,
    # and both are All Rights Reserved, so they stay out of the server pack
    "cupboard-", "memorysettings-",
)
# config files that belong to those mods
CLIENT_CONFIG = ("sodium", "iris", "immediatelyfast", "bad_optimizations", "badoptimizations", "entityculling",
                 "moreculling", "dynamic_fps", "zume", "xaero", "mousetweaks", "controlling", "toastcontrol",
                 "searchables", "showthelyrics", "craftpresence", "unilib", "athena", "fusion", "betteradvancements",
                 "particle_core", "cloth", "fzzy_config", "cupboard", "memorysettings")

README = """PACOTE DO SERVIDOR - Create Lantern Skies %s - Minecraft 1.21.1 / NeoForge 21.1.267 / Java 21

Contem: mods/ (so os mods que o servidor usa), config/ (com as quests) e defaultconfigs/.
Nao contem: o NeoForge, o mundo, nem a EULA aceita.

BAIXE ESTES 5 MODS E COLOQUE EM mods/ (a licenca nao permite incluir aqui; sem eles os jogadores nao entram)
- netherportalfix-neoforge-1.21.1-21.1.1.jar      https://www.curseforge.com/minecraft/mc-mods/netherportalfix
- sophisticatedcore-1.21.1-1.5.43.2504.jar        https://www.curseforge.com/minecraft/mc-mods/sophisticated-core
- sophisticatedbackpacks-1.21.1-3.26.23.2263.jar  https://www.curseforge.com/minecraft/mc-mods/sophisticated-backpacks
- sophisticatedstorage-1.21.1-1.6.22.2244.jar     https://www.curseforge.com/minecraft/mc-mods/sophisticated-storage
- cookingforblockheads-neoforge-1.21.1-21.1.25.jar https://www.curseforge.com/minecraft/mc-mods/cooking-for-blockheads
Os mesmos arquivos ficam na pasta mods/ de quem instalou o modpack.

PASSO A PASSO
1. No painel, escolha NeoForge 21.1.267, Minecraft 1.21.1, Java 21. Pare o servidor.
2. Se o servidor for novo, apague mods/, config/ e defaultconfigs/ que ja existirem (copie antes o que quiser guardar).
   Se for um mundo existente, mantenha o mundo e troque so essas tres pastas.
3. Envie este .zip para a pasta principal e extraia ali. mods/, config/ e defaultconfigs/ ficam na raiz.
4. Aceite a EULA depois de ler (eula.txt).
5. server.properties:
      allow-flight=true      (aneis, jetpack e naves)
      online-mode=true
      white-list=true
      view-distance=6
      simulation-distance=5
6. Memoria: comece com 4 GB ou mais (ponto de partida, nao medido).
7. Portas: TCP 25565 e UDP 24454 (Simple Voice Chat).

OBSERVACOES
- config/sable-common.toml ja usa disable_udp_pipeline = true (evita erros de pacote UDP atras de Docker/NAT).
- config/spark/config.json desliga o profiler em segundo plano (senao o servidor demora a fechar).
- Jogadores usam o modpack Create Lantern Skies do CurseForge, na mesma versao.
- Mundo novo: chunks gerados antes de uma atualizacao nao ganham os minerios novos dos mods adicionados depois.
""" % VERSION


# CurseForge refuses to host these inside a server pack: whoever runs the server downloads them
NOT_REDISTRIBUTABLE = ("netherportalfix-", "sophisticatedbackpacks-", "sophisticatedcore-", "sophisticatedstorage-",
                       "cookingforblockheads-")


def keep_jar(name):
    return not name.startswith(CLIENT_ONLY + NOT_REDISTRIBUTABLE)


def keep_config(rel):
    base = Path(rel).name.lower()
    if "-client" in base or base.startswith(CLIENT_CONFIG):
        return False
    return not (rel.startswith("config/") and rel.split("/")[1].lower().startswith(CLIENT_CONFIG))


def build():
    jars = [j for j in pack.mod_jars() if keep_jar(j.name)]
    OUT.parent.mkdir(exist_ok=True)
    cfgs = 0
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("LEIA-ANTES.txt", README)
        for j in jars:
            z.write(j, f"mods/{j.name}")
        for sub in ("config", "defaultconfigs"):
            for f in sorted((pack.ROOT / "pack/overrides" / sub).rglob("*")):
                rel = f.relative_to(pack.ROOT / "pack/overrides").as_posix()
                if f.is_file() and keep_config(rel):
                    z.write(f, rel); cfgs += 1
    print(f"{OUT.name}: {len(jars)} mods, {cfgs} config files, {OUT.stat().st_size // 2**20} MB")
    return jars


if __name__ == "__main__":
    build()
