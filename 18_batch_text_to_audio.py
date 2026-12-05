"""18: Save each UTF-8 text file as a spoken WAV using a local voice."""
from pathlib import Path
from media_helpers import INPUT, OUTPUT, files_in, new_output, parser, run

def texts_to_audio(folder, output, rate=170):
    """Take folders/rate; save one speech WAV per nonempty .txt file."""
    import pyttsx3
    if rate <= 0:
        raise ValueError('Speech rate must be positive')
    plan = []
    for source in files_in(folder, {'.txt'}):
        text = source.read_text(encoding='utf-8').strip()
        if not text:
            print(f'Skipping empty file: {source.name}')
            continue
        plan.append((text, new_output(Path(output) / (source.name + '.wav'))))
    if not plan:
        return []
    engine = pyttsx3.init()
    try:
        engine.setProperty('rate', rate)
        for text, target in plan:
            engine.save_to_file(text, str(target))
        engine.runAndWait()
    finally:
        engine.stop()
    for _, target in plan:
        if not target.exists() or target.stat().st_size <= 44:
            raise RuntimeError(f'Speech engine did not produce audio: {target}')
        print(target)
    return [target for _, target in plan]

def main():
    """Read folders/rate and produce spoken files."""
    p = parser(__doc__)
    p.add_argument('folder', nargs='?', type=Path, default=INPUT / 'texts')
    p.add_argument('--output', type=Path, default=OUTPUT / 'speech')
    p.add_argument('--rate', type=int, default=170)
    args = p.parse_args()
    texts_to_audio(args.folder, args.output, args.rate)

if __name__ == '__main__':
    run(main)
