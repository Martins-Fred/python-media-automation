"""16: Map RGB brightness to a pitch and save a WAV tone."""
from pathlib import Path
from media_helpers import OUTPUT, colour_pitch, write_tones, rgb, parser, run

def main():
    """Read RGB and output; report pitch and save a one-second tone."""
    p = parser(__doc__)
    p.add_argument('colour', nargs='?', type=rgb, default=(255, 128, 0))
    p.add_argument('--output', type=Path, default=OUTPUT / 'colour.wav')
    args = p.parse_args()
    frequency = colour_pitch(args.colour)
    print(f'{frequency:.2f} Hz')
    print(write_tones([frequency], args.output, duration=1))

if __name__ == '__main__':
    run(main)
