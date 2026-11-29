"""Instala ou remove a tradução PT-BR otimizada do SimpleRockets 2 v0.9.704.0."""

import argparse
import json
import os
import sys
from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory

from aplicar_ptbr import BACKUP, PATCHES, apply_bsdiff, digest


PACKAGE = PATCHES / "0.9.704.0-otimizada"
RESOURCES = "SimpleRockets2_Data/resources.assets"
PROFILE = Path.home() / "AppData/LocalLow/Jundroo/SimpleRockets 2"


def read_manifest(folder):
    return json.loads((folder / "manifesto.json").read_text(encoding="utf-8"))


def original_backup(game, name, expected):
    path = game / BACKUP / name
    if not path.is_file():
        raise ValueError(f"Backup original ausente para {name}. Restaure os arquivos do jogo e tente novamente.")
    data = path.read_bytes()
    if digest(data) != expected:
        raise ValueError(f"O backup de {name} diverge do original da versão 0.9.704.0.")
    return data


def plan_game(game, manifest, restore):
    changes = []
    delta = manifest["resources"]
    for name, entry in read_manifest(PATCHES / "0.9.704.0").items():
        target = game / name
        current = target.read_bytes()
        current_hash = digest(current)
        supported = {entry["original"], entry["traduzido"]}
        if name == RESOURCES:
            supported.add(delta["sha256"])
        if current_hash not in supported:
            raise ValueError(f"Arquivo incompatível com a versão 0.9.704.0: {name}")

        optimized = name == RESOURCES and not restore
        wanted = delta["sha256"] if optimized else entry["original"]
        if current_hash == wanted:
            continue
        if current_hash == entry["original"]:
            original = current
            backup = game / BACKUP / name
            if backup.exists():
                original_backup(game, name, entry["original"])
            else:
                changes.append((backup, None, original))
        else:
            original = original_backup(game, name, entry["original"])

        output = original
        if optimized:
            patch = (PACKAGE / "resources.assets.bsdiff").read_bytes()
            output = apply_bsdiff(original, patch, delta["tamanho"])
        if digest(output) != wanted:
            raise ValueError(f"Falha na verificação do arquivo preparado: {name}")
        changes.append((target, current, output))
    return changes


def plan_overrides(profile, manifest, restore):
    changes = []
    preserved = []
    overrides = profile / "UserInterface/Overrides"
    for name, expected in manifest["overrides"].items():
        target = overrides / name
        current = target.read_bytes() if target.exists() else None
        if current is not None and digest(current) != expected:
            if not restore:
                raise ValueError(f"Já existe uma personalização de interface em {target}."
                                 " Mova esse arquivo para uma pasta de backup e tente novamente.")
            preserved.append(name)
            continue
        if restore:
            if current is not None:
                changes.append((target, current, None))
        elif current is None:
            output = (PACKAGE / "overrides" / name).read_bytes()
            if digest(output) != expected:
                raise ValueError(f"XML do pacote alterado: {name}. Baixe e extraia o ZIP novamente.")
            changes.append((target, None, output))
    return changes, preserved


def commit_changes(groups):
    with ExitStack() as stack:
        prepared = []
        for root, changes in groups:
            if not changes:
                continue
            root.mkdir(parents=True, exist_ok=True)
            stage = Path(stack.enter_context(TemporaryDirectory(prefix=".sr2-ptbr-", dir=root)))
            for index, (target, before, after) in enumerate(changes):
                rollback = stage / f"{index}.anterior" if before is not None else None
                output = stage / f"{index}.novo" if after is not None else None
                if rollback is not None:
                    rollback.write_bytes(before)
                if output is not None:
                    output.write_bytes(after)
                prepared.append((target, before, rollback, output))

        applied = []
        try:
            for target, before, rollback, output in prepared:
                current = target.read_bytes() if target.exists() else None
                if current != before:
                    raise ValueError(f"O arquivo mudou durante a operação: {target}")
                if output is None:
                    target.unlink()
                else:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    os.replace(output, target)
                applied.append((target, rollback))
        except (OSError, ValueError):
            for target, rollback in reversed(applied):
                if rollback is None:
                    target.unlink()
                else:
                    os.replace(rollback, target)
            raise


def change_optimized(game, profile, restore):
    if not (game / "SimpleRockets2.exe").is_file():
        raise ValueError("Selecione a pasta que contém o arquivo SimpleRockets2.exe.")
    manifest = read_manifest(PACKAGE)
    game_changes = plan_game(game, manifest, restore)
    override_changes, preserved = plan_overrides(profile, manifest, restore)
    commit_changes(((game, game_changes), (profile, override_changes)))
    return preserved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pasta", type=Path, help="Pasta do SimpleRockets2.exe")
    parser.add_argument("--restaurar", action="store_true", help="Restaura os arquivos do jogo em inglês e remove os XML do pacote")
    args = parser.parse_args()
    try:
        preserved = change_optimized(args.pasta.resolve(), PROFILE, args.restaurar)
    except (OSError, ValueError) as error:
        print(f"Erro: {error}", file=sys.stderr)
        return 1
    print("Arquivos originais do jogo restaurados." if args.restaurar else "Tradução PT-BR otimizada instalada.")
    for name in preserved:
        print(f"Personalização preservada: {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
