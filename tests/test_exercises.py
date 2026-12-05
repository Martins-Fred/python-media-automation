"""Behaviour checks using temporary folders; never touch personal files/audio."""
import csv
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from PIL import Image
import media_helpers as helpers


def exercise(number):
    path = next(ROOT.glob(f'{number:02d}_*.py'))
    spec = importlib.util.spec_from_file_location(f'exercise_{number}', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ExercisesTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_rename_preview_apply_and_collision(self):
        source = self.folder / 'holiday.txt'
        source.write_text('keep this')
        ex = exercise(1)
        ex.rename_files(self.folder)
        self.assertTrue(source.exists())
        ex.rename_files(self.folder, apply=True)
        self.assertEqual((self.folder / 'trip_001.txt').read_text(), 'keep this')
        source.write_text('another')
        with self.assertRaises(FileExistsError):
            ex.rename_files(self.folder, apply=True)
        self.assertEqual(source.read_text(), 'another')

    def test_organise_and_unknown_extensions(self):
        (self.folder / 'PHOTO.PNG').write_bytes(b'image')
        (self.folder / 'keep.xyz').write_text('keep')
        exercise(2).organise(self.folder)
        self.assertFalse((self.folder / 'Images').exists())
        exercise(2).organise(self.folder, apply=True)
        self.assertTrue((self.folder / 'Images/PHOTO.PNG').exists())
        self.assertTrue((self.folder / 'keep.xyz').exists())
        (self.folder / 'PHOTO.PNG').write_bytes(b'new')
        with self.assertRaises(FileExistsError):
            exercise(2).organise(self.folder, apply=True)

    def test_word_counts_and_stable_colours(self):
        self.assertEqual(exercise(3).word_counts('Python, PYTHON! café 123'), {'python': 2, 'café': 1})
        ex = exercise(4)
        self.assertEqual(ex.text_colours('Hello hello'), ex.text_colours('hello'))
        self.assertEqual(ex.text_colours('hello')['hello'], ex.text_colours('world hello')['hello'])

    def test_colour_conversions_and_palette(self):
        ex = exercise(5)
        self.assertEqual(ex.hex_to_rgb('#FF8000'), (255, 128, 0))
        self.assertEqual(ex.rgb_to_hex((255, 128, 0)), '#FF8000')
        with self.assertRaises(ValueError):
            ex.hex_to_rgb('#GG0000')
        with self.assertRaises(ValueError):
            ex.rgb_to_hex((256, 0, 0))
        self.assertEqual(exercise(6).nearest_colour((254, 0, 0)), 'red')
        self.assertEqual(exercise(7).make_palette(10), exercise(7).make_palette(10))
        self.assertEqual(len(exercise(7).make_palette(10)), 5)

    def test_swatch_pixels(self):
        path = self.folder / 'strip.png'
        exercise(8).save_swatch([[255, 0, 0], [0, 0, 255]], path, 12)
        with Image.open(path) as image:
            self.assertEqual(image.size, (24, 12))
            self.assertEqual(image.getpixel((13, 5)), (0, 0, 255))

    def test_resize_and_transparency_conversion(self):
        source = self.folder / 'input'
        source.mkdir()
        Image.new('RGBA', (1200, 600), (255, 0, 0, 0)).save(source / 'large.png')
        Image.new('RGB', (120, 60), 'blue').save(source / 'small.png')
        results = exercise(9).resize_images(source, self.folder / 'resized')
        with Image.open(results[0]) as image:
            self.assertEqual(image.size, (800, 400))
        with Image.open(results[1]) as image:
            self.assertEqual(image.size, (120, 60))
        converted = exercise(10).convert_images(source, self.folder / 'jpg')
        with Image.open(converted[0]) as image:
            self.assertEqual(image.getpixel((0, 0)), (255, 255, 255))
        with Image.open(source / 'large.png') as image:
            self.assertEqual(image.size, (1200, 600))

    def test_watermark_and_dominant_colour(self):
        source = self.folder / 'input'
        source.mkdir()
        Image.new('RGB', (200, 100), 'red').save(source / 'red.png')
        result = exercise(11).watermark_images(source, self.folder / 'marked', 'Test')[0]
        with Image.open(result) as image:
            self.assertNotEqual(image.getpixel((1, 99)), (255, 0, 0))
        self.assertEqual(helpers.dominant_colour(source / 'red.png'), (255, 0, 0))

    def test_wav_duration_format_and_overwrite(self):
        path = self.folder / 'tone.wav'
        helpers.write_tones([440, 880], path, duration=0.5)
        with wave.open(str(path), 'rb') as audio:
            self.assertEqual(audio.getnframes(), 22050)
            self.assertEqual(audio.getsampwidth(), 2)
            self.assertEqual(audio.getnchannels(), 1)
        with self.assertRaises(FileExistsError):
            helpers.write_tones([440], path)
        with self.assertRaises(ValueError):
            helpers.write_tones([440], self.folder / 'bad.wav', duration=-1)

    def test_reversible_melody_and_colour_pitch(self):
        ex = exercise(15)
        text = 'hello python'
        self.assertEqual(ex.decode(ex.encode(text)), text)
        with self.assertRaises(ValueError):
            ex.encode('hello!')
        self.assertEqual(helpers.colour_pitch((0, 0, 0)), 220)
        self.assertEqual(helpers.colour_pitch((255, 255, 255)), 880)

    def test_speech_calls_without_speaker(self):
        engine = MagicMock()
        with patch('pyttsx3.init', return_value=engine):
            exercise(17).speak('hello', 150)
        engine.say.assert_called_once_with('hello')
        engine.setProperty.assert_called_once_with('rate', 150)
        engine.runAndWait.assert_called_once()

    def test_batch_speech_with_fake_engine(self):
        source = self.folder / 'texts'
        source.mkdir()
        (source / 'hello.txt').write_text('Hello')
        (source / 'empty.txt').write_text('')
        engine = MagicMock()
        engine.save_to_file.side_effect = lambda text, path: helpers.write_tones([440], path)
        with patch('pyttsx3.init', return_value=engine):
            results = exercise(18).texts_to_audio(source, self.folder / 'speech')
        self.assertEqual(len(results), 1)
        self.assertTrue(results[0].exists())

    def test_recorder_with_simulated_microphone(self):
        import numpy as np
        with patch('sounddevice.rec', return_value=np.zeros((4410, 1), dtype='int16')) as rec:
            with patch('sounddevice.wait'):
                path = exercise(19).record_note(self.folder / 'voice.wav', 0.1)
        rec.assert_called_once_with(4410, samplerate=44100, channels=1, dtype='int16')
        with wave.open(str(path)) as audio:
            self.assertEqual(audio.getnframes(), 4410)

    def test_image_melody_report(self):
        source = self.folder / 'images'
        source.mkdir()
        Image.new('RGB', (10, 10), 'black').save(source / 'a.png')
        Image.new('RGB', (10, 10), 'white').save(source / 'b.png')
        output = self.folder / 'melody.wav'
        rows = exercise(20).images_to_melody(source, output)
        self.assertEqual([row[-1] for row in rows], [220, 880])
        with output.with_suffix('.csv').open() as file:
            self.assertEqual(len(list(csv.reader(file))), 3)

    def test_every_cli_help(self):
        for path in sorted(ROOT.glob('[0-9][0-9]_*.py')):
            result = subprocess.run([sys.executable, str(path), '--help'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, f'{path.name}: {result.stderr}')

    def test_portable_cli_pipeline(self):
        for number in (3, 4, 7, 8, 9, 10, 11, 13, 14, 15, 16, 20):
            path = next(ROOT.glob(f'{number:02d}_*.py'))
            suffix = {3: '.csv', 4: '.json', 7: '.json', 8: '.png'}.get(number, '.wav')
            output = self.folder / f'output_{number}{suffix}'
            result = subprocess.run([sys.executable, str(path), '--output', str(output)],
                                    cwd=self.folder, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, f'{path.name}: {result.stderr}')
            self.assertTrue(output.exists())


if __name__ == '__main__':
    unittest.main()
