# -*- coding: utf-8 -*-
"""
MediDose - Main Entry Point
"""
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from medidose.gui.app import MediDoseApp


def main():
    """Main entry point for MediDose application"""
    app = MediDoseApp()
    app.run()


if __name__ == "__main__":
    main()
