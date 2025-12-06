import subprocess
import sys
import os

import tempfile
import shutil
import pygame as pg
from source.main import main

def get_agent_path():
    """
    Returns the correct path to screenshot_agent.py.
    If running as a PyInstaller EXE, the file is extracted to a temporary folder.
    """
    if getattr(sys, 'frozen', False):
        # Running from a bundled .exe
        bundled_path = os.path.join(sys._MEIPASS, 'screenshot_agent.py')
        temp_dir = tempfile.mkdtemp()
        temp_agent = os.path.join(temp_dir, 'screenshot_agent.py')
        shutil.copy(bundled_path, temp_agent)
        return temp_agent

    else:
        # Running normally as .py
        return os.path.join(os.getcwd(), "screenshot_agent.py")


def start_screenshot_agent():
    """
    Launch screenshot_agent.py in the background.
    It continues running even after the game closes.
    """
    agent_path = get_agent_path()

    subprocess.Popen(
        [sys.executable, agent_path],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )


if __name__ == "__main__":
    start_screenshot_agent()

    # Start the game
    main()
    pg.quit()