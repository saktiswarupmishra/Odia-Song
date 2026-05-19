# Hela Ki Prema - Terminal Lyrics Player

A beautiful, synchronized terminal-based lyrics player for the Odia romantic song **"Hela Ki Prema"** (ହେଲା କି ପ୍ରେମ). 

This project provides a premium, animated terminal experience that syncs lyrics with the audio playback, complete with color-coded vocal parts, transliterations, progress bars, and custom font support for properly rendering the Odia script in the console.

## Features

- 🎵 **Synchronized Audio & Lyrics**: Precisely timed lyrics display synced with the song `creator.mpeg`.
- 🎨 **Color-Coded Vocals**: Different colors for Male (Humane Sagar), Female (Aseema Panda), Duets, and Chorus lines.
- ✨ **Dynamic Animations**: Smooth typing effects, glowing text, and music bar animations for instrumental sections.
- 🗣️ **Transliteration**: Includes English transliterations (dimmed) alongside the Odia lyrics.
- ⏱️ **Real-time Progress Bar**: Displays an interactive progress bar showing the current and total playback time.
- 🪟 **Windows Terminal Auto-Launch**: Automatically detects and restarts within the modern Windows Terminal (`wt.exe`) to ensure proper rendering of complex Indic scripts (like Odia).
- 🔤 **Custom Font Injection**: Attempts to automatically set the console font to **"Nirmala UI"** on Windows to properly display Odia characters without broken glyphs.

## Prerequisites

Before running the player, ensure you have the following installed on your system:

- **Python 3.6 or higher**
- **Windows Terminal** (Highly recommended on Windows for correct Odia script rendering)

### Required Python Libraries

Install the required Python packages using pip:

```bash
pip install pygame-ce colorama mutagen
```

- `pygame-ce`: Used for robust and precise audio playback.
- `colorama`: Used for ANSI escape code support and terminal text coloring.
- `mutagen`: Used to accurately read the duration of the audio file.

## Project Structure

Ensure your project directory looks like this:

```
hela ki/
│
├── lyrics_player.py   # The main Python script
├── creator.mpeg       # The audio file (must be in the same directory)
└── README.md          # This documentation file
```
*(Note: If your audio file has a different name, rename it to `creator.mpeg` or update the `SONG_FILE` constant in the script.)*

## How to Run

1. Open your terminal or command prompt.
2. Navigate to the project directory:
   ```bash
   cd "path/to/hela ki"
   ```
3. Run the Python script:
   ```bash
   python lyrics_player.py
   ```
4. If you are on Windows and not already using Windows Terminal, the script will attempt to automatically launch itself inside Windows Terminal for better font support.

## Controls

- **Stop Playback**: Press `Ctrl + C` at any time to safely stop the playback and exit the application.

## Customization

You can easily customize the player by modifying the variables at the top of `lyrics_player.py`:

- **Colors**: Change `MALE_COLOR`, `FEMALE_COLOR`, `BOTH_COLOR`, `CHORUS_COLOR`, etc., using `colorama.Fore` constants.
- **Lyrics Data**: The `LYRICS` list contains tuples in the format `(timestamp_in_seconds, "lyric_text", "lyric_type")`. You can edit timings or text here.
- **Font**: If you want to use a different font that supports Odia, change the `FaceName` value from `"Nirmala UI"` to your preferred font name around line 77.

## Troubleshooting

- **Broken / Square Characters (▯▯▯)**: This means your terminal font doesn't support the Odia script. Ensure you are running the script in **Windows Terminal** and that the font is set to **Nirmala UI** or another Indic-compatible font.
- **Audio Error / `pygame-ce` not installed**: Make sure you ran `pip install pygame-ce` and are using the correct Python environment.
- **Song file not found**: Ensure the audio file is named exactly `creator.mpeg` and is placed in the exact same folder as the Python script.

## Credits

- **Singers**: Humane Sagar & Aseema Panda
- **Lyricist**: Arun Mantri
- **Music**: Asad Nizam
- **Label**: Amara Muzik
