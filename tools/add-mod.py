"""Adds a reviewed mod to the marketplace, or a new version of one.

    python tools/add-mod.py path/to/Mod.spacemod [--icon icon.png] [--description "One or two sentences."]

Copies the file into mods/<id>/ and writes its entry in mods.json. Look through the mod before running this: being in the
list means a person has looked at it.
"""
import argparse, hashlib, json, pathlib, re, shutil, sys, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
args = argparse.ArgumentParser()
args.add_argument("file", type=pathlib.Path)
args.add_argument("--icon", type=pathlib.Path)
args.add_argument("--description", help='"" lists the mod without one')
args = args.parse_args()

with zipfile.ZipFile(args.file) as package:
    names = package.namelist()
    mod = json.loads(package.read("mod.json").decode("utf-8-sig"))
    code = any(n.replace("\\", "/").startswith(".pawns/") and n.lower().endswith(".dll") for n in names)
    pawns = json.loads(package.read(".pawns/pawns.json").decode("utf-8-sig")) if ".pawns/pawns.json" in names else {}

mod_id, version = mod["id"], mod["version"]
for text in (mod_id, version):
    if not re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9._-]{0,63}", text):
        sys.exit(f'"{text}" is not a safe name')

folder = root / "mods" / mod_id
target = folder / f"{mod_id}-{version}.spacemod"
sha256 = hashlib.sha256(args.file.read_bytes()).hexdigest()
if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() != sha256:
    sys.exit(f"{mod_id} {version} is already here with different content. Give the new one a higher version.")
folder.mkdir(parents=True, exist_ok=True)
if not target.exists():
    shutil.copyfile(args.file, target)
if args.icon:
    shutil.copyfile(args.icon, folder / "icon.png")

path = root / "mods.json"
data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"mods": []}
old = next((m for m in data["mods"] if m["id"] == mod_id), {})
entry = {
    "id": mod_id,
    "name": mod.get("name", mod_id),
    "author": mod.get("author", ""),
    "version": version,
    "description": args.description if args.description is not None else old.get("description", pawns.get("description") or mod.get("description", "")),
    "kind": "code" if code else "game",
    "download": target.relative_to(root).as_posix(),
    "sha256": sha256,
}
if (folder / "icon.png").exists():
    entry["icon"] = (folder / "icon.png").relative_to(root).as_posix()
data["mods"] = sorted([m for m in data["mods"] if m["id"] != mod_id] + [entry], key=lambda m: m["name"].lower())
path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
print(f"{entry['name']} {version} ({entry['kind']} mod) {sha256}")
