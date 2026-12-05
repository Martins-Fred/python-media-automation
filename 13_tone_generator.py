"""13: Write a sine-wave tone to a WAV file."""
from pathlib import Path
from media_helpers import OUTPUT, write_tones, parser, run

def main():
    """Read pitch/duration and save a mono WAV tone."""
    p = parser(__doc__)
    p.add_argument('--frequency', type=float, default=440)
    p.add_argument('--duration', type=float, default=1)
    p.add_argument('--output', type=Path, default=OUTPUT / 'tone.wav')
    args = p.parse_args()
    print(write_tones([args.frequency], args.output, args.duration))

if __name__ == '__main__':
    run(main)
