from pathlib import Path


def human_size(num_bytes: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if num_bytes < 1024:
            return f"{num_bytes:.1f} {unit}" if unit != "B" else f"{num_bytes} B"
        num_bytes /= 1024
    return f"{num_bytes:.1f} PB"


def print_tree(root: Path, prefix: str = "", max_depth: int = 3, depth: int = 0) -> None:
    if depth > max_depth:
        return
    entries = sorted(root.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
    for idx, entry in enumerate(entries):
        connector = "└── " if idx == len(entries) - 1 else "├── "
        if entry.is_dir():
            print(f"{prefix}{connector}{entry.name}/")
            extension = "    " if idx == len(entries) - 1 else "│   "
            print_tree(entry, prefix + extension, max_depth, depth + 1)
        else:
            size = human_size(entry.stat().st_size)
            print(f"{prefix}{connector}{entry.name} ({size})")


if __name__ == "__main__":
    target = Path(".")
    print(f"{target.resolve().name}/")
    print_tree(target, max_depth=2)