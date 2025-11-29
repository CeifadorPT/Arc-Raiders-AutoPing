# AutoPing Utility

A lightweight, external Python utility designed to automate middle-mouse clicks when holding both the Left and Right mouse buttons. Useful for games or applications requiring repetitive pinging or middle-click actions while aiming.

## Features

- **Smart Activation**: Only activates when *both* LMB and RMB are held down.
- **Visual Interface**: Clean console UI with ASCII art and real-time status indicators.
- **Toggleable**: Easily enable/disable without closing the script.
- **Safety Kill Switch**: Instant force-exit using the `Delete` key.
- **Low Latency**: Runs on a high-performance background thread.

## Requirements

- Python 3.x
- Windows OS (Uses `ctypes` for input detection)

### Dependencies
Install the required libraries using pip:

```bash
pip install keyboard mouse colorama
```

## Usage

1. Run the script:
   ```bash
   python 1.py
   ```
2. The console window will appear with the status menu.

### Controls

| Key | Action |
| :--- | :--- |
| **NUM 9** | Toggle AutoPing ON/OFF |
| **NUM 0** | Exit Application |
| **DELETE** | Force Quit (Panic Button) |
| **LMB + RMB** | Hold to activate AutoPing (while ON) |

## Disclaimer

This software is for educational purposes only. Using automation tools or macros in Arc Raiders violates Terms of Service and could lead to account bans. Use responsibly and at your own risk.
