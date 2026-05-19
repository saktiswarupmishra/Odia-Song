"""
╔══════════════════════════════════════════════════════════════╗
║              ହେଲା କି ପ୍ରେମ — HELA KI PREMA                  ║
║          Terminal Lyrics Player (Odia Song)                   ║
║                                                              ║
║   Singers : Humane Sagar & Aseema Panda                      ║
║   Lyricist: Arun Mantri                                      ║
║   Music   : Asad Nizam                                       ║
║   Label   : Amara Muzik                                      ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import sys
import io
import time
import random
import threading
import subprocess
import shutil

# ── Auto-launch in Windows Terminal for proper Odia script rendering ──
# Legacy cmd.exe/PowerShell console cannot render complex Indic scripts properly
# Windows Terminal (wt.exe) has full text shaping support
if sys.platform == 'win32' and 'WT_SESSION' not in os.environ:
    wt_path = shutil.which('wt')
    if wt_path:
        # Re-launch inside Windows Terminal
        script_path = os.path.abspath(__file__)
        subprocess.Popen([wt_path, 'python', script_path])
        sys.exit(0)


# ── Force UTF-8 encoding on Windows terminal ──
if sys.platform == 'win32':
    os.system('chcp 65001 >nul 2>&1')
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from colorama import Fore, Back, Style, init

# ── Initialize colorama ──
init(wrap=False)

# Enable Windows ANSI escape sequences & set Odia-compatible font
if sys.platform == 'win32':
    import ctypes
    from ctypes import wintypes

    kernel32 = ctypes.windll.kernel32
    # Enable virtual terminal processing
    kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)

    # ── Change console font to "Nirmala UI" (supports Odia ଓଡ଼ିଆ script) ──
    # Default fonts like Consolas/Lucida Console don't have Odia glyphs
    try:
        class COORD(ctypes.Structure):
            _fields_ = [("X", ctypes.c_short), ("Y", ctypes.c_short)]

        class CONSOLE_FONT_INFOEX(ctypes.Structure):
            _fields_ = [
                ("cbSize", ctypes.c_ulong),
                ("nFont", ctypes.c_ulong),
                ("dwFontSize", COORD),
                ("FontFamily", ctypes.c_uint),
                ("FontWeight", ctypes.c_uint),
                ("FaceName", ctypes.c_wchar * 32)
            ]

        font = CONSOLE_FONT_INFOEX()
        font.cbSize = ctypes.sizeof(CONSOLE_FONT_INFOEX)
        font.nFont = 0
        font.dwFontSize.X = 0
        font.dwFontSize.Y = 22   # Font size in pixels
        font.FontFamily = 0x00   # FF_DONTCARE
        font.FontWeight = 400    # FW_NORMAL
        font.FaceName = "Nirmala UI"

        handle = kernel32.GetStdHandle(-11)
        kernel32.SetCurrentConsoleFontEx(
            handle, ctypes.c_long(False), ctypes.pointer(font)
        )
    except Exception:
        pass  # If font change fails, continue with default font

# ═══════════════════════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════════════════════
SONG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "creator.mpeg")

# Color palette for lyrics display
MALE_COLOR = Fore.CYAN          # Male vocals (Humane Sagar)
FEMALE_COLOR = Fore.MAGENTA     # Female vocals (Aseema Panda)
BOTH_COLOR = Fore.YELLOW        # Duet parts
CHORUS_COLOR = Fore.GREEN       # Chorus / hook line
MUSIC_COLOR = Fore.BLUE         # Instrumental sections
TITLE_COLOR = Fore.WHITE        # Title / info text
DIM = Style.DIM
BRIGHT = Style.BRIGHT
RESET = Style.RESET_ALL

# ═══════════════════════════════════════════════════════════
# LYRICS DATA — (timestamp_seconds, lyric_line, color, type)
# type: "male", "female", "both", "chorus", "music", "info"
# Song duration: ~48 seconds (short clip of Hela Ki Prema)
# ═══════════════════════════════════════════════════════════

LYRICS = [
    # --- Intro Music ---
    (0.0,   "♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫", "music"),

    # --- Pre-Chorus (Male - Humane Sagar) ---
    (2.0,   "ଆକାଶଟା ମାଟି ସାଥେ ମିଶେ ଯଉଁଠି", "male"),
    (3.5,   "(Akashata mati sathe mise jouthi)", "info"),
    (6.0,   "ମନ ମୋର ହଜିଗଲା ସେଇଠି", "male"),
    (7.5,   "(Mana mora hajigala seithi)", "info"),

    # --- Pre-Chorus (Female - Aseema Panda) ---
    (10.0,  "ସପନକୁ ଆଖି ବସି ଗଢ଼େ ଯଉଁଠି", "female"),
    (11.5,  "(Sapanaku akhi basi gadhe jouthi)", "info"),
    (14.0,  "ନିଦ ମୋର ହଜିଗଲା ସେଇଠି", "female"),
    (15.5,  "(Nida mora hajigala seithi)", "info"),

    # --- Bridge (Male) ---
    (18.0,  "ଏମିତି ହେଲା ମୋ ଜୀବନେ ପ୍ରଥମ..", "male"),
    (19.5,  "(Emiti hela mo jibane pratama..)", "info"),

    # --- Chorus (Both) ---
    (22.0,  "✧ କହିଦେ.. କହିଦେ.. ହେଲା କି ପ୍ରେମ ✧", "chorus"),
    (23.5,  "  (Kahide.. Kahide.. Hela Ki Prema)", "info"),
    (26.0,  "✧ କହିଦେ.. କହିଦେ.. ହେଲା କି ପ୍ରେମ ✧", "chorus"),
    (27.5,  "  (Kahide.. Kahide.. Hela Ki Prema)", "info"),

    # --- Interlude Music ---
    (30.0,  "♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫", "music"),

    # --- Chorus Repeat (Both) ---
    (34.0,  "✧ କହିଦେ.. କହିଦେ.. ହେଲା କି ପ୍ରେମ ✧", "chorus"),
    (35.5,  "  (Kahide.. Kahide.. Hela Ki Prema)", "info"),
    (38.0,  "✧ କହିଦେ.. କହିଦେ.. ହେଲା କି ପ୍ରେମ ✧", "chorus"),
    (39.5,  "  (Kahide.. Kahide.. Hela Ki Prema)", "info"),

    # --- Outro ---
    (42.0,  "♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫", "music"),
    (46.0,  "❤  ଧନ୍ୟବାଦ! Thank you for listening!  ❤", "info"),
]

# ═══════════════════════════════════════════════════════════
# TERMINAL ANIMATION FUNCTIONS
# ═══════════════════════════════════════════════════════════

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def get_terminal_width():
    """Get terminal width for centering text"""
    try:
        return os.get_terminal_size().columns
    except:
        return 80


def center_text(text, width=None):
    """Center text in terminal"""
    if width is None:
        width = get_terminal_width()
    # Strip ANSI codes for accurate length calculation
    import re
    clean = re.sub(r'\x1b\[[0-9;]*m', '', text)
    padding = max(0, (width - len(clean)) // 2)
    return " " * padding + text


def typing_effect(text, color=Fore.WHITE, delay=0.015, center=True):
    """Display text with a typing animation effect"""
    width = get_terminal_width()
    if center:
        import re
        clean = re.sub(r'\x1b\[[0-9;]*m', '', text)
        padding = max(0, (width - len(clean)) // 2)
        sys.stdout.write(" " * padding)
    
    for char in text:
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(delay)
    print(RESET)


def glow_text(text, color=Fore.WHITE, center_it=True):
    """Display text with a glow/pulse effect"""
    width = get_terminal_width()
    
    # Dim → Bright → Normal
    phases = [
        (DIM + color, 0.08),
        (BRIGHT + color, 0.12),
        (color, 0.0),
    ]
    for style, wait in phases:
        if center_it:
            print(f"\r{center_text(style + text + RESET, width)}", end="")
        else:
            print(f"\r{style}{text}{RESET}", end="")
        sys.stdout.flush()
        if wait > 0:
            time.sleep(wait)
    print()


def music_bar_animation(duration=0.5):
    """Show animated music bars ▁▂▃▄▅▆▇█"""
    bars = "▁▂▃▄▅▆▇█▇▆▅▃▂▁"
    width = get_terminal_width()
    end_time = time.time() + duration
    colors = [Fore.CYAN, Fore.MAGENTA, Fore.GREEN, Fore.YELLOW, Fore.BLUE]
    
    while time.time() < end_time:
        bar_str = ""
        for i in range(20):
            idx = random.randint(0, len(bars) - 1)
            c = colors[i % len(colors)]
            bar_str += c + bars[idx]
        
        centered = center_text(bar_str + RESET, width)
        print(f"\r{centered}", end="")
        sys.stdout.flush()
        time.sleep(0.05)
    
    print(f"\r{' ' * width}\r", end="")


def progress_bar(current, total, width=40):
    """Create a beautiful progress bar"""
    filled = int(width * current / total) if total > 0 else 0
    empty = width - filled
    
    # Time formatting
    cur_min, cur_sec = divmod(int(current), 60)
    tot_min, tot_sec = divmod(int(total), 60)
    
    bar = (
        Fore.WHITE + "  ⟨ " +
        Fore.CYAN + "━" * filled +
        Fore.WHITE + BRIGHT + "●" +
        DIM + Fore.WHITE + "─" * empty +
        Fore.WHITE + " ⟩ " +
        Fore.YELLOW + f"{cur_min}:{cur_sec:02d}" +
        Fore.WHITE + " / " +
        Fore.YELLOW + f"{tot_min}:{tot_sec:02d}" +
        RESET
    )
    return bar


def get_color(lyric_type):
    """Get the color for a lyric type"""
    color_map = {
        "male": MALE_COLOR + BRIGHT,
        "female": FEMALE_COLOR + BRIGHT,
        "both": BOTH_COLOR + BRIGHT,
        "chorus": CHORUS_COLOR + BRIGHT,
        "music": MUSIC_COLOR + BRIGHT,
        "info": DIM + Fore.WHITE,
    }
    return color_map.get(lyric_type, Fore.WHITE)


# ═══════════════════════════════════════════════════════════
# HEADER / TITLE ART
# ═══════════════════════════════════════════════════════════

def show_header():
    """Display the song header with Odia title art"""
    clear_screen()
    width = get_terminal_width()
    
    border = Fore.CYAN + "═" * min(62, width - 4) + RESET
    
    header_lines = [
        "",
        border,
        "",
        Fore.CYAN + BRIGHT + "   ♪  ହେଲା  କି  ପ୍ରେମ  ♪",
        Fore.WHITE + "   H E L A   K I   P R E M A",
        "",
        Fore.YELLOW + "   ┌─────────────────────────────────────┐",
        Fore.YELLOW + "   │" + Fore.WHITE + "  🎤 Humane Sagar & Aseema Panda     " + Fore.YELLOW + "│",
        Fore.YELLOW + "   │" + Fore.WHITE + "  ✍  Lyrics: Arun Mantri             " + Fore.YELLOW + "│",
        Fore.YELLOW + "   │" + Fore.WHITE + "  🎵 Music : Asad Nizam              " + Fore.YELLOW + "│",
        Fore.YELLOW + "   │" + Fore.WHITE + "  📀 Label : Amara Muzik             " + Fore.YELLOW + "│",
        Fore.YELLOW + "   └─────────────────────────────────────┘",
        "",
        Fore.MAGENTA + DIM + "   ─── Odia Romantic Song ── ୨୦୨୧ ───",
        "",
        border,
        "",
    ]
    
    for line in header_lines:
        print(center_text(line, width))
        time.sleep(0.06)
    
    # Animated loading bar
    loading_text = "  ♪ Starting playback..."
    typing_effect(loading_text, Fore.GREEN, delay=0.02)
    print()
    time.sleep(0.3)


# ═══════════════════════════════════════════════════════════
# LEGEND (Color Guide)
# ═══════════════════════════════════════════════════════════

def show_legend():
    """Show color legend for vocal parts"""
    width = get_terminal_width()
    legend_lines = [
        Fore.WHITE + DIM + "   ╭──────────── Legend ────────────╮",
        MALE_COLOR + BRIGHT + "   │  ■ Cyan    = Male (Humane Sagar) │",
        FEMALE_COLOR + BRIGHT + "   │  ■ Magenta = Female (Aseema)     │",
        CHORUS_COLOR + BRIGHT + "   │  ■ Green   = Chorus              │",
        Fore.WHITE + DIM + "   │  ■ Dim     = Transliteration     │",
        Fore.WHITE + DIM + "   ╰───────────────────────────────╯",
        "",
    ]
    for line in legend_lines:
        print(center_text(line, width))
    print()


# ═══════════════════════════════════════════════════════════
# MAIN PLAYER
# ═══════════════════════════════════════════════════════════

def play_song():
    """Main function to play the song with synced lyrics"""
    
    # ── Check song file exists ──
    if not os.path.isfile(SONG_FILE):
        print(Fore.RED + BRIGHT + f"\n  ✘ Song file not found: {SONG_FILE}")
        print(Fore.YELLOW + "  → Please ensure 'creator.mpeg' is in the same folder.\n")
        sys.exit(1)
    
    # ── Initialize pygame mixer ──
    try:
        import pygame
        pygame.mixer.pre_init(frequency=48000, size=-16, channels=2, buffer=1024)
        pygame.mixer.init()
    except ImportError:
        print(Fore.RED + BRIGHT + "\n  ✘ pygame-ce is not installed!")
        print(Fore.YELLOW + "  → Run: pip install pygame-ce\n")
        sys.exit(1)
    except Exception as e:
        print(Fore.RED + f"\n  ✘ Audio initialization error: {e}\n")
        sys.exit(1)
    
    # ── Get song duration ──
    try:
        from mutagen.mp3 import MP3
        audio = MP3(SONG_FILE)
        song_duration = audio.info.length
    except:
        song_duration = 48.0  # fallback
    
    # ── Load song (but don't play yet) ──
    try:
        pygame.mixer.music.load(SONG_FILE)
    except Exception as e:
        print(Fore.RED + f"\n  ✘ Cannot load audio: {e}\n")
        sys.exit(1)
    
    # ── Show header BEFORE playing ──
    show_header()
    show_legend()
    
    width = get_terminal_width()
    displayed_lyrics = []  # track what we've shown
    max_display = 12       # max lyrics visible at once
    
    lyric_index = 0
    
    # ── Print section header ──
    print(center_text(Fore.CYAN + DIM + "┄┄┄┄┄┄┄┄┄┄ ♪ LYRICS ♪ ┄┄┄┄┄┄┄┄┄┄" + RESET, width))
    print()
    
    # ── Start playback from beginning ──
    try:
        pygame.mixer.music.play()
    except Exception as e:
        print(Fore.RED + f"\n  ✘ Cannot play audio: {e}\n")
        sys.exit(1)
    
    # Small delay to let pygame audio engine initialize
    time.sleep(0.05)
    
    last_bar_len = 0  # track progress bar length for clearing
    
    try:
        while pygame.mixer.music.get_busy():
            # ── Use pygame's actual playback position for accurate sync ──
            pos_ms = pygame.mixer.music.get_pos()  # milliseconds since play()
            if pos_ms < 0:
                time.sleep(0.01)
                continue
            current_time = pos_ms / 1000.0  # convert to seconds
            
            # ── Process all lyrics that are due ──
            new_lyric_shown = False
            while lyric_index < len(LYRICS):
                timestamp, lyric_text, lyric_type = LYRICS[lyric_index]
                
                if current_time < timestamp:
                    break
                
                # Clear the progress bar line before printing lyric
                sys.stdout.write("\r" + " " * last_bar_len + "\r")
                sys.stdout.flush()
                
                # Calculate lag (how late we are displaying this lyric)
                lag = current_time - timestamp
                color = get_color(lyric_type)
                
                # If too far behind (>2s), skip animations entirely
                skip_anim = lag > 2.0
                
                if skip_anim:
                    print(center_text(color + lyric_text + RESET, width))
                
                elif lyric_type == "music":
                    if lag < 1.0:
                        music_bar_animation(duration=0.4)
                    glow_text(lyric_text, MUSIC_COLOR + BRIGHT)
                
                elif lyric_type == "chorus":
                    if lag < 0.5:
                        glow_text(lyric_text, CHORUS_COLOR + BRIGHT)
                    else:
                        print(center_text(color + lyric_text + RESET, width))
                
                elif lyric_type == "info":
                    print(center_text(DIM + Fore.WHITE + lyric_text + RESET, width))
                
                elif lyric_type in ("male", "female"):
                    if lag < 0.3:
                        typing_effect(lyric_text, color, delay=0.012)
                    else:
                        print(center_text(color + lyric_text + RESET, width))
                
                elif lyric_type == "both":
                    if lag < 0.3:
                        typing_effect(lyric_text, BOTH_COLOR + BRIGHT, delay=0.012)
                    else:
                        print(center_text(color + lyric_text + RESET, width))
                
                else:
                    print(center_text(color + lyric_text + RESET, width))
                
                displayed_lyrics.append(lyric_text)
                lyric_index += 1
                new_lyric_shown = True
            
            # ── Show progress bar on the SAME last line (overwrite with \r) ──
            bar = progress_bar(current_time, song_duration)
            bar_centered = center_text(bar, width)
            import re
            clean_bar = re.sub(r'\x1b\[[0-9;]*m', '', bar_centered)
            last_bar_len = len(clean_bar) + 5  # extra padding for safety
            sys.stdout.write("\r" + bar_centered)
            sys.stdout.flush()
            
            time.sleep(0.02)
        
        # Clear the progress bar one final time after song ends
        sys.stdout.write("\r" + " " * last_bar_len + "\r\n")
        sys.stdout.flush()
    
    except KeyboardInterrupt:
        pygame.mixer.music.stop()
        print("\n")
        print(center_text(Fore.YELLOW + "⏹  Playback stopped by user." + RESET, width))
    
    finally:
        pygame.mixer.quit()
    
    # ── Show ending ──
    print()
    print(center_text(Fore.CYAN + "═" * 50 + RESET, width))
    print(center_text(Fore.YELLOW + BRIGHT + "✧ ହେଲା କି ପ୍ରେମ — Song Complete ✧" + RESET, width))
    print(center_text(Fore.WHITE + DIM + "Humane Sagar & Aseema Panda • Arun Mantri" + RESET, width))
    print(center_text(Fore.CYAN + "═" * 50 + RESET, width))
    print()


def get_terminal_size_rows():
    """Get terminal height (rows)"""
    try:
        return os.get_terminal_size().lines
    except:
        return 24


# ═══════════════════════════════════════════════════════════
# ENTRY POINT
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    try:
        play_song()
    except Exception as e:
        print(Fore.RED + f"\n  ✘ Error: {e}\n")
        import traceback
        traceback.print_exc()
