"""02: Sort files into Images, Audio and Docs subfolders."""
from pathlib import Path
from media_helpers import INPUT, IMAGE_EXTENSIONS, files_in, parser, run

CATEGORIES = {'Images': IMAGE_EXTENSIONS,
              'Audio': {'.wav', '.mp3', '.flac', '.ogg'},
              'Docs': {'.txt', '.pdf', '.docx', '.csv', '.md'}}

def organise(folder, apply=False):
    """Take a directory; return move pairs and optionally move known types."""
    plan = []
    for source in files_in(folder):
        for category, extensions in CATEGORIES.items():
            if source.suffix.lower() in extensions:
                target = source.parent / category / source.name
                if target.exists():
                    raise FileExistsError(f'Move collision: {target}')
                plan.append((source, target))
                break
    for source, target in plan:
        print(f'{source.name} -> {target.parent.name}/{target.name}')
        if apply:
            target.parent.mkdir(exist_ok=True)
            source.rename(target)
    return plan

def main():
    """Read a folder/apply flag and organise or preview."""
    p = parser(__doc__)
    p.add_argument('folder', nargs='?', type=Path, default=INPUT / 'organise_test')
    p.add_argument('--apply', action='store_true')
    args = p.parse_args()
    organise(args.folder, args.apply)
    if not args.apply:
        print('Preview only. Add --apply to move files.')

if __name__ == '__main__':
    run(main)
