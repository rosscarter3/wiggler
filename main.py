import ctypes
import platform
import time
from pynput.keyboard import Controller as KeyboardController, Key
from pynput.mouse import Controller


def main():
    if platform.system() == "Windows":
        ES_CONTINUOUS = 0x80000000
        ES_DISPLAY_REQUIRED = 0x00000002
        ES_SYSTEM_REQUIRED = 0x00000001
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_DISPLAY_REQUIRED | ES_SYSTEM_REQUIRED)

    mouse = Controller()
    keyboard = KeyboardController()

    count = 0
    try:
        while True:
            pos = mouse.position
            mouse.position = (pos[0] + 1, pos[1])
            time.sleep(0.1)
            mouse.position = pos
            keyboard.press(Key.shift)
            keyboard.release(Key.shift)
            count += 1
            print(f"\rWiggled {count} time{'s' if count != 1 else ''}", end="", flush=True)
            time.sleep(30)
    finally:
        if platform.system() == "Windows":
            ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
