"""20: Turn the dominant colours of sorted images into a short melody."""
import csv
from pathlib import Path
from media_helpers import (INPUT, OUTPUT, IMAGE_EXTENSIONS, files_in, new_output,
                           dominant_colour, colour_pitch, write_tones, parser, run)

def images_to_melody(folder, output):
    """Take image folder/output WAV; save a melody and a traceable CSV report."""
    if Path(output).suffix.lower() != '.wav':
        raise ValueError('Output must have a .wav extension')
    rows = []
    for source in files_in(folder, IMAGE_EXTENSIONS):
        colour = dominant_colour(source)
        rows.append((source.name, *colour, colour_pitch(colour)))
    if not rows:
        raise ValueError('No supported images found')
    report = new_output(Path(output).with_suffix('.csv'))
    write_tones([row[-1] for row in rows], output, duration=0.5)
    with report.open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['image', 'red', 'green', 'blue', 'frequency_hz'])
        writer.writerows(rows)
    return rows

def main():
    """Read folder/output and create the image-to-audio pipeline result."""
    p = parser(__doc__)
    p.add_argument('folder', nargs='?', type=Path, default=INPUT / 'images')
    p.add_argument('--output', type=Path, default=OUTPUT / 'image_melody.wav')
    args = p.parse_args()
    for row in images_to_melody(args.folder, args.output):
        print(row)
    print(args.output)

if __name__ == '__main__':
    run(main)
