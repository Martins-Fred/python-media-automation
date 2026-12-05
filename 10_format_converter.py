"""10: Convert PNG files to JPEG, compositing transparency onto white."""
from pathlib import Path
from PIL import Image, ImageOps
from media_helpers import INPUT, OUTPUT, files_in, new_output, parser, run

def convert_images(folder, output):
    """Take input/output folders; return JPEG paths for each PNG."""
    results = []
    for source in files_in(folder, {'.png'}):
        with Image.open(source) as original:
            image = ImageOps.exif_transpose(original).convert('RGBA')
            background = Image.new('RGB', image.size, 'white')
            background.paste(image, mask=image.getchannel('A'))
            target = new_output(Path(output) / (source.name + '.jpg'))
            background.save(target, quality=90)
            results.append(target)
            print(target)
    return results

def main():
    """Read input/output folders and convert a PNG batch."""
    p = parser(__doc__)
    p.add_argument('folder', nargs='?', type=Path, default=INPUT / 'images')
    p.add_argument('--output', type=Path, default=OUTPUT / 'converted')
    args = p.parse_args()
    convert_images(args.folder, args.output)

if __name__ == '__main__':
    run(main)
