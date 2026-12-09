# Python Media Automation

A Python automation learning project with 20 completed command-line exercises for
files, text reports, colours, images, generated audio and speech. It follows on
from [ml-text-tokenization](https://github.com/Martins-Fred/ml-text-tokenization).

The exercises progress from small functions to a batch image-to-audio pipeline.
Some colour and sound exercises teach building blocks used by the later automation
tasks. Reference implementations and checks were completed with Codex assistance;
the separate workbook is for rebuilding them independently.

## Project purpose and learning

This project is a set of Python exercises for practising automation with text, images, colour, audio, and speech.

I used AI assistance while developing this project. I’m reviewing the code and using the exercises to practise Python automation.

The completed scripts are reference examples. The separate practice workbook lets me attempt the exercises independently and check what I can explain and do on my own.

## Quick start on Windows

Use Python 3.12 or newer. Open PowerShell in the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe create_samples.py
.\.venv\Scripts\python.exe 01_batch_renamer.py
.\.venv\Scripts\python.exe 03_word_frequency_report.py
```

The commands below use `python` for brevity. Use the virtual environment's Python
path above, or activate your environment first. You do not need VS Code: IDLE,
another plain-text editor, and a terminal are enough. On macOS/Linux, the virtual
environment interpreter is `.venv/bin/python`.

Default inputs and outputs are located relative to the scripts, so the scripts
also work when launched from another directory. Your own relative path arguments
are resolved from your terminal's current directory. Quote paths containing spaces.

## Exercises

| # | Exercise | Behaviour |
| --- | --- | --- |
| 01 | [Batch renamer](01_batch_renamer.py) | Preview or apply sequential names without replacing existing files. |
| 02 | [Folder organiser](02_folder_organiser.py) | Preview or move recognised files into Images, Audio and Docs. |
| 03 | [Word frequency report](03_word_frequency_report.py) | Count words in UTF-8 text and save the top ten to CSV. |
| 04 | [Text to colour](04_text_to_colour.py) | Create a repeatable word-to-RGB vocabulary in JSON. |
| 05 | [Hex/RGB converter](05_hex_rgb_converter.py) | Convert six-digit hex colours and RGB values. |
| 06 | [Nearest colour name](06_nearest_colour_name.py) | Find the closest name in a small RGB palette. |
| 07 | [Random palette](07_random_palette.py) | Generate five related colours, with an optional seed. |
| 08 | [Colour swatch image](08_colour_swatch_image.py) | Render a JSON palette as a PNG strip. |
| 09 | [Batch resizer](09_batch_resizer.py) | Shrink image copies to a maximum width, preserving aspect ratio. |
| 10 | [Format converter](10_format_converter.py) | Convert PNGs to JPEGs, placing transparency on white. |
| 11 | [Text watermark](11_text_watermark.py) | Put a readable text label on image copies. |
| 12 | [Dominant colour](12_dominant_colour.py) | Count exact RGB pixels with a dictionary. |
| 13 | [Tone generator](13_tone_generator.py) | Save a one-second 440 Hz tone, or choose a pitch and duration. |
| 14 | [Note scale](14_note_scale.py) | Save C through B from a dictionary; use --play to listen. |
| 15 | [Text to melody](15_text_to_melody.py) | Encode letters/spaces into notes; decode the companion JSON. |
| 16 | [Colour to sound](16_colour_to_sound.py) | Map RGB brightness to a pitch and save a WAV. |
| 17 | [Text reader](17_text_reader.py) | Speak a sentence with the installed offline voice. |
| 18 | [Batch text to audio](18_batch_text_to_audio.py) | Create a spoken WAV for each nonempty text file. |
| 19 | [Voice note recorder](19_voice_note_recorder.py) | Record the microphone to a timestamped WAV. |
| 20 | [Image to melody](20_image_to_melody.py) | Combine colour extraction and audio generation, with a CSV report. |

Every script supports `--help`. Most have a sample input and can run without
arguments. Exercise 17 speaks immediately when run; exercise 19 records immediately.

## Useful commands

```powershell
# Preview first, then apply to a disposable practice folder.
python 01_batch_renamer.py "samples/input/rename_test" --prefix trip
python 01_batch_renamer.py "samples/input/rename_test" --prefix trip --apply
python 02_folder_organiser.py "samples/input/organise_test" --apply

# Connect two colour automation steps.
python 07_random_palette.py --seed 42 --output samples/output/my_palette.json
python 08_colour_swatch_image.py samples/output/my_palette.json --output samples/output/my_swatch.png

# Batch-process images; originals stay in place.
python 09_batch_resizer.py --width 600 --output samples/output/small
python 11_text_watermark.py --text "Practice image"

# Generate audio and decode saved note data.
python 14_note_scale.py --play
python 15_text_to_melody.py "hello python"
python 15_text_to_melody.py --decode samples/output/text_melody.json
python 20_image_to_melody.py

# Local speech and microphone exercises.
python 17_text_reader.py "I am practising automation"
python 18_batch_text_to_audio.py
python 19_voice_note_recorder.py --seconds 5
```

## Behaviour and boundaries

- Exercises 01 and 02 preview by default. `--apply` changes names or locations.
  They skip subfolders, hidden files and symbolic links. Rename collisions are
  rejected before the rename batch starts. Unknown organiser extensions stay put.
- Generated files refuse to replace existing outputs. For another run, use a new
  `--output` path, or remove only your previous practice output. Batch image jobs
  stop on an unreadable image; outputs from earlier files may already exist.
- Image copies keep the original filename plus the output extension, for example
  `red.png.jpg`, to avoid clashes between different source formats. Resize does
  not enlarge small images. Animated images use their first frame.
- Dominant colour counts exact RGB values; it is not a perceptual clustering
  algorithm. It ignores alpha, so transparent pixels contribute their stored RGB.
  Colour-to-pitch uses average RGB brightness: different colours can share a pitch.
- The melody decoder reads note JSON, not sound recordings. Only a-z letters and
  spaces are supported, and uppercase text is normalised to lowercase.
- Speech requires a working system voice. Microphone/speaker use requires a local
  audio device and OS permission. These features may not work in online notebooks.
  The main tested platform is Windows; other systems may require native speech
  or PortAudio packages. Speech files are produced by the installed system engine.
- `create_samples.py` adds missing synthetic examples without overwriting files.
  The empty `rename_test` files are naming practice placeholders, including its
  `photo.png`; use `samples/input/images` for real image processing.
- User-generated audio and all other `samples/output` results are ignored by Git.
  Never put private recordings or personal input files into a public commit.

## Tests

```powershell
python -m unittest discover -s tests -v
```

The 15 automated checks cover preview/apply behaviour, collisions, conversions,
image dimensions and pixels, WAV format and duration, reversible note encoding,
all 20 help commands, and portable command-line pipelines. Speech and microphone
unit tests use simulated devices. Batch speech was also exercised with the local
Windows voice and produced nonempty WAV files. Listening quality and real microphone
capture still require a manual local check.

GitHub Actions runs the automated checks on Windows with Python 3.12.

## Independent practice

Download [the Word practice workbook](docs/python-automation-practice-workbook.docx).
It contains 20 tasks, fixtures, hints, checks and stretch exercises, with space for
your plans and notes. Work in a separate `practice-work` folder, try each task
without looking at the completed scripts, then compare your results.

## Layout

```text
01_*.py ... 20_*.py    Numbered reference implementations
media_helpers.py      Shared paths, file checks, colour and audio helpers
create_samples.py     Synthetic sample generator
samples/input/        Small practice inputs
samples/output/       Local generated files (ignored by Git)
tests/                Automated behaviour checks
docs/                 Portable Word practice workbook
```
