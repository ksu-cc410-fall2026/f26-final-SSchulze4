"""Sample Main Project File.

This file is executed when the entire src directory is run using Python
and serves as the main entry point for the application. On X Server.

Usage:
    python3 -m src - execute this program.

Author: Sean Schulze
Version: 0.1
"""

import sys
from MonsterEncounter.monsterencounter.Main import Main
app = Main.main(sys.argv)
app.run()
