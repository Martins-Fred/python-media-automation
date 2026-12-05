"""Create synthetic practice inputs without replacing existing files."""
import json
from PIL import Image
from media_helpers import INPUT, write_tones


def main():
    """Create tiny text, image, palette and audio fixtures for the exercises."""
    for folder in ('texts', 'images', 'organise_test', 'rename_test'):
        (INPUT / folder).mkdir(parents=True, exist_ok=True)
    texts = {'texts/story.txt': 'Python saves time. Python makes work easier. Automation saves time.\n',
             'texts/greeting.txt': 'Hello! This is a Python automation practice file.\n',
             'organise_test/notes.txt': 'Sort this text file into Docs.\n',
             'organise_test/unknown.xyz': 'Unknown extensions stay where they are.\n'}
    for filename, text in texts.items():
        target = INPUT / filename
        if not target.exists():
            target.write_text(text, encoding='utf-8')
    for name, colour, size in [('red.png', (255, 0, 0), (1200, 600)),
                               ('blue.png', (0, 0, 255), (320, 200)),
                               ('white.png', (255, 255, 255), (200, 200))]:
        target = INPUT / 'images' / name
        if not target.exists():
            Image.new('RGB', size, colour).save(target)
    target = INPUT / 'images' / 'transparent.png'
    if not target.exists():
        Image.new('RGBA', (240, 160), (0, 128, 0, 0)).save(target)
    target = INPUT / 'organise_test' / 'picture.png'
    if not target.exists():
        Image.new('RGB', (64, 64), 'orange').save(target)
    target = INPUT / 'organise_test' / 'beep.wav'
    if not target.exists():
        write_tones([440], target, duration=0.1)
    target = INPUT / 'palette.json'
    if not target.exists():
        target.write_text(json.dumps([[255, 0, 0], [255, 128, 0], [255, 255, 0],
                                     [0, 128, 0], [0, 0, 255]], indent=2), encoding='utf-8')
    print(f'Practice inputs ready: {INPUT}')


if __name__ == '__main__':
    main()
