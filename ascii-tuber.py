import sounddevice as sd
import numpy as np
import os
import sys
import time
import random

# Konfigurasi warna ANSI
RESET = "\033[0m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
BOLD = "\033[1m"
DIM = "\033[2m"
WHITE = "\033[97m"
BLUE = "\033[94m"

# Sans Undertale ASCII Art - Silent (Mata Hitam)
CLOSED_MOUTH = f"""{WHITE}{BOLD}
                ██████████████
             ████▓▓▓▓▓▓▓▓▓▓▓▓▓▓████
           ██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██
          ██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██
          ██▓▓████████▓▓▓▓▓▓████████▓▓██
          ██▓▓████████▓▓▓▓▓▓████████▓▓██
          ██▓▓████████▓▓▓▓▓▓████████▓▓██
          ██▓▓▓▓▓▓▓▓▓▓▓▓██▓▓▓▓▓▓▓▓▓▓▓▓██
          ░░██▓▓▓▓▓▓▓▓██████▓▓▓▓▓▓▓▓██░░
          ████▓▓██████████████████▓▓████
          ██▓▓██▓█▓█▓█▓█▓█▓█▓█▓█▓█▓██▓▓██
          ██▓▓██████████████████████▓▓██
            ██████████████████████████
{RESET}"""

# Sans Undertale ASCII Art - Talking (Mata Glowing + Mulut Gigi)
OPEN_MOUTH = f"""{WHITE}{BOLD}
                ██████████████
             ████▓▓▓▓▓▓▓▓▓▓▓▓▓▓████
           ██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██
          ██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██
          ██▓▓{CYAN}████████{WHITE}▓▓▓▓▓▓████████▓▓██
          ██▓▓{CYAN}████████{WHITE}▓▓▓▓▓▓████████▓▓██
          ██▓▓{CYAN}████████{WHITE}▓▓▓▓▓▓████████▓▓██
          ██▓▓▓▓▓▓▓▓▓▓▓▓██▓▓▓▓▓▓▓▓▓▓▓▓██
          ░░██▓▓▓▓▓▓▓▓██████▓▓▓▓▓▓▓▓██░░
          ████▓▓██████████████████▓▓████
          ██▓▓██▒▒█▒▒█▒▒█▒▒█▒▒█▒▒█▒▒██▓▓██
          ██▓▓██▒▒█▒▒█▒▒█▒▒█▒▒█▒▒█▒▒██▓▓██
            ██████████████████████████
{RESET}"""

# Ambang batas suara (silakan sesuaikan jika terlalu sensitif/kurang peka)
THRESHOLD = 11.0 


def generate_matrix_background(width=80, height=25):
    """Generate matrix rain effect background"""
    matrix_chars = ['0', '1', '█', '▓', '▒', '░', '║', '╚', '╝', '╗', '╔']
    background = []
    
    for row in range(height):
        line = ""
        for col in range(width):
            # Area tengah untuk karakter (kosongkan)
            if 20 <= row <= 35 and 15 <= col <= 65:
                line += " "
            else:
                # Random matrix effect di background
                if random.random() < 0.3:
                    line += f"{GREEN}{DIM}{random.choice(matrix_chars)}{RESET}"
                else:
                    line += " "
        background.append(line)
    
    return "\n".join(background)

def create_ui_frame(character, volume, is_speaking):
    """Create game-like UI frame - Undertale Style"""
    status_color = CYAN if is_speaking else BLUE
    status_text = "* you're gonna have a bad time..." if is_speaking else "* sans is relaxing."
    
    # Volume bar
    bar_length = 30
    filled = int((min(volume, 20) / 20) * bar_length)
    volume_bar = "█" * filled + "░" * (bar_length - filled)
    
    # HP bar style (Undertale)
    hp_style = f"{WHITE}HP {CYAN}{'█' * 20}{WHITE} LV 1{RESET}"
    
    ui = f"""
{CYAN}{DIM}{'━' * 80}{RESET}

{character}

{CYAN}{DIM}{'━' * 80}{RESET}
{BOLD}{WHITE}╔════════════════════════════════════════════════════════════════════════════╗
║  {status_color}* {status_text:<68}{WHITE}║
║  {hp_style}  {WHITE}│  VOL: {CYAN}[{volume_bar}] {volume:05.2f}{WHITE}                      ║
╚════════════════════════════════════════════════════════════════════════════╝{RESET}
{BLUE}{DIM}
    SANS UNDERTALE EDITION  
  * you feel like you're going to have a good time. (threshold: {THRESHOLD})
{'━' * 80}{RESET}
"""
    return ui

def callback(indata, frames, time_info, status):
    # Menghitung volume suara (RMS)
    volume_norm = np.linalg.norm(indata) * 10 / np.sqrt(len(indata))
    
    # Bersihkan layar terminal (Windows: 'cls', Mac/Linux: 'clear')
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Logika deteksi mulut
    is_speaking = volume_norm > THRESHOLD
    character = OPEN_MOUTH if is_speaking else CLOSED_MOUTH
    
    # Tampilkan UI dengan background matrix
    print(create_ui_frame(character, volume_norm, is_speaking))
    
    # Delay kecil untuk mengurangi kedipan
    time.sleep(0.05)

print(f"""{BLUE}{BOLD}
╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║                    {WHITE}☠  UNDERTALE - SANS EDITION  ☠{BLUE}                        ║
║                                                                            ║
║              {CYAN}* The skeleton appears to be watching you...{BLUE}             ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝
{RESET}""")

time.sleep(1)

# Memulai stream audio
try:
    with sd.InputStream(callback=callback):
        while True:
            pass
except KeyboardInterrupt:
    print(f"\n\n{BLUE}{BOLD}╔════════════════════════════════════════════════════════════════════════════╗")
    print(f"║                  {WHITE}* You're filled with DETERMINATION.{BLUE}                     ║")
    print(f"║                        {CYAN}* See you later, buddy.{BLUE}                        ║")
    print(f"╚════════════════════════════════════════════════════════════════════════════╝{RESET}\n")