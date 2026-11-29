"""Instala ou restaura a tradução PT-BR ampliada do SimpleRockets 2 v0.9.704.0."""

import argparse
import sys
from pathlib import Path

from aplicar_ptbr import BACKUP, PATCHES, apply_bsdiff, digest
from aplicar_ptbr_otimizada import PACKAGE as OPTIMIZED
from aplicar_ptbr_otimizada import PROFILE, RESOURCES, commit_changes, original_backup, read_manifest


PACKAGE = PATCHES / "0.9.704.0-ampliada"


def plan_game(game, manifest, optimized, restore):
    changes = []
    for name, classic in read_manifest(PATCHES / "0.9.704.0").items():
        target = game / name
        current = target.read_bytes()
        original_hash = classic["original"]
        current_hash = digest(current)
        release = manifest["arquivos"][name]
        supported = {original_hash, classic["traduzido"], release["sha256"], *release.get("anteriores", ())}
        if name == RESOURCES:
            supported.add(optimized["resources"]["sha256"])
        if current_hash not in supported:
            raise ValueError(f"Arquivo incompatível com a versão 0.9.704.0: {name}")
        wanted = original_hash if restore else release["sha256"]
        if current_hash == wanted:
            continue
        backup = game / BACKUP / name
        if current_hash == original_hash and not backup.exists():
            original = current
            changes.append((backup, None, current))
        else:
            original = original_backup(game, name, original_hash)
        output = original
        if not restore:
            delta = (PACKAGE / (target.name + ".bsdiff")).read_bytes()
            output = apply_bsdiff(original, delta, release["tamanho"])
        if digest(output) != wanted:
            raise ValueError(f"Falha ao verificar o arquivo preparado: {name}")
        changes.append((target, current, output))
    return changes


def plan_interface(profile, manifest, optimized, restore):
    changes = []
    preserved = []
    for name, wanted in manifest["overrides"].items():
        target = profile / "UserInterface/Overrides" / name
        current = target.read_bytes() if target.exists() else None
        previous = optimized["overrides"].get(name)
        current_hash = digest(current) if current is not None else None
        if current_hash not in {None, previous, wanted}:
            if not restore:
                raise ValueError(f"Já existe uma personalização de interface em {target}. "
                                 "Mova esse arquivo para uma pasta de backup e tente novamente.")
            preserved.append(name)
            continue
        if restore:
            if current is not None:
                changes.append((target, current, None))
        elif current_hash != wanted:
            base = OPTIMIZED if wanted == previous else PACKAGE
            output = (base / "overrides" / name).read_bytes()
            if digest(output) != wanted:
                raise ValueError(f"XML do pacote alterado: {name}. Extraia o ZIP novamente.")
            changes.append((target, current, output))
    return changes, preserved


def change_language(game, profile, restore=False):
    if not (game / "SimpleRockets2.exe").is_file():
        raise ValueError("Selecione a pasta que contém o arquivo SimpleRockets2.exe.")
    manifest = read_manifest(PACKAGE)
    optimized = read_manifest(OPTIMIZED)
    files = plan_game(game, manifest, optimized, restore)
    interface, preserved = plan_interface(profile, manifest, optimized, restore)
    commit_changes(((game, files), (profile, interface)))
    return preserved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pasta", type=Path, help="Pasta do SimpleRockets2.exe")
    parser.add_argument("--restaurar", action="store_true", help="Volta aos arquivos originais em inglês")
    arguments = parser.parse_args()
    try:
        preserved = change_language(arguments.pasta.resolve(), PROFILE, arguments.restaurar)
    except (OSError, ValueError, EOFError) as error:
        print(f"Erro: {error}", file=sys.stderr)
        return 1
    print("Arquivos originais restaurados." if arguments.restaurar else "Tradução PT-BR ampliada instalada.")
    for name in preserved:
        print(f"Personalização preservada: {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
