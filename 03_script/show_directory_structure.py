import sys
from pathlib import Path
from colorama import Fore, init

init(autoreset=True)

def print_colored(text: str, color: str) -> None:
    print(f"{color}{text}")

def validate_directory(path: str) -> Path:
    """
    Validates that the path exists and is a directory.
    Returns Path object if valid.
    Raises ValueError if invalid.
    """
    directory = Path(path)

    if not directory.exists():
        raise ValueError(f"Path '{directory}' does not exist.")

    if not directory.is_dir():
        raise ValueError(f"Path '{directory}' is not a directory.")

    return directory

def print_entry(path: Path, indent: int = 0) -> None:
    spaces = " " * indent
    is_dir = path.is_dir()

    color = Fore.BLUE if is_dir else Fore.GREEN
    suffix = "/" if is_dir else ""

    print_colored(f"{spaces}{path.name}{suffix}", color)

def get_sorted_items(directory: Path):
    """
    Returns directory contents sorted:
    - folders first
    - then files
    - alphabetically (case insensitive)
    """
    return sorted(
        directory.iterdir(),
        key=lambda x: (not x.is_dir(), x.name.lower())
    )


def render_directory_tree(directory: Path, indent: int = 0) -> None:
    """
    Recursively traverses directory and prints structure.
    """
    try:
        items = get_sorted_items(directory)
    except PermissionError:
        print_colored(f"Permission denied: '{directory}'", Fore.RED)
        return

    for item in items:
        print_entry(item, indent)

        if item.is_dir():
            render_directory_tree(item, indent + 4)

def show_directory_structure(directory_path: str) -> None:
    """
    Entry point for printing directory structure.
    """
    directory = validate_directory(directory_path)
    print_entry(directory)
    render_directory_tree(directory, indent=4)


def main():
    if len(sys.argv) != 2:
        print_colored("Please specify the path to the directory.", Fore.RED)
        sys.exit(1)

    try:
        show_directory_structure(sys.argv[1])
    except (ValueError, PermissionError) as e:
        print_colored(str(e), Fore.RED)
        sys.exit(1)

if __name__ == "__main__":
    main()