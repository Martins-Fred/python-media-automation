"""11: Add a visible text watermark to copies of a batch of images."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from media_helpers import INPUT, OUTPUT, IMAGE_EXTENSIONS, files_in, new_output, parser, run

def watermark_images(folder, output, text='Python automation'):
    """Take folders and text; save PNG copies with a bottom-left label."""
    if not text.strip():
        raise ValueError('Watermark text cannot be empty')
    results = []
    for source in files_in(folder, IMAGE_EXTENSIONS):
        with Image.open(source) as original:
            image = ImageOps.exif_transpose(original).convert('RGB')
            draw = ImageDraw.Draw(image)
            size = min(28, max(8, image.width // 25))
            font = ImageFont.load_default(size=size)
            while size > 1 and draw.textbbox((0, 0), text, font=font)[2] > image.width - 12:
                size -= 1
                font = ImageFont.load_default(size=size)
            box = draw.textbbox((0, 0), text, font=font)
            height = box[3] - box[1]
            if box[2] > image.width - 12 or height > image.height - 12:
                raise ValueError(f'Image too small for watermark: {source.name}')
            y = image.height - height - 6
            draw.rectangle((0, y - 6, box[2] + 12, image.height), fill='black')
            draw.text((6, y - box[1]), text, font=font, fill='white')
            target = new_output(Path(output) / (source.name + '.png'))
            image.save(target)
            results.append(target)
            print(target)
    return results

def main():
    """Read folders/text and stamp image copies."""
    p = parser(__doc__)
    p.add_argument('folder', nargs='?', type=Path, default=INPUT / 'images')
    p.add_argument('--output', type=Path, default=OUTPUT / 'watermarked')
    p.add_argument('--text', default='Python automation')
    args = p.parse_args()
    watermark_images(args.folder, args.output, args.text)

if __name__ == '__main__':
    run(main)
