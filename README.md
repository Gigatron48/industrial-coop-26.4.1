<div align="center">

# Unofficial HBM / NTM NEXT port to Minecraft 26.4.1
### Public beta · NeoForge · Industrial Co-op

![Minecraft 26.4.1](https://img.shields.io/badge/Minecraft-26.4.1-437D35?style=for-the-badge)
![NeoForge](https://img.shields.io/badge/NeoForge-26.4.1.7--beta-F16436?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Public_Beta-F2B84B?style=for-the-badge)
![Source](https://img.shields.io/badge/Source-LGPL--3.0-1E7A8A?style=for-the-badge)

[**Beta release**](https://github.com/Gigatron48/industrial-coop-26.4.1/releases/tag/v26.4.1-coop.1-beta) · [**Source changes**](port-26.4.1.patch) · [**Known issues**](#known-issues)

</div>


**Unofficial community port derived from [NTM NEXT](https://github.com/Warfactory-Official/ntm-next) (HBM's Nuclear Tech Mod). Not an official release or endorsed by HbmMods, Warfactory, Mojang or Microsoft.**

- Minecraft Java Edition **26.4.1**, NeoForge **26.4.1.7-beta**, JDK **25**.
- Port version: **26.4.1-coop.1**. Modified on **2026-12-28**.
- Original source base: [`6eefe9ba`](https://github.com/Warfactory-Official/ntm-next/tree/6eefe9ba738b2b6d7161f1782d3757d086086c63) (NTM NEXT 1.1.0, Minecraft 26.3).
- Local port revision: `52380a936d6ca5ba832e2e2444bf9901e1e90dbc`. The published patch was checked against the exact upstream base and reproduces the complete tracked source tree for that revision.

## Gameplay gallery

Real screenshots from the 26.4.1 beta test, not promotional mockups.

| Village scene | Industrial structure |
| :---: | :---: |
| ![Village scene](gallery/village-before.png) | ![Industrial structure by the river](gallery/industrial-structure.png) |

### Visual effects demo

Actual Minecraft beta footage showing the in-game visual effects and changed terrain. The clip is silent and contains bright flashes.

[**Download the 34-second silent gameplay video (MP4)**](https://github.com/Gigatron48/industrial-coop-26.4.1/releases/download/v26.4.1-coop.1-beta/industrial-coop-gameplay-demo.mp4)

| Effects | Changed environment |
| :---: | :---: |
| ![In-game visual effects](gallery/effect-flash.png) | ![In-game changed terrain and sky](gallery/effect-aftermath.png) |

### Industrial technology playtest

[**Download the 18-second silent reactor gameplay test (MP4)**](https://github.com/Gigatron48/industrial-coop-26.4.1/releases/download/v26.4.1-coop.1-beta/industrial-coop-reactor-demo.mp4) — in-game interaction and damage effects, not a long-duration stability test.

| In-game reactor installation | Gameplay control interface |
| :---: | :---: |
| ![In-game reactor installation](gallery/reactor-overview.png) | ![Game interface](gallery/reactor-ui.png) |
| **Machine details** | **Industrial equipment** |
| ![Machine details](gallery/reactor-machinery.png) | ![Industrial equipment](gallery/turbine-machinery.png) |

## Beta testing status

This is an experimental beta release, not a feature-complete or stability-certified release. The author reports the following smoke tests with the mod in the test pack:

- Entering the world alone and with two players.
- Structure generation and basic world gameplay.
- Crafting and ME autocrafting.
- Smelting ore and moving ore/items into ordinary and modded chests.
- In-game reactor operation (reported by the tester; not a certification of every configuration).
- In-game visual effects and terrain changes observed in the supplied gameplay recording.

The local development report also records a dedicated-server boot and client join, plus a small smelting/storage check. This does **not** establish remote two-PC multiplayer, long-duration stability, every machine/recipe, compatibility with existing worlds, or all optional integrations. Back up your world and use a separate test instance. Fabric is not supported by this beta.

## Known issues

**Rendering / occlusion:** tester reports some dropped clothing, helmets and masks can appear through opaque geometry (for example, above a roof). This is a known visual defect in the current beta. The exact cause and reproducibility on other GPUs remain unverified.

![Reported rendering issue](gallery/occlusion-bug.png)

**Equipped armor rendering:** the tester reports armor is equipped but the player model shows only parts/outline of the armor, with the underlying character skin visible. The same issue is visible in the world and inventory preview. Cause not verified.

| Third-person view | Inventory preview |
| :---: | :---: |
| ![Armor outline in third person](gallery/armor-rendering-world.png) | ![Equipped armor inventory preview](gallery/armor-rendering-inventory.png) |

## Install the public beta

**Download the standalone JAR from the [release assets](https://github.com/Gigatron48/industrial-coop-26.4.1/releases/tag/v26.4.1-coop.1-beta).** Place it in the `mods` folder of an isolated Minecraft Java 26.4.1 NeoForge installation. Install the required CrankShaft client dependency from its official source. The public JAR contains silent placeholders for four music records; no other mods are bundled. Do not mix it with the original NTM NEXT JAR.

## Source and build

The complete changes are in [`port-26.4.1.patch`](port-26.4.1.patch); [`MODIFIED_FILES.tsv`](MODIFIED_FILES.tsv) lists all 674 modified files. To obtain the exact corresponding source from upstream and the patch, run the following in a fresh directory with Git and Python 3.11+ installed:

```sh
python prepare-source.py ./source-workspace
cd source-workspace/upstream
```

Install JDK 25 and set `JAVA_HOME`. Build the NeoForge mod using `./gradlew :neoforge:jar` (Windows: `gradlew.bat :neoforge:jar`). Compilation dependencies in `compiledeps` are for building only, **not** for installation into the game. The build also resolves upstream Maven dependencies (some snapshots/optional integrations can change or disappear). The original build used a prepared local cache; running this from a clean machine has not yet been verified. A locally produced JAR can be found under `build/neoforge/libs/` if the build succeeds. The exact local beta JAR checksum is in `BUILD_SHA256.txt` for identification. To reproduce the public packaging variant, run `python create-public-jar.py <local-built.jar> <public-beta.jar>`. It replaces only four unverified music recordings with the included silent Ogg file; the original compiled classes and all other entries are unchanged. See `PUBLIC_BUILD_SHA256.txt` for the public binary checksum. The public audio-cleared variant passed archive and byte-comparison checks but has not been separately launched.

CrankShaft 2.0.0+mc26.4.1 is required on the client: [official release](https://modrinth.com/mod/crankshaft/version/msuUKFUX). Use the same mod version on client and server, with its appropriate dependencies. Do not mix loader versions. A previous local startup required `earlyWindowControl=false` in `config/fml.toml` to work around an early-window graphics initialization issue; not every machine needs this.

## Scope and licensing

This repository contains the mod port's source changes, build dependency references, documentation, and inherited licensing notices. The release includes the standalone NeoForge mod JAR; no other mods, private server/world, account data, launcher, base game or upstream logo are included. The JAR includes a small number of original upstream resources identified under Minecraft EULA in the upstream licensing metadata; those remain subject to Mojang's terms. Obtain upstream source material from the original project; this repository does not grant rights to it. Four music recordings with unverified third-party rights have been replaced by silence in the public JAR.

The port is distributed under LGPL-3.0-only, with original Apache/MIT and other notices preserved where applicable. See [upstream licensing terms](UPSTREAM-README.md#licensing), [LICENSE.LESSER](LICENSE.LESSER), [LICENSES](LICENSES), [REUSE.toml](REUSE.toml), and [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES). Copyright and credit remain with the original authors and contributors. The name Industrial Co-op distinguishes this modified version from the original NTM NEXT.

## Feedback

Issues and contributions are welcome. Include the exact Minecraft/NeoForge/mod versions, steps to reproduce, and sanitized logs (remove IP addresses, account/session information, and any private data). Do not report the port's issues as defects in the official upstream mod.

## По-русски

Это неофициальная публичная бета переноса NTM NEXT на Minecraft 26.4.1 (NeoForge). По сообщению автора проверены вход в мир одному и вдвоём, генерация построек, автокрафт ME, переплавка руды и перенос предметов в обычные и модифицированные сундуки, а также работа игрового реактора (по сообщению тестировщика). Полный кооперативный и нагрузочный тест ещё не подтверждён. Известная визуальная ошибка: некоторые предметы одежды, шлемы и маски видны сквозь непрозрачные блоки; пример в разделе Known Issues. Исходные изменения открыты для изучения и доработки; готовый отдельный JAR доступен в релизе. В публичной копии четыре музыкальные записи заменены тишиной; остальное содержимое совпадает с локальной тестовой сборкой, но повторный запуск публичного файла ещё не проверен. Сборка модпака и посторонние моды не распространяются.
