# Typing Speed Test

A terminal typing test written in Python with `curses`. Type the sentence shown and watch your words per minute (WPM) update live.

## Features

- A random sentence for each round
- Color feedback: green for correct characters, red for mistakes
- Live WPM counter
- Backspace to correct mistakes
- Play repeatedly without restarting the program

## Requirements

- Python 3.6 or later
- A terminal with color support, wide enough to fit the sentence on one line
- On Windows only, the `windows-curses` package:

```bash
pip install windows-curses
```

## Usage

Save the script as `typing_test.py`, then run:

```bash
python typing_test.py
```

On some systems the command is `python3`.

## How to play

1. Press any key on the welcome screen.
2. Type the sentence exactly as shown, including capitals and punctuation.
3. The round ends when your text matches the sentence. Fix any red characters first.
4. Press any key to start another round.

| Key | Action |
| --- | --- |
| `Backspace` | Delete the last character |
| `Esc` during a test | Abort the round |
| `Esc` on the result screen | Quit |

## How WPM is calculated

```
WPM = (characters typed / 5) / minutes elapsed
```

One "word" counts as five characters. Incorrect characters still on screen are included. The timer starts when the sentence appears, and elapsed time is treated as at least one second.

## Adding sentences

Edit the `text_pool` list in `wpm_test()`:

```python
text_pool = [
    'Your new sentence here',
    'Another sentence to practice',
]
```

Keep each sentence shorter than your terminal width.

## Known limitations

- Backspace may not work in some terminals, which send `\x7f` instead of the keys the script checks for.
- Long sentences or narrow terminals can garble the display or crash the program.