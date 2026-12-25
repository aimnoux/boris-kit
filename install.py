"""Локальная установка boris-kit. Требуется Python 3.9+."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

VERSION = "1.1.0"
BASE = Path(__file__).resolve().parent
FILES = (
    "CLAUDE.md", "docs/PRODUCT.md", "docs/DESIGN.md", "docs/SECURITY.md",
    "docs/boris/prompts.md", "docs/boris/routines.md",
    *(f".claude/skills/{s}/SKILL.md" for s in ("boris", "boris-verify", "boris-review", "boris-optimize")),
)
STATE = ".boris-kit.json"


def safe(path, directory=False):
    if path.is_symlink() or (path.exists() and not (
            path.is_dir() if directory else path.is_file())):
        raise ValueError(f"Недопустимый путь или ссылка {path}")


def fingerprint(path):
    stat = path.stat()
    return [stat.st_dev, stat.st_ino, hashlib.sha256(path.read_bytes()).hexdigest()]


def execute(args):
    root = Path(args.target).expanduser().absolute()
    safe(root, True)
    root = root.resolve()
    if not root.is_dir() or root.resolve() in (BASE, *BASE.parents) or BASE in root.resolve().parents:
        raise ValueError("Выбери отдельную существующую папку проекта вне набора.")
    print("Проект", root)
    dirs = sorted({p for f in FILES for p in Path(f).parents if p != Path(".")},
                  key=lambda p: (len(p.parts), str(p)))
    for d in dirs:
        safe(root / d, True)
    for f in (*FILES, STATE):
        safe(root / f)
    manifest = root / STATE
    if args.check:
        failed = False
        for f in FILES:
            path = root / f
            ok = path.is_file() and path.stat().st_size > 0
            print("Есть" if ok else "Нет или пусто", f)
            failed |= not ok
        return int(failed)
    if manifest.exists():
        data = json.loads(manifest.read_text(encoding="utf-8"))
        if (not isinstance(data, dict) or data.get("boris-kit") != VERSION
                or data.get("project") != [root.stat().st_dev, root.stat().st_ino]
                or not isinstance(data.get("files"), dict)
                or not data["files"].keys() <= set(FILES)
                or not isinstance(data.get("dirs"), list)
                or not set(data["dirs"]) <= set(map(str, dirs))):
            raise ValueError("Проверь журнал установки и путь проекта.")
        if args.rollback:
            for f, original in data["files"].items():
                path = root / f
                if not path.exists():
                    continue
                if fingerprint(path) != original:
                    print("Сохранить изменённый", f)
                    continue
                print("Убрать", f)
                if not args.dry_run:
                    path.unlink()
            if not args.dry_run:
                for d in reversed(dirs):
                    path = root / d
                    if str(d) in data["dirs"] and path.exists() and not any(path.iterdir()):
                        path.rmdir()
                manifest.unlink()
            return 0
        print("Установка уже была. Изменения сохранены. Для диагностики используй --check.")
        return 0
    if args.rollback:
        print("Нет журнала установки. Ничего не удалено.")
        return 0
    pending = {}
    for f in FILES:
        if (root / f).exists():
            print("Сохранить существующий", f)
        else:
            print("Создать", f)
            source = BASE / "templates" / f
            if source.resolve() != source or not source.is_file():
                raise ValueError(f"Проверь шаблон {f}")
            pending[f] = source.read_bytes()
    if not pending:
        return 0
    print("Создать", STATE)
    if not args.apply:
        return 0
    data = {"boris-kit": VERSION, "project": [root.stat().st_dev, root.stat().st_ino], "files": {}, "dirs": []}
    with manifest.open("x", encoding="utf-8") as journal:
        try:
            for d in dirs:
                if not (root / d).exists():
                    (root / d).mkdir()
                    data["dirs"].append(str(d))
            for f, content in pending.items():
                path = root / f
                with path.open("xb") as output:
                    output.write(content)
                data["files"][f] = fingerprint(path)
        finally:
            json.dump(data, journal, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", default=".", help="Папка проекта")
    parser.add_argument("--version", action="version", version=VERSION)
    parser.add_argument("--dry-run", action="store_true", help="Только показать план")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Добавить недостающие файлы")
    mode.add_argument("--check", action="store_true", help="Проверить наличие файлов")
    mode.add_argument("--rollback", action="store_true", help="Убрать неизменённые файлы набора")
    options = parser.parse_args()
    if options.dry_run and (options.apply or options.check):
        parser.error("--dry-run сочетается только с --rollback или --target")
    try:
        sys.exit(execute(options))
    except (OSError, ValueError, TypeError) as error:
        sys.exit(f"Остановка. {error}")
