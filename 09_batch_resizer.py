"""09: Resize images to a maximum width, keeping aspect ratio."""
from pathlib import Path
from PIL import Image, ImageOps
from media_helpers import INPUT, OUTPUT, IMAGE_EXTENSIONS, files_in, new_output, parser, run

def resize_images(folder, output, width=800):
    """Take input/output folders and width; save smaller copies as PNG."""
    if width <= 0:
        raise ValueError('Width must be positive')
    results = []
    for source in files_in(folder, IMAGE_EXTENSIONS):
        with Image.open(source) as original:
            image = ImageOps.exif_transpose(original).convert('RGBA')
            if image.width > width:
                height = max(1, round(image.height * width / image.width))
                image = image.resize((width, height), Image.Resampling.LANCZOS)
            target = new_output(Path(output) / (source.name + '.png'))
            image.save(target)
            results.append(target)
            print(target)
    return results

def main():
    """Read folders and maximum width; resize a batch."""
    p = parser(__doc__)
    p.add_argument('folder', nargs='?', type=Path, default=INPUT / 'images')
    p.add_argument('--output', type=Path, default=OUTPUT / 'resized')
    p.add_argument('--width', type=int, default=800)
    args = p.parse_args()
    resize_images(args.folder, args.output, args.width)

if __name__ == '__main__':
    run(main)
