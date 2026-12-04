import random
from pathlib import Path


def get_extension(filename):
    extension = Path(filename).suffix
    return extension[1:] if len(extension) > 1 else ''


def generate_unique_suffix(field_name, filename):
    extension = Path(filename).suffix
    unique_number = random.randint(0, 999999999)
    return f'{field_name}-{unique_number}{extension}'


def get_directory_tree(directory):
    root = Path(directory)
    if not root.exists():
        return {'name': 'uploads', 'type': 'directory', 'children': []}

    def build_tree(path):
        entries = sorted(
            path.iterdir(),
            key=lambda entry: (not entry.is_dir(), entry.name.lower()),
        )
        return [
            {
                'name': entry.name,
                'type': 'directory' if entry.is_dir() else 'file',
                **({'children': build_tree(entry)} if entry.is_dir() else {}),
            }
            for entry in entries
            if entry.is_dir() or entry.is_file()
        ]

    return {
        'name': 'uploads',
        'type': 'directory',
        'children': build_tree(root),
    }
