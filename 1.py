import ctypes
import os
import threading
import time

import colorama
import keyboard
import mouse
from colorama import Fore, Style


class AutoPing:
    """Background worker that fires middle clicks while LMB+RMB are held."""

    CLICK_INTERVAL = 0.5
    _VK_DELETE = 0x2E
    _VK_LBUTTON = 0x01
    _VK_RBUTTON = 0x02

    def __init__(self):
        self.enabled = True
        self.running = True
        self.last_click_time = time.time() - self.CLICK_INTERVAL
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._delete_triggered = False

    def start(self):
        if not self._thread.is_alive():
            self._thread.start()

    def _loop(self):
        while self.running:
            if self.enabled and self._combo_pressed():
                current_time = time.time()
                if current_time - self.last_click_time >= self.CLICK_INTERVAL:
                    mouse.click(button="middle")
                    self.last_click_time = current_time
            else:
                # reset timer so the next activation fires immediately
                self.last_click_time = time.time() - self.CLICK_INTERVAL

            if self._delete_pressed():
                self._delete_triggered = True
                self.running = False
                break

            time.sleep(0.003)

    @staticmethod
    def _button_down(vk_code: int) -> bool:
        return bool(ctypes.windll.user32.GetAsyncKeyState(vk_code) & 0x8000)

    def _combo_pressed(self) -> bool:
        return self._button_down(self._VK_LBUTTON) and self._button_down(self._VK_RBUTTON)

    def toggle(self) -> bool:
        self.enabled = not self.enabled
        if self.enabled:
            self.last_click_time = time.time() - self.CLICK_INTERVAL
        return self.enabled

    def shutdown(self):
        self.running = False
        if self._thread.is_alive():
            self._thread.join(timeout=1)

    def _delete_pressed(self) -> bool:
        return self._button_down(self._VK_DELETE)

    @property
    def delete_triggered(self) -> bool:
        return self._delete_triggered


class ConsoleMenu:
    """Handles ASCII art display and keypad-only controls info."""

    ASCII_ART = r"""
    ███    ██ ██  ██████   ██████   █████  ██████  ██  ██████ ███████ ███████ 
    ████   ██ ██ ██       ██       ██   ██ ██   ██ ██ ██      ██      ██      
    ██ ██  ██ ██ ██   ███ ██   ███ ███████ ██████  ██ ██      █████   ███████ 
    ██  ██ ██ ██ ██    ██ ██    ██ ██   ██ ██   ██ ██ ██      ██           ██ 
    ██   ████ ██  ██████   ██████  ██   ██ ██   ██ ██  ██████ ███████ ███████                                                                                                                                               
    """

    def __init__(self):
        colorama.init(autoreset=True)

    @staticmethod
    def _clear_console():
        os.system("cls" if os.name == "nt" else "clear")

    def render(self, autoping_on: bool):
        self._clear_console()
        print(Fore.CYAN + self.ASCII_ART + Style.RESET_ALL)
        print(Fore.WHITE + " NUMPAD CONTROLS" + Style.RESET_ALL)
        print(Fore.YELLOW + " ──────────────────────────────" + Style.RESET_ALL)

        status_color = Fore.GREEN if autoping_on else Fore.RED
        status_text = "ON" if autoping_on else "OFF"
        print(f" {Fore.CYAN}NUM 9{Style.RESET_ALL} - AutoPing [{status_color}{status_text}{Style.RESET_ALL}] (Banable)")
        print(f" {Fore.CYAN}NUM 0{Style.RESET_ALL} - Exit")
        print(Fore.YELLOW + "\n Press NUMPAD keys only." + Style.RESET_ALL)
        print(Fore.BLUE + "\n Hold LMB + RMB to auto-ping. Press Delete to force-exit." + Style.RESET_ALL)


def main():
    autoping = AutoPing()
    autoping.start()

    menu = ConsoleMenu()
    menu.render(autoping.enabled)

    shutdown_event = threading.Event()

    def toggle_autoping():
        state = autoping.toggle()
        menu.render(state)

    def shutdown():
        if shutdown_event.is_set():
            return
        shutdown_event.set()
        autoping.shutdown()
        keyboard.unhook_all_hotkeys()
        print("\n👋 AutoPing stopped!")

    keyboard.add_hotkey("num 9", toggle_autoping, suppress=True)
    keyboard.add_hotkey("num 0", shutdown, suppress=True)

    try:
        while not shutdown_event.is_set():
            if autoping.delete_triggered:
                shutdown()
                break
            time.sleep(0.1)
    except KeyboardInterrupt:
        shutdown()


if __name__ == "__main__":
    main()

