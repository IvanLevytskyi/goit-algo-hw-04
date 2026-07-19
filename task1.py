import argparse
import shutil
from pathlib import Path

def parse_arguments():
    # Парсить аргументи командного рядка.
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання та сортування файлів за розширенням."
    )

    parser.add_argument(
        "source",
        type=Path,
        help="Шлях до вихідної директорії"
    )

    parser.add_argument(
        "destination",
        type=Path,
        nargs="?",
        default=Path("dist"),
        help="Шлях до директорії призначення (за замовчуванням: dist)"
    )

    return parser.parse_args()

def get_file_extension(file_path):
    # Повертає розширення файлу або no_extension.
    return file_path.suffix.lower().lstrip(".") or "no_extension"

def get_unique_file_path(directory, file_path):
    """Повертає унікальний шлях для файлу."""
    target_path = directory / file_path.name
    counter = 1

    while target_path.exists():
        target_path = directory / (
            f"{file_path.stem}_{counter}{file_path.suffix}"
        )
        counter += 1

    return target_path


def copy_file(file_path, destination):
    # Копіює файл у піддиректорію відповідно до його розширення.
    extension = get_file_extension(file_path)
    target_directory = destination / extension

    target_directory.mkdir(parents=True, exist_ok=True)

    target_file = get_unique_file_path(target_directory, file_path)

    shutil.copy2(file_path, target_file)


def process_directory(source, destination):
    # Рекурсивно обробляє директорію та копіює файли
    try:
        for item in source.iterdir():
            if item.is_dir():
                process_directory(item, destination)
            elif item.is_file():
                copy_file(item, destination)

    except PermissionError as error:
        print(f"Помилка доступу до {source}: {error}")

    except OSError as error:
        print(f"Помилка роботи з директорією {source}: {error}")


def main():
    args = parse_arguments()

    if not args.source.exists():
        print(f"Вихідна директорія не існує: {args.source}")
        return

    if not args.source.is_dir():
        print(f"Шлях не є директорією: {args.source}")
        return

    try:
        args.destination.mkdir(parents=True, exist_ok=True)
        process_directory(args.source, args.destination)

        print("Копіювання та сортування файлів завершено.")

    except PermissionError as error:
        print(f"Помилка доступу: {error}")

    except OSError as error:
        print(f"Помилка файлової системи: {error}")

if __name__ == "__main__":
    main()
