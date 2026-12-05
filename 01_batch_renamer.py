"""01: Preview or apply sequential filenames, preserving extensions."""
from pathlib import Path
from media_helpers import INPUT, files_in, parser, run

def rename_files(folder, prefix='trip', apply=False):
    """Take folder/prefix; return rename pairs and optionally apply them."""
    if not prefix or any(c in prefix for c in '/\\:*?"<>|') or prefix.endswith(('.', ' ')):
        raise ValueError('Prefix must be a valid filename component')
    plan = [(source, source.with_name(f'{prefix}_{i:03d}{source.suffix}'))
            for i, source in enumerate(files_in(folder), 1)]
    for source, target in plan:
        if source != target and target.exists():
            raise FileExistsError(f'Rename collision: {target}; choose another prefix')
    for source, target in plan:
        print(f'{source.name} -> {target.name}')
        if apply and source != target:
            source.rename(target)
    return plan

def main():
    """Read options and preview or apply sequential names."""
    p = parser(__doc__)
    p.add_argument('folder', nargs='?', type=Path, default=INPUT / 'rename_test')
    p.add_argument('--prefix', default='trip')
    p.add_argument('--apply', action='store_true')
    args = p.parse_args()
    rename_files(args.folder, args.prefix, args.apply)
    if not args.apply:
        print('Preview only. Add --apply to rename.')

if __name__ == '__main__':
    run(main)
