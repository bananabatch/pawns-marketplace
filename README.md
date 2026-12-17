# Pawns Marketplace

The mod list behind **Mod Marketplace** in [Pawns Mod Loader](https://github.com/bananabatch/Pawns-Mod-loader), for the
game Rocket Foundry. Every mod here is free.

## Getting a mod

Open Pawns Mod Loader, choose **Mod Marketplace** and press **Install**. You don't have to download anything from this page.

A code mod can do anything on your computer that the game can. A person looks at every version before it is added here, and
the manager checks that the file you get is exactly that one. That helps, but it is not a promise that a mod is safe, so the
manager still asks before a mod's code runs.

## Sending in a mod

Use [this form](../../issues/new?template=mod.yml). A person looks at every mod before it is added, so it can take a while.

## How it works

- `mods.json` is the list the manager reads. Each mod has the SHA-256 fingerprint of its file.
- `mods/<id>/` holds the files themselves. A version never changes once it is here; a change means a new version.
- `tools/add-mod.py` adds a mod to the list.

The mods belong to the people who made them. Being listed here doesn't give anyone a licence to reuse their code or art.
