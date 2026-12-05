"""14: Save the C-to-B scale from a note dictionary; optionally play it."""
from pathlib import Path
from media_helpers import OUTPUT, NOTES, write_tones, play_wav, parser, run

def main():
    """Read output/play options; generate a seven-note scale."""
    p = parser(__doc__)
    p.add_argument('--output', type=Path, default=OUTPUT / 'scale.wav')
    p.add_argument('--play', action='store_true')
    args = p.parse_args()
    print(write_tones(NOTES.values(), args.output))
    if args.play:
        play_wav(args.output)

if __name__ == '__main__':
    run(main)
