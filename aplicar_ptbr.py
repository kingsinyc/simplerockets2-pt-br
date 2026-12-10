"""Aplica ou restaura a tradução parcial do SimpleRockets 2."""

import argparse
import bz2
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


PATCHES = Path(__file__).resolve().parent / "patches"
BACKUP = "_backup_idioma_original"
EDITIONS = (
    ("0.8.107.0", PATCHES, False),
    ("0.9.704.0", PATCHES / "0.9.704.0", True),
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def decode_offset(raw):
    """BSDIFF40 usa inteiros little-endian com sinal no bit mais alto."""
    value = int.from_bytes(raw, "little")
    magnitude = value & ((1 << 63) - 1)
    return -magnitude if value >> 63 else magnitude


def apply_bsdiff(original, patch, expected_size):
    if len(patch) < 32 or patch[:8] != b"BSDIFF40":
        raise ValueError("Cabeçalho do patch inválido.")
    control_size = decode_offset(patch[8:16])
    diff_size = decode_offset(patch[16:24])
    size = decode_offset(patch[24:32])
    control_end = 32 + control_size
    diff_end = control_end + diff_size
    if min(control_size, diff_size) < 0 or diff_end > len(patch) or size != expected_size:
        raise ValueError("Tamanho do patch inválido.")

    control = bz2.decompress(patch[32:control_end])
    diff = bz2.decompress(patch[control_end:diff_end])
    extra = bz2.decompress(patch[diff_end:])
    if len(control) % 24:
        raise ValueError("Instruções do patch inválidas.")

    result = bytearray()
    old_position = diff_position = extra_position = 0
    for position in range(0, len(control), 24):
        add = decode_offset(control[position:position + 8])
        copy = decode_offset(control[position + 8:position + 16])
        seek = decode_offset(control[position + 16:position + 24])
        add_end = diff_position + add
        copy_end = extra_position + copy
        if (
            min(add, copy) < 0
            or add_end > len(diff)
            or copy_end > len(extra)
            or len(result) + add + copy > size
        ):
            raise ValueError("Instrução do patch fora dos limites.")

        delta = diff[diff_position:add_end]
        # A especificação trata bytes fora do arquivo original como zero.
        start = min(add, max(0, -old_position))
        end = max(start, min(add, len(original) - old_position))
        result.extend(delta[:start])
        source = original[old_position + start:old_position + end]
        result.extend((a + b) & 255 for a, b in zip(source, delta[start:end]))
        result.extend(delta[end:])
        result.extend(extra[extra_position:copy_end])
        old_position += add + seek
        diff_position, extra_position = add_end, copy_end

    if len(result) != size or diff_position != len(diff) or extra_position != len(extra):
        raise ValueError("O conteúdo do patch está incompleto.")
    return result


def select_patch(game):
    current = {}
    versions = []
    for version, folder, nested_backup in EDITIONS:
        manifest_path = folder / "manifesto.json"
        if not manifest_path.is_file():
            continue
        versions.append(version)
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for name, entry in manifest.items():
            if name not in current:
                target = game / name
                current[name] = digest(target.read_bytes()) if target.is_file() else None
            if current[name] not in (entry["original"], entry["traduzido"], *entry.get("anteriores", ())):
                break
        else:
            return version, folder, nested_backup, manifest
    if not versions:
        raise ValueError("Nenhum manifesto de tradução foi encontrado no pacote.")
    supported_versions = " e ".join(versions)
    raise ValueError(f"Os arquivos do jogo não correspondem às instalações compatíveis ({supported_versions}).")


def stage_changes(game, staging, restore, folder, nested_backup, manifest):
    changes = []
    for name, entry in manifest.items():
        target = game / name
        data = target.read_bytes()
        current = digest(data)
        wanted = entry["original" if restore else "traduzido"]
        if current == wanted:
            continue
        if current not in (entry["original"], entry["traduzido"], *entry.get("anteriores", ())):
            raise ValueError(f"{target.name} não corresponde à versão compatível.")

        backup = game / BACKUP / (name if nested_backup else target.name)
        # Arquivos com "etapas" são atualizados em sequência (original -> revisão anterior -> atual).
        # Sem o backup original, a atualização continua a partir da etapa que corresponde ao arquivo atual.
        steps = entry.get("etapas") or [{"patch": target.name + ".bsdiff", "tamanho": entry["tamanho_traduzido"]}]
        start = 0
        if backup.exists():
            original = backup.read_bytes()
            if digest(original) != entry["original"]:
                raise ValueError(f"O backup de {target.name} não corresponde ao original.")
        elif current != entry["original"]:
            reached = [index for index, step in enumerate(steps) if step.get("sha256") == current]
            if restore or not reached:
                raise ValueError(f"Backup original de {target.name} não encontrado.")
            start = reached[-1] + 1
            original = data
            backup = None
        else:
            original = data

        rollback = staging / (target.name + ".anterior")
        rollback.write_bytes(data)
        output = staging / (target.name + ".novo")
        if restore:
            output.write_bytes(original)
        else:
            result = original
            for step in steps[start:]:
                result = apply_bsdiff(result, (folder / step["patch"]).read_bytes(), step["tamanho"])
            output.write_bytes(result)
        if digest(output.read_bytes()) != wanted:
            raise ValueError(f"Falha na verificação de {target.name}.")
        changes.append((target, rollback, output, backup))
    return changes


def change_language(game, restore):
    if not (game / "SimpleRockets2.exe").is_file():
        raise ValueError("Selecione a pasta que contém o arquivo SimpleRockets2.exe.")
    version, folder, nested_backup, manifest = select_patch(game)
    with TemporaryDirectory(prefix=".sr2-ptbr-", dir=game) as temporary:
        staging = Path(temporary)
        changes = stage_changes(game, staging, restore, folder, nested_backup, manifest)
        if not restore:
            for _, rollback, _, backup in changes:
                if backup is not None and not backup.exists():
                    backup.parent.mkdir(parents=True, exist_ok=True)
                    staged_backup = staging / (backup.name + ".backup")
                    shutil.copyfile(rollback, staged_backup)
                    os.replace(staged_backup, backup)

        replaced = []
        try:
            for target, rollback, output, _ in changes:
                os.replace(output, target)
                replaced.append((target, rollback))
        except OSError:
            for target, rollback in reversed(replaced):
                os.replace(rollback, target)
            raise

    if not changes:
        print(f"O SimpleRockets 2 v{version} já está no idioma selecionado.")
    else:
        print("Idioma original restaurado." if restore else "Tradução PT-BR instalada.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pasta", type=Path, help="Pasta do SimpleRockets2.exe")
    parser.add_argument("--restaurar", action="store_true", help="Volta para o idioma original")
    arguments = parser.parse_args()
    try:
        change_language(arguments.pasta.resolve(), arguments.restaurar)
    except (OSError, ValueError) as error:
        print(f"Erro: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
