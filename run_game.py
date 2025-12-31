#!/usr/bin/env python3
"""
Entry point for running the poker game.
Run this from the project root: python3 run_game.py
"""
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main import main

if __name__ == "__main__":
    main()

